#!/usr/bin/env python3
"""Make the Contact Us page's hero art from its transparent original.

tools/contact/guardian-reading.png and guardian-reading-light.png are the guardian at her desk, her head bowed over
a letter she holds in both hands, on a transparent background (4:3, 2048x1536), Leonardo.Ai's finals, kept only
here (VpnHood.Artworks' site/contact-us/prompt.json has their prompts and drafts): in her indigo robe by a lit lantern for the dark theme, and for the light one a snow
version drawn as a picture of its own (white wool, fluffy white gloves, a pale desk, the lantern unlit in
daylight), never recoloured. This script writes assets/images/contact-us/guardian-reading.webp and
guardian-reading-light.webp, which the page (contact-us/index.html) shows as the background of its hero's
.vh-contact-pic, the light one from _sass/theme/_light.scss, so a visitor downloads only the picture of their
own theme: a faded layer behind the title, as the authorized-reseller hero shows its guardian
(tools/make-reseller-guardian.py), but fainter (owner, 2026-11-29: "make it more fade"):

- in four widths, as each screen takes the smallest that still gives it every pixel (the image-set() in
  _sass/pages/_custom.scss): 1440x1080 under the plain name, and -1800, -1080 and -720. The hero shows it up to 900
  CSS px wide on a computer and 560 on a phone. Quality stays at 88: lower breaks skin and hair into blocks;
- opaque wherever the original reaches OPAQUE;
- faded out at the edges, each picture by its own fades (fractions of the width or height, from each side):
  - the dark one only where the robe and the desk run off the picture and would end in straight lines; the page
    fades it as a whole and masks its edges in CSS;
  - the light one over long, slow fades, full strength at her face, her hands and the letter and dissolving into
    the page's white towards every side. Baked in, as a CSS mask follows the box and not the figure, so the light
    theme fades it as a whole but masks nothing.

    python tools/make-contact-guardian.py            # writes both pictures, in every width
    python tools/make-contact-guardian.py --check    # reports a picture that differs from a fresh run

Never edit the output by hand; change this script or the original and rerun it. Needs Pillow and NumPy. Run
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
SRC = ROOT / "tools" / "contact"
OUT = ROOT / "assets" / "images" / "contact-us"

# How far each fade reaches in from its side, as a fraction of the picture. The desk runs off the bottom; her face
# sits at about 42% across, 30-42% down, her hands at 40% and 70% across, 50-65% down, the letter's right edge at
# 72% across.
DARK_FADES = {"left": 0.06, "right": 0.08, "top": 0.0, "bottom": 0.2}
LIGHT_FADES = {"left": 0.4, "right": 0.36, "top": 0.3, "bottom": 0.48}
JOBS = {
    SRC / "guardian-reading.png": ("guardian-reading", DARK_FADES),
    SRC / "guardian-reading-light.png": ("guardian-reading-light", LIGHT_FADES),
}

WIDTHS = (1440, 1800, 1080, 720)  # 4:3; the first keeps the plain name
OPAQUE = 250        # the original's alpha from here up is a figure
QUALITY, ALPHA_QUALITY = 88, 90


def _ease(t: np.ndarray) -> np.ndarray:
    # smootherstep: starts and ends flat, so a long fade shows no edge where it begins or ends
    t = np.clip(t, 0, 1)
    return t * t * t * (t * (6 * t - 15) + 10)


def out_path(stem: str, width: int) -> Path:
    return OUT / (f"{stem}.webp" if width == WIDTHS[0] else f"{stem}-{width}.webp")


def picture(src: Path, fades: dict[str, float], width: int) -> Image.Image:
    # Each width straight from the original, resized with premultiplied alpha, so no colour bleeds in from the
    # transparent pixels.
    w, h = width, width * 3 // 4
    image = Image.open(src).convert("RGBa").resize((w, h), Image.LANCZOS).convert("RGBA")
    rgba = np.asarray(image).astype(np.float64)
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

    OUT.mkdir(parents=True, exist_ok=True)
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
                    print(f"stale: {rel} (rerun python tools/make-contact-guardian.py)")
                    stale += 1
                else:
                    print(f"ok: {rel}")
                continue
            out.write_bytes(data)
            print(f"wrote {rel} ({len(data):,} bytes)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
