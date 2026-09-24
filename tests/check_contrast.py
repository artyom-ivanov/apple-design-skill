"""Run with python3 tests/check_contrast.py; no dependencies or network."""

import json
import math
import subprocess
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "apple-hig-design" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from contrast import contrast, rgb

assert contrast("#000", "#fff") == 21
assert contrast("#fff", "#fff") == 1
assert contrast("#ABC", "#123456") == contrast("#123456", "#AABBCC")
assert math.isclose(contrast("#777", "#fff"), 4.47808945, abs_tol=1e-8)
assert contrast("#777", "#fff") < 4.5 < contrast("#767676", "#fff")
for color in ("#FFFFFF80", "#FFFF", "label", "#GGGGGG"):
    try:
        rgb(color)
    except ValueError:
        continue
    raise AssertionError(f"Accepted invalid or nonopaque color: {color}")

command = [sys.executable, str(SCRIPTS / "contrast.py"), "#777", "#fff"]
assert json.loads(subprocess.check_output(command))["meets_threshold"] is None
assert json.loads(subprocess.check_output(command + ["--threshold", "4.5"]))["meets_threshold"] is False
for threshold in ("nan", "inf", "0", "22"):
    assert subprocess.run(command + ["--threshold", threshold], capture_output=True).returncode != 0
print("Contrast checks passed")
