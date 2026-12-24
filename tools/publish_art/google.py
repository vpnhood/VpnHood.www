"""The boards of Google Play's two pages: the account and the steps, then the VpnService policy."""
from .shapes import *


def account():
    """The company, its number and US$25 on one side; what the store then shows of it on the other."""
    b = Board("google-account", "A company with its nine-digit number and a 25 dollar coin, and the store page that shows its name, address, mail and phone")
    b.building(66, 150, 224, 330)
    b.pill(40, 520, "12-345-6789", size=32, c=MINT, w=276)
    b.coin(178, 664, 58, "$25")
    b.arrow("M322 330 H 392", (408, 330), 0)
    b.card(440, 84, 404, 610, o=.95, sw=6)
    b.app(480, 126, 112)
    b.line(622, 142, 176, h=22, o=.9)
    b.line(622, 184, 120, h=16)
    b.add(f'<rect x="480" y="268" width="324" height="58" rx="29" fill="{TEAL}"/>')
    b.path("M642 282 V 306 M630 296 L 642 309 L 654 296", c=D_DEEP, w=7)
    b.path("M480 366 H 804", c=LAV, w=4, o=.4)
    y = 422
    b.building(496, y - 20, 36, 44, cols=2, rows=2)
    b.pin(514, y + 100, .84)
    b.mail(514, y + 148, .82)
    b.call(514, y + 222, .76)
    for i, w in enumerate((210, 236, 180, 200)):
        b.line(564, y - 8 + i * 74, w, h=16, o=.75)
    return b


def console():
    """The app bundle goes to a few testers first, then to everyone."""
    b = Board("google-console", "An app bundle dropped into a testing lane with three testers in a store's console, and from there into the lane for everyone")
    b.window(56, 168, 788, 524)
    for i in range(6):
        b.line(90, 266 + i * 62, (104, 82, 112, 92, 74, 100)[i], h=16, o=.9 if i == 3 else .4)
    b.path("M226 230 V 688", c=LAV, w=4, o=.4)
    b.card(262, 262, 250, 392, r=24, c=MINT, o=.8, sw=5)
    b.card(560, 262, 250, 392, r=24, c=LAV, o=.6, sw=5)
    b.file(300, 44, 172, ".aab")
    b.arrow("M387 268 V 300", (387, 318), 90)
    b.phone_app(344, 338, 86, 158)
    for i in range(3):
        b.person(316 + i * 71, 586, .98, c=MINT)
    b.arrow("M526 350 H 590", (608, 350), 0, size=18)
    b.app(642, 306, 86, glow=True)
    for r in range(4):
        for c in range(4):
            b.person(610 + c * 50, 450 + r * 54, .6, c=LAV, o=.85)
    return b


def brands():
    """All brands in one account: one falls and takes the others along. Each in its own: the others stand."""
    b = Board("google-brands", "Four apps in one account, where a problem with one stops them all; below, four apps in accounts of their own, where the other three stay up")
    b.card(60, 84, 780, 236, r=34, c=ROSE, o=1, sw=7)
    for i in range(4):
        x = 104 + i * 180
        b.app(x, 132, 132)
        b.cross(x + 122, 254, 34)
        if i < 3:
            b.path(f"M{x + 144} 190 H {x + 170}", c=ROSE, w=8, dash="2 14")
    b.path("M60 400 H 840", c=LAV, w=5, dash="2 20", o=.5)
    for i in range(4):
        x = 60 + i * 200
        bad = i == 0
        b.card(x, 470, 180, 236, r=30, c=ROSE if bad else MINT, o=1, sw=6)
        b.app(x + 32, 506, 116)
        (b.cross if bad else b.tick)(x + 142, 620, 32)
        b.line(x + 32, 662, 76, h=14, o=.6)
    return b


def money():
    """What is paid and what is waited for, on the way to the store."""
    b = Board("google-money", "A 25 dollar coin, thirty days for the company's number and seven days for a review, on the way to the store")
    b.path("M110 640 C 240 640 210 470 340 470 C 470 470 440 300 560 300 C 640 300 640 236 690 220", c=LAV, w=9, dash="2 24", o=.8)
    b.coin(146, 606, 92, "$25")
    b.calendar(258, 366, 190, 190, "30", size=92)
    b.calendar(482, 216, 170, 170, "7", size=92)
    b.shop(648, 92, 214, 262)
    b.app(681, 206, 66)
    b.hourglass(588, 560, 1.3)
    return b


