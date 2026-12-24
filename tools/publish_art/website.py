"""The boards of the page about your own website."""
from .shapes import *


def handout():
    """What your page can hand out, and what has to go through Apple's store."""
    b = Board("website-handout", "A web page that hands out an app for Android, Windows, Linux and a router; the iPhone's goes through Apple's store")
    b.window(210, 46, 480, 270)
    b.app(252, 140, 118, glow=True)
    b.line(404, 154, 230, h=20, o=.85)
    b.line(404, 192, 160, h=14)
    b.add(f'<rect x="404" y="230" width="170" height="48" rx="24" fill="{TEAL}"/>')
    b.path("M489 242 V 262 M479 254 L 489 265 L 499 254", c=D_DEEP, w=7)
    for i, name in enumerate(("android", "windows", "linux", "openwrt")):
        x = 32 + i * 168
        b.card(x, 470, 152, 232, r=26, c=MINT, o=1, sw=6)
        if name == "android":
            b.android(x + 32, 496, 88, c=MINT)
        else:
            b.brand(name, x + 36, 502, 80, c=MINT)
        b.pill(x + 23, 630, (".apk", ".exe", ".run", ".apk")[i], size=25, c=MINT, w=106)
        b.arrow(f"M{(290, 370, 450, 530)[i]} 332 C {(290, 366, 456, 560)[i]} 392 {x + 76} 384 {x + 76} 436", (x + 76, 450), 90)
    b.card(716, 470, 152, 232, r=26, c=LAV, o=.8, sw=5)
    b.shop(744, 516, 96, 116)
    b.line(752, 660, 80, h=13)
    b.path("M664 330 C 710 360 788 366 792 436", c=ROSE, w=8, dash="2 19")
    b.cross(752, 372, 30)
    return b


def ways():
    """Two ways to a phone; where the store is missing, your page still leads there."""
    b = Board("android-ways", "A store that leads to one phone, and a web page that leads to two, one of which has no store")
    b.bag(76, 92, 188, 202)
    b.add(f'<path d="M146 158 L 206 196 L 146 234 Z" fill="{D_LAV}" stroke="{D_LAV}" stroke-width="12" stroke-linejoin="round"/>')
    b.window(410, 50, 412, 262)
    b.app(450, 148, 108, glow=True)
    b.line(590, 160, 180, h=20, o=.85)
    b.line(590, 196, 120, h=14)
    b.add(f'<rect x="590" y="232" width="160" height="46" rx="23" fill="{TEAL}"/>')
    b.path("M670 243 V 262 M660 254 L 670 265 L 680 254", c=D_DEEP, w=7)
    for i, x in enumerate((90, 378, 666)):
        b.phone_app(x, 434, 160, 280)
        b.tick(x + 152, 690, 32)
    b.arrow("M170 322 V 386", (170, 406), 90, c=LAV)
    b.arrow("M560 330 C 556 366 470 356 462 388", (460, 406), 94)
    b.arrow("M676 330 C 680 366 738 356 744 388", (746, 406), 86)
    # the last phone has no store
    b.bag(836, 420, 48, 50)
    b.cross(842, 470, 24)
    return b


