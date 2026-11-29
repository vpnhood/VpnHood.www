#!/usr/bin/env python3
"""Make the About page's night hero picture from its lossless original.

tools/about/about-team.png is the night team scene (2172x724): our hooded guardian at a planning table with two
robots, a hooded scientist and a hooded guild leader. VpnHood.Artworks site/about-us/compose.py writes it. This
script writes assets/images/about/about-team.webp, which _sass/pages/_about.scss shows behind the hero. The light
theme's about-team-daylight.webp is a separately drawn picture and is not made here.

Quality stays high, as on the other heroes: at 72 the skin, hair and cloth broke into blocks (owner,
2026-11-27).

    python tools/make-about-team.py            # writes the picture
    python tools/make-about-team.py --check    # reports a picture that differs from a fresh run

Never edit the output by hand; change the original and rerun this. Needs Pillow. Run from the repo root.
"""
from __future__ import annotations

import argparse
import io
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "about" / "about-team.png"
OUT = ROOT / "assets" / "images" / "about" / "about-team.webp"
QUALITY = 88


def encode() -> bytes:
    buf = io.BytesIO()
    Image.open(SRC).convert("RGB").save(buf, "WEBP", quality=QUALITY, method=6)
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report a stale picture, write nothing")
    args = parser.parse_args()
    data = encode()
    rel = OUT.relative_to(ROOT).as_posix()
    if args.check:
        ok = OUT.exists() and OUT.read_bytes() == data
        print(("ok: " if ok else "stale: ") + rel)
        return 0 if ok else 1
    OUT.write_bytes(data)
    print(f"wrote {rel} ({len(data):,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
