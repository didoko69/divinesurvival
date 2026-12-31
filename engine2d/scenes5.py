"""S3E4 backgrounds: Maple Close (street, window POV, aerial, peephole, gatepost), Ada's house interior (hall, kitchen,
lounge, cellar), back garden, mall loading yard, route aerial, cards. 1600x900 coords."""
import math, random
import cairocffi as cairo
from ink import Pen, hexc, INK
from scenes import _bg, W, H, SS, CREAM
from scenes3 import _grad

RED = (0.75, 0.15, 0.12, 1)
DARK = (0.12, 0.11, 0.12, 1)
PINK = '#e58aa8'
SKY = {'dusk': ('#27355f', '#e39a62'), 'dawn': ('#3b4272', '#f2a98c'), 'day': ('#8fa3b5', '#dde4e8'), 'night': ('#070c1c', '#26325a')}


def mound(p, x, y, w, h, a=1.0):
    c = p.c
    pts = [(x, y)] + [(x + w * i / 10, y - h * math.sin(math.pi * i / 10) ** 0.8) for i in range(1, 10)] + [(x + w, y)]
    p.poly(pts, fill=(0.95, 0.97, 1, a), lw=3, wob=1.2)
    p.shade(x, y - h, w, h, top=(1, 1, 1, 0), bot=(0.45, 0.55, 0.75, 0.28))


def house(p, x, y, w, h, wall, roof='#4b4550', lit=False, door=None, snowroof=True, seed=1, chim=True, dark=False):
    """Front elevation. (x,y) = top-left of the wall; ground at y+h."""
    r = random.Random(seed)
    p.rect(x, y, w, h, fill=hexc(wall), lw=4.5)
    for yy in range(int(y) + 14, int(y + h), 14):
        p.line(x + 4, yy, x + w - 4, yy, lw=1.0, ink=(0.1, 0.08, 0.08, 0.13), wob=0.6)
    rh = h * 0.55
    p.poly([(x - 26, y + 4), (x + w / 2, y - rh), (x + w + 26, y + 4)], fill=hexc(roof), lw=5, wob=1.2)
    if snowroof:
        p.poly([(x - 30, y + 8), (x + w / 2, y - rh - 8), (x + w + 30, y + 8), (x + w + 22, y + 22), (x + w / 2, y - rh + 14), (x - 22, y + 22)], fill=(0.96, 0.98, 1, 1), lw=3.5, wob=1.6)
        for k in range(7):
            ix = x + 10 + k * (w - 20) / 6
            p.poly([(ix, y + 22), (ix + 5, y + 22), (ix + 2.5, y + 44 + r.randint(0, 22))], fill=hexc('#e7f4fb'), lw=1.5, wob=0.3)
    if chim:
        cx = x + w * 0.76
        p.rect(cx, y - rh * 0.8, 40, rh * 0.6, fill=hexc('#7a5648'), lw=4)
        p.rect(cx - 4, y - rh * 0.84, 48, 14, fill=(0.96, 0.98, 1, 1), lw=3)
    wy = y + 38
    for k, wx in enumerate((x + 28, x + w - 28 - 56)):
        on = lit and not dark and (k + seed) % 2 == 0
        p.rect(wx, wy, 56, 70, fill=hexc('#f0c26a' if on else '#2a3040'), lw=4)
        p.line(wx + 28, wy, wx + 28, wy + 70, lw=2.5)
        p.line(wx, wy + 35, wx + 56, wy + 35, lw=2.5)
        p.rect(wx - 6, wy + 70, 68, 9, fill=(0.96, 0.98, 1, 1), lw=2.5, wob=0.8)
        if on:
            p.glow(wx + 28, wy + 35, 80, (1, 0.8, 0.45), 0.3)
    if door:
        dx = x + w / 2 - 24
        p.rect(dx, y + h - 112, 48, 112, fill=hexc(door), lw=4.5)
        p.rect(dx + 8, y + h - 100, 32, 34, fill=hexc('#2a3040' if not lit else '#f0c26a'), lw=3)
        p.ellipse(dx + 38, y + h - 52, 3.5, 3.5, fill=hexc('#d9b34a'), lw=2)
        p.rect(dx - 8, y + h - 8, 64, 10, fill=(0.96, 0.98, 1, 1), lw=2.5)


def tree(p, x, y, s=1.0, seed=2, leaf=False):
    r = random.Random(seed)
    p.poly([(x - 12 * s, y), (x - 6 * s, y - 200 * s), (x + 6 * s, y - 200 * s), (x + 12 * s, y)], fill=hexc('#4a3b36'), lw=4, wob=1)
    def br(bx, by, ang, ln, d):
        if d == 0 or ln < 12:
            return
        ex, ey = bx + math.cos(ang) * ln, by + math.sin(ang) * ln
        p.line(bx, by, ex, ey, lw=max(1.6, d * 1.5), ink=(0.2, 0.15, 0.15, 1), wob=0.8)
        if d > 1:
            p.line(bx, by, bx + (ex - bx) * 0.8, by + (ey - by) * 0.8 - 3, lw=max(1.2, d * 0.9), ink=(0.95, 0.97, 1, 0.9), wob=0.5)
        br(ex, ey, ang - r.uniform(0.3, 0.7), ln * 0.7, d - 1)
        br(ex, ey, ang + r.uniform(0.3, 0.7), ln * 0.7, d - 1)
    br(x, y - 190 * s, -math.pi / 2 - 0.5, 110 * s, 5)
    br(x, y - 170 * s, -math.pi / 2 + 0.6, 100 * s, 5)
    br(x, y - 200 * s, -math.pi / 2, 90 * s, 4)


def car(p, x, y, s=1.0, col='#8d9fb0'):
    p.poly([(x, y), (x + 20 * s, y - 46 * s), (x + 110 * s, y - 56 * s), (x + 160 * s, y - 24 * s), (x + 190 * s, y - 20 * s), (x + 190 * s, y)], fill=hexc(col), lw=4, wob=1)
    p.poly([(x + 8 * s, y - 40 * s), (x + 30 * s, y - 64 * s), (x + 120 * s, y - 66 * s), (x + 150 * s, y - 38 * s)], fill=(0.96, 0.98, 1, 1), lw=3.5, wob=1.5)
    p.rect(x + 36 * s, y - 52 * s, 38 * s, 20 * s, fill=hexc('#aebccb'), lw=2.5)
    p.rect(x + 82 * s, y - 52 * s, 38 * s, 20 * s, fill=hexc('#aebccb'), lw=2.5)
    for wx in (x + 40 * s, x + 150 * s):
        p.ellipse(wx, y + 2, 20 * s, 20 * s, fill=hexc('#17181b'), lw=4)
    mound(p, x + 4 * s, y + 6, 180 * s, 12 * s)


def lamp(p, x, y, on=False, h=330):
    p.line(x, y, x, y - h, lw=7)
    p.poly([(x - 40, y - h + 6), (x, y - h - 8), (x + 8, y - h - 2), (x + 8, y - h + 8), (x - 40, y - h + 16)], fill=hexc('#2f333b'), lw=4)
    if on:
        p.glow(x - 24, y - h + 18, 230, (1, 0.8, 0.45), 0.4)