def identity():
    """The website's app has an ID and a key of its own, and only that key makes its updates."""
    b = Board("android-identity", "An ID card for the website's app with a package name of its own, a key in a safe, and an update that the same key opens")
    b.add(f'<rect x="196" y="38" width="96" height="46" rx="16" fill="{VIOLET}"/>')
    b.card(52, 70, 384, 268, r=30, c=MINT, o=1, sw=6)
    b.app(88, 128, 104, glow=True)
    b.line(220, 140, 176, h=20, o=.85)
    b.line(220, 178, 116, h=14)
    b.pill(84, 266, "com.myvpn.web", size=28, c=MINT, w=320)
    # the safe
    b.add(f'<rect x="512" y="62" width="336" height="284" rx="34" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="5"/><rect x="544" y="94" width="272" height="220" rx="20" fill="{D_DEEP}" fill-opacity=".86"/>',
          f'<rect x="560" y="342" width="44" height="26" rx="8" fill="{VIOLET}"/><rect x="756" y="342" width="44" height="26" rx="8" fill="{VIOLET}"/>')
    b.key(688, 204, .92, angle=-24, c=D_MINT)
    # the update
    b.file(94, 482, 150, "1.0.3", c=LAV)
    b.arrow("M272 576 H 366", (386, 576), 0)
    b.disc(450, 576, 50, c=MINT, w=7)
    b.key(454, 580, .34, angle=-30, c=MINT)
    b.arrow("M514 576 H 570", (590, 576), 0)
    b.file(620, 482, 150, "1.0.4", c=MINT)
    b.tick(780, 668, 38)
    b.path("M688 384 C 688 440 560 470 492 526", c=LAV, w=7, dash="2 18", o=.8)
    return b


def android():
    """Download, allow, install."""
    b = Board("website-android", "Three phones in a row: the download, the switch that allows apps from the browser, and the installed app")
    for i in range(3):
        x = 50 + i * 278
        sx, sy, sw, sh = b.phone(x, 116, 244, 470)
        cx = sx + sw / 2
        if i == 0:
            b.app(cx - 42, sy + 84, 84)
            b.add(f'<rect x="{sx + 30:.0f}" y="{sy + 210:.0f}" width="{sw - 60:.0f}" height="54" rx="27" fill="{D_TEAL}"/>')
            b.path(f"M{cx} {sy + 222:.0f} V {sy + 246:.0f} M{cx - 12} {sy + 236:.0f} L {cx} {sy + 249:.0f} L {cx + 12} {sy + 236:.0f}", c=D_DEEP, w=7)
            for k in range(3):
                b.add(f'<rect x="{sx + 30:.0f}" y="{sy + 306 + k * 32:.0f}" width="{(148, 120, 134)[k]}" height="13" rx="6" fill="{D_LAV}" opacity=".45"/>')
        elif i == 1:
            b.globe(cx, sy + 116, 40, c=D_LAV, w=5)
            b.add(f'<rect x="{sx + 18:.0f}" y="{sy + 210:.0f}" width="{sw - 36:.0f}" height="96" rx="22" fill="{VIOLET}" fill-opacity=".35" stroke="{D_MINT}" stroke-width="4"/>',
                  f'<rect x="{sx + 36:.0f}" y="{sy + 236:.0f}" width="66" height="14" rx="7" fill="{D_LAV}" opacity=".8"/><rect x="{sx + 36:.0f}" y="{sy + 264:.0f}" width="46" height="12" rx="6" fill="{D_LAV}" opacity=".5"/>',
                  f'<rect x="{sx + sw - 96:.0f}" y="{sy + 236:.0f}" width="62" height="36" rx="18" fill="{D_TEAL}"/><circle cx="{sx + sw - 53:.0f}" cy="{sy + 254:.0f}" r="13" fill="{D_WHITE}"/>')
            b.cursor(sx + sw - 62, sy + 262, .9)
        else:
            b.app(cx - 50, sy + 100, 100, glow=False)
            b.ring(cx, sy + 300, 54, on=True)
        b.disc(x + 122, 654, 36, c=MINT, w=6)
        b.text(x + 122, 671, str(i + 1), size=46, c=MINT)
        if i < 2:
            b.path(f"M{x + 252} 340 L {x + 268} 356 L {x + 252} 372", c=MINT, w=9)
    return b


