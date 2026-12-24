"""The boards of the Galaxy Store's page."""
from .shapes import *


def seller():
    """Samsung reads the company's record, and compares it with the website and the mail."""
    b = Board("galaxy-seller", "A company's record with its industry, its website and its principal ticked, and the same mail domain on the website and in the Samsung account")
    b.card(52, 84, 372, 480, r=30, c=LAV, o=.95, sw=6)
    b.building(92, 126, 84, 112, cols=2, rows=3)
    b.pill(204, 150, "12-345-6789", size=23, c=MINT, w=196)
    b.line(206, 212, 140, h=14)
    b.path("M88 276 H 388", c=LAV, w=4, o=.4)
    for i in range(3):
        y = 336 + i * 82
        if i == 0:
            b.gear(116, y, 22)
        elif i == 1:
            b.globe(116, y, 24, w=5)
        else:
            b.person(116, y, .95)
        b.line(162, y - 9, (150, 176, 132)[i], h=17, o=.8)
        b.tick(376, y, 23)
    b.window(504, 84, 344, 232)
    b.line(540, 186, 200, h=17, o=.8)
    b.line(540, 220, 140, h=13)
    b.pill(540, 250, "@myvpn", size=25, c=MINT, w=150)
    b.card(504, 420, 344, 144, r=28, c=LAV, o=.95, sw=6)
    b.mail(562, 492, 1.15)
    b.pill(620, 470, "@myvpn", size=25, c=MINT, w=150)
    b.path("M676 330 V 346 M676 396 V 410", c=MINT, w=8)
    b.equal(676, 370, 26)
    b.path("M424 418 C 462 418 458 230 490 224", c=MINT, w=8, dash="2 18")
    b.add(f'<rect x="236" y="620" width="428" height="82" rx="41" fill="{MINT}" fill-opacity=".14" stroke="{MINT}" stroke-width="6"/>')
    b.tick(290, 661, 25)
    b.bag(352, 640, 40, 42)
    b.line(424, 652, 190, h=18, c=MINT, o=1)
    return b


def public():
    """What everyone sees on the app's page."""
    b = Board("galaxy-public", "An app's page on a phone with the company, a person's name, a phone number and an address, and people reading it")
    sx, sy, sw, sh = b.phone(286, 46, 330, 690)
    b.app(sx + 30, sy + 56, 92)
    for i, w in enumerate((120, 84)):
        b.add(f'<rect x="{sx + 142:.0f}" y="{sy + 74 + i * 34:.0f}" width="{w}" height="{(18, 13)[i]}" rx="7" fill="{D_LAV}" opacity="{(.85, .5)[i]}"/>')
    b.add(f'<rect x="{sx + 30:.0f}" y="{sy + 182:.0f}" width="{sw - 60:.0f}" height="50" rx="25" fill="{D_TEAL}"/>')
    for i in range(4):
        y = sy + 300 + i * 88
        b.add(f'<rect x="{sx + 22:.0f}" y="{y - 36:.0f}" width="{sw - 44:.0f}" height="72" rx="18" fill="{VIOLET}" fill-opacity=".28" stroke="{D_MINT}" stroke-opacity="{.9 if i == 1 else .3}" stroke-width="4"/>')
        if i == 0:
            b.building(sx + 40, y - 20, 32, 42, cols=2, rows=2)
        elif i == 1:
            b.person(sx + 56, y + 1, .82, c=D_MINT)
        elif i == 2:
            b.call(sx + 58, y, .72, c=D_LAV)
        else:
            b.pin(sx + 56, y + 23, .68, c=D_LAV)
        b.add(f'<rect x="{sx + 92:.0f}" y="{y - 8:.0f}" width="{(146, 120, 132, 158)[i]}" height="16" rx="8" fill="{D_LAV}" opacity=".75"/>')
    for x, y, side in ((112, 220, 1), (112, 500, 1), (790, 220, -1), (790, 500, -1)):
        b.disc(x, y, 66, c=LAV, w=6)
        b.person(x, y + 3, 1.4)
        b.path(f"M{x + side * 78} {y} H {x + side * 152}", c=LAV, w=7, dash="2 17", o=.7)
    b.eye(112, 360, 1.3, c=MINT)
    b.eye(790, 360, 1.3, c=MINT)
    return b


