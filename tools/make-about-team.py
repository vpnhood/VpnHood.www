#!/usr/bin/env python3
"""Make the About page's hero pictures, night and daylight, from their lossless originals.

tools/about/about-team.png and about-team-daylight.png are the team scene (2172x724) at night and in daylight: our
hooded guardian at a planning table with two robots, a hooded elder scientist and a hooded guild leader.
VpnHood.Artworks site/about-us/compose.py writes them. This script writes assets/images/about/about-team.webp, which
_sass/pages/_about.scss shows behind the hero, and about-team-daylight.webp, which _sass/theme/_light.scss shows
instead in the light theme.

Quality stays high, as on the other heroes: at 72 the skin, hair and cloth broke into blocks (owner,
2026-11-27).

    python tools/make-about-team.py            # writes the pictures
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
NAMES = ("about-team", "about-team-daylight")
QUALITY = 88


def encode(src: Path) -> bytes:
    buf = io.BytesIO()
    Image.open(src).convert("RGB").save(buf, "WEBP", quality=QUALITY, method=6)
    return buf.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="report a stale picture, write nothing")
    args = parser.parse_args()
    stale = 0
    for name in NAMES:
        data = encode(ROOT / "tools" / "about" / f"{name}.png")
        out = ROOT / "assets" / "images" / "about" / f"{name}.webp"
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