def dates():
    """First some stores in some places, then every app everywhere."""
    b = Board("website-dates", "Two globes on a line of time: in 2026 a small part of the world and the stores in it, in 2027 all of it, a website's app too")
    b.path("M70 560 H 830", c=LAV, w=9, o=.8)
    for cx, label, share in ((240, "2026", .22), (660, "2027", 1)):
        b.add(f'<circle cx="{cx}" cy="300" r="156" fill="{b.url("Card")}"/>')
        if share < 1:
            b.add(f'<path d="M{cx} 300 L {cx} 144 A 156 156 0 0 1 {cx + 153:.0f} 270 Z" fill="{MINT}" opacity=".5"/>')
        else:
            b.add(f'<circle cx="{cx}" cy="300" r="156" fill="{MINT}" opacity=".5"/>')
        b.globe(cx, 300, 156, c=MINT if share == 1 else LAV, w=6)
        b.disc(cx, 560, 22, c=MINT, w=8)
        b.text(cx, 648, label, size=58, c=MINT)
    b.bag(292, 158, 70, 74)
    b.arrow("M426 300 H 460", (478, 300), 0, size=18)
    b.window(560, 208, 200, 156, bar=40, address=False)
    b.app(588, 264, 78)
    b.path("M720 270 V 312 M704 296 L 720 314 L 736 296", c=MINT, w=9)
    return b


def windows():
    """An app with no signature: a warning each time. A signed one: the name, and trust that grows."""
    b = Board("website-windows", "A warning window for an unsigned setup, and beside it a signed one whose trust grows with each version")
    b.card(46, 86, 390, 310, r=26, c=ROSE, o=1, sw=7)
    b.shield(120, 172, .92, c=ROSE)
    b.text(120, 190, "!", size=52, c=ROSE)
    b.line(192, 140, 196, h=20, c=ROSE, o=.95)
    b.line(192, 180, 140, h=14, c=ROSE, o=.6)
    b.line(84, 262, 300, h=14, o=.5)
    b.line(84, 294, 220, h=14, o=.5)
    b.add(f'<rect x="250" y="332" width="150" height="38" rx="19" fill="none" stroke="{ROSE}" stroke-width="4"/>')
    b.card(464, 86, 390, 310, r=26, c=MINT, o=1, sw=7)
    b.app(502, 126, 92)
    b.line(620, 144, 180, h=20, c=MINT, o=1)
    b.line(620, 184, 120, h=14, c=MINT, o=.6)
    b.building(504, 264, 58, 80, cols=2, rows=2)
    b.line(588, 290, 130, h=16, o=.8)
    b.line(588, 320, 90, h=12)
    b.seal(784, 300, 50)
    for k, c in ((0, ROSE), (418, MINT)):
        b.path(f"M{76 + k} 690 H {406 + k}", c=LAV, w=6, o=.6)
        for i in range(4):
            h = 34 if k == 0 else (44, 96, 156, 208)[i]
            b.add(f'<rect x="{98 + k + i * 78}" y="{684 - h}" width="50" height="{h}" rx="10" fill="{c}" opacity="{.75 if k == 0 else .55 + i * .15}"/>')
    b.path("M530 624 C 600 560 700 520 800 452", c=MINT, w=7, dash="2 18")
    return b


def sign():
    """The company's name goes onto the file, with the hour, and Windows shows it."""
    b = Board("windows-sign", "A setup file that gets a signature with a time stamp, and its properties in Windows, where the company's name stands")
    b.file(48, 62, 256, ".exe", c=LAV)
    b.path("M92 210 C 112 164 128 164 130 198 C 132 226 160 170 174 184 C 188 198 192 210 234 190", c=MINT, w=9)
    b.pencil(256, 170, 1.4, c=MINT, angle=36)
    b.seal(330, 398, 68)
    b.clock(104, 500, 54, c=MINT, w=8)
    b.path("M104 566 V 588", c=MINT, w=7, dash="2 15")
    b.calendar(48, 616, 112, 100, "3", c=LAV, size=42)
    b.arrow("M356 232 H 414", (434, 232), 0, w=9)
    # the file's properties
    b.window(462, 78, 388, 592, address=False)
    for i in range(3):
        on = i == 1
        b.add(f'<rect x="{486 + i * 118}" y="162" width="104" height="44" rx="14" fill="{MINT if on else LAV}" fill-opacity="{.2 if on else .1}" stroke="{MINT if on else LAV}" stroke-opacity="{1 if on else .4}" stroke-width="4"/>')
        b.line(506 + i * 118, 178, 64, h=12, c=MINT if on else LAV, o=.9 if on else .5)
    b.card(494, 240, 324, 186, r=22, c=MINT, o=1, sw=5)
    b.building(522, 270, 76, 122, cols=2, rows=3)
    b.line(624, 288, 156, h=20, c=MINT, o=1)
    b.line(624, 326, 110, h=14, c=MINT, o=.6)
    b.tick(776, 384, 28)
    for i in range(4):
        b.line(506, 470 + i * 42, (260, 210, 276, 160)[i], h=14, o=.5)
    return b