def badge():
    """The Verified badge: a shield of its own on the app."""
    b = Board("google-badge", "A VPN app with a Verified badge, among other apps without one")
    for i, (x, y, s) in enumerate(((90, 130, 118), (92, 480, 118), (690, 120, 118), (694, 470, 118))):
        b.other_app(x, y, s, kind=("note", "game", "shield", "note")[i], o=.4)
    b.app(300, 170, 300, glow=True)
    b.seal(590, 470, 108)
    for x, y, r in ((242, 180, 15), (650, 300, 20), (262, 420, 11), (470, 120, 13)):
        b.star(x, y, r)
    for i in range(5):
        b.star(316 + i * 50, 556, 21, c=MINT)
    b.line(300, 604, 220, h=18, o=.6)
    return b


# ---- the VpnService policy ---------------------------------------------------------------------------------------------

def tunnel():
    """What the policy wants: all of it closed from the phone to the server, and said on the store page."""
    b = Board("policy-tunnel", "A phone's traffic going through a closed tunnel to the VPN's server, with a store page above that names VpnService")
    b.card(250, 66, 400, 210, o=.95, sw=6)
    b.app(282, 98, 78)
    b.line(384, 110, 190, h=18, o=.85)
    b.line(384, 146, 130, h=14)
    b.pill(282, 202, "VpnService", size=30, c=MINT, w=236)
    b.line(538, 216, 82, h=14)
    b.phone_app(52, 330, 184, 350)
    b.tunnel(222, 448, 410, 112)
    b.padlock(300, 500, 1.3, c=D_MINT, hole=D_DEEP)
    for i, w in enumerate((64, 92, 48)):
        b.add(f'<rect x="{(362, 446, 558)[i]}" y="494" width="{w}" height="20" rx="10" fill="{D_MINT}" opacity="{(.55, .8, 1)[i]}"/>')
    b.server(628, 398, w=216, units=3, unit_h=62)
    b.arrow("M736 640 V 676", (736, 692), 90, size=13)
    b.globe(736, 726, 28, c=MINT, w=5)
    # what is never done: other apps' traffic sent elsewhere for money
    b.path("M430 584 C 430 640 400 662 372 676", c=ROSE, w=8, dash="2 19")
    b.coin(326, 700, 40, "$", c=ROSE)
    b.cross(430, 628, 28)
    return b


def video():
    """The film: open it, press, connected; ninety seconds at most."""
    b = Board("policy-video", "A video of a phone in three scenes: the VPN app is opened, its button is pressed, it is connected; it runs for a minute and a half at most")
    b.window(52, 92, 796, 594, address=False)
    b.add(f'<circle cx="790" cy="121" r="12" fill="{ROSE}"/>')
    for i in range(3):
        x = 106 + i * 244
        sx, sy, sw, sh = b.phone(x, 186, 200, 350)
        if i == 0:
            for r in range(3):
                for c in range(3):
                    px, py = sx + 22 + c * 48, sy + 66 + r * 62
                    if (r, c) != (1, 1):
                        b.add(f'<rect x="{px:.0f}" y="{py:.0f}" width="36" height="36" rx="10" fill="{D_LAV}" opacity=".35"/>')
            b.app(sx + 60, sy + 118, 54)
            b.cursor(sx + 100, sy + 152, .95)
        else:
            b.app(sx + sw / 2 - 18, sy + 50, 36)
            b.ring(sx + sw / 2, sy + 176, 52, on=i == 2)
            if i == 1:
                b.cursor(sx + sw / 2 + 12, sy + 192, .95)
            b.add(f'<rect x="{sx + 26:.0f}" y="{sy + 262:.0f}" width="{sw - 52:.0f}" height="18" rx="8" fill="{D_LAV}" opacity=".35"/>')
        if i < 2:
            b.path(f"M{x + 212} 344 L {x + 228} 360 L {x + 212} 376", c=MINT, w=9)
    b.add(f'<path d="M108 594 L 138 612 L 108 630 Z" fill="{MINT}" stroke="{MINT}" stroke-width="6" stroke-linejoin="round"/>',
          f'<rect x="170" y="604" width="460" height="16" rx="8" fill="{LAV}" opacity=".35"/><rect x="170" y="604" width="356" height="16" rx="8" fill="{MINT}"/><circle cx="526" cy="612" r="17" fill="{MINT}"/>')
    b.pill(664, 586, "01:30", size=32, c=ROSE, w=138, solid=True)
    return b


