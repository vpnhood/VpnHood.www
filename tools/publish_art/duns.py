"""The boards of the page on the company's D-U-N-S number. The number on them is made up."""
from .shapes import *

NUMBER = "12-345-6789"


def who():
    """One number, and everyone who asks for it: four stores and Android."""
    b = Board("duns-who", "One nine-digit number with lines to four stores and an Android phone")
    for x, y, d in ((560, 74, "M330 330 C 420 300 450 170 536 156"), (724, 74, None), (560, 300, "M330 384 H 536"), (724, 300, None)):
        if d:
            b.path(d, c=MINT, w=8, dash="2 19")
        b.shop(x, y, 136, 158)
    b.path("M330 440 C 420 470 450 600 590 624", c=MINT, w=8, dash="2 19")
    sx, sy, sw, sh = b.phone(632, 506, 130, 232)
    b.android(sx + sw / 2 - 34, sy + sh / 2 - 34, 68, c=D_MINT)
    b.card(44, 196, 300, 376, r=32, o=.95, sw=6)
    b.building(116, 246, 156, 186)
    b.pill(66, 478, NUMBER, size=30, c=MINT, w=256)
    return b


def get():
    """The register's paper goes in, a card with the number comes out, and it costs nothing."""
    b = Board("duns-get", "A company's registration paper, sent off, comes back as a card with a nine-digit number, for free")
    b.doc(54, 96, 258, 320, c=LAV, sw=6)
    b.building(92, 144, 88, 108, cols=2, rows=3)
    b.line(200, 176, 62, h=14, o=.8)
    b.line(200, 206, 46, h=14)
    for i, w in enumerate((172, 140, 158)):
        b.line(92, 290 + i * 34, w, h=14)
    b.arrow("M336 256 H 496", (512, 256), 0, size=20, w=10)
    b.card(536, 130, 318, 252, r=30, c=MINT, o=1, sw=6)
    b.building(572, 170, 70, 88, cols=2, rows=3)
    b.line(668, 186, 140, h=18, c=MINT, o=.9)
    b.line(668, 222, 96, h=14, c=MINT, o=.55)
    b.pill(566, 300, NUMBER, size=29, c=MINT, w=258)
    b.tick(846, 136, 36)
    b.coin(214, 604, 92, "$0")
    b.calendar(392, 528, 150, 154, "30")
    b.coin(700, 604, 78, "$", c=ROSE)
    b.cross(766, 666, 34)
    return b


def record():
    """What the store reads: two lines are empty, and the answer is no."""
    b = Board("duns-record", "A company's record with five lines: the name, the mail and the principal are ticked, the industry and the website are empty and marked in red")
    b.card(48, 56, 500, 668, r=32, o=.95, sw=6)
    b.building(92, 98, 84, 108, cols=2, rows=3)
    b.pill(208, 112, NUMBER, size=30, c=MINT, w=262)
    b.line(210, 182, 180, h=14)
    b.path("M88 246 H 508", c=LAV, w=4, o=.4)
    for i in range(5):
        y = 308 + i * 84
        empty = i in (1, 2)
        c = ROSE if empty else LAV
        if i == 0:
            b.pin(120, y + 26, .78)
        elif i == 1:
            b.gear(120, y, 23, c=c)
        elif i == 2:
            b.globe(120, y, 25, c=c, w=5)
        elif i == 3:
            b.mail(120, y, .92)
        else:
            b.person(120, y, 1)
        if empty:
            b.add(f'<rect x="170" y="{y - 24}" width="258" height="48" rx="14" fill="none" stroke="{ROSE}" stroke-width="5" stroke-dasharray="12 14"/>')
            b.cross(488, y, 26)
        else:
            b.line(172, y - 9, (228, 0, 0, 200, 172)[i], h=18, o=.8)
            b.tick(488, y, 26)
    for y in (392, 476):
        b.path(f"M654 330 C 610 {y - 30} 590 {y} 542 {y}", c=ROSE, w=7, dash="2 18")
    b.disc(730, 290, 82, c=LAV, w=7)
    b.eye(730, 290, 1.5)
    b.bag(662, 486, 140, 150)
    b.cross(792, 636, 42)
    return b


def fix():
    """Two empty lines, filled in: one once the principal has proved who they are, one by a form."""
    b = Board("duns-fix", "The empty lines of a company's record are filled in, one by its principal and one through a form")
    sx, sy, sw, sh = b.phone(64, 52, 196, 372)
    b.add(f'<circle cx="{sx + sw / 2:.0f}" cy="{sy + 128:.0f}" r="58" fill="none" stroke="{D_MINT}" stroke-width="7" stroke-dasharray="22 14"/>')
    b.person(sx + sw / 2, sy + 130, 1.35, c=D_LAV)
    b.add(f'<rect x="{sx + 28:.0f}" y="{sy + 236:.0f}" width="{sw - 56:.0f}" height="40" rx="20" fill="{D_TEAL}"/>')
    b.doc(214, 262, 118, 142, c=LAV, sw=5)
    b.line(236, 312, 62, h=11, o=.8)
    b.line(236, 338, 72, h=11)
    b.tick(330, 404, 28)
    b.window(44, 500, 316, 216, bar=46)
    b.link(98, 602, 1.1, c=MINT)
    b.add(f'<rect x="140" y="580" width="186" height="44" rx="12" fill="{MINT}" fill-opacity=".14" stroke="{MINT}" stroke-width="4"/>')
    b.line(158, 595, 118, h=14, c=MINT, o=.9)
    b.add(f'<rect x="222" y="652" width="104" height="36" rx="18" fill="{TEAL}"/>')
    b.card(486, 92, 366, 570, r=32, o=.95, sw=6)
    b.building(520, 130, 74, 94, cols=2, rows=3)
    b.pill(616, 150, NUMBER, size=24, c=MINT, w=208)
    b.path("M520 266 H 818", c=LAV, w=4, o=.4)
    for i, y in enumerate((334, 456)):
        b.add(f'<rect x="510" y="{y - 40}" width="318" height="80" rx="20" fill="{MINT}" fill-opacity=".13" stroke="{MINT}" stroke-width="5"/>')
        if i == 0:
            b.gear(554, y, 23, c=MINT)
        else:
            b.globe(554, y, 25, c=MINT, w=5)
        b.line(600, y - 9, (150, 172)[i], h=18, c=MINT, o=1)
    b.person(554, 566, 1)
    b.line(600, 557, 140, h=18, o=.8)
    b.arrow("M356 318 C 410 318 430 334 478 334", (494, 334), 0)
    b.arrow("M378 602 C 440 602 420 456 478 456", (494, 456), 0)
    b.pencil(800, 316, .92, c=LAV, angle=32)
    b.tick(846, 656, 40)
    return b


ALL = (who, get, record, fix)