def choice():
    """Two ways to a PC: through the Store's check, or straight from your page."""
    b = Board("windows-choice", "Two ways to a PC: through the Microsoft Store, where a person checks the app and the store signs it, or from one's own website, with one's own signature")
    b.app(384, 48, 132, glow=True)
    b.arrow("M372 118 C 270 130 206 158 204 206", (204, 224), 90, c=LAV, w=9)
    b.arrow("M528 130 C 630 146 694 176 696 226", (696, 244), 90, w=9)
    b.bag(112, 298, 184, 178)
    b.brand("windows", 170, 350, 68, c=D_LAV)
    b.disc(330, 380, 44, c=LAV, w=7)
    b.person(330, 384, .92)
    b.seal(108, 454, 40, c=LAV)
    b.window(560, 276, 272, 194, address=False)
    b.line(592, 358, 120, h=16, o=.8)
    b.add(f'<rect x="592" y="396" width="136" height="42" rx="21" fill="{TEAL}"/>')
    b.pencil(776, 392, 1.25, c=MINT, angle=36)
    b.arrow("M204 496 C 204 540 250 566 296 582", (314, 588), 18, c=LAV, w=9)
    b.arrow("M696 496 C 696 540 650 566 604 582", (586, 588), 162, w=9)
    x, y, w, h = b.laptop(330, 528, 240)
    b.app(x + w / 2 - 36, y + h / 2 - 36, 72)
    return b


def alarm():
    """An alarm that is wrong: the file goes for a second look, and comes back cleared."""
    b = Board("windows-alarm", "An antivirus program that stops the setup, the file sent in for a second look, and the same file cleared")
    b.shield(196, 236, 3.3, c=ROSE, w=9)
    b.box(126, 176, 140, 128)
    b.app(166, 212, 60)
    b.disc(300, 378, 42, c=ROSE, w=8)
    b.text(300, 396, "!", size=52, c=ROSE)
    b.arrow("M372 232 H 452", (472, 232), 0, c=LAV, w=9)
    b.disc(596, 232, 100, c=LAV, w=8)
    b.person(596, 238, 1.9)
    b.magnifier(690, 306, 48, w=12)
    b.arrow("M596 356 C 596 440 540 500 460 540", (444, 548), 154, w=9)
    b.shield(296, 604, 2.5, c=MINT, w=9)
    b.box(244, 556, 104, 96)
    b.app(273, 582, 46)
    b.tick(386, 690, 36)
    b.card(520, 556, 300, 132, r=26, c=MINT, o=.9, sw=5)
    b.mail(574, 622, 1.05, c=MINT)
    b.line(624, 600, 156, h=17, c=MINT, o=.9)
    b.line(624, 634, 104, h=14, c=MINT, o=.55)
    return b


def linux():
    """One command, and what it sets up."""
    b = Board("website-linux", "A terminal with one install command, and the three things it sets up: a service, a command and an app in the menu")
    b.terminal(48, 70, 804, 252, (("$ sudo bash MyVPN-1.0.3-linux.run", D_MINT), ("  [##############      ]", D_LAV), ("  OK", D_MINT)), size=32)
    b.brand("linux", 724, 176, 116, c=D_LAV)
    for i in range(3):
        x = 48 + i * 276
        b.arrow(f"M{x + 126} 342 V 388", (x + 126, 406), 90)
        b.card(x, 428, 252, 266, r=28, c=LAV, o=.9, sw=5)
        cx = x + 126
        if i == 0:
            b.gear(cx, 520, 44)
        elif i == 1:
            b.path(f"M{cx - 44} 488 L {cx - 10} 518 L {cx - 44} 548 M{cx + 6} 552 H {cx + 50}", c=LAV, w=12)
        else:
            b.app(cx - 48, 472, 96)
        b.line(cx - 72, 614, 144, h=16, o=.8)
        b.line(cx - 46, 646, 92, h=12, o=.45)
    return b


