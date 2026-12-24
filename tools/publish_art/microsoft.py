"""The boards of the Microsoft Store's page."""
from .shapes import *


def permission():
    """A person reads who is behind the app; a link to its code alone does not do."""
    b = Board("microsoft-permission", "A letter with a company, a website and a support address, read by a person who hands over a key; a letter with only a link is sent back")
    b.doc(56, 60, 300, 330, c=MINT, sw=7, fold=.16)
    for i in range(3):
        y = 144 + i * 82
        if i == 0:
            b.building(92, y - 28, 46, 58, cols=2, rows=2)
        elif i == 1:
            b.globe(115, y, 25, c=MINT, w=5)
        else:
            b.mail(115, y, .92, c=MINT)
        b.line(164, y - 9, (140, 116, 132)[i], h=17, c=MINT, o=.85)
    b.doc(56, 460, 300, 236, c=ROSE, sw=7, fold=.16)
    b.link(206, 568, 1.7, c=ROSE)
    b.line(116, 636, 170, h=14, c=ROSE, o=.6)
    b.arrow("M376 230 H 444", (462, 230), 0)
    b.path("M376 566 C 440 566 470 500 500 420", c=ROSE, w=8, dash="2 19")
    b.cross(438, 540, 34)
    b.disc(560, 230, 92, c=LAV, w=8)
    b.person(560, 236, 1.9)
    b.arrow("M560 340 C 560 420 600 450 640 470", (654, 476), 24)
    b.key(740, 220, .9, angle=-35)
    b.path("M664 226 H 676", c=MINT, w=8)
    b.box(640, 460, 210, 210)
    b.app(698, 526, 94)
    return b


def package():
    """The Store seals its own kind of parcel; your setup file you seal yourself."""
    b = Board("microsoft-package", "A Store package sealed by the store, beside a setup file with a driver of its own that its maker has to sign")
    b.card(40, 60, 396, 660, r=36, c=MINT, o=.9, sw=6)
    b.card(464, 60, 396, 660, r=36, c=LAV, o=.6, sw=5)
    b.pill(136, 100, ".msix", size=36, c=MINT, w=204)
    b.pill(560, 100, ".exe", size=36, c=LAV, w=204)
    b.box(112, 230, 252, 230)
    b.app(184, 308, 108)
    b.seal(350, 430, 62)
    b.box(536, 230, 252, 230)
    b.app(566, 316, 88)
    b.gear(716, 360, 38, c=D_LAV)
    b.path("M556 560 C 580 510 596 510 598 548 C 600 578 628 512 644 528 C 660 544 664 556 706 536", c=LAV, w=8)
    b.pencil(748, 512, 1.2, c=LAV, angle=36)
    b.tick(238, 610, 48)
    b.brand("windows", 118, 582, 58, c=MINT)
    b.disc(662, 640, 40, c=LAV, w=7)
    b.text(662, 660, "?", size=54, c=LAV)
    return b


