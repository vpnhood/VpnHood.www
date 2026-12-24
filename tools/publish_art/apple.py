"""The boards of the App Store's two pages and of Apple TV's."""
from .shapes import *


def rule():
    """Guideline 5.4 as a tablet with its five points."""
    b = Board("apple-rule", "A tablet headed 5.4 with five signs, each ticked: a company, the system's own VPN, a notice before the first use, no data passed on, a licence")
    b.add(f'<rect x="96" y="60" width="708" height="660" rx="64" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="5"/>')
    b.card(130, 94, 640, 592, r=40, o=.9, sw=5)
    b.text(450, 232, "5.4", size=138, c=MINT)
    b.path("M190 274 H 710", c=LAV, w=5, o=.45)
    for i in range(5):
        cx, cy = ((238, 366), (450, 366), (662, 366), (344, 560), (556, 560))[i]
        b.disc(cx, cy, 72, c=LAV, w=6)
        if i == 0:
            b.building(cx - 26, cy - 34, 52, 72, cols=2, rows=3)
        elif i == 1:
            b.tunnel(cx - 46, cy - 18, 92, 36)
            b.padlock(cx - 22, cy - 1, .52, c=D_MINT, hole=D_DEEP)
        elif i == 2:
            b.phone(cx - 25, cy - 46, 50, 92)
            b.add(f'<rect x="{cx - 14}" y="{cy - 14}" width="28" height="6" rx="3" fill="{D_LAV}"/><rect x="{cx - 14}" y="{cy}" width="20" height="6" rx="3" fill="{D_LAV}"/><rect x="{cx - 14}" y="{cy + 18}" width="28" height="10" rx="5" fill="{D_MINT}"/>')
        elif i == 3:
            b.person(cx - 22, cy + 2, .9)
            b.path(f"M{cx + 10} {cy} H {cx + 40}", c=ROSE, w=8)
            b.path(f"M{cx + 14} {cy - 16} L {cx + 36} {cy + 16}", c=ROSE, w=8)
        else:
            b.doc(cx - 26, cy - 36, 52, 70, c=LAV, sw=5, fold=.28)
            b.line(cx - 14, cy - 4, 26, h=6, o=.9)
            b.line(cx - 14, cy + 10, 18, h=6, o=.9)
        b.tick(cx + 54, cy + 50, 25)
    return b


def company():
    """What Apple checks: the company, its number, its website, and who signs."""
    b = Board("apple-company", "A company building, its nine-digit number, its website and a signature, with a coin of 99 dollars a year")
    b.building(80, 176, 232, 342)
    b.pill(52, 560, "12-345-6789", size=34, c=MINT, w=290)
    b.window(410, 100, 420, 262)
    b.building(446, 200, 74, 112, cols=2, rows=3)
    b.line(552, 214, 220, h=20, o=.85)
    b.line(552, 252, 160, h=14)
    b.line(552, 284, 190, h=14)
    b.tick(820, 350, 34)
    b.doc(430, 430, 262, 270, c=LAV, sw=6)
    for i in range(3):
        b.line(466, 500 + i * 32, (170, 190, 120)[i], h=12, o=.55)
    b.path("M466 646 C 486 606 500 606 502 636 C 504 660 526 610 540 622 C 552 634 556 644 590 628", c=MINT, w=8)
    b.pencil(646, 594, 1.25, c=MINT, angle=35)
    b.coin(786, 600, 78, "$99")
    return b


