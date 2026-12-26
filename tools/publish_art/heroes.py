"""The heroes: one idea for each page, and your app's icon in every one of them. They are the thumbnails of the lists too,
so each has to read at 112 px."""
from functools import partial

from .shapes import *


def hero(name, title) -> Board:
    return Board(name, title, 1000, 1000)


def hub():
    """A shop whose shelves hold every device, and the same app on each."""
    b = hero("hub", "A shop with a phone, a TV, a laptop and a router on its shelves, the same VPN app on each of them")
    b.add(f'<rect x="150" y="250" width="700" height="640" rx="18" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".45" stroke-width="5"/>',
          f'<rect x="184" y="330" width="632" height="526" rx="12" fill="{D_DEEP}" fill-opacity=".82"/>')
    b.awning(110, 150, 780, 150, stripes=9)
    for y in (580, 836):
        b.add(f'<rect x="184" y="{y}" width="632" height="20" fill="{VIOLET}"/>')
    b.phone(246, 370, 112, 210)
    b.app(272, 430, 60)
    b.tv(450, 392, 310, 166)
    b.app(566, 436, 78, glow=True)
    x, y, w, h = b.laptop(250, 660, 226)
    b.app(x + w / 2 - 33, y + h / 2 - 33, 66)
    b.router(566, 768, 200)
    b.app(633, 660, 66)
    return b


def laws():
    """The app weighed against the law."""
    b = hero("laws", "A pair of scales with a VPN app in one pan and a law book in the other")
    b.add(f'<rect x="478" y="236" width="44" height="560" rx="18" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".45" stroke-width="4"/>',
          f'<path d="M330 860 C 330 800 420 790 478 780 H 522 C 580 790 670 800 670 860 Z" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".45" stroke-width="4" stroke-linejoin="round"/>',
          f'<rect x="150" y="238" width="700" height="34" rx="17" fill="{VIOLET}"/>')
    b.disc(500, 254, 46, c=MINT, w=12)
    for x in (212, 788):
        b.path(f"M{x} 272 L {x - 118} 560 M{x} 272 L {x + 118} 560", c=LAV, w=7)
        b.add(f'<path d="M{x - 146} 560 H {x + 146} C {x + 132} 640 {x + 70} 672 {x} 672 C {x - 70} 672 {x - 132} 640 {x - 146} 560 Z" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".45" stroke-width="4"/>')
    b.app(130, 384, 164, glow=True)
    b.book(712, 364, 156, 190)
    return b


def google_play():
    """Google wants to see the app at work: the store's triangle in its four parts, and a phone in a viewfinder before it."""
    b = hero("google-play", "Google Play's triangle, and before it a phone with a connected VPN app, framed by a camera's viewfinder")
    b.google_play(66, 60, 720)
    b.phone_app(610, 398, 214, 420)
    # the viewfinder
    for d in ("M528 446 V 338 H 636", "M798 338 H 906 V 446", "M906 770 V 878 H 798", "M636 878 H 528 V 770"):
        b.path(d, c=MINT, w=17)
    b.add(f'<rect x="250" y="806" width="250" height="78" rx="39" fill="{DEEP}" stroke="{ROSE}" stroke-width="7"/>',
          f'<circle cx="298" cy="845" r="17" fill="{ROSE}"/>')
    b.text(396, 862, "01:30", size=46, c=ROSE, font=MONO)
    return b


def google_play_policy():
    """The declaration as the app's passport."""
    b = hero("google-play-policy", "A passport with a VPN app on its photo page, stamped as checked")
    # the back page and the front one, a little open
    b.add(f'<rect x="228" y="150" width="520" height="700" rx="40" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".45" stroke-width="5" transform="rotate(-9 488 500)"/>')
    b.add('<g transform="rotate(4 520 520)">')
    b.card(262, 170, 520, 700, r=40, o=.9, sw=7)
    b.app(306, 226, 178)
    for i, w in enumerate((214, 160, 190)):
        b.line(524, 244 + i * 56, w, h=22, o=.75 if i == 0 else .5)
    b.path("M306 462 H 738", c=LAV, w=5, o=.4)
    for i in range(3):
        y = 528 + i * 78
        b.tick(334, y, 26)
        b.line(388, y - 10, (300, 240, 270)[i], h=20)
    b.text(500, 822, "VPNSERVICE&lt;&lt;&lt;&lt;&lt;", size=38, c=LAV, font=MONO)
    b.add("</g>")
    # the stamp
    b.add(f'<g transform="rotate(-16 742 700)"><circle cx="742" cy="700" r="118" fill="{DEEP}" fill-opacity=".9" stroke="{MINT}" stroke-width="13"/><circle cx="742" cy="700" r="90" fill="none" stroke="{MINT}" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/></g>')
    b.tick(742, 700, 86, disc=False)
    return b