def notice():
    """The notice stands in the app and takes a yes or a no; not in the settings, not in the terms."""
    b = Board("policy-notice", "A phone showing a notice about data with a button for yes and one for no; the same notice hidden in the settings or in the terms is crossed out")
    sx, sy, sw, sh = b.phone(452, 50, 356, 680)
    b.app(sx + sw / 2 - 40, sy + 66, 80)
    for i, w in enumerate((206, 236, 170)):
        b.add(f'<rect x="{sx + sw / 2 - w / 2:.0f}" y="{sy + 178 + i * 32:.0f}" width="{w}" height="14" rx="7" fill="{D_LAV}" opacity="{.8 if i == 0 else .5}"/>')
    for i in range(2):
        y = sy + 312 + i * 84
        b.add(f'<rect x="{sx + 26:.0f}" y="{y - 34:.0f}" width="{sw - 52:.0f}" height="68" rx="18" fill="{VIOLET}" fill-opacity=".3" stroke="{D_LAV}" stroke-opacity=".5" stroke-width="3"/>')
        if i == 0:
            b.pin(sx + 62, y + 23, .64, c=D_MINT)
        else:
            b.path(f"M{sx + 62:.0f} {y - 11:.0f} V {y:.0f} L {sx + 71:.0f} {y + 6:.0f}", c=D_MINT, w=5)
            b.add(f'<circle cx="{sx + 62:.0f}" cy="{y:.0f}" r="19" fill="none" stroke="{D_MINT}" stroke-width="5"/>')
        b.add(f'<rect x="{sx + 100:.0f}" y="{y - 7:.0f}" width="{(140, 112)[i]}" height="14" rx="7" fill="{D_LAV}" opacity=".7"/>')
    b.add(f'<rect x="{sx + 26:.0f}" y="{sy + 476:.0f}" width="{sw - 52:.0f}" height="62" rx="31" fill="{D_TEAL}"/>',
          f'<rect x="{sx + 26:.0f}" y="{sy + 554:.0f}" width="{sw - 52:.0f}" height="62" rx="31" fill="none" stroke="{D_LAV}" stroke-width="4"/>')
    cx = sx + sw / 2
    b.path(f"M{cx - 18:.0f} {sy + 508:.0f} L {cx - 4:.0f} {sy + 522:.0f} L {cx + 20:.0f} {sy + 494:.0f}", c=D_DEEP, w=9)
    b.path(f"M{cx - 12:.0f} {sy + 573:.0f} L {cx + 12:.0f} {sy + 597:.0f} M{cx + 12:.0f} {sy + 573:.0f} L {cx - 12:.0f} {sy + 597:.0f}", c=D_LAV, w=8)
    b.card(76, 118, 236, 220, r=30, c=LAV, o=.7, sw=5)
    b.gear(194, 214, 52)
    b.cross(300, 326, 38)
    b.doc(84, 420, 222, 262, c=LAV, sw=6)
    for i in range(5):
        b.line(116, 494 + i * 32, (150, 158, 136, 158, 90)[i], h=12, o=.6)
    b.cross(300, 660, 38)
    return b


