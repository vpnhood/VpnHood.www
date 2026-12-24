#!/usr/bin/env python3
"""Cut the pictures of VpnHood! BUILDER for its docs (/vpnhood-builder/docs/) out of screenshots of its panel.

    python tools/make-builder-shots.py <folder>

The folder has the panel's own pictures, `<page>-dark.png` and `<page>-light.png`, each a window 1280 px wide at 2x: a
made-up brand, and no person, price, account or address of ours in them. A script beside the website's own notes takes them.
Take them again when its panel changes. `router-page-phone.png` beside them is a built app's
page on an OpenWrt router, as a phone shows it.

Writes assets/images/vpnhood-builder/docs/builder/<shot>.webp and <shot>-light.webp, and their sizes to _data/builder_shots.yml,
where _includes/publish/builder.html finds them. BOTH ARE GENERATED. A page that isn't in the folder keeps the picture it had.
"""
import pathlib
import re
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "images" / "vpnhood-builder" / "docs" / "builder"
SIZES = ROOT / "_data" / "builder_shots.yml"
SCALE = 2

# The panel's page beside its menu and under its top bar, in CSS px
PAGE = (240, 56, 1280, None)
# The app as it becomes, beside what it is made of
PREVIEW = (658, 167, 1272, None)
LEFT, RIGHT, TOP = 264, 768, 182   # the cards of the built files: two columns, 488 px wide

# shot: (page, part). A part is a box of the picture, the column of the one card to show under the app's name, or another page,
# whose first row of cards goes under this one's.
SHOTS = {
    "publish": ("publish-visitor-whole", (240, 56, 1280, 1074)),   # to the last place, before the line on keys
    "design": ("design", PAGE),
    "design-phone": ("design", PREVIEW),
    "design-tv": ("design-tv", (658, 167, 1272, 767)),
    "files": ("build-ready-website", "build-ready-router"),   # two rows of cards, which no window shows whole
    "google-play": ("build-ready-galaxy-store", LEFT),
    "galaxy-store": ("build-ready-galaxy-store", RIGHT),
    "app-store": ("build-ready-apple", LEFT),
    "android": ("build-ready-website", LEFT),
    "windows": ("build-ready-website", RIGHT),
    "linux": ("build-ready-router", LEFT),
    "routers": ("build-ready-router", RIGHT),
    "signature": ("signature", (312, 30, 968, 768)),   # a dialog, with some of the page behind it
    "download": ("published", (240, 56, 1280, 644)),   # a published version, and the way to its download page
    "documents": ("terms", (328, 98, 952, 1132)),
    "shop": ("shop", (0, 0, 1040, 756)),   # a shop's download page, to the end of its first row
}


def box(im: Image.Image, part) -> Image.Image:
    x1, y1, x2, y2 = part
    return im.crop((x1 * SCALE, y1 * SCALE, x2 * SCALE, min(im.height, (y2 or im.height) * SCALE)))


def card_end(im: Image.Image, left: int):
    """The page's ground, and where the first row's card in that column ends."""
    ground = im.getpixel(((LEFT - 12) * SCALE, (TOP - 8) * SCALE))
    x = (left + 30) * SCALE
    return ground, next(y for y in range((TOP + 40) * SCALE, im.height) if im.getpixel((x, y)) == ground)


def two_rows(im: Image.Image, below: Image.Image) -> Image.Image:
    """The page to the end of its first row of cards, and under it the row that another picture has as its first."""
    ground, end = card_end(im, LEFT)
    top = im.crop((240 * SCALE, 56 * SCALE, 1280 * SCALE, end + 16 * SCALE))
    row = below.crop((240 * SCALE, TOP * SCALE, 1280 * SCALE, max(card_end(below, x)[1] for x in (LEFT, RIGHT))))
    out = Image.new("RGB", (top.width, top.height + row.height + 24 * SCALE), ground)
    out.paste(top, (0, 0))
    out.paste(row, (0, top.height))
    return out


def one_file(im: Image.Image, left: int) -> Image.Image:
    """The app's name over the card of one file, as the page looks for an app with that place alone."""
    ground, bottom = card_end(im, left)
    name = im.crop((240 * SCALE, 56 * SCALE, 776 * SCALE, 162 * SCALE))
    card = im.crop((left * SCALE, TOP * SCALE, (left + 488) * SCALE, bottom))
    out = Image.new("RGB", (name.width, name.height + 20 * SCALE + card.height + 24 * SCALE), ground)
    out.paste(name, (0, 0))
    out.paste(card, ((LEFT - 240) * SCALE, name.height + 20 * SCALE))
    return out


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    folder = pathlib.Path(sys.argv[1])
    OUT.mkdir(parents=True, exist_ok=True)
    sizes = dict(re.findall(r"^([a-z-]+): (\[.+\])$", SIZES.read_text(encoding="utf-8"), re.M)) if SIZES.exists() else {}
    for shot, (page, part) in SHOTS.items():
        if not (folder / f"{page}-dark.png").exists():
            print(f"{shot}: no picture of {page}")
            continue
        for theme in ("dark", "light"):
            im = Image.open(folder / f"{page}-{theme}.png").convert("RGB")
            if isinstance(part, str):
                im = two_rows(im, Image.open(folder / f"{part}-{theme}.png").convert("RGB"))
            else:
                im = one_file(im, part) if isinstance(part, int) else box(im, part)
            im.save(OUT / (shot + ("-light" if theme == "light" else "") + ".webp"), "WEBP", quality=84, method=6)
        sizes[shot] = f"[{im.width}, {im.height}]"
        print(f"{shot}: {im.width} x {im.height}, from {page}")
    # the app's own page on a router, on a phone: one picture, at its own size
    page = folder / "router-page-phone.png"
    if page.exists():
        Image.open(page).convert("RGB").save(OUT / "router-page.webp", "WEBP", quality=88, method=6)
        print("router-page")
    SIZES.write_text("# The pictures of VpnHood! BUILDER in its docs, with their sizes. Generated by tools/make-builder-shots.py.\n"
                     + "".join(f"{shot}: {sizes[shot]}\n" for shot in SHOTS if shot in sizes), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
