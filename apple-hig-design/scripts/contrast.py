#!/usr/bin/env python3
"""Contrast for two opaque sRGB colors; no implicit platform/type threshold."""

import argparse
import json
import math
import re


def rgb(value):
    if not re.fullmatch(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})", value):
        raise ValueError("Use opaque sRGB #RGB or #RRGGBB, not alpha, semantic tokens, or sampled material names")
    digits = value[1:]
    if len(digits) == 3:
        digits = "".join(c * 2 for c in digits)
    return tuple(int(digits[i:i + 2], 16) / 255 for i in (0, 2, 4))


def luminance(color):
    channels = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb(color)]
    return sum(c * weight for c, weight in zip(channels, (0.2126, 0.7152, 0.0722)))


def contrast(foreground, background):
    low, high = sorted((luminance(foreground), luminance(background)))
    return (high + 0.05) / (low + 0.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("foreground")
    parser.add_argument("background")
    parser.add_argument("--threshold", type=float, help="Explicit applicable threshold, 1–21; does not change exit status")
    args = parser.parse_args()
    if args.threshold is not None and (not math.isfinite(args.threshold) or not 1 <= args.threshold <= 21):
        parser.error("Threshold must be finite and between 1 and 21")
    try:
        ratio = contrast(args.foreground, args.background)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({
        "foreground": args.foreground,
        "background": args.background,
        "color_space": "opaque sRGB",
        "ratio": ratio,
        "threshold": args.threshold,
        "meets_threshold": None if args.threshold is None else ratio >= args.threshold,
        "scope": "Only these two colors; not an overall HIG compliance result",
    }, indent=2))


if __name__ == "__main__":
    main()