def data():
    """What the server keeps is what the form has to say."""
    b = Board("policy-data", "A VPN server's stored records on the left and the store's form on the right, each record matched by a switch that is on")
    b.server(56, 118, w=262, units=2, unit_h=70)
    kept = (True, True, False)
    for i in range(3):
        y = 356 + i * 128
        on = kept[i]
        c = LAV
        b.card(56, y - 46, 262, 92, r=20, c=c, o=.95 if on else .4, sw=5)
        if i == 0:
            b.pin(102, y + 27, .74, c=c)
        elif i == 1:
            b.path(f"M102 {y - 13} V {y} L 112 {y + 7}", c=c, w=6)
            b.add(f'<circle cx="102" cy="{y}" r="24" fill="none" stroke="{c}" stroke-width="6"/>')
        else:
            b.globe(102, y, 24, c=c, w=5, o=.5)
        if on:
            b.line(146, y - 8, (136, 108)[i], h=16, o=.8)
        else:
            b.path(f"M148 {y} H 272", c=c, w=8, dash="2 18", o=.5)
        b.path(f"M336 {y} H 462", c=MINT if on else LAV, w=8, dash="2 19", o=1 if on else .5)
    b.window(486, 110, 360, 582, address=False)
    b.app(522, 196, 68)
    b.line(614, 212, 150, h=18, o=.85)
    b.line(614, 246, 100, h=14)
    for i in range(3):
        y = 356 + i * 128
        b.line(526, y - 18, (130, 150, 120)[i], h=16, o=.8)
        b.line(526, y + 10, (90, 84, 104)[i], h=12, o=.45)
        b.switch(716, y - 26, on=kept[i])
    return b


def answer():
    """The old build goes out of every track, the two for tests as well as the public one, and the right one goes in."""
    b = Board("policy-answer", "Three tracks, two for tests and the public one; in each the old build is taken out and the corrected one put in")
    for i in range(3):
        y, public = 46 + i * 232, i == 2
        b.card(48, y, 804, 206, r=36, c=MINT if public else LAV, o=.95 if public else .6, sw=6 if public else 5)
        cy = y + 103
        b.disc(150, cy, 62, c=MINT if public else LAV, w=6)
        if public:
            b.globe(150, cy, 34, c=MINT, w=5)
        else:
            for k in range(2 * i + 1):
                b.person(150 + (0, -28, 28)[k], cy + (2, -2, -2)[k] if i == 0 else cy + (14, -12, -12)[k], (1.15, .62, .62)[k] if i == 0 else (.72, .62, .62)[k], o=1 if k == 0 else .65)
        b.other_app(274, cy - 56, 112, c=ROSE, kind="shield", o=.95)
        b.cross(386, cy + 50, 28)
        b.arrow(f"M438 {cy} H 514", (534, cy), 0, w=9)
        b.app(574, cy - 60, 120, glow=public)
        b.tick(774, cy, 38)
    return b


def refused():
    """The app comes back from the store, with the four usual reasons."""
    b = Board("policy-refused", "An app sent back from a store, and four reasons around it: a personal account, a missing video, a twin of another app, no key for the reviewer")
    b.shop(600, 86, 252, 320)
    b.arrow("M590 226 C 520 196 440 196 380 222", (362, 232), 150, c=ROSE, w=11, size=20)
    b.app(150, 170, 178, glow=True)
    b.cross(318, 338, 40)
    for i in range(4):
        cx = 138 + i * 208
        b.disc(cx, 566, 88, c=ROSE, w=8)
        if i == 0:
            b.person(cx, 570, 1.75, c=ROSE)
        elif i == 1:
            b.add(f'<rect x="{cx - 52}" y="532" width="74" height="68" rx="14" fill="{ROSE}"/><path d="M{cx + 28} 566 L {cx + 56} 540 V 592 Z" fill="{ROSE}" stroke="{ROSE}" stroke-width="8" stroke-linejoin="round"/>')
        elif i == 2:
            b.other_app(cx - 58, 516, 72, c=ROSE, kind="shield", o=1)
            b.other_app(cx - 12, 546, 72, c=ROSE, kind="shield", o=1)
        else:
            b.key(cx - 8, 572, .6, angle=-35, c=ROSE)
        b.path(f"M{cx} 470 V 446", c=ROSE, w=7, dash="2 14", o=.8)
    b.path("M138 432 H 762", c=ROSE, w=7, dash="2 18", o=.8)
    return b


ALL = (account, console, brands, money, badge, tunnel, video, notice, data, refused, answer)
