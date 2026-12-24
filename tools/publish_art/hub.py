"""The boards of the hub page: what every store asks, and in which order the work goes."""
from .shapes import *


def company():
    """A person at the store's counter is turned away; a company with its nine-digit number is let in."""
    b = Board("hub-company", "A store turns away an app that comes from a person, and takes the same app from a company with its nine-digit number")
    b.shop(584, 220, 270, 350)
    b.app(627, 372, 86)
    # a person
    b.disc(150, 210, 84, c=LAV, w=7)
    b.person(150, 214, 1.75)
    b.app(256, 172, 76)
    b.path("M352 210 H 432", c=ROSE, w=8, dash="2 19")
    b.cross(480, 210, 36)
    # a company
    b.building(66, 398, 176, 236)
    b.app(256, 474, 76)
    b.arrow("M352 512 C 430 512 470 480 548 452", (562, 446), -20)
    b.tick(448, 494, 34)
    b.pill(66, 664, "12-345-6789", size=34, c=MINT, w=296)
    return b


def papers():
    """The policy, the store's form and the app say the same, row by row."""
    b = Board("hub-papers", "A privacy policy, a store's form and the app's own screen, each with the same three rows, joined as equal")
    rows = (334, 440, 546)
    b.doc(46, 130, 238, 530, c=LAV, sw=6)
    b.shield(120, 214, .8, c=LAV, w=6)
    b.card(330, 130, 240, 530, o=.9, sw=6)
    b.line(362, 178, 120, h=18, o=.8)
    b.line(362, 214, 174, o=.4)
    sx, sy, sw, sh = b.phone(618, 110, 240, 570)
    b.app(sx + sw / 2 - 36, sy + 56, 72)
    for i, y in enumerate(rows):
        for x in (100, 384):
            sign(b, i, x, y, LAV)
            b.line(x + 42, y - 8, 96, h=16, o=.75)
        sign(b, i, sx + 50, y, D_LAV)
        b.add(f'<rect x="{sx + 92:.0f}" y="{y - 8}" width="86" height="16" rx="8" fill="{D_LAV}" opacity=".8"/>')
        b.path(f"M250 {y} H 338 M534 {y} H 628", c=MINT, w=8)
        for x in (307, 594):
            b.equal(x, y, 25)
    b.path("M58 706 H 846", c=MINT, w=7, o=.5)
    b.tick(450, 706, 34)
    return b


def builder_work():
    """BUILDER's part: a design in the browser that becomes the app on every device."""
    b = Board("builder-work", "A design in a browser, with a name, colours and an icon, that becomes the app on a phone, a TV, a PC and a router")
    b.window(190, 46, 520, 300)
    b.app(236, 140, 156, glow=True)
    b.line(430, 150, 210, h=22, o=.85)
    b.line(430, 190, 130, h=15)
    for i, c in enumerate((VIOLET, D_LAV, D_TEAL, D_ROSE)):
        b.add(f'<circle cx="{446 + i * 52}" cy="254" r="19" fill="{c}"/>')
    b.add(f'<circle cx="550" cy="254" r="28" fill="none" stroke="{MINT}" stroke-width="6"/>')
    for x, end in ((290, 116), (400, 330), (500, 572), (610, 790)):
        b.arrow(f"M{x} 372 C {x} 420 {end} 400 {end} 446", (end, 464), 90)
    b.phone(52, 492, 128, 216)
    b.app(86, 548, 60)
    b.tv(222, 506, 220, 136)
    b.app(302, 544, 60)
    x, y, w, h = b.laptop(490, 510, 168)
    b.app(x + w / 2 - 25, y + h / 2 - 25, 50)
    b.router(708, 588, 164)
    b.app(766, 636, 48)
    return b


def your_work():
    """The customer's part, with us beside them: somebody at their forms, and somebody with a headset who answers."""
    b = Board("your-work", "A person with a pile of forms to fill in, and beside them a helper with a headset who answers their question")
    # their papers, one filled in and signed
    b.doc(222, 300, 220, 290, c=LAV, sw=6, fold=.18, tilt=9)
    b.doc(140, 330, 236, 310, c=LAV, sw=7, fold=.18)
    for i, w in enumerate((130, 164, 110)):
        b.line(172, 408 + i * 44, w, h=14)
    b.path("M176 578 C 196 540 206 606 226 570 S 262 584 292 562", c=MINT, w=8)
    b.pencil(330, 520, 2.1, c=MINT, angle=32)
    b.person(150, 196, 3.1, c=LAV)
    b.bubble(262, 70, 128, 96, c=LAV)
    b.text(326, 139, "?", size=66, c=LAV)
    # the helper
    b.person(690, 372, 4.3, c=MINT)
    b.path("M606 316 A 86 86 0 0 1 774 316", c=D_LAV, w=13)
    for x in (604, 776):
        b.add(f'<rect x="{x - 17}" y="296" width="34" height="62" rx="16" fill="{VIOLET}"/>')
    b.path("M776 356 C 776 396 748 408 722 408", c=D_LAV, w=9)
    b.add(f'<circle cx="716" cy="408" r="11" fill="{D_LAV}"/>')
    b.bubble(470, 96, 200, 120, c=MINT, tail="right")
    b.tick(570, 156, 40, disc=False)
    b.arrow("M422 620 H 566", (590, 620), 0)
    b.shop(616, 548, 176, 160)
    return b