def two_apps():
    """Two packages are two apps on one phone; one package is one app that both stores update."""
    b = Board("galaxy-two-apps", "Two stores with a package each put two apps side by side on a phone; two stores with the same package and the same key update one app")
    def bags(y):
        b.bag(66, y + 40, 116, 122)
        b.path(f"M96 {y + 114} C 104 {y + 84} 150 {y + 88} 152 {y + 112} C 152 {y + 132} 122 {y + 134} 122 {y + 116}", c=D_MINT, w=7)
        b.bag(66, y + 214, 116, 122)
        b.add(f'<path d="M106 {y + 252} L 148 {y + 276} L 106 {y + 300} Z" fill="{D_MINT}" stroke="{D_MINT}" stroke-width="8" stroke-linejoin="round"/>')
    b.card(36, 40, 400, 700, r=36, c=MINT, o=.8, sw=5)
    b.card(464, 40, 400, 700, r=36, c=LAV, o=.7, sw=5)
    # two apps
    bags(84)
    b.phone(270, 206, 136, 268)
    b.app(306, 252, 64)
    b.app(306, 346, 64)
    b.arrow("M198 190 C 228 196 236 230 244 262", (248, 274), 66, size=13, w=7)
    b.arrow("M198 356 C 218 358 228 364 238 370", (248, 376), 20, size=13, w=7)
    b.tick(236, 612, 52)
    # one app
    b.add('<g transform="translate(428 0)">')
    bags(84)
    b.phone(270, 206, 136, 268)
    b.app(298, 296, 80)
    b.arrow("M198 190 C 228 200 234 260 242 304", (246, 316), 70, size=13, w=7, c=LAV)
    b.arrow("M198 368 C 218 368 226 364 236 358", (246, 351), -30, size=13, w=7, c=LAV)
    b.key(142, 612, .56, c=LAV)
    b.equal(236, 612, 25, c=LAV)
    b.key(340, 612, .56, c=LAV)
    b.add("</g>")
    return b


def registry():
    """The register knows the package and its key; a package it doesn't know stops at the store."""
    b = Board("galaxy-registry", "A register of packages and keys: the app whose package is in it reaches the phone, one that is missing is stopped")
    b.doc(286, 44, 330, 384, c=MINT, sw=7, fold=.15)
    for i in range(3):
        y = 144 + i * 92
        b.add(f'<rect x="316" y="{y - 34}" width="270" height="68" rx="18" fill="{MINT}" fill-opacity="{.2 if i == 1 else .06}" stroke="{MINT}" stroke-opacity="{1 if i == 1 else .4}" stroke-width="4"/>')
        if i == 1:
            b.app(328, y - 24, 48)
        else:
            b.other_app(328, y - 24, 48, c=MINT, kind=("note", "", "game")[i], o=.6)
        b.line(392, y - 7, 96, h=14, c=MINT, o=.8 if i == 1 else .4)
        b.key(540, y, .36, c=MINT)
    for i in range(2):
        y = 526 + i * 148
        ok = i == 0
        c = MINT if ok else ROSE
        if ok:
            b.app(60, y - 48, 96)
        else:
            b.other_app(60, y - 48, 96, c=ROSE, kind="shield", o=1)
        b.path(f"M176 {y} H 296", c=c, w=8, dash="2 19")
        if ok:
            b.tick(346, y, 36)
            b.arrow(f"M400 {y} H 566", (586, y), 0, c=MINT)
        else:
            b.cross(346, y, 36)
    b.path("M451 436 V 470 C 451 500 380 480 356 490", c=LAV, w=7, dash="2 17", o=.7)
    b.phone(640, 430, 170, 310)
    b.app(680, 510, 90, glow=True)
    return b