def app_store():
    """The App Store's sign, App Review's glass over the VPN app, and its rule for VPN apps kept."""
    b = hero("app-store", "The App Store's sign, a magnifying glass over the VPN app before it, and the number 5.4 with a tick")
    b.tile(96, 96, 600)
    b.app_store(96, 96, 600)
    b.path("M800 800 L 916 916", c=MINT, w=50)
    b.add(f'<circle cx="672" cy="672" r="184" fill="{D_DEEP}" stroke="{MINT}" stroke-width="26"/>')
    b.app(550, 550, 244)
    b.add(f'<rect x="640" y="130" width="296" height="124" rx="62" fill="{DEEP}" stroke="{MINT}" stroke-width="9"/>')
    b.text(748, 217, "5.4", size=78, c=MINT)
    b.tick(870, 192, 38, disc=False)
    return b


def app_store_rejected():
    """A letter from App Review with its three questions, and the way round again."""
    b = hero("app-store-rejected", "A letter from App Review with three question marks on it, and an app going round for another review")
    b.path("M236 330 A 330 330 0 0 1 790 330", c=MINT, w=20)
    b.add(f'<path d="M-34 -34 L 0 0 L 34 -34" transform="translate(792 338) rotate(-26)" fill="none" stroke="{MINT}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>')
    # the letter, out of its envelope
    b.doc(286, 268, 428, 420, c=ROSE, sw=8, fold=.16)
    for i in range(3):
        b.disc(500 - 118 + i * 118, 430, 46, c=ROSE, w=8)
        b.text(500 - 118 + i * 118, 451, "?", size=60, c=ROSE)
    b.line(346, 524, 308, h=20, c=ROSE, o=.5)
    b.add(f'<path d="M200 600 V 852 A 34 34 0 0 0 234 886 H 766 A 34 34 0 0 0 800 852 V 600 L 500 776 Z" fill="{PAPER}" stroke="{ROSE}" stroke-width="9" stroke-linejoin="round"/>')
    b.path("M214 874 L 420 730 M786 874 L 580 730", c=ROSE, w=9, o=.75)
    b.app(108, 340, 170, glow=True)
    return b


def apple_tv():
    """The Apple TV by its sign, the app connected on it, and all that its user holds: a remote."""
    b = hero("apple-tv", "A TV with the Apple TV sign and the VPN app connected on it, and a remote in front of it")
    x, y, w, h = b.tv(70, 170, 860, 510)
    b.apple(x + 66, y + 118, 206, c=D_WHITE)
    b.tv_word(x + 262, y + 126, 200, c=D_WHITE)
    b.app(x + 536, y + 118, 206, glow=True)
    b.tick(x + 736, y + 316, 46)
    for i in range(2):
        b.add(f'<rect x="{x + 74}" y="{y + 378 + i * 42}" width="{(330, 220)[i]}" height="20" rx="10" fill="{D_LAV}" opacity="{(.6, .35)[i]}"/>')
    b.remote(560, 590, 132, 350, tilt=16)
    return b


