#!/usr/bin/env python3

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PALETTE_PATH = ROOT / "palette.json"
DIST_DIR = ROOT / "dist"
TEMPLATES = [
    "templates/kitty.tera",
    "templates/fzf.tera",
    "templates/lazygit.tera",
    "templates/chrome.tera",
    "templates/codex.tera",
    "templates/zed.tera",
]
HEX_COLOR_RE = re.compile(r"^[0-9a-f]{6}([0-9a-f]{2})?$")


def load_palette() -> dict:
    return json.loads(PALETTE_PATH.read_text())


def make_color_overrides(palette: dict) -> dict:
    colors = palette["flavors"]["osaka-jade"]["colors"]
    return {
        "mocha": {
            name: value["hex"].removeprefix("#")
            for name, value in colors.items()
        }
    }


def run() -> None:
    palette = load_palette()
    overrides = make_color_overrides(palette)
    frontmatter_overrides = {"version": palette["version"]}

    shutil.rmtree(DIST_DIR, ignore_errors=True)
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        json.dump(overrides, handle)
        handle.flush()
        overrides_path = handle.name
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
        json.dump(frontmatter_overrides, handle)
        handle.flush()
        frontmatter_overrides_path = handle.name

    try:
        for template in TEMPLATES:
            subprocess.run(
                [
                    "whiskers",
                    template,
                    "--flavor",
                    "mocha",
                    "--color-overrides",
                    overrides_path,
                    "--overrides",
                    frontmatter_overrides_path,
                ],
                cwd=ROOT,
                check=True,
            )
    finally:
        Path(overrides_path).unlink(missing_ok=True)
        Path(frontmatter_overrides_path).unlink(missing_ok=True)

    normalize_zed_theme()
    write_codex_export()

    chrome_images = ROOT / "dist" / "chrome" / "images"
    chrome_images.mkdir(parents=True, exist_ok=True)
    for icon in ["icon16.png", "icon48.png", "icon128.png"]:
        shutil.copy2(ROOT / "templates" / "images" / icon, chrome_images / icon)


def normalize_zed_color(value):
    if isinstance(value, str) and HEX_COLOR_RE.fullmatch(value):
        return f"#{value}"
    if isinstance(value, list):
        return [normalize_zed_color(item) for item in value]
    if isinstance(value, dict):
        return {key: normalize_zed_color(item) for key, item in value.items()}
    return value


def normalize_zed_theme() -> None:
    zed_path = ROOT / "dist" / "zed" / "osaka-jade.json"
    data = json.loads(zed_path.read_text())
    normalized = normalize_zed_color(data)
    zed_path.write_text(json.dumps(normalized, indent=2) + "\n")


def write_codex_export() -> None:
    codex_path = ROOT / "dist" / "codex" / "osaka-jade.json"
    export_path = ROOT / "dist" / "codex" / "osaka-jade.codex-theme"
    data = json.loads(codex_path.read_text())
    payload = json.dumps(data, separators=(",", ":"))
    export_path.write_text(f"codex-theme-v1:{payload}\n")


def validate_generated_json() -> None:
    for path in [
        ROOT / "dist" / "zed" / "osaka-jade.json",
        ROOT / "dist" / "chrome" / "manifest.json",
        ROOT / "dist" / "codex" / "osaka-jade.json",
    ]:
        json.loads(path.read_text())

    codex_export = (ROOT / "dist" / "codex" / "osaka-jade.codex-theme").read_text().strip()
    prefix = "codex-theme-v1:"
    if not codex_export.startswith(prefix):
        raise ValueError("Codex theme export is missing codex-theme-v1 prefix")
    json.loads(codex_export.removeprefix(prefix))


if __name__ == "__main__":
    run()
    validate_generated_json()