def linux_fits():
    """A PC with the right processor and a service manager; a small board has another kind."""
    b = Board("linux-fits", "A PC with an x86-64 processor and a service that starts with it, which runs the app, and a small board with an ARM processor that does not")
    x, y, w, h = b.laptop(80, 96, 400)
    b.brand("linux", x + 40, y + 46, 118, c=D_LAV)
    b.app(x + w - 158, y + 50, 112, glow=True)
    b.tick(484, 118, 42)
    b.chip(178, 530, 140, "x86-64")
    b.card(296, 446, 216, 168, r=26, c=MINT, o=1, sw=6)
    b.gear(362, 530, 34, c=MINT)
    b.switch(418, 508, True, .8)
    b.path("M566 92 V 700", c=LAV, w=5, dash="2 22", o=.5)
    # the small board
    b.add(f'<rect x="622" y="196" width="226" height="164" rx="18" fill="{DEEP}" stroke="{ROSE}" stroke-width="7"/>')
    for i in range(7):
        b.add(f'<circle cx="{650 + i * 24}" cy="218" r="6" fill="{ROSE}" opacity=".7"/>')
    b.chip(716, 292, 66, "", c=ROSE)
    b.add(f'<rect x="800" y="252" width="64" height="34" rx="6" fill="{DEEP}" stroke="{ROSE}" stroke-width="6"/><rect x="800" y="304" width="64" height="34" rx="6" fill="{DEEP}" stroke="{ROSE}" stroke-width="6"/>')
    b.text(735, 446, "ARM", size=54, c=ROSE, font=MONO)
    b.cross(735, 530, 40)
    return b


def linux_check():
    """The number on your page, and the number their own PC works out."""
    b = Board("linux-check", "A download page with a file's fingerprint and a terminal that works the same one out from the file, joined as equal")
    b.window(52, 54, 796, 262, address=False)
    b.app(92, 146, 102, glow=True)
    b.line(224, 158, 210, h=20, o=.85)
    b.line(224, 196, 150, h=14)
    b.add(f'<rect x="640" y="152" width="168" height="54" rx="27" fill="{TEAL}"/>')
    b.path("M724 164 V 188 M712 178 L 724 192 L 736 178", c=D_DEEP, w=8)
    b.text(224, 278, "SHA-256  9f3a1c2e...b07d55e1", size=30, c=MINT, font=MONO, anchor="start")
    b.path("M450 336 V 362 M450 444 V 470", c=MINT, w=8, dash="2 17")
    b.equal(450, 403, 36)
    b.terminal(52, 490, 796, 206, (("$ sha256sum MyVPN-1.0.3-linux.run", D_LAV), ("  9f3a1c2e...b07d55e1", D_MINT)), size=32)
    b.tick(788, 636, 34)
    return b