def street_base(mood):
    """Maple Close seen from the pavement. Ada's house No. 4 centre (pink door x~800), No. 7 (Walter) right, No. 3 left."""
    s, c, p = _bg(hexc('#1a1c26'))
    top, bot = SKY[mood]
    _grad(c, 0, 0, W, 520, hexc(top), hexc(bot))
    r = random.Random(5)
    for k in range(9):                                     # far roofs / trees
        x = k * 190 - 60
        p.poly([(x, 520), (x + 60, 430 - r.randint(0, 60)), (x + 130, 520)], fill=hexc('#3a3f58' if mood != 'day' else '#7e8a9a'), lw=3, wob=1.2)
    tree(p, 40, 560, 0.9, 3); tree(p, 1500, 560, 0.85, 4)
    lit = mood in ('dusk', 'night')
    house(p, 20, 330, 430, 290, '#8a7a6c', '#4a4452', lit=lit, door='#3f6f8f', seed=2, dark=mood == 'night')
    house(p, 590, 300, 430, 320, '#b99a84', '#5b4349', lit=False, door=PINK, seed=4)
    house(p, 1130, 340, 440, 280, '#7e8f98', '#4a4f5c', lit=lit, door='#8f3f36', seed=7, dark=mood == 'night')
    # Ada's house details: brass 4, hanging flower pot, pink door glow
    p.text('4', 840, 520, 26, col=(0.95, 0.85, 0.4, 1), font='Archivo Black')
    p.text('7', 1405, 560, 26, col=(0.95, 0.85, 0.4, 1), font='Archivo Black')
    # lawns + hedges
    _grad(c, 0, 610, W, 140, hexc('#e8eff5'), hexc('#c4d2e0'))
    for hx in (0, 480, 1060):
        p.rect(hx, 600, 150, 40, fill=hexc('#506a52'), lw=3.5)
        p.poly([(hx, 600), (hx + 40, 586), (hx + 110, 590), (hx + 150, 600)], fill=(0.96, 0.98, 1, 1), lw=2.5, wob=1.2)
    for mx, mw, mh in ((90, 220, 36), (470, 110, 28), (1030, 170, 32), (1330, 250, 40)):
        mound(p, mx, 700, mw, mh)
    # pavement + road
    _grad(c, 0, 745, W, 60, hexc('#d9e3ec'), hexc('#bcc8d4'))
    p.line(0, 745, W, 745, lw=3.5)
    _grad(c, 0, 805, W, 95, hexc('#aab4c0'), hexc('#7a8490'))
    p.line(0, 805, W, 805, lw=3)
    for k in range(5):
        p.line(0 + k * 330 + r.randint(0, 40), 845 + r.randint(-6, 6), 300 + k * 330, 850 + r.randint(-6, 6), lw=2, ink=(0.2, 0.25, 0.3, 0.45))
    lamp(p, 540, 745, on=mood in ('dusk', 'night', 'dawn'))
    lamp(p, 1110, 745, on=mood in ('dusk', 'night', 'dawn'))
    car(p, 120, 800, 1.2, '#7f93a7'); car(p, 1180, 798, 1.1, '#9a8f84')
    return s, c, p


def maple(mood='dusk'):
    s, c, p = street_base(mood)
    # THE PATH: clean strip from Ada's door, down the lawn, along the pavement to the bus stop (right)
    mound(p, 690, 742, 84, 30); mound(p, 846, 742, 100, 28)                          # snow banked each side of the walkway
    p.poly([(772, 624), (832, 624), (846, 745), (766, 745)], fill=hexc('#59626e'), lw=3, wob=1)
    p.poly([(766, 745), (1580, 745), (1580, 796), (746, 796), (746, 770)], fill=hexc('#59626e'), lw=3.5, wob=1)
    p.line(770, 748, 1580, 748, lw=3, ink=(0.95, 0.97, 1, 0.9), wob=1.5)
    p.line(750, 794, 1580, 794, lw=3, ink=(0.95, 0.97, 1, 0.9), wob=1.5)
    for xx in range(800, 1560, 120):
        p.line(xx, 772, xx + 40, 772, lw=2, ink=(0.8, 0.85, 0.9, 0.35), wob=1)
    p.rect(1480, 556, 10, 190, fill=hexc('#44484f'), lw=3)                           # bus stop pole + sign
    p.rect(1440, 500, 90, 70, fill=hexc('#2c5c8e'), lw=4)
    p.text('9', 1485, 536, 50, col=(1, 1, 1, 1), font='Luckiest Guy')
    # No. 7: dead rose bush + a gate
    for k in range(7):
        a = -2.6 + k * 0.45
        p.line(1250, 690, 1250 + math.cos(a) * 44, 690 + math.sin(a) * 44, lw=2.5, ink=(0.3, 0.12, 0.14, 1), wob=0.6)
    p.glow(800, 560, 200, (1, 0.6, 0.7), 0.06)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.07, 0.16), bot=(0, 0.02, 0.07, 0.12))
    if mood == 'night':
        p.shade(0, 0, W, H, top=(0, 0, 0.05, 0.35), bot=(0, 0, 0.05, 0.35))
    return s


def window(mood='dawn'):
    """From inside Ada's front bedroom: frosted window, curtains, the street below with the path. Overlay draws hero + sill (win_fg)."""
    s, c, p = _bg(hexc('#1f2530'))
    top, bot = SKY[mood]
    _grad(c, 150, 60, 1300, 680, hexc(top), hexc(bot))
    r = random.Random(8)
    # across the road: houses, tree, lamp
    house(p, 170, 250, 380, 250, '#8a7a6c', '#4a4452', lit=mood != 'day', door='#3f6f8f', seed=12, dark=mood == 'night')
    house(p, 980, 260, 440, 260, '#7e8f98', '#4a4f5c', lit=mood != 'day', door='#8f3f36', seed=17)
    tree(p, 700, 520, 1.1, 6); lamp(p, 880, 560, on=True, h=300)
    # snowy ground + road + parked cars
    _grad(c, 150, 490, 1300, 250, hexc('#e9eff5'), hexc('#c6d3e0'))
    _grad(c, 150, 520, 1300, 70, hexc('#aab4c0'), hexc('#8f99a5'))
    car(p, 1180, 570, 0.9, '#8d9fb0'); car(p, 260, 566, 0.8, '#9a8f84')
    # near lawn with the path diagonal
    mound(p, 150, 740, 520, 90); mound(p, 1100, 740, 360, 70)
    p.poly([(540, 745), (770, 745), (1030, 612), (930, 596)], fill=hexc('#59626e'), lw=3, wob=1.2)
    p.poly([(930, 596), (1030, 612), (1450, 576), (1450, 556)], fill=hexc('#59626e'), lw=2.5, wob=1.2)
    p.line(930, 596, 1450, 556, lw=3, ink=(0.95, 0.97, 1, 0.9), wob=1.2)
    # frost on the glass: corners + ferns
    c.save(); c.rectangle(150, 60, 1300, 680); c.clip()
    c.set_source_rgba(0.9, 0.96, 1, 0.12); c.rectangle(150, 60, 1300, 680); c.fill()
    for _ in range(70):
        side = r.choice('lrtb')
        x = {'l': r.uniform(150, 260), 'r': r.uniform(1340, 1450), 't': r.uniform(150, 1450), 'b': r.uniform(150, 1450)}[side]
        y = {'t': r.uniform(60, 130), 'b': r.uniform(640, 740), 'l': r.uniform(60, 740), 'r': r.uniform(60, 740)}[side]
        for a in range(4):
            ang = r.uniform(0, 6.28)
            p.line(x, y, x + math.cos(ang) * 46, y + math.sin(ang) * 46, lw=1.7, ink=(1, 1, 1, 0.8), wob=1.2)
    p.glow(150, 60, 420, (0.9, 0.96, 1), 0.28); p.glow(1450, 60, 380, (0.9, 0.96, 1), 0.22)
    p.glow(150, 740, 380, (0.9, 0.96, 1), 0.22); p.glow(1450, 740, 380, (0.9, 0.96, 1), 0.22)
    c.restore()
    # frame, mullion, curtains
    p.rect(150, 60, 1300, 680, fill=None, lw=22, ink=hexc('#5d5148'))
    p.rect(120, 30, 1360, 740, fill=None, lw=14, ink=hexc('#7a6a5c'))
    p.poly([(-20, 0), (170, 0), (185, 780), (-20, 800)], fill=hexc('#7a3340'), lw=5, wob=1)
    p.poly([(1430, 0), (1620, 0), (1620, 800), (1415, 780)], fill=hexc('#7a3340'), lw=5, wob=1)
    for k in range(6):
        p.line(30 + k * 28, 10, 40 + k * 26, 780, lw=2.2, ink=(0.2, 0.05, 0.08, 0.5), wob=1)
        p.line(1440 + k * 28, 10, 1450 + k * 26, 780, lw=2.2, ink=(0.2, 0.05, 0.08, 0.5), wob=1)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.08, 0.2 if mood != 'night' else 0.4), bot=(0, 0.02, 0.08, 0.1))
    return s