def console():
    """The tabs of the seller's console, one after the other."""
    b = Board("galaxy-console", "A seller's console with seven tabs, an .apk file going in, pictures, countries, data and notes, all ticked")
    b.window(56, 150, 788, 560)
    b.file(110, 40, 150, ".apk")
    b.arrow("M185 240 V 262", (185, 280), 90)
    b.card(96, 300, 178, 352, r=24, c=MINT, o=.85, sw=5)
    b.app(135, 332, 100)
    b.line(130, 470, 110, h=16, o=.8)
    b.line(130, 502, 78, h=12)
    b.tick(185, 588, 34)
    for i in range(4):
        x, y = 306 + (i % 2) * 262, 250 + (i // 2) * 212
        b.card(x, y, 240, 190, r=24, o=.8, sw=5)
        cx, cy = x + 66, y + 72
        if i == 0:
            b.add(f'<rect x="{cx - 34}" y="{cy - 34}" width="68" height="68" rx="12" fill="none" stroke="{LAV}" stroke-width="6"/><path d="M{cx - 24} {cy + 20} L {cx - 6} {cy - 6} L {cx + 8} {cy + 10} L {cx + 16} {cy} L {cx + 26} {cy + 20} Z" fill="{LAV}"/>')
        elif i == 1:
            b.globe(cx, cy, 36, w=5)
        elif i == 2:
            b.shield(cx, cy, .8, c=LAV, w=6)
        else:
            b.key(cx - 4, cy + 4, .46, angle=-30, c=LAV)
        b.line(x + 128, y + 54, 84, h=14, o=.75)
        b.line(x + 128, y + 82, 60, h=12)
        b.line(x + 34, y + 142, 110, h=13)
        b.tick(x + 196, y + 146, 23)
    return b


def refused():
    """Another store's bag in one screenshot is enough."""
    b = Board("galaxy-refused", "Three screenshots of an app's page, one of them with another store's sign in it, which is found and crossed out")
    for i in range(3):
        x = 66 + i * 264
        bad = i == 1
        sx, sy, sw, sh = b.phone(x, 130, 240, 460)
        if bad:
            for k in range(5):
                y = sy + 66 + k * 70
                hit = k == 2
                b.add(f'<rect x="{sx + 22:.0f}" y="{y:.0f}" width="46" height="46" rx="12" fill="{D_LAV if not hit else "none"}" opacity="{.35 if not hit else 1}"/>')
                if hit:
                    b.bag(sx + 24, y + 12, 42, 36)
                b.add(f'<rect x="{sx + 84:.0f}" y="{y + 16:.0f}" width="{(80, 64, 92, 70, 84)[k]}" height="14" rx="7" fill="{D_LAV}" opacity="{.8 if hit else .4}"/>')
        elif i == 0:
            b.app(sx + sw / 2 - 26, sy + 60, 52)
            b.ring(sx + sw / 2, sy + 210, 58, on=True)
            b.add(f'<rect x="{sx + 28:.0f}" y="{sy + 320:.0f}" width="{sw - 56:.0f}" height="26" rx="10" fill="{D_LAV}" opacity=".4"/>')
        else:
            b.globe(sx + sw / 2, sy + 170, 66, c=D_MINT, w=6)
            for k in range(3):
                b.add(f'<rect x="{sx + 28:.0f}" y="{sy + 276 + k * 36:.0f}" width="{(148, 110, 130)[k]}" height="16" rx="8" fill="{D_LAV}" opacity=".45"/>')
    b.add(f'<rect x="336" y="318" width="228" height="82" rx="22" fill="{ROSE}" fill-opacity=".14" stroke="{ROSE}" stroke-width="7"/>')
    b.magnifier(500, 366, 74, c=ROSE, w=14, angle=60, reach=1.15)
    b.tick(186, 640, 40)
    b.cross(450, 640, 40)
    b.tick(714, 640, 40)
    return b


def share():
    """What stays with you: 85 percent of a subscription, 80 of anything else."""
    b = Board("galaxy-share", "Two rings: 85 percent of a subscription is yours, and 80 percent of a single sale")
    for cx, part, s in ((236, .15, "85%"), (664, .20, "80%")):
        b.donut(cx, 270, 150, part, w=48)
        b.text(cx, 270 + 28, s, size=78, c=MINT)
    b.path("M236 452 V 506 M664 452 V 506", c=LAV, w=7, dash="2 18", o=.8)
    # sold again each month, and sold once
    b.calendar(160, 552, 152, 142)
    b.path("M262 646 A 27 27 0 1 1 252 626 M256 602 L 255 628 L 230 626", c=MINT, w=9)
    b.coin(664, 620, 72, "$", c=LAV)
    return b


ALL = (seller, public, two_apps, registry, console, refused, share)
