#!/usr/bin/env python3

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette.json"
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
SLOTS = [
    "rosewater", "flamingo", "pink", "mauve", "red", "maroon", "peach",
    "yellow", "green", "teal", "sky", "sapphire", "blue", "lavender",
    "text", "subtext1", "subtext0", "overlay2", "overlay1", "overlay0",
    "surface2", "surface1", "surface0", "base", "mantle", "crust",
]


def srgb_channel(value: int) -> float:
    channel = value / 255
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    red = int(hex_color[1:3], 16)
    green = int(hex_color[3:5], 16)
    blue = int(hex_color[5:7], 16)
    r = srgb_channel(red)
    g = srgb_channel(green)
    b = srgb_channel(blue)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(color_a: str, color_b: str) -> float:
    lum_a = relative_luminance(color_a)
    lum_b = relative_luminance(color_b)
    lighter = max(lum_a, lum_b)
    darker = min(lum_a, lum_b)
    return (lighter + 0.05) / (darker + 0.05)


def fail(message: str) -> None:
    print(message, file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    palette = json.loads(PALETTE_PATH.read_text())
    flavor = palette["flavors"]["osaka-jade"]
    colors = flavor["colors"]

    for index, slot in enumerate(SLOTS):
        if slot not in colors:
            fail(f"missing slot: {slot}")
        color = colors[slot]
        if color["identifier"] != slot:
            fail(f"identifier mismatch for {slot}")
        if color["order"] != index:
            fail(f"order mismatch for {slot}")
        if not HEX_RE.match(color["hex"]):
            fail(f"invalid hex for {slot}")

    if contrast_ratio(colors["text"]["hex"], colors["base"]["hex"]) < 4.5:
        fail("text/base contrast is below 4.5:1")

    for slot in ["red", "green", "yellow", "blue", "mauve", "pink", "teal", "lavender", "peach"]:
        if contrast_ratio(colors[slot]["hex"], colors["surface1"]["hex"]) < 3:
            fail(f"{slot}/surface1 contrast is below 3:1")

    print("palette validation passed")


if __name__ == "__main__":
    main()