def aerial_maple():
    """Top-down: Maple Close, roofs in snow, the clean path from No. 4 to the bus stop, back gardens, back lane."""
    s, c, p = _bg(hexc('#e4ebf1'))
    r = random.Random(11)
    # back lane (top) + street (middle)
    p.rect(-20, 60, W + 40, 70, fill=hexc('#c3ccd5'), lw=3)
    p.rect(-20, 520, W + 40, 130, fill=hexc('#9ca6b1'), lw=4)
    for k in range(10):
        p.rect(30 + k * 160, 584, 80, 8, fill=hexc('#e8e3c8'), lw=0)
    # north side: houses with back gardens; south side
    xs = [30, 330, 630, 930, 1230]
    for k, x in enumerate(xs):
        wcol = hexc(r.choice(['#c9ced6', '#d2cfd0', '#c4ccd0']))
        p.rect(x, 170, 260, 190, fill=wcol, lw=4)                     # roof
        p.line(x + 130, 170, x + 130, 360, lw=2.5, ink=(0.4, 0.45, 0.5, 0.6))
        p.hatch(x, 170, 260, 190, gap=14, a=0.06)
        for _ in range(26):
            c.set_source_rgba(1, 1, 1, 0.9); c.arc(x + r.uniform(0, 260), 170 + r.uniform(0, 190), r.uniform(3, 8), 0, 6.3); c.fill()
        p.rect(x, 380, 260, 120, fill=hexc('#f4f8fb'), lw=2.5)        # front garden
        p.rect(x - 8, 135, 276, 22, fill=hexc('#a98f78'), lw=3)       # back fence
        for _ in range(3):
            p.ellipse(x + r.randint(30, 230), 105 + r.randint(-6, 6), 12, 10, fill=hexc('#eef3f7'), lw=2.5)
    for k, x in enumerate(xs[:4]):
        p.rect(x + 40, 690, 220, 150, fill=hexc(r.choice(['#c9ced6', '#d2cfd0'])), lw=4)
        p.hatch(x + 40, 690, 220, 150, gap=14, a=0.06)
    # the house No. 4 = x 630..890; pink door marker
    p.rect(630, 170, 260, 190, fill=hexc('#d8bfae'), lw=5)
    p.rect(745, 360, 30, 22, fill=hexc(PINK), lw=3)
    p.text('No. 4', 760, 270, 36, col=(0.35, 0.2, 0.2, 1), font='Archivo Black')
    p.text('No. 7', 1360, 270, 30, col=(0.3, 0.3, 0.35, 1), font='Archivo Black')
    p.text('BACK LANE', 300, 95, 26, col=(0.4, 0.4, 0.45, 1), font='Archivo Black')
    p.text('MAPLE CLOSE', 360, 585, 30, col=(0.95, 0.95, 0.9, 1), font='Archivo Black')
    # THE PATH: clean white-grey ribbon from the door, to the pavement, along to the bus stop (right)
    p.poly([(745, 382), (775, 382), (775, 505), (745, 505)], fill=hexc('#6a737e'), lw=2.5, wob=0.8)
    p.poly([(745, 498), (1560, 498), (1560, 522), (745, 522)], fill=hexc('#6a737e'), lw=2.5, wob=0.8)
    p.line(740, 392, 740, 505, lw=2, ink=(0.2, 0.3, 0.45, 0.7)); p.line(780, 392, 780, 505, lw=2, ink=(0.2, 0.3, 0.45, 0.7))
    p.ellipse(1560, 508, 22, 22, fill=hexc('#2c5c8e'), lw=3.5); p.text('9', 1560, 508, 22, font='Anton')
    for tx, ty in ((150, 460), (460, 455), (1120, 460), (1420, 455)):
        p.ellipse(tx, ty, 26, 22, fill=hexc('#f4f8fb'), lw=2.8)
    p.glow(800, 450, 700, (0.8, 0.9, 1), 0.08)
    return s


def peephole():
    """Fish-eye through the front-door peephole: the path, the gate, grey faces. Brass ring + black surround."""
    s, c, p = _bg((0.02, 0.02, 0.03, 1))
    c.save()
    c.arc(800, 450, 400, 0, 6.3); c.clip()
    _grad(c, 400, 50, 800, 800, hexc('#7f93aa'), hexc('#e1e8ee'))
    r = random.Random(14)
    # the street bulged: fence, gate, path receding to the bus stop
    p.rect(420, 430, 760, 40, fill=hexc('#6b4a40'), lw=4)
    for k in range(16):
        p.poly([(430 + k * 48, 470), (430 + k * 48, 392), (448 + k * 48, 374), (466 + k * 48, 392), (466 + k * 48, 470)], fill=hexc('#7a5a4e'), lw=3, wob=0.8)
    p.poly([(700, 900), (900, 900), (860, 470), (740, 470)], fill=hexc('#a7b1bc'), lw=3.5, wob=1.2)
    mound(p, 440, 880, 300, 90); mound(p, 880, 880, 300, 90)
    for k in range(9):                                       # the crowd on the path
        zx = 790 + r.uniform(-70, 70) + (k % 3 - 1) * 50; zy = 500 + k * 34
        sc = 0.28 + k * 0.045
        import hero
        hero.draw(p, zx, zy + 40, sc, 'stand', t=0.3 * k, kind='zombie', face=1 if k % 2 else -1)
    p.glow(800, 330, 150, (1, 0.15, 0.1), 0.0)
    c.restore()
    p.ellipse(800, 450, 400, 400, fill=None, lw=18, ink=hexc('#c9a24a'))
    p.ellipse(800, 450, 414, 414, fill=None, lw=6, ink=(0.05, 0.05, 0.05, 1))
    g = cairo.RadialGradient(800, 450, 220, 800, 450, 400)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.75)
    c.arc(800, 450, 400, 0, 6.3); c.set_source(g); c.fill()
    return s