def console():
    """A name kept for three months, then the parts of the submission."""
    b = Board("microsoft-console", "A name reserved for three months in a store's console, then price, properties, age, package and page, all ticked")
    b.window(56, 66, 788, 646)
    b.add(f'<rect x="96" y="162" width="708" height="112" rx="26" fill="{MINT}" fill-opacity=".12" stroke="{MINT}" stroke-width="5"/>')
    b.app(122, 182, 72)
    b.line(222, 190, 220, h=22, c=MINT, o=1)
    b.line(222, 228, 130, h=14, c=MINT, o=.6)
    b.calendar(704, 180, 78, 76, "3", c=MINT, size=36)
    for i in range(6):
        x, y = 96 + (i % 3) * 244, 306 + (i // 3) * 194
        b.card(x, y, 220, 172, r=24, o=.8, sw=5)
        cx, cy = x + 60, y + 62
        if i == 0:
            b.globe(cx, cy, 32, w=5)
        elif i == 1:
            b.mail(cx, cy, 1.1)
        elif i == 2:
            b.person(cx, cy + 2, 1.1)
        elif i == 3:
            b.box(cx - 32, cy - 30, 64, 62)
        elif i == 4:
            b.add(f'<rect x="{cx - 34}" y="{cy - 28}" width="68" height="56" rx="10" fill="none" stroke="{LAV}" stroke-width="6"/><path d="M{cx - 24} {cy + 17} L {cx - 8} {cy - 6} L {cx + 5} {cy + 8} L {cx + 13} {cy} L {cx + 24} {cy + 17} Z" fill="{LAV}"/>')
        else:
            b.key(cx - 6, cy + 4, .42, angle=-30, c=LAV)
        b.line(x + 114, y + 44, 76, h=14, o=.75)
        b.line(x + 114, y + 72, 52, h=12)
        b.line(x + 32, y + 126, 100, h=13)
        b.tick(x + 180, y + 130, 22)
    return b


def checkout():
    """Two tills: your own, and the store's."""
    b = Board("microsoft-checkout", "Two tills for the same app: the owner's own checkout keeps it all, the store's keeps 15 percent")
    for cx, part, s, c in ((232, 0, "0%", MINT), (668, .15, "15%", LAV)):
        b.window(cx - 176, 60, 352, 250, address=part == 0)
        b.app(cx - 140, 148, 82)
        b.line(cx - 34, 160, 150, h=18, o=.8)
        b.line(cx - 34, 194, 96, h=13)
        b.add(f'<rect x="{cx - 140}" y="250" width="280" height="36" rx="18" fill="{TEAL if part == 0 else VIOLET}"/>')
        if part:
            b.brand("windows", cx + 112, 76, 28)
            b.donut(cx, 526, 122, part, w=42)
        else:
            b.add(f'<circle cx="{cx}" cy="526" r="122" fill="none" stroke="{MINT}" stroke-width="42"/>')
        b.path(f"M{cx} 326 V 356", c=c, w=8, dash="2 17")
        b.text(cx, 526 + 24, s, size=64, c=c)
    b.path("M450 90 V 690", c=LAV, w=5, dash="2 22", o=.5)
    return b


def refused():
    """The parcel comes back with a report, and one line of it isn't ticked."""
    b = Board("microsoft-refused", "An app's parcel sent back with a report in which one policy, 10.6, is not met and the others are")
    b.doc(446, 48, 404, 640, c=LAV, sw=6, fold=.14)
    b.brand("windows", 488, 92, 58, c=LAV)
    b.line(570, 98, 150, h=19, o=.85)
    b.line(570, 132, 100, h=14)
    for i, (rule, w) in enumerate((("10.1", 74), ("10.3", 92), ("10.6", 84), ("10.7", 66))):
        y, bad = 246 + i * 112, i == 2
        if bad:
            b.add(f'<rect x="468" y="{y - 46}" width="360" height="92" rx="24" fill="{ROSE}" fill-opacity=".15" stroke="{ROSE}" stroke-width="6"/>')
        b.text(494, y + 15, rule, size=44, c=ROSE if bad else LAV, anchor="start")
        b.line(618, y - 9, w, h=17, c=ROSE if bad else LAV, o=.9 if bad else .5)
        b.cross(778, y, 30) if bad else b.tick(778, y, 26)
    b.arrow("M424 150 C 330 96 226 130 210 262", (208, 282), 94, c=ROSE, w=11, size=20)
    b.box(58, 330, 300, 290)
    b.app(142, 424, 132)
    b.cross(346, 344, 44)
    return b


def source():
    """Two files from two hands: a developer makes the Store's package, the builder makes your website's setup."""
    b = Board("microsoft-source", "A developer's code becomes the .msix file for the Store; a design made in the browser becomes the .exe file for one's own website")
    # the Store's
    b.terminal(48, 82, 290, 226, (), size=26)
    b.path("M126 186 L 92 220 L 126 254 M260 186 L 294 220 L 260 254 M208 172 L 178 268", c=D_LAV, w=11)
    b.arrow("M362 196 H 384", (404, 196), 0, c=LAV)
    b.file(430, 104, 150, ".msix", c=LAV)
    b.arrow("M604 196 H 626", (646, 196), 0, c=LAV)
    b.bag(676, 118, 170, 180)
    b.brand("windows", 726, 172, 70, c=D_LAV)
    b.path("M70 390 H 830", c=LAV, w=5, dash="2 22", o=.5)
    # your website's
    b.window(48, 470, 290, 234, address=False)
    b.line(80, 552, 120, h=16, o=.75)
    for i, c in enumerate((VIOLET, TEAL, ROSE)):
        b.add(f'<circle cx="{98 + i * 50}" cy="616" r="18" fill="{c}"/>')
    b.add(f'<circle cx="98" cy="616" r="25" fill="none" stroke="{MINT}" stroke-width="5"/>')
    b.app(240, 584, 66)
    b.arrow("M362 588 H 384", (404, 588), 0)
    b.file(430, 496, 150, ".exe", c=MINT)
    b.arrow("M604 588 H 626", (646, 588), 0)
    b.window(672, 496, 180, 186, bar=44, address=False)
    b.app(728, 552, 68)
    b.add(f'<rect x="708" y="636" width="108" height="26" rx="13" fill="{TEAL}"/>')
    return b


ALL = (permission, package, console, refused, checkout, source)
