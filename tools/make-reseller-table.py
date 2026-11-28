#!/usr/bin/env python3
"""Make the reseller hub's hero art from its transparent originals.

tools/reseller/partner-table.png and partner-table-light.png are four hooded people at a table talking through
a "VpnHood! PARTNER" contract: our guardian and her teammate on one side, two merchants, the guests, on the
other, on a transparent background (2048x1136): at night for the dark theme, and a snow version drawn as a
picture of its own for the light one. They come from VpnHood.Artworks site/reseller-hub/. This script writes
assets/images/reseller/partner-table.webp and partner-table-light.webp, which the hub (reseller/index.html)
shows as the background of its hero's .vh-partner-table-pic, the light one from _sass/theme/_light.scss, so a
visitor downloads only the picture of their own theme:

- in three widths, as each screen takes the smallest that still gives it every pixel (the image-set() in
  _sass/pages/_custom.scss): 2048 wide under the plain name, and -1400 and -960;
- opaque wherever the original reaches OPAQUE;
- faded out at the edges, each picture by its own FADES (fractions of the width or height, from each side):
  the dark one only where the chairs and cloaks run off the picture, as the page masks its edges in CSS; the
  light one over long, slow fades into the page's white, baked in, as the light theme masks nothing (the same
  recipe as the authorized-reseller hero, tools/make-reseller-guardian.py).

    python tools/make-reseller-table.py            # writes both pictures, in every width
    python tools/make-reseller-table.py --check    # reports a picture that differs from a fresh run

Never edit the output by hand; change this script or the originals and rerun it. Needs Pillow and NumPy. Run
from the repo root.
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "reseller"
OUT = ROOT / "assets" / "images" / "reseller"

DARK_FADES = {"left": 0.05, "right": 0.05, "top": 0.0, "bottom": 0.12}
# The faces sit about 15-25% down, the contract in the middle; the table's front edge near the bottom.
LIGHT_FADES = {"left": 0.22, "right": 0.22, "top": 0.18, "bottom": 0.4}
JOBS = {
    SRC / "partner-table.png": ("partner-table", DARK_FADES),
    SRC / "partner-table-light.png": ("partner-table-light", LIGHT_FADES),
}

WIDTHS = (2048, 1400, 960)  # the first keeps the plain name
OPAQUE = 250
QUALITY, ALPHA_QUALITY = 88, 90


def _ease(t: np.ndarray) -> np.ndarray:
    # smootherstep: starts and ends flat, so a long fade shows no edge where it begins or ends
    t = np.clip(t, 0, 1)
    return t * t * t * (t * (6 * t - 15) + 10)


def out_path(stem: str, width: int) -> Path:
    return OUT / (f"{stem}.webp" if width == WIDTHS[0] else f"{stem}-{width}.webp")


def picture(src: Path, fades: dict[str, float], width: int) -> Image.Image:
    # Resized with premultiplied alpha, so no colour bleeds in from the transparent pixels.
    original = Image.open(src)
    size = (width, round(original.height * width / original.width))
    image = original.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")
    rgba = np.asarray(image).astype(np.float64)
    w, h = size
    y = np.arange(h, dtype=np.float64)[:, None] / (h - 1)
    x = np.arange(w, dtype=np.float64)[None, :] / (w - 1)
    alpha = np.clip(rgba[..., 3] / OPAQUE, 0, 1)
    for distance, reach in ((x, fades["left"]), (1 - x, fades["right"]), (y, fades["top"]), (1 - y, fades["bottom"])):
        if reach:
            alpha = alpha * _ease(distance / reach)
    alpha = np.round(alpha * 255)
    alpha[alpha < 2] = 0
    rgba[..., 3] = alpha
    return Image.fromarray(rgba.round().astype(np.uint8), "RGBA")


def encode(image: Image.Image) -> bytes:
    buf = io.BytesIO()
    image.save(buf, "WEBP", quality=QUALITY, alpha_quality=ALPHA_QUALITY, method=6, exact=False)
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report a stale picture, write nothing")
    args = parser.parse_args()

    stale = 0
    for src, (stem, fades) in JOBS.items():
        for width in WIDTHS:
            out = out_path(stem, width)
            data = encode(picture(src, fades, width))
            rel = out.relative_to(ROOT).as_posix()
            if args.check:
                if not out.exists():
                    print(f"missing: {rel}")
                    stale += 1
                elif out.read_bytes() != data:
                    print(f"stale: {rel} (rerun python tools/make-reseller-table.py)")
                    stale += 1
                else:
                    print(f"ok: {rel}")
                continue
            out.write_bytes(data)
            print(f"wrote {rel} ({len(data):,} bytes)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