def galaxy_store():
    """The app out of the Galaxy Store's smiling bag, stars around it."""
    b = hero("galaxy-store", "The Galaxy Store's bag with its smile, and the VPN app coming out of its top, among stars")
    b.path("M334 400 V 262 A 166 166 0 0 1 666 262 V 400", c=VIOLET, w=36)
    b.app(392, 146, 216, glow=True)
    b.add(f'<path d="M214 352 H 786 L 822 826 A 58 58 0 0 1 764 890 H 236 A 58 58 0 0 1 178 826 Z" fill="{b.url("Mark")}"/>',
          f'<path d="M340 520 A 160 160 0 0 0 660 520" fill="none" stroke="{D_WHITE}" stroke-width="50" stroke-linecap="round"/>')
    for x, y, r in ((160, 230, 20), (838, 214, 24), (892, 420, 14), (108, 480, 14), (780, 96, 12)):
        b.star(x, y, r, c=MINT if r > 15 else LAV)
    return b


def microsoft_store():
    """The Microsoft Store's bag with its four panes, and the permission: a key into it, the app on its ring."""
    b = hero("microsoft-store", "The Microsoft Store's bag with the four panes on it, a key going into a keyhole between them, and the VPN app hanging from the key")
    b.path("M300 300 V 226 A 142 142 0 0 1 584 226 V 300", c=VIOLET, w=36)
    b.add(f'<rect x="110" y="262" width="664" height="560" rx="58" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="6"/>')
    for x, y in ((234, 334), (452, 334), (234, 552), (452, 552)):
        b.add(f'<rect x="{x}" y="{y}" width="198" height="198" rx="8" fill="{b.url("Mark")}"/>')
    b.disc(442, 542, 88, c=MINT, w=13)
    b.add(f'<path d="M442 498 a27 27 0 0 1 15 49 L 470 594 H 414 L 427 547 A 27 27 0 0 1 442 498 Z" fill="{MINT}"/>')
    b.add(f'<g transform="translate(700 800) rotate(45)" fill="none" stroke="{MINT}" stroke-linecap="round" stroke-linejoin="round">'
          f'<circle cx="58" cy="0" r="66" stroke-width="34" fill="{DEEP}"/><path d="M-10 0 H -262" stroke-width="34"/><path d="M-250 0 V 54 M-180 0 V 44" stroke-width="30"/></g>')
    b.app(772, 640, 168)
    return b


def text_sheet(b):
    """A text that is written already: only the brackets are left to fill in."""
    b.doc(286, 96, 520, 700, c=LAV, sw=9, fold=.16, tilt=8)
    b.doc(166, 150, 540, 740, c=MINT, sw=10, fold=.17)
    b.line(392, 246, 180, h=26, o=.85)
    b.line(392, 296, 120, h=18)
    for i, (w, gap) in enumerate(((410, 0), (0, 1), (410, 0), (330, 0), (0, 2), (380, 0))):
        y = 424 + i * 72
        if gap:
            b.line(226, y - 9, 150, h=20)
            b.path(f"M416 {y - 26} H 400 V {y + 28} H 416 M596 {y - 26} H 612 V {y + 28} H 596", c=ROSE if gap == 2 else MINT, w=9)
            if gap == 1:
                b.line(432, y - 10, 148, h=22, c=MINT, o=.9)
        else:
            b.line(226, y - 9, w, h=20)
    b.pencil(700, 500, 3.6, c=MINT, angle=32)
    b.tick(706, 868, 62)


def templates():
    """The policy, for every app."""
    b = hero("templates", "A privacy policy as a sheet of finished text, with two brackets left to fill in and a pen")
    text_sheet(b)
    b.app(226, 214, 140)
    return b


def your_website():
    """Your own page, your own download, for four kinds of device."""
    b = hero("your-website", "A web page with the VPN app and a large download button, and the marks of Android, Windows, Linux and a router under it")
    b.window(96, 150, 808, 640, bar=92, address=False)
    b.add(f'<rect x="230" y="172" width="560" height="48" rx="24" fill="{LAV}" opacity=".24"/>')
    b.padlock(262, 196, .72)
    b.line(292, 188, 220, h=16, c=LAV, o=.85)
    b.app(172, 306, 206, glow=True)
    for i, (w, o) in enumerate(((360, .85), (296, .5), (330, .5))):
        b.line(436, 330 + i * 54, w, h=24, o=o)
    b.add(f'<rect x="436" y="506" width="330" height="96" rx="48" fill="{TEAL}"/>')
    b.path("M601 528 V 572 M578 552 L 601 576 L 624 552", c=D_DEEP, w=13)
    for i, name in enumerate(("android", "windows", "linux", "openwrt")):
        cx = 218 + i * 188
        b.disc(cx, 790, 76, c=LAV if i % 2 else MINT, w=9)
        if name == "android":
            b.android(cx - 42, 746, 84, c=MINT)
        else:
            b.brand(name, cx - 40, 750, 80, c=LAV if i % 2 else MINT)
    return b


