"""The boards of the laws page: one kind of law each."""
from .shapes import *


def countries():
    """Three kinds of country: the way is open, it takes a licence, or it is closed."""
    b = Board("laws-countries", "A VPN app at three borders: one open, one that asks for a licence, one closed")
    b.app(40, 356, 128, glow=True)
    for y, c in ((222, MINT), (438, LAV), (654, ROSE)):
        b.path(f"M186 420 C 270 420 280 {y - 34} 372 {y - 34}", c=c, w=8, dash="2 20")
        b.path(f"M400 {y + 6} H 832", c=c, w=6, o=.45)
        b.globe(780, y - 74, 50, c=c, w=6)
    b.gate(430, 222, 172, c=MINT, up=True)
    b.gate(430, 438, 226, c=LAV)
    b.gate(430, 654, 226, c=ROSE)
    b.tick(624, 148, 34)
    b.doc(566, 262, 108, 128, c=LAV, sw=6)
    b.line(586, 298, 48, h=10, o=.8)
    b.line(586, 320, 64, h=10, o=.8)
    b.tick(656, 378, 27)
    b.cross(624, 580, 36)
    return b


def privacy():
    """What a server keeps still belongs to the person it is about: they may see it, correct it, delete it."""
    b = Board("laws-privacy", "Three people, each still holding a line to their own card on a VPN server, to see it, correct it or delete it")
    b.server(64, 176, w=250, units=5, unit_h=74)
    for i, y in enumerate((190, 390, 590)):
        cy = (212, 384, 556)[i]
        b.path(f"M300 {cy} H 348", c=LAV, w=8)
        b.card(344, cy - 48, 150, 96, r=18, o=.95, sw=5)
        b.person(384, cy, .85)
        b.line(420, cy - 22, 54, h=12, o=.8)
        b.line(420, cy + 4, 40, h=12, o=.55)
        b.path(f"M500 {cy} C 580 {cy} 620 {y} 684 {y}", c=MINT, w=8, dash="2 19")
        mx, my = 592, (cy + y) / 2
        b.disc(mx, my, 40, c=MINT, w=6)
        [lambda: b.eye(mx, my, .74, c=MINT), lambda: b.pencil(mx, my, .56, c=MINT, angle=40), lambda: b.bin(mx, my, .8, c=MINT)][i]()
        b.disc(758, y, 72, c=LAV, w=7)
        b.person(758, y + 4, 1.5)
    return b


def no_logs():
    """The promise on one side, what the server writes on the other."""
    b = Board("laws-no-logs", "An app that says it keeps no logs, beside a server that prints a long one: the two are not the same")
    b.bubble(60, 130, 310, 226, c=MINT, tail="left")
    b.rows_sign(215, 240, 2.1, c=MINT, w=13)
    b.path("M150 312 L 280 172", c=MINT, w=15)
    b.app(56, 424, 150, glow=True)
    b.server(574, 128, w=252, units=2, unit_h=70)
    # the strip it prints
    b.add(f'<path d="M606 290 H 794 V 640 L 762 622 L 731 640 L 700 622 L 669 640 L 638 622 L 606 640 Z" fill="{PAPER}" stroke="{ROSE}" stroke-width="7" stroke-linejoin="round"/>')
    for i in range(5):
        y = 332 + i * 56
        b.path(f"M640 {y - 10} V {y} L 648 {y + 5}", c=ROSE, w=5)
        b.add(f'<circle cx="640" cy="{y}" r="16" fill="none" stroke="{ROSE}" stroke-width="5"/>')
        b.line(672, y - 7, (92, 74, 96, 66, 86)[i], h=14, c=ROSE, o=.8)
    b.equal(462, 300, 58, same=False)
    b.magnifier(500, 560, 62, w=13, angle=135)
    b.path("M572 540 L 598 520", c=MINT, w=8, dash="2 17")
    return b


