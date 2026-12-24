"""The boards of the page about routers."""
from .shapes import *


def fits():
    """The router that can run it, and the small one that can't."""
    b = Board("routers-fits", "A router with OpenWrt, a 64-bit processor and 512 MB of memory that runs the app, and a small one that does not")
    b.router(76, 250, 424)
    b.app(228, 72, 120, glow=True)
    b.chip(172, 510, 132, "x86-64")
    b.chip(404, 510, 132, "ARM64")
    # a memory stick
    b.add(f'<rect x="64" y="636" width="448" height="74" rx="14" fill="{DEEP}" stroke="{MINT}" stroke-width="7"/>')
    for i in range(3):
        b.add(f'<rect x="{88 + i * 48}" y="656" width="34" height="34" rx="6" fill="{MINT}" opacity=".55"/>')
    b.text(372, 686, "512 MB", size=38, c=MINT, font=MONO)
    b.tick(498, 250, 42)
    b.path("M566 100 V 690", c=LAV, w=5, dash="2 22", o=.5)
    b.add('<g opacity=".75">')
    b.router(628, 330, 200, lit=False)
    b.add("</g>")
    b.chip(684, 512, 66, "", c=ROSE)
    b.add(f'<rect x="746" y="492" width="86" height="40" rx="10" fill="{DEEP}" stroke="{ROSE}" stroke-width="6"/>')
    b.cross(728, 250, 40)
    return b


def two_apk():
    """The same ending, two things."""
    b = Board("routers-two-apk", "Two files that both end in .apk, one for an Android phone and one for a router, with a sign between them that they are not the same")
    b.file(70, 74, 250, ".apk", c=LAV)
    b.android(133, 146, 124, c=LAV)
    b.file(580, 74, 250, ".apk", c=MINT)
    svg = (ROOT / "_includes" / "icons" / "brands" / "openwrt.svg").read_text(encoding="utf-8")
    d = re.search(r'<path d="([^"]+)"', svg).group(1)
    b.add(f'<path d="{d}" transform="translate(655 142) scale(1.22)" fill="{MINT}"/>')
    b.equal(450, 230, 62, same=False)
    b.arrow("M195 408 V 450", (195, 466), 90, c=LAV)
    b.arrow("M705 408 V 520", (705, 538), 90)
    b.phone_app(118, 490, 154, 256)
    b.router(570, 640, 270)
    return b


def install():
    """One command on the router, then its page in a browser."""
    b = Board("routers-install", "A laptop that sends one install command to a router, and the router's page in a browser with the VPN connected")
    b.terminal(48, 62, 804, 168, (("# apk add --allow-untrusted myvpn.apk", D_MINT), ("OK", D_LAV)), size=30)
    x, y, w, h = b.laptop(74, 330, 300)
    b.path(f"M{x + 60} {y + 46} L {x + 92} {y + 74} L {x + 60} {y + 102} M{x + 112} {y + 106} H {x + 160}", c=D_MINT, w=10)
    b.path("M224 246 V 312", c=LAV, w=7, dash="2 17")
    b.arrow("M420 420 H 520", (540, 420), 0)
    b.router(572, 434, 252)
    b.arrow("M698 516 V 540", (698, 552), 90, size=13)
    b.window(396, 566, 460, 172, bar=44, address=False)
    b.add(f'<rect x="508" y="576" width="250" height="24" rx="12" fill="{MINT}" opacity=".2"/>')
    b.text(626, 594, "192.168.1.1", size=19, c=MINT, font=MONO)
    b.app(430, 636, 74)
    b.tick(588, 674, 38)
    b.line(656, 650, 150, h=16, o=.8)
    b.line(656, 682, 104, h=12)
    b.arrow("M250 560 C 260 640 310 668 356 668", (372, 668), 0, c=LAV)
    return b


