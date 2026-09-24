#!/usr/bin/env python3
"""Fetch public Apple HIG/API Markdown with explicit provenance. Python 3.9+."""

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

HOST = "developer.apple.com"
HIG = "/design/human-interface-guidelines"
MAX_BYTES = 6 * 1024 * 1024


def canonical_url(value):
    if re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value):
        return "https://" + HOST + HIG + "/" + value
    parts = urlsplit(value)
    if (parts.scheme != "https" or parts.netloc != HOST
            or parts.username or parts.password or parts.query):
        raise ValueError("Use a HIG slug or a public HTTPS developer.apple.com URL without query parameters")
    path = unquote(parts.path).rstrip("/")
    if path.startswith("/tutorials/data/"):
        path = path[len("/tutorials/data"):]
    if path.endswith(".md"):
        path = path[:-3]
    if not (path.lower().startswith(HIG + "/") or path.lower().startswith("/documentation/")):
        raise ValueError("Only HIG topic and API documentation paths are supported")
    if any(p in (".", "..") for p in path.split("/")) or any(ord(c) < 32 for c in path):
        raise ValueError("Invalid path")
    return urlunsplit(("https", HOST, quote(path, safe="/():,_-"), "", ""))


def candidates(canonical):
    parts = urlsplit(canonical)
    if parts.path.lower().startswith(HIG + "/"):
        return ["https://" + HOST + "/tutorials/data" + parts.path.lower() + ".md"]
    return [canonical + ".md", "https://" + HOST + "/tutorials/data" + parts.path + ".md"]


class AppleRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        parts = urlsplit(newurl)
        if parts.scheme != "https" or parts.netloc != HOST:
            raise ValueError("Refused redirect outside HTTPS developer.apple.com")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(value, timeout=20, opener=None):
    canonical = canonical_url(value)
    opener = opener or build_opener(AppleRedirects())
    errors = []
    for url in candidates(canonical):
        request = Request(url, headers={"Accept": "text/markdown,text/plain;q=0.9", "User-Agent": "apple-hig-design/1.0"})
        try:
            with opener.open(request, timeout=timeout) as response:
                final_url = response.geturl()
                final = urlsplit(final_url)
                if final.scheme != "https" or final.netloc != HOST:
                    raise ValueError("Response is not from HTTPS developer.apple.com")
                content_type = response.headers.get_content_type()
                if content_type not in ("text/markdown", "text/plain", "text/x-markdown"):
                    raise ValueError("Expected Markdown, received " + content_type)
                data = response.read(MAX_BYTES + 1)
                if len(data) > MAX_BYTES:
                    raise ValueError("Document exceeds size limit")
                body = data.decode("utf-8-sig")
                if re.search(r"<(?:!doctype\s+html|html|body)\b", body, re.I) or not re.search(r"^#\s+\S", body, re.M):
                    raise ValueError("Response is not an article with a Markdown title")
                title = re.search(r"^#\s+(.+)$", body, re.M).group(1).strip()
                return body, {
                    "canonical_url": canonical,
                    "retrieved_url": final_url,
                    "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "title": title,
                    "content_type": content_type,
                    "sha256": hashlib.sha256(body.encode("utf-8")).hexdigest(),
                    "authority": "Apple",
                    "status": "retrieved",
                }
        except (HTTPError, URLError, TimeoutError, OSError, UnicodeError, ValueError) as exc:
            errors.append(url + ": " + str(exc))
    raise RuntimeError("No verified Markdown retrieved. Existing cache was not updated.\n" + "\n".join(errors))


def save_document(output, body, metadata):
    """Stage both files and roll back completed replacements on ordinary I/O errors.

    Each replacement is atomic, but the pair is not a transaction for concurrent
    readers/writers or process/machine crashes. Use a separate cache path per writer.
    If rollback itself fails, retain recovery copies and report their directory.
    """
    meta_path = output.with_suffix(".meta.json")
    contents = (body.encode("utf-8"),
                (json.dumps(metadata, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    output.parent.mkdir(parents=True, exist_ok=True)
    staging = Path(tempfile.mkdtemp(prefix=".hig-cache-", dir=output.parent))
    replacements = []
    completed = []
    retain_recovery = False
    try:
        for index, (destination, data) in enumerate(zip((output, meta_path), contents)):
            staged = staging / (str(index) + ".new")
            staged.write_bytes(data)
            backup = None
            if destination.exists() or destination.is_symlink():
                backup = staging / (str(index) + ".previous")
                shutil.copy2(destination, backup, follow_symlinks=False)
            replacements.append((staged, destination, backup))
        for staged, destination, backup in replacements:
            staged.replace(destination)
            completed.append((destination, backup))
    except OSError as exc:
        rollback_errors = []
        for destination, backup in reversed(completed):
            try:
                if backup is None:
                    destination.unlink()
                else:
                    backup.replace(destination)
            except OSError as rollback_exc:
                rollback_errors.append(str(rollback_exc))
        if rollback_errors:
            retain_recovery = True
            raise RuntimeError(
                f"Cache save failed: {exc}. Rollback incomplete; recovery files: {staging}\n"
                + "\n".join(rollback_errors)
            ) from exc
        raise
    finally:
        if not retain_recovery:
            shutil.rmtree(staging, ignore_errors=True)
    return meta_path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="HIG slug or Apple HIG/API URL")
    parser.add_argument("--output", required=True, type=Path, help="Local .md path; metadata is saved beside it")
    parser.add_argument("--timeout", type=float, default=20, help="Timeout per HTTP attempt in seconds (1–60)")
    args = parser.parse_args()
    if args.output.suffix != ".md":
        parser.error("--output must end in .md")
    if not 1 <= args.timeout <= 60:
        parser.error("--timeout must be between 1 and 60")
    try:
        body, metadata = fetch(args.source, timeout=args.timeout)
        meta_path = save_document(args.output, body, metadata)
    except (ValueError, RuntimeError, OSError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps({"document": str(args.output), "metadata": str(meta_path), **metadata}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