def consumer():
    """The bill with its tax, the way back, and who the seller is."""
    b = Board("laws-consumer", "A receipt with its tax line marked and a way to give the purchase back, beside a card with the seller's name, address, mail and phone")
    b.receipt(70, 92, 330, 500)
    b.app(112, 134, 70)
    b.line(204, 146, 130, h=16, o=.8)
    b.line(204, 178, 90, h=14)
    for i, w in enumerate((130, 160, 110)):
        b.line(112, 246 + i * 42, w, h=14)
        b.line(312, 246 + i * 42, 52, h=14, o=.8)
    b.add(f'<rect x="98" y="374" width="276" height="74" rx="20" fill="{MINT}" fill-opacity=".16" stroke="{MINT}" stroke-width="5"/>')
    b.text(146, 427, "%", size=48, c=MINT)
    b.line(262, 402, 86, h=18, c=MINT, o=1)
    b.line(112, 490, 90, h=20, o=.9)
    b.line(280, 490, 84, h=20, o=.9)
    b.path("M500 674 A 58 58 0 1 0 442 724", c=MINT, w=12)
    b.add(f'<path d="M-24 -24 L 0 0 L -24 24" transform="translate(462 724)" fill="none" stroke="{MINT}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    b.card(484, 176, 350, 420, o=.9, sw=6)
    b.building(520, 222, 74, 96, cols=2, rows=3)
    b.line(620, 244, 168, h=20, o=.85)
    b.line(620, 280, 116, h=16)
    b.path("M516 354 H 802", c=LAV, w=4, o=.4)
    b.pin(546, 424, .92)
    b.mail(546, 480, .88)
    b.call(546, 552, .82)
    for i, w in enumerate((196, 160, 180)):
        b.line(604, 393 + i * 78, w, h=16, o=.75)
    return b


def encryption():
    """A lock is a thing that crosses a border, with its form."""
    b = Board("laws-encryption", "A parcel with a padlock crossing a border, its customs form ticked and stamped")
    b.path("M450 70 V 706", c=LAV, w=8, dash="26 22", o=.7)
    b.globe(692, 214, 92, c=LAV, w=6, o=.8)
    b.box(80, 430, 250, 214)
    b.padlock(205, 556, 2.0, c=D_MINT, hole=D_DEEP)
    b.arrow("M352 538 H 548", (566, 538), 0, size=20, w=10)
    b.box(594, 430, 250, 214)
    b.app(668, 490, 102)
    # the form
    b.doc(96, 84, 270, 300, c=LAV, sw=6, fold=.18)
    for i in range(3):
        b.tick(144, 160 + i * 62, 21)
        b.line(182, 152 + i * 62, (110, 138, 96)[i], h=16, o=.75)
    b.add(f'<g transform="rotate(-14 330 330)"><circle cx="330" cy="330" r="64" fill="{DEEP}" stroke="{MINT}" stroke-width="9"/></g>')
    b.padlock(330, 332, 1.24)
    return b


def names():
    """Before you use a name: is there one like it already?"""
    b = Board("laws-names", "A search in a register of brands finds a name too close to yours; another name, with nothing like it, is free")
    b.window(56, 86, 520, 460)
    for i in range(4):
        y = 196 + i * 84
        hit = i == 1
        c = ROSE if hit else LAV
        if hit:
            b.add(f'<rect x="80" y="{y - 36}" width="472" height="72" rx="20" fill="{ROSE}" fill-opacity=".14" stroke="{ROSE}" stroke-width="4"/>')
        b.other_app(100, y - 26, 52, c=c, kind="shield" if hit else ("note", "", "game", "note")[i], o=1 if hit else .7)
        b.line(176, y - 9, (170, 200, 150, 210)[i], h=18, c=c, o=.9 if hit else .5)
        b.disc(516, y, 19, c=c, w=4)
        b.text(516, y + 9, "R", size=24, c=c)
    b.magnifier(404, 282, 84, w=15, angle=48)
    b.app(626, 150, 96)
    b.line(742, 188, 104, h=20, c=ROSE, o=.9)
    b.cross(674, 290, 34)
    b.add(f'<g><rect x="566" y="508" width="118" height="118" rx="28" fill="{b.url("App")}"/></g>')
    b.star(625, 570, 42, c=D_WHITE)
    b.line(712, 536, 132, h=22, c=MINT, o=1)
    b.line(712, 578, 92, h=16, c=MINT, o=.6)
    b.tick(690, 632, 34)
    return b


def misuse():
    """A complaint goes to the address the world sees: your server's."""
    b = Board("laws-misuse", "A complaint arriving at a VPN server, behind which many people connect and one of them caused it")
    b.envelope(44, 156, 260, 178, c=ROSE, sign="!", tilt=-6)
    b.arrow("M300 292 C 340 330 350 350 386 372", (394, 380), 42, c=ROSE)
    b.server(404, 280, w=214, units=3, unit_h=66)
    for i, y in enumerate((130, 268, 406, 544)):
        for k, x in enumerate((742, 836)):
            bad = (i, k) == (2, 0)
            if k == 0:
                b.path(f"M{630} {390} L {x - 46} {y}", c=ROSE if bad else LAV, w=6, o=1 if bad else .4)
            b.person(x, y, 1.12, c=ROSE if bad else LAV, o=1 if bad else (.8 if k == 0 else .45))
    b.doc(96, 430, 214, 260, c=MINT, sw=6)
    b.shield(176, 516, .84, w=7)
    b.tick(176, 516, 34, disc=False)
    for i in range(2):
        b.line(130, 598 + i * 34, (146, 104)[i], h=14, c=MINT, o=.7)
    b.arrow("M326 580 C 380 580 420 560 450 540", (460, 533), -35)
    return b


def maker():
    """The company's name on the app makes it the maker: it has a day to report a hole, and it sees to the fix."""
    b = Board("laws-maker", "An app with a company's name on it, in a ring of stars, with a clock for the report and a hole in its shield that is mended")
    for i in range(12):
        a = math.radians(i * 30 - 90)
        b.star(316 + 246 * math.cos(a), 340 + 246 * math.sin(a), 27, c=MINT)
    b.app(226, 206, 180, glow=True)
    b.card(170, 412, 292, 92, r=26, c=LAV, o=1, sw=6)
    b.building(196, 432, 42, 54, cols=2, rows=2)
    b.line(262, 440, 168, h=18, o=.9)
    b.line(262, 470, 110, h=13)
    b.clock(730, 208, 106, c=LAV, w=9, part=1)
    b.pill(660, 334, "24 h", size=34, c=LAV, w=140)
    b.shield(652, 560, 1.32, c=ROSE)
    b.text(652, 586, "!", size=78, c=ROSE)
    b.arrow("M730 560 H 752", (768, 560), 0, dotted=False, w=9)
    b.shield(836, 560, 1.02, c=MINT)
    b.tick(836, 560, 40, disc=False)
    return b


def age():
    """Who may have it: a grown-up at once, a child with a parent's word."""
    b = Board("laws-age", "An app marked 16+, a grown-up who gets it, and a child who is asked for a parent first")
    b.app(354, 56, 192, glow=True)
    b.pill(456, 214, "16+", size=46, c=MINT, w=142, solid=True)
    b.arrow("M346 268 C 262 320 226 372 212 424", (207, 440), 108)
    b.disc(200, 556, 100, c=MINT, w=8)
    b.person(200, 562, 2.1, c=MINT)
    b.tick(278, 636, 36)
    b.arrow("M560 290 C 600 330 616 362 624 402", (628, 418), 78, c=LAV)
    b.disc(640, 528, 92, c=LAV, w=8)
    b.person(640, 534, 1.9)
    b.bubble(700, 366, 116, 92, c=MINT, tail="left")
    b.tick(758, 412, 28, disc=False)
    b.arrow("M716 604 L 736 624", (748, 636), 45, c=LAV, dotted=False)
    b.disc(806, 676, 62, c=LAV, w=7)
    b.person(806, 680, 1.15)
    return b


ALL = (countries, privacy, no_logs, consumer, maker, encryption, names, age, misuse)