def gatepost():
    """Close-up of the brick gatepost with snow cap and the digger's chalk marks (arrow, music note, 3.4 KM)."""
    s, c, p = _bg(hexc('#9fb0c0'))
    _grad(c, 0, 0, W, 420, hexc('#8fa3b5'), hexc('#dde4e8'))
    p.rect(560, 120, 480, 740, fill=hexc('#8a4f43'), lw=6)
    r = random.Random(3)
    for row, yy in enumerate(range(140, 860, 40)):
        p.line(560, yy, 1040, yy, lw=1.6, ink=(0.1, 0.04, 0.04, 0.5))
        for xx in range(560 + (row % 2) * 60, 1040, 120):
            p.line(xx, yy - 40, xx, yy, lw=1.5, ink=(0.1, 0.04, 0.04, 0.5))
    p.poly([(520, 130), (1080, 130), (1050, 60), (550, 60)], fill=hexc('#7a443a'), lw=5)
    p.poly([(500, 70), (1100, 70), (1060, 20), (540, 20)], fill=(0.96, 0.98, 1, 1), lw=4, wob=2)
    mound(p, 500, 900, 600, 100)
    p.rect(660, 300, 280, 70, fill=None, lw=0)
    chalk = (0.97, 0.97, 0.92, 0.92)
    # arrow pointing right (east)
    p.poly([(640, 430), (860, 430)], lw=11, closed=False, ink=chalk, wob=2)
    p.poly([(820, 392), (880, 430), (820, 470)], lw=11, closed=False, ink=chalk, wob=2)
    # music note
    p.ellipse(700, 590, 30, 22, fill=chalk, lw=0)
    p.poly([(726, 590), (726, 490), (800, 510)], lw=10, closed=False, ink=chalk, wob=1.5)
    # 3.4 km
    p.text('3.4 KM', 850, 650, 74, col=chalk, font='Luckiest Guy')
    p.text('(chalk)', 800, 760, 1, col=(0, 0, 0, 0), font='Anton')
    p.shade(0, 0, W, H, top=(0, 0.02, 0.08, 0.12), bot=(0, 0.02, 0.08, 0.2))
    return s


# ======================================================================= INTERIORS
def wallpaper(p, c, x, y, w, h, base='#d8d3bf', stripe='#c5cfba'):
    p.rect(x, y, w, h, fill=hexc(base), lw=0)
    for xx in range(int(x), int(x + w), 46):
        c.set_source_rgba(*hexc(stripe, 0.55)); c.rectangle(xx, y, 20, h); c.fill()
    p.hatch(x, y, w, h, gap=16, a=0.05)


def hall():
    """Ada's hall: front door (pink, inside) right, coat hooks left, console table with the photo of Arthur, runner. Floor y~840."""
    s, c, p = _bg(hexc('#2a2d36'))
    wallpaper(p, c, 0, 0, W, 760, '#cfc9b8', '#bfc9b4')
    p.rect(0, 540, W, 24, fill=hexc('#7b6a5a'), lw=3)                     # dado rail
    p.rect(0, 560, W, 200, fill=hexc('#6d5a4c'), lw=0)
    for xx in range(0, W, 70):
        p.line(xx, 566, xx, 756, lw=1.4, ink=(0, 0, 0, 0.25))
    _grad(c, 0, 756, W, 144, hexc('#6b4a38'), hexc('#3b2a22'))             # floor
    p.line(0, 756, W, 756, lw=5)
    p.rect(0, 744, W, 16, fill=hexc('#ece6d6'), lw=3)                      # skirting
    # runner
    p.poly([(520, 860), (1050, 860), (1010, 772), (560, 772)], fill=hexc('#8a2f3a'), lw=4)
    for k in range(6):
        p.line(560 + k * 8, 780 + k * 14, 1010 - k * 8, 780 + k * 14, lw=2.2, ink=(0.95, 0.8, 0.5, 0.5))
    # front door (right): pink, frosted glass, chain, bolt, peephole
    p.rect(1150, 150, 300, 600, fill=hexc('#a99a86'), lw=6)                # frame
    p.rect(1168, 168, 264, 590, fill=hexc(PINK), lw=5)
    p.hatch(1168, 168, 264, 590, gap=18, a=0.07)
    p.rect(1210, 210, 180, 150, fill=hexc('#cfe0ea'), lw=4.5)
    c.save(); c.rectangle(1210, 210, 180, 150); c.clip()
    r = random.Random(5)
    for _ in range(30):
        x, y = r.uniform(1210, 1390), r.uniform(210, 360)
        for a in range(3):
            ang = r.uniform(0, 6.28); p.line(x, y, x + math.cos(ang) * 22, y + math.sin(ang) * 22, lw=1.4, ink=(1, 1, 1, 0.8), wob=1)
    c.restore()
    p.ellipse(1300, 432, 9, 9, fill=hexc('#c9a24a'), lw=3)                  # peephole
    p.rect(1190, 480, 22, 70, fill=hexc('#c9a24a'), lw=3)                  # bolt
    p.poly([(1170, 500), (1215, 500), (1232, 520)], lw=4, closed=False, ink=(0.3, 0.3, 0.3, 1))
    p.ellipse(1190, 560, 14, 14, fill=hexc('#d9b34a'), lw=3)               # knob
    p.text('4', 1300, 590, 40, col=(0.95, 0.85, 0.4, 1), font='Archivo Black')
    p.line(1168, 744, 1432, 744, lw=0)
    p.poly([(1160, 752), (1440, 752), (1430, 770), (1170, 770)], fill=(0.96, 0.98, 1, 0.9), lw=2, wob=2)   # snow drift under the door
    # coat hooks + coats
    p.rect(110, 250, 440, 30, fill=hexc('#5b4636'), lw=4)
    for k, (cx, col) in enumerate(((160, '#7b7468'), (260, '#4a5a4a'), (360, '#5f5568'), (460, '#6c5b44'))):
        p.ellipse(cx, 268, 5, 5, fill=hexc('#c9a24a'), lw=2)
        p.poly([(cx - 26, 276), (cx + 26, 276), (cx + 44, 560 - k * 14), (cx - 44, 560 - k * 14)], fill=hexc(col), lw=4.5, wob=1.5)
        p.hatch(cx - 40, 290, 80, 250, gap=9, a=0.1)
    p.poly([(110, 200), (210, 200), (200, 232), (118, 232)], fill=hexc('#6b6355'), lw=3)   # flat cap on a shelf
    p.poly([(116, 200), (200, 200), (190, 188), (130, 184)], fill=hexc('#7a7164'), lw=3)
    for k in range(4):
        p.poly([(120 + k * 120, 760), (190 + k * 120, 760), (186 + k * 120, 724), (150 + k * 120, 716), (122 + k * 120, 730)], fill=hexc('#2d2b2f'), lw=3.5)
    # console table + photo + mirror + clock
    p.rect(610, 560, 420, 34, fill=hexc('#6a4a36'), lw=4.5)
    for lx in (630, 990):
        p.rect(lx, 594, 20, 160, fill=hexc('#6a4a36'), lw=3.5)
    p.rect(640, 450, 70, 108, fill=hexc('#a98f78'), lw=4)
    p.rect(650, 462, 50, 80, fill=hexc('#d2cdb8'), lw=2)
    hxx, hyy = 675, 495
    p.ellipse(hxx, hyy - 4, 12, 14, fill=hexc('#efe5d5'), lw=2); p.poly([(hxx - 14, hyy - 14), (hxx + 14, hyy - 14), (hxx + 10, hyy - 24), (hxx - 10, hyy - 24)], fill=hexc('#6b6355'), lw=2)
    p.poly([(hxx - 18, hyy + 40), (hxx - 14, hyy + 12), (hxx + 14, hyy + 12), (hxx + 18, hyy + 40)], fill=hexc('#7a7268'), lw=2)
    p.ellipse(880, 300, 130, 190, fill=hexc('#c9d4dc'), lw=8, ink=hexc('#7a6a5c'))
    p.poly([(790, 380), (850, 210), (880, 200)], lw=3, closed=False, ink=(1, 1, 1, 0.5), wob=1)
    p.ellipse(880, 520, 38, 38, fill=hexc('#efe5d5'), lw=4.5)
    p.line(880, 520, 880, 496, lw=3.5); p.line(880, 520, 898, 530, lw=3.5)
    p.rect(940, 520, 54, 40, fill=hexc('#8f4a52'), lw=3); p.text('POST', 967, 540, 15, col=(1, 1, 1, 1), font='Archivo Black')
    p.glow(1300, 300, 420, (0.7, 0.85, 1), 0.2)
    p.shade(0, 0, W, H, top=(0, 0.03, 0.08, 0.3), bot=(0, 0.03, 0.08, 0.15))
    return s


