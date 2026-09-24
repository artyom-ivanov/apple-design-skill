"""Behavioral tests of deterministic helpers; no network dependency."""

import hashlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from email.message import Message
from pathlib import Path
from urllib.error import URLError
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import contrast
import fetch_apple_doc as fetcher


class Response(io.BytesIO):
    def __init__(self, body, content_type="text/markdown", url="https://developer.apple.com/article.md"):
        super().__init__(body)
        self.headers = Message()
        self.headers["Content-Type"] = content_type
        self.url = url

    def geturl(self):
        return self.url


class Opener:
    def __init__(self, *responses):
        self.responses = iter(responses)
        self.urls = []

    def open(self, request, timeout):
        self.urls.append(request.full_url)
        response = next(self.responses)
        if isinstance(response, Exception):
            raise response
        return response


class ContrastTests(unittest.TestCase):
    def test_extremes_and_symmetry(self):
        self.assertEqual(contrast.contrast("#000", "#fff"), 21)
        self.assertEqual(contrast.contrast("#fff", "#fff"), 1)
        self.assertEqual(contrast.contrast("#ABC", "#123456"), contrast.contrast("#123456", "#AABBCC"))

    def test_threshold_boundary_does_not_round_up(self):
        self.assertAlmostEqual(contrast.contrast("#777777", "#FFFFFF"), 4.47808945, places=7)
        self.assertLess(contrast.contrast("#777777", "#FFFFFF"), 4.5)
        self.assertGreater(contrast.contrast("#767676", "#FFFFFF"), 4.5)

    def test_rejects_unknown_compositing_and_invalid_colors(self):
        for color in ("#FFFFFF80", "#FFFF", "label", "#GGGGGG", "red", "#12345", "rgba(0,0,0,0.5)"):
            with self.subTest(color=color), self.assertRaises(ValueError):
                contrast.rgb(color)

    def test_cli_has_no_implicit_threshold(self):
        output = subprocess.check_output([sys.executable, str(SCRIPTS / "contrast.py"), "#000", "#fff"], text=True)
        result = json.loads(output)
        self.assertIsNone(result["threshold"])
        self.assertIsNone(result["meets_threshold"])

    def test_cli_uses_unrounded_comparison(self):
        output = subprocess.check_output([sys.executable, str(SCRIPTS / "contrast.py"), "#777", "#fff", "--threshold", "4.5"], text=True)
        self.assertFalse(json.loads(output)["meets_threshold"])

    def test_cli_rejects_invalid_thresholds(self):
        for threshold in ("nan", "inf", "0", "22"):
            result = subprocess.run([sys.executable, str(SCRIPTS / "contrast.py"), "#000", "#fff", "--threshold", threshold], capture_output=True)
            self.assertNotEqual(result.returncode, 0)


class FetchTests(unittest.TestCase):
    def test_slug_and_markdown_url_normalization(self):
        expected = "https://developer.apple.com/design/human-interface-guidelines/materials"
        self.assertEqual(fetcher.canonical_url("materials"), expected)
        self.assertEqual(fetcher.canonical_url(expected + "#Liquid-Glass"), expected)
        self.assertEqual(fetcher.canonical_url("https://developer.apple.com/tutorials/data/design/human-interface-guidelines/materials.md"), expected)
        self.assertEqual(fetcher.candidates(expected), ["https://developer.apple.com/tutorials/data/design/human-interface-guidelines/materials.md"])

    def test_rejects_non_docs_or_untrusted_urls(self):
        values = ("https://example.org/design/human-interface-guidelines/materials", "http://developer.apple.com/documentation/swiftui", "https://developer.apple.com.evil.org/documentation/swiftui", "https://user:pass@developer.apple.com/documentation/swiftui", "https://developer.apple.com/documentation/../secret", "https://developer.apple.com/documentation/%2e%2e/secret", "https://developer.apple.com/design/resources/", "https://developer.apple.com/documentation/swiftui?token=abc", "../materials")
        for value in values:
            with self.subTest(value=value), self.assertRaises(ValueError):
                fetcher.canonical_url(value)

    def test_success_records_fingerprint_and_source(self):
        body = b"<!-- metadata -->\n# Materials\n\nExample content.\n"
        text, metadata = fetcher.fetch("materials", opener=Opener(Response(body)))
        self.assertEqual(text.encode(), body)
        self.assertEqual(metadata["sha256"], hashlib.sha256(body).hexdigest())
        self.assertEqual(metadata["title"], "Materials")
        self.assertIn("retrieved_at", metadata)
        self.assertEqual(metadata["canonical_url"], fetcher.canonical_url("materials"))

    def test_api_fallback_after_network_failure(self):
        opener = Opener(URLError("unavailable"), Response(b"# Example\n\nContent"))
        fetcher.fetch("https://developer.apple.com/documentation/swiftui/example", opener=opener)
        self.assertEqual(opener.urls, ["https://developer.apple.com/documentation/swiftui/example.md", "https://developer.apple.com/tutorials/data/documentation/swiftui/example.md"])

    def test_rejects_html_and_invalid_content(self):
        for response in (Response(b"# Fake", "text/html"), Response(b"<!doctype html><html># Fake</html>"), Response(b"Service unavailable"), Response(b"# Fake", url="https://example.org/fake.md"), Response(b"# " + b"x" * fetcher.MAX_BYTES)):
            with self.subTest(response=response), self.assertRaises(RuntimeError):
                fetcher.fetch("materials", opener=Opener(response))

    def test_redirect_rejects_external_host(self):
        handler = fetcher.AppleRedirects()
        with self.assertRaises(ValueError):
            handler.redirect_request(None, None, 302, "Found", {}, "https://example.org/fake.md")


class SaveTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="hig-tools-test-")
        self.addCleanup(self.directory.cleanup)
        self.output = Path(self.directory.name) / "materials.md"
        self.meta = self.output.with_suffix(".meta.json")
        self.body = "# Materials\n\nNew content.\n"
        self.metadata = {"sha256": hashlib.sha256(self.body.encode()).hexdigest(),
                         "canonical_url": fetcher.canonical_url("materials")}
        self.previous = (b"# Previous\n", b'{"sha256": "previous"}\n')

    def existing_pair(self):
        self.output.write_bytes(self.previous[0])
        self.meta.write_bytes(self.previous[1])

    def run_main(self, fetch_error=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch.object(sys, "argv", ["fetch_apple_doc.py", "materials", "--output", str(self.output)]), \
                patch.object(fetcher, "fetch", return_value=(self.body, self.metadata), side_effect=fetch_error), \
                redirect_stdout(stdout), redirect_stderr(stderr):
            status = fetcher.main()
        return status, stdout.getvalue(), stderr.getvalue()

    def assert_previous_pair(self):
        self.assertEqual(self.output.read_bytes(), self.previous[0])
        self.assertEqual(self.meta.read_bytes(), self.previous[1])
        self.assertEqual(set(self.output.parent.iterdir()), {self.output, self.meta})

    def test_main_saves_matching_document_and_metadata(self):
        for existing in (False, True):
            with self.subTest(existing=existing):
                if existing:
                    self.existing_pair()
                status, stdout, stderr = self.run_main()
                self.assertEqual((status, stderr), (0, ""))
                self.assertEqual(self.output.read_text(), self.body)
                saved = json.loads(self.meta.read_text())
                self.assertEqual(saved, self.metadata)
                self.assertEqual(saved["sha256"], hashlib.sha256(self.output.read_bytes()).hexdigest())
                self.assertEqual(json.loads(stdout)["metadata"], str(self.meta))
                self.assertEqual(set(self.output.parent.iterdir()), {self.output, self.meta})

    def test_main_fetch_failure_preserves_existing_pair(self):
        self.existing_pair()
        status, stdout, stderr = self.run_main(RuntimeError("Network unavailable"))
        self.assertEqual((status, stdout), (1, ""))
        self.assertIn("Network unavailable", stderr)
        self.assert_previous_pair()

    def test_main_staging_write_failure_preserves_existing_pair(self):
        self.existing_pair()
        write_bytes = Path.write_bytes

        def fail_metadata_write(path, data):
            if path.name == "1.new":
                raise OSError("Staging storage full")
            return write_bytes(path, data)

        with patch.object(Path, "write_bytes", fail_metadata_write):
            status, stdout, stderr = self.run_main()
        self.assertEqual((status, stdout), (1, ""))
        self.assertIn("Staging storage full", stderr)
        self.assert_previous_pair()

    def test_main_metadata_replace_failure_restores_existing_pair(self):
        self.existing_pair()
        replace = Path.replace

        def fail_metadata_replace(path, destination):
            if destination == self.meta:
                raise PermissionError("Metadata replacement denied")
            return replace(path, destination)

        with patch.object(Path, "replace", fail_metadata_replace):
            status, stdout, stderr = self.run_main()
        self.assertEqual((status, stdout), (1, ""))
        self.assertIn("Metadata replacement denied", stderr)
        self.assert_previous_pair()

    def test_main_metadata_replace_failure_removes_new_document(self):
        replace = Path.replace

        def fail_metadata_replace(path, destination):
            if destination == self.meta:
                raise PermissionError("Metadata replacement denied")
            return replace(path, destination)

        with patch.object(Path, "replace", fail_metadata_replace):
            status, stdout, stderr = self.run_main()
        self.assertEqual((status, stdout), (1, ""))
        self.assertIn("Metadata replacement denied", stderr)
        self.assertEqual(list(self.output.parent.iterdir()), [])

    def test_main_rollback_failure_retains_recovery_files(self):
        self.existing_pair()
        replace = Path.replace

        def fail_metadata_and_rollback(path, destination):
            if destination == self.meta or path.name.endswith(".previous"):
                raise PermissionError("Replacement denied")
            return replace(path, destination)

        with patch.object(Path, "replace", fail_metadata_and_rollback):
            status, stdout, stderr = self.run_main()
        self.assertEqual((status, stdout), (1, ""))
        self.assertIn("Rollback incomplete", stderr)
        recovery = next(self.output.parent.glob(".hig-cache-*"))
        self.assertIn(str(recovery), stderr)
        self.assertEqual((recovery / "0.previous").read_bytes(), self.previous[0])
        self.assertEqual((recovery / "1.previous").read_bytes(), self.previous[1])


if __name__ == "__main__":
    unittest.main()
