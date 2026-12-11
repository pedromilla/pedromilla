"""Build the profile banners (assets/banner-light.svg, assets/banner-dark.svg) with Quarto's Typst.

Usage (from the repo root):
    python scripts/build_banner.py [--preview DIR]

Typst writes the text as vector paths, so GitHub shows the same letters without loading any font.
The font is Fira Sans Extra Condensed (SIL OFL 1.1), the portfolio site's font; it must be
installed on the machine that builds, and the build fails if Typst falls back to another font.
Colors are palette D tokens (portfolio-site/styles/_tokens.scss). --preview also writes PNGs to
DIR for a visual check. Only the standard library; Quarto must be on the PATH.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = [
    ("operar", "EnergyLens"),
    ("mantener", "FleetHealth"),
    ("abastecer", "PartsPlanner"),
    ("detectar", "FieldSignal"),
]
TAGLINE = "Ingeniería mecánica + ciencia de datos para que vehículos y máquinas paren menos"
MODES = {
    "light": {
        "bg": "#F2F5F4",
        "border": "#DCE5E2",
        "text": "#102A2B",
        "tagline": "#0E4A4C",
        "accent": "#A4521B",
        "chip_bg": "#D7EBE7",
        "chip_text": "#0B4A4C",
    },
    "dark": {
        "bg": "#12292A",
        "border": "#1B3637",
        "text": "#E8F0EE",
        "tagline": "#F2A46B",
        "accent": "#F2A46B",
        "chip_bg": "#173F40",
        "chip_text": "#9BDAD5",
    },
}

TEMPLATE = """\
#set page(width: 1200pt, height: 300pt, margin: 0pt, fill: none)
#set text(font: "Fira Sans", stretch: 50%, fill: rgb("{text}"), fallback: false)
#let chip(stage, name) = box(fill: rgb("{chip_bg}"), inset: (x: 14pt, y: 9pt), radius: 8pt,
  text(size: 23pt, fill: rgb("{chip_text}"))[#stage · #text(weight: 600)[#name]])
#let arrow = box(inset: (x: 2pt), text(size: 26pt, weight: 600, fill: rgb("{accent}"))[→])
#place(top + left, rect(width: 1200pt, height: 300pt, radius: 18pt, fill: rgb("{bg}"),
  stroke: 2pt + rgb("{border}")))
#place(top + left, dx: 64pt, dy: 58pt, rect(width: 10pt, height: 188pt, fill: rgb("{accent}")))
#place(top + left, dx: 100pt, dy: 52pt, text(size: 78pt, weight: 700, top-edge: "cap-height",
  bottom-edge: "baseline")[Pedro Milla])
#place(top + left, dx: 102pt, dy: 148pt, text(size: 33pt, weight: 500, fill: rgb("{tagline}"),
  top-edge: "cap-height", bottom-edge: "baseline")[{tagline_text}])
#place(top + left, dx: 100pt, dy: 208pt, {chips_row})
"""


def typst_source(colors: dict[str, str]) -> str:
    # Inline boxes share the text baseline, so the arrows sit level with the chip labels.
    chips = " #arrow ".join(f'#chip("{stage}", "{name}")' for stage, name in STAGES)
    row = f"text(size: 23pt)[{chips}]"
    return TEMPLATE.format(tagline_text=TAGLINE, chips_row=row, **colors)


def compile_typst(quarto: str, source: Path, out: Path, fmt: str) -> None:
    args = [quarto, "typst", "compile", "--format", fmt]
    if fmt == "png":
        args += ["--ppi", "72"]
    run = subprocess.run(
        [*args, str(source), str(out)], capture_output=True, text=True, encoding="utf-8"
    )
    if run.returncode != 0 or "unknown font" in run.stderr:
        raise SystemExit(f"typst failed for {source.name}:\n{run.stderr}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--preview", type=Path, help="also write PNG previews to this folder")
    opts = parser.parse_args()
    quarto = shutil.which("quarto")
    if quarto is None:
        raise SystemExit("quarto not found on the PATH")
    with tempfile.TemporaryDirectory() as tmp:
        for mode, colors in MODES.items():
            source = Path(tmp) / f"banner-{mode}.typ"
            source.write_text(typst_source(colors), encoding="utf-8")
            out = ROOT / "assets" / f"banner-{mode}.svg"
            compile_typst(quarto, source, out, "svg")
            svg = out.read_text(encoding="utf-8")
            if re.search(r"<text\b", svg):
                raise SystemExit(f"{out.name} still has <text> elements")
            print(f"{out.relative_to(ROOT).as_posix()}: {len(svg) // 1024} KB, text as paths")
            if opts.preview:
                opts.preview.mkdir(parents=True, exist_ok=True)
                compile_typst(quarto, source, opts.preview / f"banner-{mode}.png", "png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