def builder():
    """The service hands the app to you; you, not the service, take it to the store."""
    b = Board("apple-builder", "A workshop hands an app to a company, which takes it to the store; the workshop's own way to the store is crossed out")
    # the workshop
    b.add(f'<path d="M70 300 V 170 L 130 214 V 170 L 190 214 V 170 L 250 214 V 300 Z" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="4" stroke-linejoin="round"/>',
          f'<rect x="70" y="236" width="180" height="96" rx="10" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="4"/>',
          f'<rect x="204" y="96" width="26" height="100" rx="6" fill="{VIOLET}"/>')
    b.gear(160, 284, 25, c=D_MINT)
    b.shop(624, 112, 208, 234)
    b.path("M282 254 H 596", c=ROSE, w=9, dash="2 22")
    b.cross(440, 254, 42)
    # to you, and from you to the store
    b.arrow("M160 356 C 160 420 190 470 250 510", (264, 520), 38, size=20, w=10)
    b.app(92, 420, 82)
    b.building(330, 438, 190, 252)
    b.arrow("M546 560 C 660 550 728 480 728 380", (728, 364), -90, size=20, w=10)
    b.app(588, 566, 112, glow=True)
    b.tick(690, 462, 38)
    return b


def connect():
    """A Mac sends the file up; the same build lands on your own phone first."""
    b = Board("apple-connect", "A Mac sending an .ipa file up to the store's console, and the build on a phone to be tried first")
    b.window(238, 64, 584, 320)
    b.app(276, 154, 92)
    b.line(396, 170, 190, h=20, o=.85)
    b.line(396, 210, 130, h=14)
    for i in range(3):
        b.line(276, 282 + i * 30, (240, 280, 190)[i], h=12, o=.5)
    b.tick(748, 200, 34)
    b.tick(748, 300, 24)
    b.line(620, 292, 84, h=16, o=.6)
    x, y, w, h = b.laptop(80, 480, 330)
    b.file(x + w / 2 - 50, y + 26, 100, ".ipa", c=MINT)
    b.arrow("M246 462 V 408", (246, 398), -90, size=20, w=10)
    b.phone_app(620, 440, 156, 286)
    b.path("M688 408 L 698 420 L 708 408", c=MINT, w=8)
    b.add(f'<path d="M498 560 L 582 520 L 560 606 L 536 580 Z" fill="{MINT}" stroke="{MINT}" stroke-width="7" stroke-linejoin="round"/><path d="M536 580 L 582 520" stroke="{DEEP}" stroke-width="6"/>')
    b.path("M446 620 C 470 610 486 596 494 584", c=MINT, w=7, dash="2 15")
    return b