def kitchen():
    """Cold kitchen: counter with frozen kettle, window over the sink (back garden), table, pantry door open. Floor y~850."""
    s, c, p = _bg(hexc('#2a2d36'))
    wallpaper(p, c, 0, 0, W, 770, '#dad6c4', '#cfd8c2')
    for yy in range(300, 560, 40):                                         # tile splash
        for xx in range(560, 1120, 40):
            p.rect(xx, yy, 40, 40, fill=hexc('#e9efe9'), lw=1.6, wob=0.3)
    _grad(c, 0, 770, W, 130, hexc('#b8aa94'), hexc('#7d6e5c'))
    p.line(0, 770, W, 770, lw=5)
    for k in range(0, W, 120):
        p.line(k, 770, k - 60, 900, lw=1.5, ink=(0, 0, 0, 0.3))
    # window over the sink
    p.rect(640, 120, 400, 300, fill=hexc('#8fa3b5'), lw=8)
    _grad(c, 650, 130, 380, 280, hexc('#51608a'), hexc('#c9d4de'))
    p.rect(650, 330, 380, 80, fill=hexc('#eef3f7'), lw=0)
    p.line(840, 130, 840, 410, lw=6); p.line(650, 270, 1030, 270, lw=6)
    r = random.Random(7)
    for _ in range(28):
        x, y = r.choice([(r.uniform(650, 700), r.uniform(130, 410)), (r.uniform(980, 1030), r.uniform(130, 410)), (r.uniform(650, 1030), r.uniform(130, 170))])
        for a in range(3):
            ang = r.uniform(0, 6.28); p.line(x, y, x + math.cos(ang) * 30, y + math.sin(ang) * 30, lw=1.5, ink=(1, 1, 1, 0.85), wob=1)
    p.rect(630, 408, 420, 16, fill=hexc('#f2f6f8'), lw=3)
    for k in range(3):
        p.ellipse(700 + k * 90, 400, 16, 14, fill=hexc('#c9453b' if k != 1 else '#6a8f5a'), lw=2.5)
        p.rect(690 + k * 90, 388, 20, 10, fill=hexc('#7a5648'), lw=2)
    # counter + sink + kettle
    p.rect(560, 520, 560, 250, fill=hexc('#8f7a62'), lw=5)
    p.rect(552, 490, 576, 36, fill=hexc('#d9d3c4'), lw=4.5)
    p.rect(720, 482, 200, 18, fill=hexc('#aeb8c0'), lw=3.5)
    p.line(820, 482, 820, 440, lw=8, ink=hexc('#8a8f96')); p.line(820, 440, 780, 440, lw=8, ink=hexc('#8a8f96'))
    for yy in (540, 650):
        for xx in (580, 760, 940):
            p.rect(xx, yy, 160, 96, fill=hexc('#a38d73'), lw=3.5)
            p.ellipse(xx + 80, yy + 28, 5, 5, fill=hexc('#d9b34a'), lw=2)
    p.rect(1000, 440, 90, 50, fill=hexc('#8a8f96'), lw=4)                  # kettle
    p.poly([(1010, 440), (1080, 440), (1070, 410), (1020, 410)], fill=hexc('#a7adb4'), lw=4)
    p.poly([(1090, 450), (1130, 430), (1130, 470)], lw=4, closed=False)
    p.poly([(1006, 444), (1084, 444), (1090, 456), (1000, 456)], fill=(0.96, 0.98, 1, 1), lw=2, wob=1)   # frost on kettle
    # fridge (left)
    p.rect(120, 260, 260, 510, fill=hexc('#e3e8e8'), lw=6)
    p.line(120, 500, 380, 500, lw=4); p.rect(350, 330, 12, 110, fill=hexc('#9a9fa4'), lw=3); p.rect(350, 520, 12, 140, fill=hexc('#9a9fa4'), lw=3)
    for k, col in enumerate(('#c9453b', '#e0b13a', '#5a8f5a', '#4a6fa5')):
        p.rect(150 + k * 52, 290 + (k % 2) * 6, 38, 38, fill=hexc(col), lw=2.5)       # magnets
    p.rect(170, 350, 110, 120, fill=hexc('#f2ecd8'), lw=3); p.text('MARCH', 225, 372, 18, col=(0.2, 0.2, 0.2, 1), font='Archivo Black')
    # pantry (right): open door with shelves of tins
    p.rect(1230, 150, 330, 620, fill=hexc('#2c2622'), lw=7)
    for k in range(5):
        yy = 190 + k * 114
        p.rect(1240, yy + 82, 310, 12, fill=hexc('#7a6650'), lw=3)
        for j in range(8):
            col = r.choice(['#c9453b', '#d9b34a', '#e8e2cf', '#5a8f5a', '#4a6fa5'])
            p.rect(1250 + j * 38, yy + 40, 32, 42, fill=hexc(col), lw=2.5)
            p.line(1250 + j * 38, yy + 52, 1282 + j * 38, yy + 52, lw=1.5, ink=(0, 0, 0, 0.45))
    p.rect(1170, 150, 64, 620, fill=hexc('#c9bda7'), lw=5)               # open door edge
    # table + chairs (front)
    p.poly([(250, 760), (1000, 760), (1040, 800), (210, 800)], fill=hexc('#b9ab6f'), lw=4)
    p.rect(228, 800, 790, 16, fill=hexc('#8a7c4f'), lw=3)
    for lx in (250, 960):
        p.rect(lx, 816, 18, 76, fill=hexc('#6a4a36'), lw=3.5)
    p.rect(470, 730, 150, 28, fill=hexc('#efe9d8'), lw=3); p.text('HOT TEA', 545, 744, 14, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    p.shade(0, 0, W, H, top=(0, 0.03, 0.1, 0.32), bot=(0, 0.03, 0.1, 0.18))
    return s


def lounge():
    """Living room, curtains drawn, fireplace (glow per-frame), armchairs, photos, Arthur's coat on the chair. Floor y~850."""
    s, c, p = _bg(hexc('#2a2420'))
    wallpaper(p, c, 0, 0, W, 780, '#c9b79c', '#bba88c')
    _grad(c, 0, 780, W, 120, hexc('#6b4a38'), hexc('#3a2a22'))
    p.line(0, 780, W, 780, lw=5)
    p.rect(0, 766, W, 18, fill=hexc('#ece6d6'), lw=3)
    # curtains (closed) left window
    p.rect(110, 120, 380, 520, fill=hexc('#3a3f52'), lw=6)
    for k in range(9):
        p.poly([(120 + k * 42, 120), (150 + k * 42, 380), (120 + k * 42, 640)], lw=3, closed=False, ink=(0.1, 0.08, 0.15, 0.7), wob=2)
    p.rect(100, 100, 400, 26, fill=hexc('#5b4636'), lw=4)
    # fireplace (centre-right)
    p.rect(700, 300, 560, 470, fill=hexc('#8f5f4a'), lw=6)
    p.rect(660, 270, 640, 44, fill=hexc('#d2c4ac'), lw=5)
    p.rect(800, 420, 340, 350, fill=hexc('#17120f'), lw=6)
    for k in range(7):
        p.poly([(814 + k * 46, 760), (830 + k * 46, 700 - (k % 3) * 18), (846 + k * 46, 760)], fill=hexc('#2a2420'), lw=2, wob=1)
    p.rect(790, 760, 360, 14, fill=hexc('#5a4a40'), lw=3.5)
    for k in range(4):                                                      # tiles
        p.line(700, 330 + k * 90, 800, 330 + k * 90, lw=1.6, ink=(0, 0, 0, 0.3)); p.line(1140, 330 + k * 90, 1260, 330 + k * 90, lw=1.6, ink=(0, 0, 0, 0.3))
    # mantel: clock + photos + candles
    p.rect(900, 216, 120, 54, fill=hexc('#6a4a36'), lw=4); p.ellipse(960, 242, 20, 20, fill=hexc('#efe5d5'), lw=3)
    p.line(960, 242, 960, 228, lw=2.5); p.line(960, 242, 970, 248, lw=2.5)
    for k, x in enumerate((730, 1090, 1160)):
        p.rect(x, 200, 56, 66, fill=hexc('#a98f78'), lw=3.5); p.rect(x + 7, 208, 42, 50, fill=hexc('#d2cdb8'), lw=1.6)
    # armchairs + sofa with blankets
    p.poly([(1290, 770), (1290, 560), (1340, 520), (1560, 520), (1580, 570), (1580, 770)], fill=hexc('#7a4646'), lw=5, wob=1.2)
    p.rect(1300, 680, 280, 100, fill=hexc('#8a5252'), lw=4.5)
    p.poly([(1316, 560), (1360, 540), (1540, 546), (1560, 600), (1560, 690), (1316, 690)], fill=hexc('#5f6a58'), lw=4, wob=1.5)  # Arthur's coat on the chair
    p.hatch(1316, 540, 244, 150, gap=9, a=0.12)
    p.poly([(60, 770), (60, 600), (110, 560), (560, 560), (620, 600), (620, 770)], fill=hexc('#4f6b5f'), lw=5, wob=1.2)
    p.rect(60, 660, 560, 110, fill=hexc('#5f7b6f'), lw=4.5)
    p.poly([(130, 700), (330, 640), (330, 700), (130, 740)], fill=hexc('#c9a24a'), lw=3.5, wob=1.2)    # blanket
    # rug + coal scuttle + poker
    p.ellipse(960, 850, 340, 60, fill=hexc('#7a3a44'), lw=4.5)
    p.ellipse(960, 850, 280, 44, fill=None, lw=2.5, ink=(0.95, 0.8, 0.5, 0.5))
    p.poly([(640, 770), (700, 770), (710, 720), (630, 720)], fill=hexc('#2a2a30'), lw=4)
    p.poly([(1190, 600), (1240, 770)], lw=6, closed=False, ink=hexc('#3a3a3e'))
    p.shade(0, 0, W, H, top=(0, 0, 0, 0.35), bot=(0, 0, 0, 0.18))
    return s


def cellar():
    """Arthur's blackout cellar: stone wall, shelves of jars and tins, coal bunker (empty-ish), steps up. Floor y~850."""
    s, c, p = _bg(hexc('#1d1f26'))
    r = random.Random(9)
    for yy in range(0, 780, 46):
        for xx in range(-(yy // 46 % 2) * 60, W, 120):
            p.rect(xx, yy, 120, 46, fill=hexc(r.choice(['#6b6e76', '#5f636b', '#74777f'])), lw=2.5, wob=1)
    _grad(c, 0, 780, W, 120, hexc('#4a4a50'), hexc('#26262c'))
    p.line(0, 780, W, 780, lw=5)
    # shelves with jars and tins (centre-left)
    for k in range(4):
        yy = 190 + k * 142
        p.rect(120, yy + 108, 860, 14, fill=hexc('#7a6650'), lw=3.5)
        for j in range(15):
            if (j + k) % 4 == 0:
                col = r.choice(['#c9453b', '#d9b34a', '#e8e2cf'])
                p.rect(130 + j * 56, yy + 56, 46, 52, fill=hexc(col), lw=2.5); p.line(130 + j * 56, yy + 70, 176 + j * 56, yy + 70, lw=1.5, ink=(0, 0, 0, 0.5))
            else:
                p.rect(134 + j * 56, yy + 52, 38, 56, fill=hexc(r.choice(['#c9453b', '#7a3a58', '#d9a23a', '#5a8f5a']), 0.9), lw=2.5)
                p.rect(131 + j * 56, yy + 44, 44, 10, fill=hexc('#d9d3c4'), lw=2)
                p.rect(138 + j * 56, yy + 70, 30, 18, fill=(1, 1, 1, 0.75), lw=1)
    # coal bunker (right) mostly empty with a few black lumps
    p.poly([(1060, 780), (1060, 500), (1480, 500), (1480, 780)], fill=hexc('#2a2c33'), lw=6)
    p.poly([(1066, 780), (1180, 720), (1300, 750), (1470, 770), (1470, 780)], fill=hexc('#141418'), lw=3.5, wob=2)
    for _ in range(14):
        p.ellipse(r.uniform(1100, 1440), r.uniform(745, 775), r.uniform(8, 16), r.uniform(6, 10), fill=hexc('#0e0e12'), lw=2)
    p.text('COAL  120 KG', 1270, 540, 34, col=(0.8, 0.8, 0.7, 1), font='Archivo Black')
    p.line(1100, 600, 1440, 600, lw=0)
    # stairs up (far right) + a pipe + hanging bulb
    p.poly([(1500, 780), (1600, 780), (1600, 330), (1540, 330)], fill=hexc('#4a3b30'), lw=4)
    for k in range(7):
        p.line(1510 + k * 6, 760 - k * 62, 1600, 760 - k * 62, lw=3, ink=(0.1, 0.07, 0.05, 1))
    p.line(0, 130, W, 130, lw=14, ink=hexc('#6a6f78')); p.line(0, 130, W, 130, lw=6, ink=hexc('#8a909a'))
    p.line(760, 130, 760, 210, lw=3); p.ellipse(760, 226, 14, 18, fill=hexc('#c9c2a8'), lw=3)
    p.rect(1010, 640, 36, 140, fill=None, lw=0)
    p.shade(0, 0, W, H, top=(0, 0, 0.05, 0.4), bot=(0, 0, 0.05, 0.3))
    return s


def backyard(mood='night'):
    """Back garden at 4:50 am: fence, shed, frozen washing line, bare apple tree, kitchen-door light off; back lane beyond. Floor y~800."""
    s, c, p = _bg(hexc('#0b1124'))
    _grad(c, 0, 0, W, 520, hexc('#070c1c'), hexc('#26325a'))
    r = random.Random(12)
    for k in range(5):
        house(p, -40 + k * 340, 260 + r.randint(-20, 20), 320, 250, r.choice(['#4a4a56', '#524a50', '#44505a']), '#2a2a34', lit=False, seed=k + 20, chim=True)
    for _ in range(60):
        c.set_source_rgba(1, 1, 1, r.uniform(0.3, 0.9)); c.arc(r.uniform(0, W), r.uniform(0, 300), r.uniform(0.8, 1.8), 0, 6.3); c.fill()
    p.ellipse(1320, 130, 42, 42, fill=hexc('#e9eef5'), lw=0); p.glow(1320, 130, 240, (0.8, 0.9, 1), 0.35)
    _grad(c, 0, 560, W, 340, hexc('#c3d0e0'), hexc('#8a9bb4'))
    # fence (grey boards) + gate to the lane
    for k in range(22):
        x = -10 + k * 76
        p.poly([(x, 640), (x, 540), (x + 34, 524), (x + 68, 540), (x + 68, 640)], fill=hexc('#6a5a52'), lw=3.5, wob=1)
        p.poly([(x - 2, 540), (x + 34, 520), (x + 70, 540), (x + 66, 552), (x + 34, 534), (x + 2, 552)], fill=(0.96, 0.98, 1, 1), lw=2.5, wob=1.4)
    p.rect(1210, 520, 130, 130, fill=hexc('#5a4a44'), lw=4); p.text('LANE', 1275, 585, 22, col=(0.9, 0.9, 0.8, 1), font='Archivo Black')
    # shed
    p.rect(120, 420, 300, 220, fill=hexc('#6f5a4a'), lw=5)
    p.poly([(100, 424), (270, 340), (440, 424)], fill=hexc('#4a3f3a'), lw=5)
    p.poly([(106, 430), (270, 346), (434, 430), (420, 446), (270, 368), (120, 446)], fill=(0.96, 0.98, 1, 1), lw=3, wob=1.5)
    p.rect(200, 500, 90, 140, fill=hexc('#3a2e28'), lw=4)
    # apple tree + washing line (frozen stiff)
    tree(p, 1000, 700, 1.0, 9)
    p.line(480, 420, 920, 440, lw=2.5, ink=(0.15, 0.15, 0.18, 1))
    p.poly([(480, 420), (480, 700)], lw=7, closed=False); p.poly([(920, 440), (920, 700)], lw=7, closed=False)
    for k, (cx, col) in enumerate(((540, '#aeb9c4'), (620, '#c9e0f0'), (700, '#8fa8c4'), (790, '#d8e0e8'))):
        p.poly([(cx - 30, 424 + k), (cx + 30, 426 + k), (cx + 38, 500 + k * 4), (cx + 22, 530 + k * 3), (cx - 24, 532), (cx - 38, 500)], fill=hexc(col), lw=3.5, wob=1.5)
        p.poly([(cx - 30, 424 + k), (cx + 30, 426 + k), (cx + 28, 436)], fill=(1, 1, 1, 1), lw=1)
    mound(p, 0, 880, 520, 100); mound(p, 560, 900, 480, 70); mound(p, 1000, 900, 640, 100)
    for k in range(4):
        p.ellipse(700 + k * 70, 800 + (k % 2) * 6, 22, 7, fill=(0.4, 0.5, 0.7, 0.5), lw=0)
    p.shade(0, 0, W, H, top=(0, 0, 0.06, 0.25), bot=(0, 0, 0.06, 0.2))
    return s


def mall_yard():
    """Westgate Mall loading yard at dusk: sign, roller shutter, service door ajar with a warm glow, buried dumpsters, chalk arrows. Floor y~800."""
    s, c, p = _bg(hexc('#1a1c26'))
    _grad(c, 0, 0, W, 520, hexc('#24315a'), hexc('#d98a62'))
    r = random.Random(13)
    p.rect(0, 160, W, 560, fill=hexc('#7a7f88'), lw=6)                     # mall wall
    for yy in range(180, 700, 44):
        p.line(0, yy, W, yy, lw=1.4, ink=(0, 0, 0, 0.22))
    for xx in range(0, W, 160):
        p.line(xx, 160, xx, 720, lw=1.4, ink=(0, 0, 0, 0.18))
    p.rect(120, 40, 1360, 140, fill=hexc('#2a2f48'), lw=6)
    p.text('WESTGATE MALL', 800, 108, 100, col=hexc('#e9d9a0'), font='Anton')
    p.poly([(140, 40), (1460, 40), (1470, 20), (130, 24)], fill=(0.96, 0.98, 1, 1), lw=3, wob=2)
    # roller shutter bay (left) + service door (right) ajar
    p.rect(160, 380, 420, 340, fill=hexc('#555b63'), lw=6)
    for yy in range(392, 716, 14):
        p.line(160, yy, 580, yy, lw=2, ink=(0, 0, 0, 0.5))
    p.rect(160, 360, 420, 24, fill=hexc('#8a909a'), lw=4)
    p.text('BAY 2', 370, 340, 30, col=(0.95, 0.85, 0.4, 1), font='Archivo Black')
    p.rect(980, 410, 190, 310, fill=hexc('#394048'), lw=6)
    p.poly([(980, 410), (1090, 400), (1090, 724), (980, 720)], fill=hexc('#6b727a'), lw=5)                 # door leaf swung open
    _grad(c, 1090, 412, 78, 306, hexc('#f0c26a'), hexc('#8a5a2a'))                                          # warm inside
    p.glow(1130, 560, 300, (1, 0.8, 0.45), 0.45)
    p.rect(985, 380, 180, 24, fill=hexc('#2a8f4a'), lw=3.5); p.text('STAFF ONLY', 1075, 392, 18, col=(1, 1, 1, 1), font='Archivo Black')
    # lamp + dumpsters buried + snow ground
    lamp(p, 760, 740, on=True, h=380)
    _grad(c, 0, 720, W, 180, hexc('#dfe7ee'), hexc('#aebccc'))
    p.line(0, 720, W, 720, lw=4)
    p.rect(1230, 600, 240, 140, fill=hexc('#2f6a4a'), lw=5); p.rect(1222, 586, 256, 20, fill=hexc('#245238'), lw=4)
    mound(p, 1190, 760, 330, 100); mound(p, 60, 780, 360, 80); mound(p, 600, 800, 300, 50)
    p.shade(0, 700, W, 200, top=(0.4, 0.5, 0.7, 0), bot=(0.1, 0.15, 0.3, 0.2))
    # chalk arrows + notes on the wall
    chalk = (0.97, 0.97, 0.92, 0.9)
    for (ax, ay) in ((700, 520), (880, 540)):
        p.poly([(ax, ay), (ax + 80, ay)], lw=8, closed=False, ink=chalk, wob=1.6)
        p.poly([(ax + 56, ay - 22), (ax + 84, ay), (ax + 56, ay + 22)], lw=8, closed=False, ink=chalk, wob=1.6)
        p.ellipse(ax + 130, ay + 8, 12, 9, fill=chalk, lw=0); p.poly([(ax + 141, ay + 6), (ax + 141, ay - 34), (ax + 166, ay - 26)], lw=5, closed=False, ink=chalk, wob=1)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.07, 0.12), bot=(0, 0.02, 0.07, 0.2))
    return s


def route_map():
    """Map-style aerial: Maple Close (left) to Westgate Mall (right) through back gardens. Route + dots drawn per-frame."""
    s, c, p = _bg(hexc('#e9edf0'))
    r = random.Random(21)
    for gx in range(0, 1600, 100):
        for gy in range(40, 900, 100):
            if r.random() < 0.82:
                p.rect(gx + 8, gy + 8, 84, 84, fill=hexc(r.choice(['#d3d9de', '#cdd3d9', '#dde1e5'])), lw=2.2)
                for _ in range(4):
                    c.set_source_rgba(1, 1, 1, 0.9); c.arc(gx + r.uniform(10, 90), gy + r.uniform(10, 90), r.uniform(3, 7), 0, 6.3); c.fill()
    p.rect(1240, 210, 330, 470, fill=hexc('#b8c0d0'), lw=5)                  # mall
    p.hatch(1240, 210, 330, 470, gap=14, a=0.1)
    p.text('WESTGATE', 1405, 400, 50, col=DARK, font='Anton'); p.text('MALL', 1405, 460, 50, col=DARK, font='Anton')
    p.rect(100, 380, 120, 90, fill=hexc('#d8bfae'), lw=4); p.text('No. 4', 160, 425, 28, col=(0.35, 0.2, 0.2, 1), font='Archivo Black')
    for pts in (((100, 480), (1300, 480)), ((240, 130), (240, 800)), ((640, 130), (640, 800)), ((1040, 130), (1040, 800))):
        p.line(pts[0][0], pts[0][1], pts[1][0], pts[1][1], lw=22, ink=(0.74, 0.77, 0.8, 1), wob=0.4)
    p.glow(800, 450, 800, (0.85, 0.92, 1), 0.08)
    return s


ROUTE = [(160, 425), (190, 330), (330, 330), (330, 560), (520, 560), (520, 250), (730, 250), (730, 640), (940, 640), (940, 360), (1130, 360), (1240, 420)]
STOPS = [(190, 330, 'DAY 104 · GARAGE'), (330, 560, 'DAY 105 · SHED'), (520, 250, 'DAY 106 · CHURCH HALL'), (730, 640, 'DAY 107 · CARAVAN'), (1130, 360, 'DAY 108 · LOADING BAY')]


# ======================================================================= CARDS
def card_supplies90():
    s, c, p = _bg(CREAM)
    p.text('SUPPLIES · DAY 90 · No. 4 MAPLE CLOSE', W / 2, 100, 56, col=DARK, font='Anton')
    rows = [('Carried from Pier 4', '6,400 cal'), ("Mrs. Okafor's pantry + Arthur's cellar", '71,600 cal'), ('TOTAL', '78,000 cal'),
            ('Three people at 1,200 cal each', '3,600 / day'), ('78,000 ÷ 3,600', '21.7 days'), ('Coal in the bunker', '120 kg')]
    y = 210
    for name, v in rows:
        big = name == 'TOTAL'
        p.text(name, 250, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1350, y, 46 if big else 42, col=RED if big else (0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 78
    p.line(250, y - 30, 1350, y - 30, lw=3)
    p.text('The food clock says: day 111.  The fire: 2 kg an hour, 6 hours a night = 10 nights.', W / 2, y + 40, 32, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    return s


def card_log():
    s, c, p = _bg(CREAM)
    p.text("THE SHOVELLER'S LOG · DAYS 91–96", W / 2, 100, 56, col=DARK, font='Anton')
    rows = [('Starts', '06:00 sharp'), ('Works for', '41 minutes'), ('Path', '31 m × 1.2 m'), ('Snow cleared (14 cm morning)', '5.2 m³ ≈ 1 tonne'),
            ('Days off', 'none'), ('When done', 'looks at the door for 10 s')]
    y = 210
    for name, v in rows:
        p.text(name, 270, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1330, y, 42, col=(0.15, 0.3, 0.55, 1), font='Anton', anchor='r')
        y += 78
    p.line(270, y - 30, 1330, y - 30, lw=3)
    p.text('31 × 1.2 × 0.14 = 5.2 m³.  About a tonne of snow, every single morning.', W / 2, y + 44, 34, col=RED, font='Archivo Black')
    return s


def card_gate():
    s, c, p = _bg(CREAM)
    p.text('AT THE GATE · INFECTED COUNTED FROM THE LOFT', W / 2, 90, 50, col=DARK, font='Anton')
    data = [(92, 0), (93, 3), (94, 5), (95, 9), (96, 17), (102, 41)]
    base = 780
    for k, (d, n) in enumerate(data):
        x = 170 + k * 230
        h = n * 11
        p.rect(x, base - h - 2, 140, h + 2, fill=hexc('#c9453b' if n > 15 else '#d9a23a'), lw=4)
        p.text(str(n), x + 70, base - h - 36, 46, col=DARK, font='Anton')
        p.text(f'DAY {d}', x + 70, base + 34, 26, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    p.line(120, base + 2, 1500, base + 2, lw=4)
    p.text('A clean path is the easiest road in the street.', W / 2, 850, 32, col=RED, font='Archivo Black')
    return s


def card_decision():
    s, c, p = _bg(CREAM)
    p.text('DAY 102 · STAY OR GO', W / 2, 100, 60, col=DARK, font='Anton')
    rows = [('Food left (78,000 − 12 days × 3,600)', '34,800 cal'), ('Coal', 'gone on Day 100'), ('Inside the house, no fire', '3 °C'),
            ('Infected at the gate', '41'), ('What 3 backpacks can carry', '18,000 cal'), ('Left in the cellar for the next person', '16,800 cal')]
    y = 210
    for name, v in rows:
        p.text(name, 230, y, 34, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1370, y, 42, col=(0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 76
    p.line(230, y - 30, 1370, y - 30, lw=3)
    p.text('18,000 ÷ 3,600 = 5 days of food. Westgate Mall is 3.4 km away.', W / 2, y + 44, 38, col=RED, font='Anton')
    return s


def card_route():
    s, c, p = _bg(CREAM)
    p.text('MAPLE CLOSE → WESTGATE MALL', W / 2, 100, 58, col=DARK, font='Anton')
    rows = [('Distance, back gardens only', '3.4 km'), ('Five days at', '680 m a day'), ('Nights', 'garage · shed · church hall · caravan'),
            ('Leave', '04:50, before the shovel'), ('Food carried', '18,000 cal = 5 days')]
    y = 220
    for name, v in rows:
        p.text(name, 250, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1360, y, 40, col=(0.15, 0.3, 0.55, 1), font='Anton', anchor='r')
        y += 80
    p.line(250, y - 30, 1360, y - 30, lw=3)
    p.text('3.4 km ÷ 5 days = 680 metres. Every night, a roof.', W / 2, y + 44, 40, col=RED, font='Anton')
    return s


def card_rule(n, title, line, tag=''):
    s, c, p = _bg(CREAM)
    p.text(f'RULE {n}', W / 2, 260, 70, col=RED, font='Anton')
    p.text(title, W / 2, 400, 84, col=DARK, font='Anton')
    p.text(line, W / 2, 520, 38, col=(0.35, 0.33, 0.33, 1), font='Archivo Black')
    if tag:
        p.text(tag, W / 2, 600, 30, col=(0.5, 0.45, 0.4, 1), font='Archivo Black')
    return s