def android():
    """The file goes into the phone, with no store on the way."""
    b = hero("android", "An APK file going into an Android phone that has the VPN app on it")
    b.file(384, 60, 232, ".apk", c=MINT)
    b.arrow("M500 366 V 404", (500, 432), 90, w=18, size=34, dotted=False)
    sx, sy, sw, sh = b.phone(310, 452, 380, 490)
    b.app(sx + sw / 2 - 92, sy + 84, 184, glow=True)
    b.add(f'<rect x="{sx + 52:.0f}" y="{sy + 316:.0f}" width="{sw - 104:.0f}" height="30" rx="13" fill="{D_LAV}" opacity=".5"/>',
          f'<rect x="{sx + 88:.0f}" y="{sy + 366:.0f}" width="{sw - 176:.0f}" height="22" rx="11" fill="{D_LAV}" opacity=".3"/>')
    b.disc(748, 780, 122, c=MINT, w=13)
    b.android(674, 704, 148, c=MINT)
    return b


def windows():
    """A setup at work on a PC, with your signature's seal on it."""
    b = hero("windows", "A PC with the VPN app's setup running on it, and a seal for the signature")
    b.add(f'<path d="M420 716 H 580 L 606 850 H 394 Z" fill="{VIOLET}"/><rect x="316" y="838" width="368" height="42" rx="21" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="5"/>',
          f'<rect x="80" y="140" width="840" height="590" rx="46" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".45" stroke-width="5"/>',
          f'<rect x="112" y="172" width="776" height="526" rx="24" fill="{D_DEEP}" fill-opacity=".86"/>')
    b.brand("windows", 152, 210, 74, c=D_MINT)
    # the setup's window
    b.add(f'<rect x="236" y="286" width="528" height="330" rx="28" fill="{VIOLET}" fill-opacity=".34" stroke="{D_LAV}" stroke-opacity=".75" stroke-width="6"/>',
          f'<path d="M236 346 H 764" stroke="{D_LAV}" stroke-opacity=".55" stroke-width="5"/><path d="M706 304 L 730 328 M730 304 L 706 328" stroke="{D_LAV}" stroke-width="7" stroke-linecap="round"/>')
    b.app(278, 382, 150)
    b.add(f'<rect x="464" y="402" width="250" height="28" rx="14" fill="{D_LAV}" opacity=".85"/><rect x="464" y="454" width="180" height="20" rx="10" fill="{D_LAV}" opacity=".5"/>',
          f'<rect x="278" y="560" width="444" height="28" rx="14" fill="{D_LAV}" opacity=".28"/><rect x="278" y="560" width="330" height="28" rx="14" fill="{D_TEAL}"/>')
    b.seal(792, 690, 120)
    return b


def linux():
    """One line in a terminal, and the app is there."""
    b = hero("linux", "A terminal with a penguin on its edge, out of which the VPN app comes")
    b.brand("linux", 604, 86, 262, c=LAV)
    b.add(f'<rect x="90" y="330" width="820" height="500" rx="46" fill="{D_DEEP}" stroke="{VIOLET}" stroke-width="12"/>',
          f'<path d="M90 416 V 376 A 46 46 0 0 1 136 330 H 864 A 46 46 0 0 1 910 376 V 416 Z" fill="{VIOLET}" fill-opacity=".5"/>',
          f'<g fill="{D_LAV}" opacity=".85">' + "".join(f'<circle cx="{146 + i * 44}" cy="374" r="13"/>' for i in range(3)) + "</g>")
    b.path("M176 508 L 276 594 L 176 680", c=D_MINT, w=32)
    b.path("M326 692 H 460", c=D_MINT, w=32)
    b.app(572, 484, 232, glow=True)
    return b


