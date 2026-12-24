"""The boards of the page on countries and sanctions. No country is drawn: a globe is any of them."""
from .shapes import *


def choose():
    """The store's list, some of it off, and the box for countries still to come without its tick."""
    b = Board("countries-choose", "A store's list of countries: some switched on, two switched off, and the box for future countries without a tick")
    b.card(118, 48, 664, 684, r=34, o=.95, sw=6)
    b.app(160, 86, 84)
    b.line(270, 104, 210, h=20, o=.85)
    b.line(270, 142, 140, h=14)
    b.path("M160 204 H 740", c=LAV, w=4, o=.4)
    for i, on in enumerate((True, False, True, True, False)):
        y = 254 + i * 76
        c = LAV if on else ROSE
        b.globe(190, y, 26, c=c, w=5)
        b.line(246, y - 9, (210, 156, 238, 180, 200)[i], h=18, c=c, o=.8 if on else .9)
        if on:
            b.switch(630, y - 26, True)
        else:
            b.add(f'<rect x="630" y="{y - 26}" width="96" height="52" rx="26" fill="{DEEP}" stroke="{ROSE}" stroke-width="4.5"/><circle cx="656" cy="{y}" r="18.700" fill="{ROSE}"/>')
    b.path("M160 616 H 740", c=LAV, w=4, o=.4)
    b.add(f'<rect x="164" y="648" width="50" height="50" rx="14" fill="{DEEP}" stroke="{MINT}" stroke-width="6"/>')
    b.add(f'<circle cx="270" cy="673" r="25" fill="none" stroke="{LAV}" stroke-width="5" stroke-dasharray="9 10"/>')
    b.path("M258 673 H 282 M270 661 V 685", c=LAV, w=6)
    b.line(318, 664, 250, h=18, o=.6)
    return b


def shield():
    """The store's own way is shut, and the app gets in all the same: as a file, and with somebody's account from elsewhere."""
    b = Board("countries-shield", "A store's door to a country is closed, and the app gets in past it, from another country and as a file")
    b.shop(40, 268, 212, 250)
    b.globe(748, 396, 112, c=LAV, w=7)
    b.app(700, 348, 96)
    b.path("M270 420 H 360", c=ROSE, w=8, dash="2 19")
    b.gate(384, 464, 226, c=ROSE)
    b.cross(560, 372, 34)
    b.path("M150 244 C 160 150 230 128 352 126", c=MINT, w=8, dash="2 19")
    b.file(384, 44, 118, ".apk", c=MINT)
    b.arrow("M526 122 C 640 124 720 170 742 250", (746, 264), 80)
    b.globe(196, 640, 62, c=MINT, w=6)
    b.disc(424, 640, 62, c=MINT, w=7)
    b.person(424, 642, 1.4, c=MINT)
    b.path("M274 640 H 346", c=MINT, w=8, dash="2 19")
    b.arrow("M502 638 C 640 632 712 590 738 536", (744, 522), -72)
    return b


def sanctions():
    """The map with a region that is closed, and the list with a name on it."""
    b = Board("countries-sanctions", "A map with one region marked and a list of names; the VPN app goes to the other places and stops at that one")
    b.card(300, 44, 552, 408, r=32, o=.95, sw=6)
    lands = (("M340 120 C 360 84 440 78 480 104 C 520 128 500 190 456 200 C 400 214 326 176 340 120 Z", LAV),
             ("M560 92 C 620 70 700 84 712 128 C 722 170 660 190 612 182 C 560 172 520 116 560 92 Z", LAV),
             ("M352 292 C 384 250 470 252 492 300 C 510 344 470 402 416 400 C 362 398 324 338 352 292 Z", LAV),
             ("M592 264 C 650 232 764 240 794 296 C 820 350 760 404 684 400 C 604 396 536 302 592 264 Z", ROSE))
    for d, c in lands:
        b.add(f'<path d="{d}" fill="{c}" fill-opacity="{.3 if c == ROSE else .2}" stroke="{c}" stroke-width="5" stroke-linejoin="round"'
              + (' stroke-dasharray="14 12"' if c == ROSE else "") + "/>")
    b.app(44, 186, 128, glow=True)
    b.path("M190 224 C 260 190 320 160 382 146", c=MINT, w=8, dash="2 19")
    b.path("M190 262 C 280 290 320 316 382 326", c=MINT, w=8, dash="2 19")
    b.path("M190 244 C 400 226 500 250 604 300", c=ROSE, w=8, dash="2 19")
    b.tick(420, 142, 30)
    b.tick(624, 134, 30)
    b.tick(424, 326, 30)
    b.cross(690, 322, 40)
    b.doc(116, 496, 668, 236, c=LAV, sw=6, fold=.09)
    for i, y in enumerate((548, 614, 680)):
        bad = i == 1
        c = ROSE if bad else LAV
        if bad:
            b.add(f'<rect x="146" y="{y - 31}" width="608" height="62" rx="18" fill="{ROSE}" fill-opacity=".14" stroke="{ROSE}" stroke-width="4"/>')
        b.person(186, y, .86, c=c)
        b.line(236, y - 9, (240, 200, 270)[i], h=18, c=c, o=.9 if bad else .7)
        if bad:
            b.cross(716, y, 21)
    return b


ALL = (choose, shield, sanctions)