def linux_upkeep():
    """The newer file takes the old one's place, the settings stay, and there is a way out."""
    b = Board("linux-upkeep", "A newer installer that takes the old version's place while the settings stay, and the app's menu with an entry that removes it")
    b.add('<g transform="translate(0 74)">')
    b.file(56, 76, 150, "1.0.3", c=LAV)
    b.arrow("M230 170 H 300", (320, 170), 0)
    b.file(348, 76, 150, "1.0.4", c=MINT)
    b.tick(504, 254, 34)
    b.path("M131 282 C 131 352 180 372 240 372 M423 282 C 423 352 380 372 316 372", c=LAV, w=7, dash="2 18", o=.8)
    b.card(96, 398, 364, 146, r=26, c=LAV, o=.9, sw=5)
    b.gear(164, 471, 32)
    b.line(222, 440, 180, h=16, o=.75)
    b.line(222, 474, 120, h=13)
    b.switch(368, 484, True, .74)
    # the app's entry in the menu, and what a right click opens
    b.card(574, 76, 278, 128, r=26, c=LAV, o=.8, sw=5)
    b.app(600, 100, 80)
    b.line(702, 118, 116, h=18, o=.85)
    b.line(702, 150, 78, h=13)
    b.card(598, 260, 262, 236, r=24, c=LAV, o=.95, sw=5)
    for i in range(2):
        b.line(638, 304 + i * 54, (150, 120)[i], h=16, o=.6)
    b.add(f'<rect x="618" y="404" width="222" height="70" rx="18" fill="{ROSE}" fill-opacity=".16" stroke="{ROSE}" stroke-width="5"/>')
    b.bin(660, 440, .78, c=ROSE)
    b.line(700, 431, 104, h=16, c=ROSE, o=.95)
    b.cursor(812, 446, 1.15)
    b.path("M700 214 V 244", c=LAV, w=7, dash="2 15", o=.8)
    b.add("</g>")
    return b


def page():
    """A download page that answers before it is asked."""
    b = Board("website-page", "A download page with the company's name, the version, the file's fingerprint and the privacy policy beside the button, each ticked")
    b.window(56, 60, 788, 648, address=False)
    b.add(f'<rect x="174" y="75" width="420" height="28" rx="14" fill="{MINT}" opacity=".2"/>')
    b.padlock(196, 90, .5)
    b.line(218, 82, 150, h=13, c=MINT, o=.9)
    b.app(104, 162, 128, glow=True)
    b.line(268, 178, 260, h=24, o=.9)
    b.line(268, 224, 180, h=15)
    b.add(f'<rect x="268" y="258" width="230" height="58" rx="29" fill="{TEAL}"/>')
    b.path("M383 272 V 297 M371 286 L 383 300 L 395 286", c=D_DEEP, w=8)
    b.path("M104 360 H 796", c=LAV, w=4, o=.4)
    for i in range(4):
        y = 420 + i * 72
        if i == 0:
            b.building(110, y - 24, 38, 48, cols=2, rows=2)
            b.line(176, y - 9, 230, h=17, o=.8)
        elif i == 1:
            b.clock(130, y, 22, c=LAV, w=5)
            b.text(212, y + 11, "1.0.3", size=32, c=LAV, font=MONO)
            b.line(290, y - 7, 130, h=14)
        elif i == 2:
            b.key(134, y, .34, c=LAV)
            b.text(390, y + 9, "SHA-256  9f3a1c2e...b07d55e1", size=26, c=LAV, font=MONO)
        else:
            b.shield(130, y, .46, c=LAV, w=5)
            b.line(176, y - 9, 190, h=17, o=.8)
        b.tick(752, y, 25)
    return b


def download():
    """A shop's page with the app: the visitor's own device first, then the others, and a store that has it."""
    b = Board("website-download", "A shop's page with the app's icon, where a visitor's own device stands first with a download button, and the other devices and a store beside it")
    b.card(74, 100, 752, 624, r=30)
    b.awning(46, 52, 808, 104, stripes=10)
    b.app(386, 206, 128, glow=True)
    b.line(334, 362, 232, h=22, o=.85)
    b.card(108, 420, 250, 264, r=26, c=MINT, o=1, sw=7)
    b.android(188, 452, 90, c=MINT)
    b.add(f'<rect x="140" y="592" width="186" height="60" rx="30" fill="{TEAL}"/>')
    b.path("M233 606 V 632 M219 620 L 233 635 L 247 620", c=D_DEEP, w=8)
    b.cursor(292, 626, 1.1)
    for i, name in enumerate(("windows", "openwrt", "")):
        x = 382 + i * 140
        b.card(x, 420, 124, 264, r=24, c=LAV, o=.75, sw=5)
        if name:
            b.brand(name, x + 28, 466, 68)
            b.path(f"M{x + 62} 602 V 634 M{x + 46} 620 L {x + 62} 637 L {x + 78} 620", c=LAV, w=8)
        else:
            b.bag(x + 26, 474, 72, 66)
            b.add(f'<path d="M{x + 52} 492 L {x + 76} 507 L {x + 52} 522 Z" fill="{D_LAV}" stroke="{D_LAV}" stroke-width="5" stroke-linejoin="round"/>')
            b.path(f"M{x + 46} 634 L {x + 76} 604 M{x + 52} 602 H {x + 78} V {x * 0 + 628}", c=LAV, w=8)
    return b


