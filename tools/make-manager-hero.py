#!/usr/bin/env python3
"""Make the VpnHood! MANAGER page's hero pictures, dawn and daylight, from their lossless originals.

tools/manager/manager-watchtower.png and manager-watchtower-light.png are the same scene: the Manager, seen from
behind on a high ledge, over four companies of armoured, hooded warriors and a watchtower in the valley. At dawn for
the dark theme, the Manager in midnight navy (VpnHood.Artworks codex/site/manager/hero/manager-watchtower-warriors.png,
1983x793); for the light one a snow version drawn as a picture of its own, never recoloured, the Manager in ivory
white (2048x864). The Manager is the guild leader of the About us picture, not our guardian. The prompts are in
VpnHood.Artworks site/manager/prompt.json. This script writes assets/images/vpnhood-manager/manager-watchtower.webp and
manager-watchtower-light.webp, which the page (vpnhood-manager/index.html) shows as the background of its hero's
.vh-manager-hero-pic, the light one from _sass/theme/_light.scss, so a visitor downloads only the picture of their own
theme:

- both cut from the right to FRAME, so the Manager and the tower stand at the same place in both themes;
- flattened onto BACKDROP: the generator left the snow picture's sky transparent, where it meant a pale one, and
  softened where it is partly transparent, as its colours there break into blocks;
- with a taller sky: FRAME leaves 40 pixels above her hood, too few for a soft fade, so that band is
  stretched to SKY_TALL, most at the very top, where the page's mask hides it, and softened there, as a stretched
  cloud shows streaks; below it nothing moves;
- in two widths, as each screen takes the smallest that still gives it every pixel (the image-set() in
  _sass/pages/_custom.scss): 2048 under the plain name, and -1240;
- opaque, with no fade of their own: the scene fills its box, so the page fades it with one CSS mask in both themes,
  as About us does (tools/make-about-team.py).

    python tools/make-manager-hero.py            # writes both pictures, in every width
    python tools/make-manager-hero.py --check    # reports a picture that differs from a fresh run

Never edit the output by hand; change the original and rerun this. Needs Pillow and NumPy. Run from the repo root.
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "manager"
OUT = ROOT / "assets" / "images" / "vpnhood-manager"
NAMES = ("manager-watchtower", "manager-watchtower-light")
WIDTHS = (2048, 1240)  # the first keeps the plain name
FRAME = (2048, 864)       # the snow original's size; the dawn one is cut and scaled to it
SKY, SKY_TALL = 38, 130  # rows of plain sky above her hood in FRAME, and in the pictures
BACKDROP = {"manager-watchtower": None, "manager-watchtower-light": (240, 241, 247)}  # None: drop the alpha
QUALITY = 88           # lower breaks cloth and stone into blocks


def out_path(name: str, width: int) -> Path:
    return OUT / (f"{name}.webp" if width == WIDTHS[0] else f"{name}-{width}.webp")


def flat(src: Path) -> Image.Image:
    image = Image.open(src).convert("RGBA")
    backdrop = BACKDROP[src.stem]
    if backdrop is None:
        return image.convert("RGB")
    ground = Image.new("RGBA", image.size, backdrop + (255,))
    composite = Image.alpha_composite(ground, image).convert("RGB")
    # Where it is partly transparent (sky and mist only) its colours break into blocks: soften them there.
    soft = np.asarray(composite.filter(ImageFilter.GaussianBlur(10))).astype(np.float64)
    weight = np.clip((250 - np.asarray(image)[..., 3:].astype(np.float64)) / 120, 0, 1)
    mixed = np.asarray(composite).astype(np.float64) * (1 - weight) + soft * weight
    return Image.fromarray(mixed.round().astype(np.uint8), "RGB")


def framed(src: Path) -> Image.Image:
    image = flat(src)
    w, h = image.size
    cut = min(w, h * FRAME[0] / FRAME[1])
    return image.resize(FRAME, Image.LANCZOS, box=(w - cut, 0, w, h))


def picture(src: Path, width: int) -> Image.Image:
    original = np.asarray(framed(src)).astype(np.float64)
    # The power makes the stretch end at the band's own scale, so no line shows where it meets the rest.
    rows = SKY * (np.arange(SKY_TALL) / SKY_TALL) ** (SKY_TALL / SKY)
    low = np.floor(rows).astype(int)
    part = (rows - low)[:, None, None]
    sky = original[low] * (1 - part) + original[low + 1] * part
    soft = np.asarray(Image.fromarray(sky.round().astype(np.uint8), "RGB").filter(ImageFilter.GaussianBlur(28)))
    blend = np.clip(1.5 * (1 - np.arange(SKY_TALL) / SKY_TALL), 0, 1)[:, None, None]
    sky = sky * (1 - blend) + soft * blend
    image = Image.fromarray(np.concatenate([sky, original[SKY:]]).round().astype(np.uint8), "RGB")
    return image.resize((width, round(image.height * width / image.width)), Image.LANCZOS)


def encode(image: Image.Image) -> bytes:
    buf = io.BytesIO()
    image.save(buf, "WEBP", quality=QUALITY, method=6)
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report a stale picture, write nothing")
    args = parser.parse_args()

    stale = 0
    for name in NAMES:
        for width in WIDTHS:
            out = out_path(name, width)
            data = encode(picture(SRC / f"{name}.png", width))
            rel = out.relative_to(ROOT).as_posix()
            if args.check:
                ok = out.exists() and out.read_bytes() == data
                stale += not ok
                print(("ok: " if ok else "stale: ") + rel)
                continue
            out.write_bytes(data)
            print(f"wrote {rel} ({len(data):,} bytes)")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