def templates_use():
    """Copy a text, fill in its brackets, and send it on."""
    b = Board("templates-use", "A sheet with brackets to fill in, a pen, and the finished sheet on its way to a store")
    b.doc(50, 120, 330, 420, c=LAV, sw=7, fold=.18)
    for i, y in enumerate((226, 286, 346, 406, 466)):
        if i in (1, 3):
            c = ROSE if i == 3 else MINT
            b.path(f"M106 {y - 18} H 94 V {y + 18} H 106 M300 {y - 18} H 312 V {y + 18} H 300", c=c, w=7)
            if i == 1:
                b.line(122, y - 8, 160, h=16, c=MINT, o=.9)
        else:
            b.line(94, y - 8, (190, 0, 226, 0, 160)[i], h=16)
    b.pencil(352, 400, 2.4, c=MINT, angle=32)
    b.arrow("M440 300 H 540", (566, 300), 0)
    b.doc(604, 96, 240, 308, c=MINT, sw=7, fold=.18)
    for i, y in enumerate((178, 222, 266, 310)):
        b.line(640, y - 7, (130, 168, 150, 110)[i], h=14)
    b.tick(832, 392, 34)
    b.arrow("M724 430 V 490", (724, 512), 90)
    b.shop(606, 536, 236, 190)
    return b


def templates_made():
    """A company's details go in once; a policy and terms come out, each on a page, and the app and a store lead there."""
    b = Board("templates-made", "A form with a company's details, out of which come a privacy policy and terms, each on a page, to which the app and a store lead")
    b.card(44, 152, 300, 470, r=28, c=LAV, o=.9, sw=6)
    for i in range(5):
        y = 214 + i * 86
        if i == 0:
            b.building(80, y - 25, 40, 50, cols=2, rows=2)
        elif i == 1:
            b.pin(100, y + 27, .8)
        elif i == 2:
            b.mail(100, y, .8)
        elif i == 3:
            b.globe(100, y, 25, w=5)
        else:
            b.coin(100, y, 27, "$", c=LAV)
        b.line(148, y - 9, (156, 128, 148, 104, 72)[i], h=18, c=MINT, o=.9)
    b.arrow("M362 372 C 440 372 430 172 500 172", (520, 172), 0)
    b.arrow("M362 402 C 440 402 430 440 500 440", (520, 440), 0)
    for i, y in enumerate((62, 322)):
        b.window(552, y, 304, 226, bar=48, address=False)
        b.add(f'<rect x="668" y="{y + 13}" width="164" height="22" rx="11" fill="{MINT}" opacity=".3"/>')
        if i == 0:
            b.shield(612, y + 128, .95)
            b.path(f"M598 {y + 128} l 11 11 l 20 -23", c=MINT, w=8)
        else:
            b.doc(582, y + 80, 64, 92, c=MINT, sw=6)
            b.path(f"M596 {y + 150} c 8 -20 14 -20 14 -6 c 0 12 10 -8 22 0", c=MINT, w=5)
        for k in range(3):
            b.line(674, y + 88 + k * 34, (146, 112, 130)[k], h=15, o=.7)
    b.arrow("M640 612 V 584", (640, 568), -90, size=13)
    b.arrow("M776 612 V 584", (776, 568), -90, size=13)
    b.app(592, 632, 96)
    b.shop(724, 628, 106, 104)
    return b


def sign(b, i, x, y, c):
    """What a VPN's servers may keep: an address, a time, an amount."""
    if i == 0:
        b.pin(x, y + 27, .74, c=c)
    elif i == 1:
        b.path(f"M{x} {y - 13} V {y} L {x + 10} {y + 7}", c=c, w=6)
        b.add(f'<circle cx="{x}" cy="{y}" r="24" fill="none" stroke="{c}" stroke-width="6"/>')
    else:
        b.path(f"M{x - 20} {y + 20} V {y + 4} M{x} {y + 20} V {y - 8} M{x + 20} {y + 20} V {y - 20}", c=c, w=11)