def updates():
    """One button sends the new version out; a phone asks its owner, a PC and a router take it by themselves."""
    b = Board("website-updates", "A new version that one button sends out: a phone offers it to its owner, and a PC and a router install it by themselves")
    b.window(170, 56, 560, 268)
    b.file(212, 140, 118, "1.0.4", c=MINT)
    b.line(368, 160, 210, h=19, o=.85)
    b.line(368, 194, 130, h=14)
    b.add(f'<rect x="368" y="234" width="250" height="60" rx="30" fill="{TEAL}"/>')
    b.path("M467 264 H 515 M500 248 L 517 264 L 500 280", c=D_DEEP, w=8)
    b.cursor(590, 262, 1.15)
    for x, turn in ((132, 96), (450, 90), (756, 84)):
        b.arrow(f"M{450 + (x - 450) * .34} 346 C {450 + (x - 450) * .5} 392 {x} 384 {x} 436", (x, 452), 90)
    # the phone's owner says yes
    b.phone(50, 474, 164, 262)
    b.app(98, 508, 68)
    b.line(88, 598, 88, h=11, o=.8)
    b.add(f'<rect x="80" y="628" width="104" height="42" rx="21" fill="{TEAL}"/>')
    b.path("M121 649 l 9 9 l 17 -18", c=D_DEEP, w=7)
    # the PC and the router do it by themselves
    x, y, w, h = b.laptop(318, 500, 264)
    b.app(x + w / 2 - 36, y + h / 2 - 36, 72)
    b.tick(584, 676, 27)
    b.router(646, 612, 222)
    b.tick(866, 676, 27)
    return b


def selling():
    """The whole price comes to you, and its tax goes on from you."""
    b = Board("website-selling", "A sale on one's own website: the whole price goes to the company, which passes the tax on to the tax office")
    b.window(46, 62, 372, 296)
    b.app(84, 158, 92)
    b.line(200, 172, 160, h=19, o=.85)
    b.line(200, 208, 110, h=14)
    b.add(f'<rect x="84" y="284" width="296" height="44" rx="22" fill="{TEAL}"/>')
    b.arrow("M442 214 H 566", (588, 214), 0, w=9)
    b.coin(504, 214, 44, "$")
    b.building(620, 92, 220, 320)
    b.arrow("M720 436 C 700 560 600 590 470 592", (450, 592), 180, c=LAV, w=9)
    b.disc(640, 560, 46, c=LAV, w=8)
    b.text(640, 579, "%", size=54, c=LAV)
    # the tax office: a gable over four columns
    b.add(f'<path d="M60 500 L 240 416 L 420 500 Z" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="4" stroke-linejoin="round"/>')
    for i in range(4):
        b.add(f'<rect x="{88 + i * 88}" y="514" width="40" height="140" rx="6" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="4"/>')
    b.add(f'<rect x="54" y="664" width="372" height="36" rx="10" fill="{b.url("Device")}" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="4"/>',
          f'<circle cx="240" cy="472" r="15" fill="{D_MINT}"/>')
    return b


ALL = (handout, ways, identity, android, dates, windows, sign, choice, alarm, linux, linux_fits, linux_check, linux_upkeep, download, page, updates, selling)