def routers():
    """One router, and a whole home behind it."""
    b = hero("routers", "A house whose router carries the VPN app, with a TV, a game console and a phone behind it")
    b.add(f'<path d="M500 92 L 908 392 V 846 A 40 40 0 0 1 868 886 H 132 A 40 40 0 0 1 92 846 V 392 Z" fill="{b.url("Card")}" stroke="{MINT}" stroke-width="14" stroke-linejoin="round"/>')
    for i, r in enumerate((190, 290, 390)):
        k = r * .8
        b.path(f"M{500 - k:.0f} {742 - r * .6:.0f} A {r} {r} 0 0 1 {500 + k:.0f} {742 - r * .6:.0f}", c=MINT, w=13, o=(.5, .34, .2)[i])
    b.tv(176, 412, 270, 152)
    b.phone(750, 388, 98, 182)
    # a game pad
    b.add(f'<path d="M520 470 H 652 C 700 470 712 566 690 584 C 668 600 652 556 634 550 H 538 C 520 556 504 600 482 584 C 460 566 472 470 520 470 Z" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".55" stroke-width="4"/>',
          f'<path d="M530 492 V 528 M512 510 H 548" stroke="{D_MINT}" stroke-width="9" stroke-linecap="round"/><circle cx="634" cy="500" r="8" fill="{D_LAV}"/><circle cx="652" cy="520" r="8" fill="{D_LAV}"/>')
    for d in ("M320 612 C 330 670 400 676 420 700", "M586 612 V 640", "M798 594 C 796 676 640 670 600 704"):
        b.path(d, c=MINT, w=10, dash="2 24")
    b.router(318, 754, 364)
    b.app(418, 590, 164, glow=True)
    return b


def duns_number():
    """The company, and the number that every store looks it up by."""
    b = hero("duns-number", "A company's card with a nine-digit number on it, under a magnifying glass")
    b.card(82, 170, 836, 590, r=56, o=.95, sw=10)
    b.building(158, 252, 196, 250)
    b.line(410, 278, 282, h=34, o=.85)
    b.line(410, 344, 200, h=24)
    b.line(410, 396, 244, h=24)
    b.app(728, 236, 132)
    b.add(f'<rect x="140" y="566" width="720" height="132" rx="66" fill="{MINT}" fill-opacity=".14" stroke="{MINT}" stroke-width="10"/>')
    b.text(500, 662, "12-345-6789", size=98, c=MINT, font=MONO)
    b.magnifier(676, 632, 148, w=28, angle=50, reach=.98)
    return b


def countries():
    """The world, with ways that are open and one that is shut."""
    b = hero("countries", "A globe with the VPN app over it, some of its places open and some behind a barrier")
    b.add(f'<circle cx="480" cy="470" r="370" fill="{b.url("Card")}"/>')
    b.globe(480, 470, 370, c=LAV, w=11, o=.8)
    b.app(376, 366, 208, glow=True)
    for x, y, ok in ((250, 330, True), (640, 236, True), (300, 676, True)):
        b.add(f'<path d="M{x} {y + 108} C {x - 42} {y + 40} {x - 78} {y + 14} {x - 78} {y - 34} A 78 78 0 0 1 {x + 78} {y - 34} C {x + 78} {y + 14} {x + 42} {y + 40} {x} {y + 108} Z" fill="{DEEP}" stroke="{MINT}" stroke-width="11" stroke-linejoin="round"/>')
        b.tick(x, y - 32, 50, disc=False)
    b.gate(560, 878, 372, c=ROSE)
    b.cross(820, 612, 74)
    return b