def feed():
    """OpenWrt's own list is built from open source code; a brand's package comes from its own site."""
    b = Board("routers-feed", "OpenWrt's own list of packages, built from source code by volunteers, and a brand's package that comes from its own website, both going to a router")
    b.card(48, 74, 372, 330, r=30, c=LAV, o=.9, sw=6)
    b.path("M130 172 L 92 210 L 130 248 M200 172 L 238 210 L 200 248 M178 156 L 152 264", c=LAV, w=11)
    for i in range(3):
        b.person(278 + i * 48, 222, .74, c=LAV, o=(1, .8, .6)[i])
    b.line(92, 312, 210, h=16, o=.75)
    b.line(92, 344, 140, h=12)
    b.window(480, 74, 372, 330)
    b.app(520, 176, 108, glow=True)
    b.line(658, 192, 150, h=18, o=.85)
    b.line(658, 226, 100, h=13)
    b.pill(520, 318, ".apk", size=28, c=MINT, w=118)
    b.tick(794, 340, 32)
    b.arrow("M234 424 C 234 560 220 664 262 670", (276, 671), 4, c=LAV)
    b.arrow("M666 424 C 666 560 680 664 638 670", (624, 671), 176)
    b.router(300, 632, 300)
    return b


def upkeep():
    """New firmware takes the app away; the package goes in again."""
    b = Board("routers-upkeep", "A router whose new firmware removes the app, and the package that is installed once more")
    b.router(70, 246, 262)
    b.app(156, 96, 90)
    b.arrow("M366 262 H 420", (440, 262), 0, c=LAV)
    b.disc(530, 262, 74, c=LAV, w=8)
    b.path("M562 262 A 34 34 0 1 1 548 234", c=LAV, w=10)
    b.path("M552 212 L 552 238 L 526 238", c=LAV, w=10)
    b.arrow("M622 262 H 640", (656, 262), 0, c=LAV)
    b.router(676, 246, 180, lit=False)
    b.add(f'<rect x="732" y="118" width="68" height="68" rx="17" fill="none" stroke="{ROSE}" stroke-width="5" stroke-dasharray="10 10"/>')
    b.arrow("M766 330 V 420", (766, 438), 90)
    b.file(420, 480, 146, ".apk")
    b.arrow("M590 570 H 634", (652, 570), 0)
    b.router(676, 616, 180)
    b.app(732, 494, 68, glow=True)
    b.tick(846, 516, 27)
    b.card(56, 480, 296, 190, r=26, c=LAV, o=.9, sw=5)
    b.gear(116, 540, 26)
    b.switch(174, 516, True, .8)
    b.line(92, 606, 210, h=14, o=.7)
    b.line(92, 634, 140, h=12)
    b.arrow("M368 566 H 382", (398, 566), 0, size=12, c=LAV)
    return b


def laws():
    """The way to the router is open; the law book stands beside it all the same."""
    b = Board("routers-laws", "A package passing an open barrier on its way to a router, and a law book beside the way: privacy, encryption and the limits of countries")
    b.file(54, 96, 150, ".apk")
    b.arrow("M226 196 H 360", (380, 196), 0, w=9)
    b.gate(420, 290, 190, up=True)
    b.arrow("M520 196 H 560", (580, 196), 0, w=9)
    b.router(610, 214, 236)
    b.app(690, 72, 76, glow=True)
    b.path("M48 322 H 852", c=MINT, w=6, o=.45)
    b.book(80, 430, 226, 274)
    for i in range(3):
        cx = 430 + i * 172
        b.path(f"M{(326, 506, 678)[i]} 566 H {(352, 532, 704)[i]}", c=LAV, w=8, dash="2 14", o=.8)
        b.disc(cx, 566, 60, c=LAV, w=7)
        if i == 0:
            b.person(cx, 570, 1.25)
        elif i == 1:
            b.padlock(cx, 562, 1.5, c=LAV)
        else:
            b.globe(cx, 566, 34, w=6)
    return b


ALL = (fits, two_apk, install, feed, upkeep, laws)