def own_brand():
    """A shelf of apps that all look alike, and yours."""
    b = Board("hub-own-brand", "Rows of VPN apps that look alike, two of them turned away as copies, and one with a look of its own")
    size, gap = 132, 34
    x0, y0 = (900 - 5 * size - 4 * gap) / 2, 120
    for r in range(3):
        for c in range(5):
            x, y = x0 + c * (size + gap), y0 + r * (size + gap + 14)
            if (r, c) == (1, 2):
                continue
            copy = (r, c) in ((0, 1), (2, 3))
            b.other_app(x, y, size, c=ROSE if copy else LAV, kind="shield", o=1 if copy else .42)
            if copy:
                b.cross(x + size - 8, y + size - 8, 28)
    x, y = x0 + 2 * (size + gap), y0 + size + gap + 14
    b.app(x - 32, y - 32, size + 64, glow=True)
    b.tick(x + size + 16, y + size + 16, 36)
    return b


def reviewer():
    """The notes carry a key; with it the reviewer's phone connects to a server that answers."""
    b = Board("hub-reviewer", "Review notes with a key and three steps, with which a reviewer's phone connects to a working server")
    b.doc(56, 92, 372, 410, c=LAV, sw=6, fold=.15)
    b.key(236, 196, .95, angle=0)
    for i in range(3):
        y = 296 + i * 64
        b.disc(116, y, 22, c=MINT, w=5)
        b.text(116, y + 10, str(i + 1), size=28, c=MINT)
        b.line(156, y - 8, (212, 168, 194)[i], h=16, o=.7)
    b.phone_app(590, 70, 236, 440)
    b.arrow("M446 268 H 552", (566, 268), 0)
    b.server(598, 610, w=220, units=2, unit_h=56)
    b.arrow("M708 530 V 580", (708, 592), 90)
    b.disc(150, 628, 84, c=LAV, w=7)
    b.person(142, 628, 1.6)
    b.magnifier(214, 670, 30, w=9, reach=.95)
    b.path("M262 610 C 400 600 470 560 556 470", c=LAV, w=7, dash="2 18", o=.8)
    return b


def laws_board():
    """The world, and three kinds of rule in it."""
    b = Board("hub-laws", "A globe with three places marked: one open, one that wants a paper, one closed, and a law book in front")
    b.add(f'<circle cx="404" cy="384" r="268" fill="{b.url("Card")}"/>')
    b.globe(404, 384, 268, c=LAV, w=6, o=.75)
    for x, y, c, what in ((286, 286, MINT, "tick"), (470, 226, LAV, "doc"), (360, 520, ROSE, "cross")):
        b.add(f'<path d="M{x} {y + 66} C {x - 26} {y + 24} {x - 48} {y + 8} {x - 48} {y - 22} A 48 48 0 0 1 {x + 48} {y - 22} C {x + 48} {y + 8} {x + 26} {y + 24} {x} {y + 66} Z" fill="{DEEP}" stroke="{c}" stroke-width="7" stroke-linejoin="round"/>')
        if what == "tick":
            b.tick(x, y - 20, 32, disc=False)
        elif what == "cross":
            b.cross(x, y - 20, 34, disc=False)
        else:
            b.rows_sign(x, y - 20, .9, c=c)
    b.add(f'<g transform="rotate(8 700 540)"><rect x="586" y="396" width="222" height="286" rx="20" fill="{PAPER}" stroke="{LAV}" stroke-width="8"/><path d="M626 396 V 682" stroke="{LAV}" stroke-width="8"/>'
          f'<text x="718" y="592" text-anchor="middle" font-family="{SANS}" font-size="150" font-weight="700" fill="{MINT}">§</text></g>')
    return b


def weeks():
    """Eight weeks: few days of work, many of waiting, and the app at the end."""
    b = Board("hub-weeks", "A calendar of eight weeks: a few days of work, many days of waiting, and the app at the end")
    b.card(70, 118, 760, 520, o=.9, sw=6)
    b.add(f'<path d="M70 196 V 146 A 28 28 0 0 1 98 118 H 802 A 28 28 0 0 1 830 146 V 196 Z" fill="{LAV}" fill-opacity=".3"/>')
    b.path("M220 100 V 138 M450 100 V 138 M680 100 V 138", c=LAV, w=11)
    work = {(0, 0), (0, 1), (0, 2), (2, 0), (2, 1), (4, 1), (4, 2), (4, 3), (5, 0), (6, 2)}
    for week in range(8):
        for day in range(5):
            x, y = 104 + week * 88, 224 + day * 79
            if (week, day) == (7, 4):
                continue
            if (week, day) in work:
                b.add(f'<rect x="{x}" y="{y}" width="70" height="61" rx="14" fill="{MINT}"/>')
            else:
                b.add(f'<rect x="{x + 2}" y="{y + 2}" width="66" height="57" rx="13" fill="none" stroke="{LAV}" stroke-opacity=".5" stroke-width="4" stroke-dasharray="8 9"/>')
    b.app(700, 508, 124, glow=True)
    b.hourglass(108, 626, 1.05)
    return b


ALL = (company, papers, own_brand, reviewer, laws_board, weeks, builder_work, your_work, templates_made, templates_use)