def store_sign(b, name, x, y, size):
    """A store's symbol on a tile in the site's colours, drawn on a grid of 200."""
    b.add(f'<g transform="translate({n(x)} {n(y)}) scale({round(size / 200, 4)})">')
    b.tile(0, 0, 200)
    if name == "google-play":
        b.google_play(56, 40, 120, plain=True)
    elif name == "app-store":
        b.app_store(0, 0, 200)
    elif name == "galaxy-store":
        b.path("M72 74 V 62 A 28 28 0 0 1 128 62 V 74", c=D_WHITE, w=11)
        b.add(f'<path d="M48 74 H 152 L 158 150 A 14 14 0 0 1 144 165 H 56 A 14 14 0 0 1 42 150 Z" fill="{D_WHITE}"/>',
              f'<path d="M72 105 A 28 28 0 0 0 128 105" fill="none" stroke="{VIOLET}" stroke-width="11" stroke-linecap="round"/>')
    else:
        b.path("M72 66 V 58 A 28 28 0 0 1 128 58 V 66", c=D_WHITE, w=11)
        b.add(f'<rect x="38" y="64" width="124" height="102" rx="14" fill="{D_WHITE}"/>')
        for x, y in ((71, 86), (103, 86), (71, 118), (103, 118)):
            b.add(f'<rect x="{x}" y="{y}" width="27" height="27" fill="{VIOLET}"/>')
    b.add("</g>")


def sign(name, title):
    """A store's sign, small, for a table: the symbol alone, with no tile behind it (owner, 2026-12-25: "remove the background and make
    them a little bigger"). Its colours are ones that make-light-art.py deepens, and what is white on a tile is cut out, so it holds on
    a light page as on a dark one."""
    b = Board(f"sign-{name}", f"The sign of {title}", 200, 200, haze=False)
    b.add(f'<defs><linearGradient id="{b.p}Ink" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{LAV}"/><stop offset="1" stop-color="{TEAL}"/></linearGradient></defs>')
    ink = b.url("Ink")

    def cut(shape):
        b.add(f'<mask id="{b.p}Cut" maskUnits="userSpaceOnUse" x="0" y="0" width="200" height="200"><rect width="200" height="200" fill="#fff"/>{shape}</mask>')

    if name == "google-play":
        b.google_play(16, 8, 184, colours=(TEAL, LAV, VIOLET, MINT))
    elif name == "app-store":
        b.app_store(-36, -34, 272, c=ink)
    elif name == "galaxy-store":
        cut('<path d="M62 104 A 38 38 0 0 0 138 104" fill="none" stroke="#000" stroke-width="16" stroke-linecap="round"/>')
        b.path("M62 62 V 48 A 38 38 0 0 1 138 48 V 62", c=ink, w=15)
        b.add(f'<path d="M26 58 H 174 L 184 172 A 18 18 0 0 1 166 192 H 34 A 18 18 0 0 1 16 172 Z" fill="{ink}" mask="{b.url("Cut")}"/>')
    else:
        cut("".join(f'<rect x="{x}" y="{y}" width="37" height="37"/>' for x, y in ((59, 81), (104, 81), (59, 126), (104, 126))))
        b.path("M62 56 V 46 A 38 38 0 0 1 138 46 V 56", c=ink, w=15)
        b.add(f'<rect x="14" y="52" width="172" height="140" rx="20" fill="{ink}" mask="{b.url("Cut")}"/>')
    return b


def store_texts(name, title):
    """The texts for one store: a finished sheet with the store's sign, and only the brackets left to fill in."""
    b = hero(f"{name}-texts", f"A sheet of finished text for {title}, with its sign, two brackets left to fill in and a pen")
    text_sheet(b)
    store_sign(b, name, 226, 208, 150)
    return b


SIGNS = tuple(partial(sign, name, title) for name, title in (
    ("google-play", "Google Play"), ("app-store", "the App Store"), ("galaxy-store", "the Galaxy Store"),
    ("microsoft-store", "the Microsoft Store")))
TEXTS = tuple(partial(store_texts, name, title) for name, title in (
    ("google-play", "Google Play"), ("app-store", "the App Store"), ("galaxy-store", "the Galaxy Store"), ("microsoft-store", "the Microsoft Store")))

ALL = (hub, duns_number, countries, laws, google_play, google_play_policy, app_store, app_store_rejected, apple_tv, galaxy_store, microsoft_store, templates, your_website, android, windows, linux, routers, *SIGNS, *TEXTS)