def forms():
    """Four forms: what is kept, for whom the app is, encryption, who you are."""
    b = Board("apple-forms", "Four forms: data kept about a person, an age of 16 and over, encryption, and a company's address")
    for i in range(4):
        x, y = 62 + (i % 2) * 402, 66 + (i // 2) * 334
        b.card(x, y, 374, 306, r=34, o=.95, sw=6)
        cx, cy = x + 187, y + 122
        if i == 0:
            b.person(cx, cy, 2.0)
            b.eye(cx + 82, cy - 40, .9, c=MINT)
        elif i == 1:
            b.text(cx, cy + 36, "16+", size=104, c=MINT)
        elif i == 2:
            b.padlock(cx, cy + 6, 2.3)
        else:
            b.building(cx - 80, cy - 62, 84, 122, cols=2, rows=3)
            b.pin(cx + 60, cy + 56, 1.7, c=MINT)
        b.line(x + 46, y + 236, 166, h=16, o=.75)
        b.line(x + 46, y + 264, 110, h=12, o=.45)
        b.tick(x + 314, y + 252, 28)
    return b


def share():
    """Apple's part of a subscription: 30 percent in the first year, 15 after it."""
    b = Board("apple-share", "Two rings: Apple keeps 30 percent of a subscription in its first year and 15 percent after it")
    for cx, part, s in ((236, .30, "30%"), (664, .15, "15%")):
        b.donut(cx, 280, 150, part, w=48)
        b.text(cx, 280 + 28, s, size=78, c=LAV)
    b.arrow("M414 280 H 466", (486, 280), 0, size=18, w=10)
    b.path("M236 456 V 500 M664 456 V 500", c=LAV, w=7, dash="2 18", o=.8)
    b.calendar(160, 544, 152, 142, "1", size=72)
    b.calendar(588, 544, 152, 142, "2", size=72)
    return b


def hours():
    """Ten reviews: five are done within a day, nine within two."""
    b = Board("apple-hours", "Ten apps in review: five of them done after 24 hours, nine after 48 hours")
    for row, (label, done) in enumerate((("24 h", 5), ("48 h", 9))):
        y = 96 + row * 312
        b.clock(120, y + 116, 66, part=.5 if row == 0 else 1, c=MINT, w=9)
        b.text(120, y + 244, label, size=46, c=MINT)
        for i in range(10):
            x, yy = 252 + (i % 5) * 120, y + (i // 5) * 124
            if i < done:
                b.app(x, yy, 98)
            else:
                b.add(f'<rect x="{x + 3}" y="{yy + 3}" width="92" height="92" rx="23" fill="none" stroke="{LAV}" stroke-opacity=".6" stroke-width="5" stroke-dasharray="10 11"/>')
    return b


# ---- rejected ----------------------------------------------------------------------------------------------------------

def questions():
    """Three questions, and three answers that are there before they are asked."""
    b = Board("rejected-questions", "Three question marks from App Review, each met by an answer that is in the notes already: what is kept, what for, and that nobody else gets it")
    b.doc(376, 62, 470, 650, c=MINT, sw=7, fold=.14)
    b.app(420, 106, 84)
    b.line(528, 122, 170, h=20, o=.8)
    b.line(528, 158, 112, h=14)
    for i in range(3):
        y = 292 + i * 148
        b.disc(132, y, 60, c=ROSE, w=8)
        b.text(132, y + 27, "?", size=78, c=ROSE)
        b.arrow(f"M214 {y} H 330", (348, y), 0, c=MINT)
        b.card(416, y - 56, 390, 112, r=24, c=LAV, o=.7, sw=5)
        if i == 0:
            b.server(442, y - 34, w=86, units=2, unit_h=28)
        elif i == 1:
            b.gear(484, y, 28)
        else:
            b.person(470, y + 2, .95)
            b.path(f"M504 {y} H 530 M508 {y - 15} L 526 {y + 15}", c=ROSE, w=7)
        b.line(562, y - 20, (150, 126, 158)[i], h=16, o=.75)
        b.line(562, y + 8, (104, 140, 96)[i], h=12, o=.45)
        b.tick(766, y, 26)
    return b


def reply():
    """Read the message, put it right, answer; a new build only where the app itself is at fault."""
    b = Board("rejected-reply", "A message from App Review, the text it names put right, and the answer sent back")
    b.bubble(56, 90, 330, 200, c=ROSE, tail="left")
    b.text(120, 206, "?", size=92, c=ROSE)
    for i in range(3):
        b.line(172, 144 + i * 38, (166, 130, 150)[i], h=15, c=ROSE, o=.75)
    b.card(286, 336, 330, 230, r=28, o=.95, sw=6)
    b.line(326, 384, 210, h=17, o=.7)
    b.line(326, 424, 150, h=17, c=ROSE, o=.9)
    b.path("M322 432 H 480", c=ROSE, w=5)
    b.line(326, 466, 236, h=17, c=MINT, o=1)
    b.line(326, 506, 180, h=17, o=.7)
    b.pencil(598, 452, 1.7, c=MINT, angle=36)
    b.bubble(514, 90, 330, 200, c=MINT, tail="right")
    b.tick(586, 190, 42, disc=False)
    for i in range(3):
        b.line(650, 144 + i * 38, (150, 118, 136)[i], h=15, c=MINT, o=.75)
    b.arrow("M150 346 C 160 410 190 440 250 446", (264, 447), 4, c=LAV)
    b.arrow("M648 400 C 690 380 710 360 720 344", (726, 332), -62, c=LAV)
    b.app(396, 612, 108, glow=True)
    b.path("M232 666 H 376 M524 666 H 668", c=MINT, w=8, dash="2 20")
    return b


def reasons():
    """The message names a number; the number leads to the rule, and the rule to what is put right."""
    b = Board("rejected-reasons", "A message from App Review with a rule's number in it, the same number found in Apple's guidelines, and the app put right")
    b.bubble(40, 74, 340, 244, c=ROSE, tail="left")
    b.cross(102, 136, 32)
    b.line(154, 118, 178, h=17, c=ROSE, o=.85)
    b.line(154, 150, 122, h=13, c=ROSE, o=.55)
    b.pill(86, 208, "4.3", size=48, c=ROSE, font=SANS, w=248, solid=True)
    # the guidelines, open at that number
    b.doc(492, 48, 366, 566, c=LAV, sw=6, fold=.15)
    b.line(532, 100, 180, h=22, o=.9)
    for i, (rule, w) in enumerate((("2.1", 150), ("3.1.1", 118), ("4.3", 150), ("5.1.1", 132), ("5.4", 110))):
        y, hit = 192 + i * 86, i == 2
        if hit:
            b.add(f'<rect x="514" y="{y - 38}" width="322" height="76" rx="20" fill="{MINT}" fill-opacity=".16" stroke="{MINT}" stroke-width="5"/>')
        b.text(536, y + 13, rule, size=38, c=MINT if hit else LAV, anchor="start")
        b.line(658, y - 8, w, h=16, c=MINT if hit else LAV, o=.95 if hit else .5)
    b.arrow("M400 250 C 440 256 440 330 462 358", (478, 364), 24, c=ROSE, w=9)
    b.arrow("M470 560 C 440 584 410 592 376 594", (358, 594), 180, w=9)
    b.app(170, 512, 160, glow=True)
    b.tick(330, 664, 40)
    return b


def silent():
    """The three fields that hold a version back and say nothing."""
    b = Board("rejected-silent", "A store's console with three fields that are empty and say nothing: the price, the privacy answers' publish button, the category")
    b.window(70, 70, 760, 620)
    b.add(f'<rect x="110" y="158" width="680" height="84" rx="22" fill="{ROSE}" fill-opacity=".16" stroke="{ROSE}" stroke-width="5"/>')
    b.text(158, 218, "!", size=54, c=ROSE)
    b.line(196, 182, 330, h=16, c=ROSE, o=.9)
    b.line(196, 208, 210, h=12, c=ROSE, o=.55)
    for i in range(3):
        y = 312 + i * 128
        if i == 0:
            b.coin(154, y, 36, "$", c=LAV)
        elif i == 1:
            b.shield(154, y, .74, c=LAV, w=7)
        else:
            for k in range(4):
                b.add(f'<rect x="{126 + (k % 2) * 32}" y="{y - 28 + (k // 2) * 32}" width="24" height="24" rx="7" fill="{LAV}"/>')
        b.line(224, y - 24, (130, 170, 150)[i], h=15, o=.75)
        b.add(f'<rect x="224" y="{y + 4}" width="376" height="42" rx="14" fill="none" stroke="{ROSE}" stroke-width="5" stroke-dasharray="12 12"/>')
        b.disc(716, y + 6, 32, c=ROSE, w=6)
        b.text(716, y + 24, str(i + 1), size=42, c=ROSE)
    return b


# ---- Apple TV ----------------------------------------------------------------------------------------------------------

def tv_record():
    """One record, two versions, two verdicts."""
    b = Board("tv-record", "One app record with two versions under it, an iPhone's that has passed and an Apple TV's still in review")
    b.card(250, 60, 400, 190, r=30, c=MINT, o=1, sw=6)
    b.app(284, 96, 116, glow=True)
    b.line(430, 122, 170, h=20, o=.85)
    b.line(430, 162, 120, h=14)
    b.path("M450 250 V 312 M206 382 V 340 A 28 28 0 0 1 234 312 H 632 A 28 28 0 0 1 660 340 V 382", c=LAV, w=8)
    b.phone_app(130, 390, 152, 276)
    b.tv(490, 404, 340, 196)
    b.app(626, 440, 66)
    b.add(f'<rect x="596" y="528" width="126" height="16" rx="8" fill="{D_LAV}" opacity=".5"/>')
    b.tick(300, 650, 44)
    b.magnifier(800, 616, 44, w=12)
    return b


def tv_remote():
    """No keyboard: the phone does the typing."""
    b = Board("tv-remote", "A remote in front of a TV, a keyboard crossed out, and a phone that sends the key to the TV")
    x, y, w, h = b.tv(60, 60, 520, 306)
    b.app(x + 40, y + 60, 96)
    b.add(f'<rect x="{x + 170:.0f}" y="{y + 74:.0f}" width="250" height="22" rx="11" fill="{D_LAV}" opacity=".7"/><rect x="{x + 170:.0f}" y="{y + 114:.0f}" width="170" height="16" rx="8" fill="{D_LAV}" opacity=".4"/>')
    # the code that the phone reads
    b.code(x + 342, y + 136, 118)
    b.remote(400, 420, 104, 280, tilt=10)
    b.phone(676, 210, 172, 322)
    b.key(764, 372, .62, angle=-35, c=D_MINT)
    b.arrow("M716 192 C 700 130 660 110 612 118", (598, 121), 172, w=9)
    # the keyboard nobody has
    b.card(64, 480, 278, 160, r=22, c=ROSE, o=1, sw=6)
    for r in range(3):
        for c in range(6):
            b.add(f'<rect x="{88 + c * 40}" y="{506 + r * 38}" width="28" height="26" rx="7" fill="{ROSE}" opacity=".55"/>')
    b.cross(332, 636, 42)
    return b


def tv_steps():
    """The record gets a second platform, with a file, pictures and notes of its own."""
    b = Board("tv-steps", "An app record in a store's console with an iPhone tab and a new TV tab, which takes its own file, its own pictures and its own notes")
    b.window(60, 78, 780, 610)
    b.add(f'<rect x="96" y="172" width="196" height="78" rx="20" fill="none" stroke="{LAV}" stroke-opacity=".6" stroke-width="4"/>',
          f'<rect x="312" y="172" width="252" height="78" rx="20" fill="{MINT}" fill-opacity=".16" stroke="{MINT}" stroke-width="5"/>')
    b.phone(126, 182, 34, 58)
    b.line(178, 204, 84, h=14, o=.6)
    b.path("M346 211 H 378 M362 195 V 227", c=MINT, w=8)
    b.tv(410, 188, 72, 42)
    b.line(500, 204, 42, h=14, c=MINT, o=1)
    for i in range(3):
        x = 96 + i * 242
        b.card(x, 296, 222, 344, r=26, o=.85, sw=5)
        if i == 0:
            b.file(x + 50, 330, 122, ".ipa")
        elif i == 1:
            b.tv(x + 30, 340, 162, 96)
            b.app(x + 90, 366, 42)
            b.line(x + 38, 480, 146, h=12, o=0)
        else:
            b.doc(x + 52, 326, 118, 150, c=LAV, sw=5)
            for k in range(3):
                b.line(x + 74, 372 + k * 26, (74, 60, 68)[k], h=10, o=.7)
        b.line(x + 40, 522, (142, 120, 134)[i], h=15, o=.75)
        b.line(x + 40, 550, (96, 104, 84)[i], h=12, o=.45)
        b.tick(x + 111, 602, 24)
    return b


def tv_field():
    """The privacy text is shared by both; while it is missing, both are held."""
    b = Board("tv-field", "One empty text field, chained to both the iPhone's version and the TV's, holds both back")
    b.doc(290, 60, 320, 330, c=ROSE, sw=7, fold=.16)
    b.shield(450, 150, .86, c=ROSE)
    b.add(f'<rect x="326" y="226" width="248" height="122" rx="18" fill="none" stroke="{ROSE}" stroke-width="5" stroke-dasharray="12 12"/>')
    b.path("M348 254 V 288", c=ROSE, w=7)
    b.phone_app(96, 400, 158, 292, on=False)
    b.tv(500, 430, 340, 200)
    b.app(636, 468, 66)
    b.path("M290 330 C 220 340 190 350 180 384", c=ROSE, w=9, dash="2 20")
    b.path("M610 330 C 660 340 672 380 674 412", c=ROSE, w=9, dash="2 20")
    for x, y in ((250, 668), (814, 600)):
        b.disc(x, y, 48, c=ROSE, w=7)
        b.padlock(x, y, 1.1, c=ROSE)
    return b


def tv_layers():
    """The TV's icon: layers that move apart when the remote reaches them."""
    b = Board("tv-layers", "A wide TV icon taken apart into its layers: a background, the logo, and a shine above it")
    def layer(x, y, fill, stroke, dash=""):
        b.add(f'<path d="M{x} {y + 74} L {x + 390} {y} V {y + 232} L {x} {y + 306} Z" fill="{fill}" stroke="{stroke}" stroke-width="6" stroke-linejoin="round"{dash}/>')
    layer(82, 336, b.url("App"), D_LAV)
    layer(232, 236, DEEP, LAV, ' stroke-dasharray="14 12" fill-opacity=".72"')
    b.add(f'<g transform="translate(427 389) skewY(-10.7)"><path d="M0 -78 L 66 -54 V -2 C 66 42 38 64 0 80 C -38 64 -66 42 -66 -2 V -54 Z" fill="{D_WHITE}" stroke="{VIOLET}" stroke-width="5"/><path d="M0 -30 a19 19 0 0 1 10 35 L 18 34 H -18 L -10 5 A 19 19 0 0 1 0 -30 Z" fill="#4a22c4"/></g>')
    layer(382, 136, "none", MINT, ' stroke-dasharray="14 12"')
    b.path("M470 268 L 560 178 M560 300 L 690 170", c=MINT, w=12, o=.6)
    b.path("M118 700 L 420 590 M700 480 L 836 410", c=LAV, w=6, dash="2 18", o=.7)
    b.remote(716, 480, 88, 236, tilt=12)
    return b


def signing():
    """What Apple signs an app by: a certificate with its key, and a profile for each of two IDs; all of them go into one file."""
    b = Board("apple-signing", "A certificate with its key, and two ID cards for the app and its VPN part, each with a profile, all of which go into one signed file")
    # the certificate, with its seal, and the key that it is worth nothing without
    b.card(52, 62, 372, 262, r=26, c=MINT, o=.75, sw=5)
    b.line(92, 108, 190, h=19, o=.85)
    b.line(92, 146, 250, h=13)
    b.line(92, 174, 214, h=13)
    b.key(140, 262, .5)
    b.seal(350, 226, 46)
    # an ID card for the app, one for its VPN part, and a profile clipped to each
    for i, y in enumerate((62, 214)):
        b.card(490, y, 358, 126, r=24)
        if i:
            b.shield(546, y + 62, .62, c=MINT, w=6)
        else:
            b.app(512, y + 29, 68)
        b.line(604, y + 34, 130, h=17, o=.85)
        b.line(604, y + 64, 104, h=12)
        b.doc(764, y + 24, 60, 78, c=MINT, sw=5, fold=.28)
        b.tick(794, y + 68, 17, disc=False)
    b.arrow("M238 346 C 238 430 330 440 366 484", (376, 498), 52)
    b.arrow("M668 362 C 668 430 570 440 534 484", (524, 498), 128)
    b.file(368, 512, 164, ".ipa")
    b.tick(544, 712, 32)
    return b


ALL = (rule, company, builder, connect, signing, forms, share, hours, questions, reasons, reply, silent, tv_record, tv_remote, tv_steps, tv_field, tv_layers)
