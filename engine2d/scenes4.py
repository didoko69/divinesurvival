"""S3E3 backgrounds: rooftop crossing, gap POV, rooftop route aerial, Pier 4 (dusk + dawn), the crane cab,
the school bus (interior, driver cab, window, exterior at a stop, aerial of the loop), cards. 1600x900 coords."""
import math, random
import cairocffi as cairo
from ink import Pen, hexc, INK
from scenes import _bg, skyline, W, H, SS, CREAM
from scenes3 import _grad

RED = (0.75, 0.15, 0.12, 1)
DARK = (0.12, 0.11, 0.12, 1)


def brick(p, x, y, w, h, col='#7a4f43', a=0.4):
    p.rect(x, y, w, h, fill=hexc(col), lw=4)
    r = random.Random(int(x + y))
    for row, yy in enumerate(range(int(y) + 18, int(y + h), 18)):
        p.line(x, yy, x + w, yy, lw=1.2, ink=(0.08, 0.04, 0.04, a))
        for xx in range(int(x) + (row % 2) * 24, int(x + w), 48):
            p.line(xx, yy - 18, xx, yy, lw=1.1, ink=(0.08, 0.04, 0.04, a * 0.8))
    p.hatch(x, y, w, h, gap=12, a=0.08)


def sky_dusk(c, bot=560):
    _grad(c, 0, 0, W, bot, hexc('#27355f'), hexc('#e39a62'))


# ======================================================================= ROOFTOPS
def roofs_gap(mood='dusk', gx0=600, gx1=1000, gapdepth=True):
    """Side-on view of two roofs and the alley gap between them. Characters stand on y~690. Ladder bridge is per-frame."""
    s, c, p = _bg(hexc('#1a1c26'))
    if mood == 'dusk':
        sky_dusk(c)
    elif mood == 'day':
        _grad(c, 0, 0, W, 560, hexc('#8fb4cc'), hexc('#e6e1cf'))
    else:
        _grad(c, 0, 0, W, 560, hexc('#0b1124'), hexc('#2e3b66'))
    skyline(p, 0, 250, W, 330, seed=31, lit=0.06 if mood != 'day' else 0, fires=False)
    c.rectangle(0, 250, W, 330)
    c.set_source_rgba(*{'dusk': (0.9, 0.55, 0.35, 0.42), 'day': (0.85, 0.88, 0.85, 0.5), 'night': (0.05, 0.08, 0.2, 0.2)}[mood])
    c.fill()
    # river glint + a far tower
    p.rect(1380, 180, 90, 380, fill=hexc('#2a2f48'), lw=4)
    p.line(1425, 180, 1425, 80, lw=4)
    # gap trench: dark alley depth with fire escapes and facing wall edges
    _grad(c, gx0, 700, gx1 - gx0, 200, hexc('#14121a'), hexc('#06060a'))
    r = random.Random(4)
    for k in range(5):
        y = 740 + k * 32
        p.line(gx0 + 10, y, gx0 + 90 + r.randint(0, 40), y + 22, lw=3.5, ink=(0.3, 0.28, 0.3, 0.7))
        p.line(gx1 - 10, y + 10, gx1 - 80 - r.randint(0, 40), y + 30, lw=3.5, ink=(0.3, 0.28, 0.3, 0.7))
    for k in range(6):
        x = gx0 + 70 + k * 56
        for dx in (-5, 5):
            c.set_source_rgba(0.9, 0.2, 0.18, r.uniform(0.15, 0.55))
            c.arc(x + dx + r.uniform(-8, 8), 870 + r.uniform(-8, 10), 2.4, 0, 6.3); c.fill()
    # left roof
    brick(p, -30, 740, gx0 + 30, 200, '#6f463c')
    p.rect(-30, 690, gx0 + 50, 54, fill=hexc('#a89488'), lw=5)       # parapet face
    for xx in range(0, gx0, 120):
        p.rect(xx + 30, 780, 54, 70, fill=hexc('#151824' if mood != 'dusk' else '#2a2230'), lw=3)
        p.rect(xx + 30, 780, 54, 70, fill=None, lw=3)
    _grad(c, -30, 610, gx0 + 40, 84, hexc('#5a5961'), hexc('#43424b'))
    p.line(-30, 610, gx0 + 10, 610, lw=3)
    for _ in range(80):
        c.set_source_rgba(0.85, 0.85, 0.8, r.uniform(0.07, 0.2)); c.arc(r.uniform(0, gx0), r.uniform(620, 690), r.uniform(1, 2.2), 0, 6.3); c.fill()
    # right roof
    brick(p, gx1, 740, W - gx1 + 30, 200, '#7d5648')
    p.rect(gx1 - 20, 690, W - gx1 + 50, 54, fill=hexc('#a89488'), lw=5)
    for xx in range(gx1 + 40, W, 130):
        p.rect(xx, 780, 56, 70, fill=hexc('#151824' if mood != 'dusk' else '#2a2230'), lw=3)
    _grad(c, gx1 - 20, 610, W - gx1 + 40, 84, hexc('#5a5961'), hexc('#43424b'))
    p.line(gx1 - 20, 610, W + 10, 610, lw=3)
    for _ in range(80):
        c.set_source_rgba(0.85, 0.85, 0.8, r.uniform(0.07, 0.2)); c.arc(r.uniform(gx1, W), r.uniform(620, 690), r.uniform(1, 2.2), 0, 6.3); c.fill()
    # props left: stair hut + vent + AC
    p.rect(-20, 380, 220, 232, fill=hexc('#8c8378'), lw=5)
    p.hatch(-20, 380, 220, 232, gap=10, a=0.12)
    p.rect(50, 470, 90, 142, fill=hexc('#4a5a63'), lw=4)
    p.rect(-30, 366, 240, 22, fill=hexc('#5c554f'), lw=4)
    p.rect(290, 520, 120, 90, fill=hexc('#8f969a'), lw=4)
    for k in range(5):
        p.line(300, 535 + k * 15, 400, 535 + k * 15, lw=1.8, ink=(0.1, 0.1, 0.12, 0.6))
    p.ellipse(350, 520, 52, 12, fill=hexc('#6d7478'), lw=3.5)
    p.rect(450, 560, 34, 50, fill=hexc('#9a9188'), lw=3.5)
    # props right: water tank on legs, antenna, vent pipes
    for lx in (1190, 1260, 1330, 1400):
        p.line(lx, 450, lx - (lx - 1295) * 0.1, 610, lw=6)
    p.rect(1170, 340, 250, 130, fill=hexc('#8b6a4f'), lw=5)
    for xx in range(1190, 1420, 36):
        p.line(xx, 342, xx, 468, lw=2, ink=(0.1, 0.05, 0.03, 0.5))
    p.poly([(1160, 340), (1295, 280), (1430, 340)], fill=hexc('#5c4a3c'), lw=5)
    p.line(1100, 610, 1100, 330, lw=4); p.line(1070, 360, 1130, 360, lw=3); p.line(1080, 400, 1120, 400, lw=3)
    for vx in (1040, 1500):
        p.rect(vx, 540, 22, 70, fill=hexc('#7d7f84'), lw=3.5); p.ellipse(vx + 11, 540, 18, 7, fill=hexc('#5d5f64'), lw=3)
    # edge shadows + dusk rim light
    p.shade(0, 610, W, 90, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.18))
    if mood == 'dusk':
        p.glow(800, 560, 700, (1, 0.62, 0.3), 0.14)
    return s


def gap_pov():
    """Looking straight down the gap between two buildings: walls converge to the alley, far below."""
    s, c, p = _bg(hexc('#07080c'))
    ox0, oy0, ox1, oy1 = -60, -60, 1660, 960
    ix0, iy0, ix1, iy1 = 640, 330, 960, 560
    for pts, col in (([(ox0, oy0), (ix0, iy0), (ix0, iy1), (ox0, oy1)], '#4a3128'),
                     ([(ox1, oy0), (ix1, iy0), (ix1, iy1), (ox1, oy1)], '#3d2c27'),
                     ([(ox0, oy0), (ox1, oy0), (ix1, iy0), (ix0, iy0)], '#271a17'),
                     ([(ox0, oy1), (ox1, oy1), (ix1, iy1), (ix0, iy1)], '#1a1210')):
        p.poly(pts, fill=hexc(col), lw=4)
    for k in range(1, 11):                    # floors as bands down the left and right walls
        f = 1 - 0.66 ** k
        x0 = ox0 + (ix0 - ox0) * f; x1 = ox1 + (ix1 - ox1) * f
        y0 = oy0 + (iy0 - oy0) * f; y1 = oy1 + (iy1 - oy1) * f
        p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=None, lw=2.4, ink=(0, 0, 0, 0.6), wob=0.8)
        for sx, xx in ((0, x0), (1, x1)):
            wy0 = y0 + (y1 - y0) * 0.3
            wy1 = y0 + (y1 - y0) * 0.55
            p.rect(xx - 12 if sx else xx - 2, wy0, 14, max(3, wy1 - wy0), fill=hexc('#10131c'), lw=1.4)
    # alley floor at the bottom: bins, a car roof, tiny shapes
    _grad(c, ix0, iy0, ix1 - ix0, iy1 - iy0, hexc('#111119'), hexc('#1d1b24'))
    r = random.Random(9)
    for _ in range(50):
        x, y = r.uniform(ix0 + 6, ix1 - 8), r.uniform(iy0 + 8, iy1 - 8)
        c.set_source_rgba(0.55, 0.65, 0.52, 0.65); c.arc(x, y, 2.6, 0, 6.3); c.fill()
        c.set_source_rgba(0.9, 0.2, 0.18, 0.9); c.arc(x - 1, y - 1, 0.9, 0, 6.3); c.fill()
    p.rect(ix0 + 40, iy0 + 50, 70, 36, fill=hexc('#5c3a38'), lw=2.5)
    p.glow(800, 450, 220, (0.2, 0.3, 0.5), 0.18)
    p.shade(0, 0, W, H, top=(0, 0, 0, 0), bot=(0, 0, 0, 0.0))
    return s


def roofs_aerial2():
    """Top-down plan: nine roofs from Carver Street (1) to the dock road, then Pier 4 on the river."""
    s, c, p = _bg(hexc('#151a28'))
    r = random.Random(5)
    # street grid between roofs
    for (x, y, w, h) in ((-10, 300, 1620, 60), (-10, 560, 1620, 60)):
        p.rect(x, y, w, h, fill=hexc('#202637'), lw=0)
    # river bottom
    p.poly([(-10, 735), (400, 760), (800, 730), (1200, 770), (1610, 740), (1610, 910), (-10, 910)], fill=hexc('#1f4a78'), lw=5, wob=2)
    for k in range(14):
        p.line(r.uniform(0, 1500), r.uniform(780, 890), r.uniform(0, 1500) + 80, r.uniform(780, 890), lw=2, ink=(0.7, 0.85, 1, 0.25))
    rects = [(70, 110, 230, 170), (350, 150, 170, 140), (580, 100, 210, 170), (850, 170, 170, 130), (1070, 120, 200, 170),
             (1310, 200, 210, 160), (1290, 410, 210, 140), (1030, 390, 190, 150), (760, 420, 200, 140)]
    cols = ['#6f7a4f', '#5a5760', '#6a5a52', '#5c5f68', '#625a56', '#585c66', '#645c58', '#5a5f60', '#625d5a']
    for k, ((x, y, w, h), col) in enumerate(zip(rects, cols)):
        p.rect(x, y, w, h, fill=hexc(col), lw=5)
        p.hatch(x, y, w, h, gap=10, a=0.12)
        for _ in range(3):
            p.rect(x + r.randint(14, int(w) - 56), y + r.randint(12, int(h) - 40), r.randint(24, 44), r.randint(18, 30), fill=hexc('#454d5a'), lw=2.5)
        p.ellipse(x + 30, y + 28, 24, 24, fill=hexc('#1a1d2a'), lw=3)
        p.text(str(k + 1), x + 30, y + 28, 30, col=(1, 0.9, 0.5, 1), font='Luckiest Guy')
    names = {0: 'CARVER ST', 2: 'HOTEL', 6: 'RESTAURANT', 8: 'DOCK RD'}
    for k, nm in names.items():
        x, y, w, h = rects[k]
        p.text(nm, x + w / 2 + 14, y + h - 24, 20, col=(1, 1, 1, 0.55), font='Archivo Black')
    # roof 1 garden: green + barrels
    x, y, w, h = rects[0]
    p.rect(x + 100, y + 70, 100, 70, fill=hexc('#4f8a48'), lw=3)
    # pier 4
    p.rect(560, 700, 90, 30, fill=hexc('#b0875a'), lw=4)
    p.rect(582, 730, 46, 150, fill=hexc('#a47c52'), lw=4)
    for k in range(7):
        p.line(582, 745 + k * 20, 628, 745 + k * 20, lw=1.6, ink=(0.2, 0.1, 0.05, 0.6))
    p.text('PIER 4', 605, 690, 26, col=(1, 0.5, 0.35, 1), font='Luckiest Guy')
    return s, rects


# ======================================================================= PIER 4 + CAB
def pier(mood='dusk'):
    """Pier 4, front on: river behind, rail along the deck edge, ticket hut left, crane right, 4 sign centre. Deck y 640..900."""
    s, c, p = _bg(hexc('#10131e'))
    if mood == 'dusk':
        _grad(c, 0, 0, W, 470, hexc('#241d3f'), hexc('#e08a58'))
    else:
        _grad(c, 0, 0, W, 470, hexc('#6f7c88'), hexc('#c6ccd0'))
    # far bank
    r = random.Random(23)
    x = -20
    while x < W:
        bw = r.randint(60, 150); bh = r.randint(50, 200)
        p.rect(x, 470 - bh, bw, bh + 4, fill=hexc('#1b1626' if mood == 'dusk' else '#8a949c'), lw=2.5, ink=(0.05, 0.05, 0.08, 1))
        for wy in range(int(470 - bh) + 10, 460, 20):
            for wx in range(int(x) + 8, int(x + bw) - 10, 18):
                if r.random() < 0.06 and mood == 'dusk':
                    c.set_source_rgba(1, 0.8, 0.45, 0.8); c.rectangle(wx, wy, 6, 8); c.fill()
        x += bw + r.randint(-5, 5)
    if mood == 'dawn':
        c.rectangle(0, 250, W, 230); c.set_source_rgba(0.85, 0.88, 0.9, 0.5); c.fill()
    # river
    _grad(c, 0, 470, W, 180, hexc('#241a32' if mood == 'dusk' else '#586c7e'), hexc('#0a0912' if mood == 'dusk' else '#2c3a48'))
    for k in range(26):
        y = 480 + k * 7
        xx = r.uniform(0, W)
        p.line(xx, y, xx + r.uniform(60, 200), y, lw=1.8, ink=((1, 0.8, 0.55, 0.14 + 0.2 * (1 - k / 26)) if mood == 'dusk' else (1, 1, 1, 0.22)))
    if mood == 'dusk':
        p.glow(800, 470, 700, (1, 0.6, 0.3), 0.2)
    # ticket hut (left)
    p.rect(40, 330, 360, 330, fill=hexc('#6d7a82' if mood == 'dusk' else '#8e989e'), lw=5)
    p.hatch(40, 330, 360, 330, gap=10, a=0.1)
    p.poly([(20, 330), (220, 270), (420, 330)], fill=hexc('#4b4f58'), lw=5)
    p.rect(80, 400, 130, 90, fill=hexc('#11141f'), lw=4)
    p.rect(250, 400, 100, 260, fill=hexc('#3a4a52'), lw=4)
    p.text('TICKETS', 145, 370, 22, col=(0.95, 0.9, 0.75, 1), font='Archivo Black')
    # crane (right)
    for dx in (0, 70):
        p.line(1330 + dx, 650, 1330 + dx * 0.6 + 20, 120, lw=11, ink=(0.07, 0.05, 0.1, 1))
    for k in range(9):
        p.line(1330 + k * 2, 650 - k * 62, 1400 - k * 6, 650 - k * 62 - 34, lw=3, ink=(0.07, 0.05, 0.1, 1))
    p.line(1180, 150, 1580, 130, lw=11, ink=(0.07, 0.05, 0.1, 1))
    p.rect(1450, 400, 120, 96, fill=hexc('#3a3340' if mood == 'dusk' else '#60666e'), lw=5)    # cab
    p.rect(1468, 418, 84, 50, fill=hexc('#11141f'), lw=3)
    p.rect(1180, 150, 30, 26, fill=hexc('#2a2430'), lw=3)       # lamp housing at jib tip (lit per frame)
    # rail + deck
    _grad(c, 0, 640, W, 260, hexc('#8a6a48' if mood == 'dusk' else '#8d7a62'), hexc('#4e3a28' if mood == 'dusk' else '#625444'))
    for k in range(14):
        y = 640 + (k / 14) ** 1.6 * 260
        p.line(0, y, W, y, lw=2.2, ink=(0.12, 0.07, 0.03, 0.55))
    for xx in range(-60, W + 60, 130):
        p.line(xx, 640, xx - 40 + (xx - 800) * 0.18, 900, lw=1.4, ink=(0.12, 0.07, 0.03, 0.4))
    p.line(0, 640, W, 640, lw=4)
    # railing with a gap where the ferry docks
    for xx in list(range(10, 700, 60)) + list(range(1010, 1300, 60)):
        p.line(xx, 560, xx, 645, lw=6, ink=(0.12, 0.1, 0.1, 1))
    p.line(0, 570, 700, 570, lw=5); p.line(0, 600, 700, 600, lw=3.5)
    p.line(1010, 570, 1320, 570, lw=5); p.line(1010, 600, 1320, 600, lw=3.5)
    for bx in (720, 990):
        p.rect(bx - 16, 600, 32, 44, fill=hexc('#2a2a2e'), lw=4)
    # the sign
    p.line(860, 650, 860, 480, lw=8)
    p.rect(760, 400, 200, 120, fill=hexc('#2c5c8e'), lw=6)
    p.text('4', 860, 462, 96, col=(1, 1, 1, 1), font='Luckiest Guy')
    p.text('PIER', 860, 420, 22, col=(1, 0.95, 0.8, 1), font='Archivo Black')
    # bollards + crate stack + rope
    for bx in (140, 1240):
        p.rect(bx - 18, 770, 36, 46, fill=hexc('#2a2a2e'), lw=4); p.ellipse(bx, 770, 20, 7, fill=hexc('#3a3a40'), lw=3)
    p.rect(1060, 720, 110, 80, fill=hexc('#a0784a'), lw=4); p.rect(1088, 664, 84, 60, fill=hexc('#8f683d'), lw=4)
    p.hatch(0, 640, W, 260, gap=14, a=0.06, ang=0.4)
    if mood == 'dusk':
        p.shade(0, 640, W, 260, top=(0, 0, 0, 0), bot=(0, 0, 0, 0.25))
    return s


def cab():
    """Inside the crane's control cab: Temi's den. Window onto the river left, blanket nest, maps taped to every wall."""
    s, c, p = _bg(hexc('#3c3a3a'))
    p.rect(0, 0, W, 640, fill=hexc('#6f6a62'), lw=0)
    p.hatch(0, 0, W, 640, gap=14, a=0.1)
    # window with river view
    p.rect(70, 90, 560, 330, fill=hexc('#2a2740'), lw=8)
    _grad(c, 80, 100, 540, 150, hexc('#2d2850'), hexc('#d98c58'))
    _grad(c, 80, 250, 540, 160, hexc('#2a2038'), hexc('#0a0912'))
    for k in range(8):
        p.line(110 + k * 60, 275 + k * 16, 190 + k * 60, 275 + k * 16, lw=2, ink=(1, 0.8, 0.55, 0.25))
    p.line(350, 90, 350, 420, lw=6); p.line(70, 255, 630, 255, lw=6)
    p.glow(400, 250, 260, (1, 0.7, 0.4), 0.2)
    # maps and drawings (Temi draws maps)
    r = random.Random(12)
    for k in range(9):
        x, y = 700 + (k % 3) * 250 + r.randint(-14, 14), 60 + (k // 3) * 160 + r.randint(-10, 10)
        w, h = r.randint(170, 220), r.randint(120, 150)
        p.poly([(x, y), (x + w, y + r.randint(-6, 6)), (x + w + 4, y + h), (x - 3, y + h - 4)], fill=hexc(r.choice(['#efe4c6', '#e6dbb8', '#f2ecd8'])), lw=3, wob=1.5)
        pts = [(x + 16 + j * (w - 36) / 4, y + 22 + r.randint(0, int(h) - 50)) for j in range(5)]
        p.poly(pts, lw=3, closed=False, ink=(0.75, 0.2, 0.15, 0.9), wob=1.2)
        for q in pts[::2]:
            p.rect(q[0] - 7, q[1] - 6, 14, 12, fill=hexc('#a3bcd8'), lw=2)
    p.text('4', 1180, 360, 70, col=(0.75, 0.15, 0.12, 0.95), font='Luckiest Guy')
    # floor
    _grad(c, 0, 640, W, 260, hexc('#4a4038'), hexc('#2a231e'))
    for k in range(8):
        p.line(0, 660 + k * 36, W, 660 + k * 36, lw=1.8, ink=(0, 0, 0, 0.35))
    p.line(0, 640, W, 640, lw=5)
    # nest: blanket + pillow + biscuit tins + lantern
    p.poly([(110, 760), (520, 740), (600, 840), (60, 860)], fill=hexc('#a55c4a'), lw=5, wob=2)
    for k in range(6):
        p.line(120 + k * 68, 760 + (k % 2) * 6, 110 + k * 78, 856, lw=2, ink=(0.4, 0.15, 0.1, 0.6))
    p.ellipse(180, 746, 60, 24, fill=hexc('#e9d9c4'), lw=4)
    for k, (tx, ty) in enumerate(((800, 800), (900, 810), (990, 795))):
        p.rect(tx - 36, ty - 40, 72, 50, fill=hexc(['#b83c33', '#d9a53a', '#3c78b0'][k]), lw=4)
        p.ellipse(tx, ty - 40, 36, 9, fill=hexc('#d8d4c8'), lw=3)
    p.rect(1190, 780, 54, 70, fill=hexc('#456a4a'), lw=4)
    p.rect(1196, 760, 42, 22, fill=hexc('#2f4a33'), lw=3)
    p.glow(1217, 800, 420, (1, 0.8, 0.45), 0.35)
    p.rect(1300, 640, 280, 210, fill=hexc('#53483f'), lw=5)       # desk of old controls
    for k in range(6):
        p.ellipse(1340 + k * 38, 700, 12, 12, fill=hexc(['#b83c33', '#3c78b0', '#d9a53a'][k % 3]), lw=3)
    p.line(1560, 640, 1520, 520, lw=8)
    p.ellipse(1520, 514, 16, 16, fill=hexc('#2a2a2e'), lw=4)
    p.shade(0, 0, W, H, top=(0, 0, 0, 0.2), bot=(0, 0, 0, 0.2))
    return s


# ======================================================================= THE BUS
VPX, VPY = 800, 400


def BX(f, u):
    return 800 + u * (840 * (1 - f) + 240 * f)


def BY(f, v):
    top = -40 * (1 - f) + 290 * f
    bot = 940 * (1 - f) + 560 * f
    return top + v * (bot - top)


def Bq(f0, f1, u0, u1, v0, v1):
    """Quad on a side wall (u fixed) or box face, spanning depth f0..f1 and vertical v0..v1."""
    return [(BX(f0, u0), BY(f0, v0)), (BX(f1, u1), BY(f1, v0)), (BX(f1, u1), BY(f1, v1)), (BX(f0, u0), BY(f0, v1))]


def window_quad(side, f0, f1):
    u = -1.0 if side < 0 else 1.0
    return Bq(f0, f1, u, u, 0.1, 0.46)


def bus_in():
    """Inside a yellow school bus looking toward the front. Aisle in the middle, seats both sides, frosted windows.
    Frozen driver is a per-frame overlay at the left front seat (driver()), so the base stays reusable."""
    s, c, p = _bg(hexc('#222a2f'))
    # ceiling
    p.poly(Bq(0, 1, -1, 1, 0, 0) + [(BX(1, 1), BY(1, 0)), (BX(1, -1), BY(1, 0))][:0], fill=hexc('#a89d86'), lw=4)
    p.poly([(BX(0, -1), BY(0, 0)), (BX(0, 1), BY(0, 0)), (BX(1, 1), BY(1, 0)), (BX(1, -1), BY(1, 0))], fill=hexc('#8c8878'), lw=4)
    for k in range(5):                         # roof ribs + lights
        f = 1 - 0.68 ** (k + 0.3)
        p.line(BX(f, -1), BY(f, 0), BX(f, 1), BY(f, 0), lw=max(2, 7 - k * 1.2), ink=(0.2, 0.2, 0.2, 0.7))
        p.rect(BX(f, -0.12), BY(f, 0) + 2, 0.24 * (840 * (1 - f) + 240 * f), 10 * (1 - f) + 5, fill=hexc('#cfc9b4'), lw=2.5)
    # side walls (yellow upper, grey lower) in perspective
    for sd in (-1, 1):
        p.poly([(BX(0, sd), BY(0, 0)), (BX(1, sd), BY(1, 0)), (BX(1, sd), BY(1, 1)), (BX(0, sd), BY(0, 1))],
               fill=hexc('#d9a21f' if sd < 0 else '#c9951c'), lw=4)
        p.poly([(BX(0, sd), BY(0, 0.62)), (BX(1, sd), BY(1, 0.62)), (BX(1, sd), BY(1, 1)), (BX(0, sd), BY(0, 1))], fill=hexc('#4d5560'), lw=3)
    # windows along both walls (per seat row) with snowy world outside
    f_edges = [1 - 0.74 ** k for k in (0.4, 1.4, 2.4, 3.4, 4.4, 5.6, 7.2)]
    for sd in (-1, 1):
        for a, b in zip(f_edges, f_edges[1:]):
            f0, f1 = a + (b - a) * 0.06, b - (b - a) * 0.06
            q = window_quad(sd, f0, f1)
            p.poly(q, fill=hexc('#a9bccb'), lw=4.5, wob=0.8)
            # snow world: grey sky upper, snow bank lower, hazy buildings
            c.save(); c.move_to(*q[0]); [c.line_to(*pt) for pt in q[1:]]; c.close_path(); c.clip()
            xs = [pt[0] for pt in q]; ys = [pt[1] for pt in q]
            g = cairo.LinearGradient(0, min(ys), 0, max(ys))
            g.add_color_stop_rgba(0, *hexc('#7e92a6')); g.add_color_stop_rgba(0.55, *hexc('#b9c8d4')); g.add_color_stop_rgba(0.62, *hexc('#e9eff3')); g.add_color_stop_rgba(1, *hexc('#cfd9e0'))
            c.set_source(g); c.paint()
            ww = max(xs) - min(xs)
            for j in range(3):
                bxx = min(xs) + ww * (0.1 + j * 0.3)
                c.set_source_rgba(0.35, 0.42, 0.5, 0.35)
                c.rectangle(bxx, min(ys) + (max(ys) - min(ys)) * 0.15, ww * 0.18, (max(ys) - min(ys)) * 0.5); c.fill()
            for j in range(6):                                       # icicles from the top edge
                ix = min(xs) + ww * (0.08 + j * 0.16)
                p.poly([(ix, min(ys) + 2), (ix + 5, min(ys) + 2), (ix + 2, min(ys) + 8 + (j % 3) * 7)], fill=hexc('#e8f3fa'), lw=1.2, wob=0.2)
            c.restore()
            p.poly(q, fill=None, lw=5, ink=hexc('#6b5412') if sd < 0 else hexc('#5e4a10'))
    # front wall + windshield
    p.poly([(BX(1, -1), BY(1, 0)), (BX(1, 1), BY(1, 0)), (BX(1, 1), BY(1, 1)), (BX(1, -1), BY(1, 1))], fill=hexc('#8f8f88'), lw=4)
    ws = [(BX(1, -0.86), BY(1, 0.08)), (BX(1, 0.86), BY(1, 0.08)), (BX(1, 0.86), BY(1, 0.62)), (BX(1, -0.86), BY(1, 0.62))]
    p.poly(ws, fill=hexc('#bccad4'), lw=6)
    c.save(); c.move_to(*ws[0]); [c.line_to(*pt) for pt in ws[1:]]; c.close_path(); c.clip()
    g = cairo.LinearGradient(0, ws[0][1], 0, ws[2][1])
    g.add_color_stop_rgba(0, *hexc('#8fa1b2')); g.add_color_stop_rgba(0.5, *hexc('#dde6ec')); g.add_color_stop_rgba(1, *hexc('#f1f5f7'))
    c.set_source(g); c.paint()
    r = random.Random(14)
    for k in range(6):                                  # white street ahead: poles + hazy buildings
        xx = ws[0][0] + (ws[1][0] - ws[0][0]) * (0.1 + 0.15 * k)
        c.set_source_rgba(0.45, 0.52, 0.6, 0.35); c.rectangle(xx, ws[0][1] + 16, 26, 60 + r.randint(0, 20)); c.fill()
    c.set_source_rgba(0.9, 0.95, 1, 0.55)
    c.move_to(ws[0][0], ws[3][1] - 18); c.line_to(ws[1][0], ws[3][1] - 18); c.line_to(ws[1][0], ws[3][1]); c.line_to(ws[0][0], ws[3][1]); c.fill()
    c.restore()
    p.line((ws[0][0] + ws[1][0]) / 2, ws[0][1], (ws[0][0] + ws[1][0]) / 2, ws[2][1], lw=6, ink=hexc('#5a5a52'))
    # dashboard + wheel (driver side left) + route sign above windshield
    p.poly([(BX(1, -0.9), BY(1, 0.62)), (BX(1, 0.9), BY(1, 0.62)), (BX(1, 0.9), BY(1, 0.74)), (BX(1, -0.9), BY(1, 0.74))], fill=hexc('#2a2c30'), lw=4)
    p.rect(BX(1, -0.35), BY(1, 0.0), 0.7 * 240, 22, fill=hexc('#1a1a1c'), lw=3)
    p.text('ROUTE 9', 800, BY(1, 0.0) + 11, 20, col=(1, 0.75, 0.2, 1), font='Archivo Black')
    p.ellipse(BX(1, -0.45), BY(1, 0.74) + 2, 40, 12, fill=hexc('#17181b'), lw=4)
    p.rect(BX(1, 0.42), BY(1, 0.64), 54, 22, fill=hexc('#17181b'), lw=3)          # dash radio
    p.rect(BX(1, 0.42) + 4, BY(1, 0.64) + 4, 20, 8, fill=hexc('#3a7a3a'), lw=0)
    # floor + aisle runner
    p.poly([(BX(0, -1), BY(0, 1)), (BX(0, 1), BY(0, 1)), (BX(1, 1), BY(1, 1)), (BX(1, -1), BY(1, 1))], fill=hexc('#3a4046'), lw=4)
    p.poly([(BX(0, -0.2), BY(0, 1)), (BX(0, 0.2), BY(0, 1)), (BX(1, 0.2), BY(1, 1)), (BX(1, -0.2), BY(1, 1))], fill=hexc('#2c3237'), lw=3)
    for k in range(7):
        f = 1 - 0.7 ** (k * 0.7 + 0.3)
        p.line(BX(f, -0.2), BY(f, 1), BX(f, 0.2), BY(f, 1), lw=2.5, ink=(0.8, 0.85, 0.85, 0.25))
    # seat rows (far to near)
    rows = [1 - 0.74 ** k for k in (6.4, 5.4, 4.4, 3.4, 2.4, 1.4, 0.4)]
    sr = random.Random(2)
    for f in rows:
        for sd in (-1, 1):
            u0, u1 = sd * 0.26, sd * 0.66
            q = [(BX(f, u0), BY(f, 0.42)), (BX(f, u1), BY(f, 0.42)), (BX(f, u1), BY(f, 0.86)), (BX(f, u0), BY(f, 0.86))]
            p.poly(q, fill=hexc('#46535f'), lw=4.5, wob=0.8)
            hh = (q[2][1] - q[0][1])
            p.poly([(q[0][0], q[0][1]), (q[1][0], q[1][1]), (q[1][0], q[0][1] + hh * 0.09), (q[0][0], q[0][1] + hh * 0.09)], fill=hexc('#6a7886'), lw=2)
            ww = abs(q[1][0] - q[0][0])
            lo = min(q[0][0], q[1][0])
            p.hatch(lo, q[0][1], ww, hh, gap=9, a=0.1, ang=1.1)
            # frost + snow on the seat-back top
            p.poly([(lo - 4, q[0][1] - 2), (lo + ww + 4, q[0][1] - 2), (lo + ww, q[0][1] + hh * 0.11), (lo, q[0][1] + hh * 0.14)], fill=hexc('#e9f1f6'), lw=2.5, wob=1)
            for j in range(4):
                ix = lo + ww * (0.15 + j * 0.23)
                p.poly([(ix, q[0][1] + hh * 0.12), (ix + 6 * (1 - f) + 2, q[0][1] + hh * 0.12), (ix + 2, q[0][1] + hh * (0.2 + 0.08 * (j % 3)))], fill=hexc('#dcebf4'), lw=1.4, wob=0.3)
            # seat cushion below
            q2 = [(BX(f, u0), BY(f, 0.86)), (BX(f, u1), BY(f, 0.86)), (BX(f, u1), BY(f, 0.92)), (BX(f, u0), BY(f, 0.92))]
            p.poly(q2, fill=hexc('#323c46'), lw=3)
            for j in range(2):                                      # snow drifts on the floor beside the seat
                p.ellipse(BX(f, sd * (0.5 + j * 0.2)), BY(f, 0.97), 28 * (1 - f) + 6, 9 * (1 - f) + 2, fill=(0.95, 0.97, 1, 0.85), lw=1.5)
    p.glow(800, 330, 520, (0.75, 0.85, 1.0), 0.18)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.06, 0.28), bot=(0, 0.02, 0.06, 0.1))
    return s


def bus_front():
    """Close-up of the driver's cab: wheel, frozen hands, route sign, dash radio, the mirror showing the aisle."""
    s, c, p = _bg(hexc('#1c2024'))
    # windshield with hazy white street
    p.rect(60, 40, 1480, 460, fill=hexc('#b7c6d2'), lw=8)
    _grad(c, 68, 48, 1464, 444, hexc('#8497a8'), hexc('#eef3f6'))
    for k in range(8):
        x = 100 + k * 190
        c.set_source_rgba(0.4, 0.47, 0.55, 0.3); c.rectangle(x, 120 + (k % 3) * 30, 90, 160); c.fill()
    p.line(800, 40, 800, 500, lw=9, ink=hexc('#4a4a44'))
    for k in range(7):
        p.poly([(120 + k * 70, 56), (128 + k * 70, 56), (124 + k * 70, 74 + (k % 3) * 16)], fill=hexc('#e8f3fa'), lw=1.5, wob=0.3)
    # route sign + mirror
    p.rect(560, 60, 300, 44, fill=hexc('#111214'), lw=5)
    p.text('ROUTE 9  RING ROAD', 710, 82, 26, col=(1, 0.75, 0.2, 1), font='Archivo Black')
    p.rect(1180, 70, 260, 110, fill=hexc('#2a2c30'), lw=6)
    p.rect(1192, 82, 236, 86, fill=hexc('#46535f'), lw=3)
    p.rect(1230, 100, 60, 52, fill=hexc('#6a7886'), lw=3)
    # dashboard
    p.poly([(-20, 500), (1620, 500), (1620, 900), (-20, 900)], fill=hexc('#26292e'), lw=5)
    p.shade(0, 500, W, 400, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.4))
    p.rect(1000, 560, 480, 150, fill=hexc('#17181b'), lw=5)
    p.rect(1030, 585, 210, 60, fill=hexc('#243a28'), lw=3)
    p.text('FM 88.1', 1135, 612, 30, col=(0.55, 1, 0.6, 1), font='Archivo Black')
    for k in range(5):
        p.ellipse(1290 + k * 36, 612, 11, 11, fill=hexc('#6a6e74'), lw=3)
    p.rect(300, 560, 260, 80, fill=hexc('#17181b'), lw=4)
    for k in range(4):
        p.ellipse(340 + k * 60, 600, 18, 18, fill=hexc('#2f3a44'), lw=3); p.line(340 + k * 60, 600, 346 + k * 60, 590, lw=2.5, ink=(1, 0.3, 0.2, 1))
    # steering wheel
    p.ellipse(700, 800, 250, 120, fill=None, lw=22, ink=hexc('#0d0e10'), wob=0.4)
    p.ellipse(700, 800, 250, 120, fill=None, lw=9, ink=hexc('#2c3036'), wob=0.4)
    p.line(700, 800, 700, 900, lw=26, ink=hexc('#0d0e10'))
    p.ellipse(700, 800, 40, 20, fill=hexc('#1a1c20'), lw=4)
    # ice on everything
    p.poly([(-20, 500), (300, 500), (200, 530), (-20, 560)], fill=(0.9, 0.96, 1, 0.8), lw=2, wob=1.2)
    p.poly([(1000, 556), (1480, 556), (1470, 574), (1010, 570)], fill=(0.9, 0.96, 1, 0.65), lw=1.6, wob=1)
    p.glow(1135, 612, 220, (0.5, 1, 0.55), 0.2)
    p.glow(800, 300, 600, (0.8, 0.9, 1), 0.14)
    return s


def bus_window():
    """From a seat: close on a frosted window, the white street outside; faces/hands are per-frame."""
    s, c, p = _bg(hexc('#d9a21f'))
    p.hatch(0, 0, W, H, gap=18, a=0.06)
    # wall frame
    p.rect(150, 90, 1300, 640, fill=hexc('#b9c8d4'), lw=14)
    _grad(c, 164, 104, 1272, 612, hexc('#7e92a6'), hexc('#d9e3ea'))
    r = random.Random(3)
    for k in range(7):
        x = 190 + k * 180
        c.set_source_rgba(0.35, 0.42, 0.5, 0.35); c.rectangle(x, 170 + (k % 3) * 40, 110, 300 - (k % 3) * 20); c.fill()
    c.set_source_rgba(0.95, 0.97, 1, 1); c.rectangle(164, 560, 1272, 156); c.fill()
    # frost ferns around the edges
    for _ in range(40):
        x, y = r.choice([(r.uniform(170, 1430), r.uniform(110, 180)), (r.uniform(170, 1430), r.uniform(650, 710)), (r.uniform(170, 260), r.uniform(110, 710)), (r.uniform(1340, 1430), r.uniform(110, 710))])
        for a in range(3):
            ang = r.uniform(0, 6.28)
            p.line(x, y, x + math.cos(ang) * 40, y + math.sin(ang) * 40, lw=1.6, ink=(1, 1, 1, 0.8), wob=1.2)
    for k in range(9):
        p.poly([(190 + k * 150, 108), (200 + k * 150, 108), (195 + k * 150, 150 + (k % 4) * 22)], fill=hexc('#eaf4fa'), lw=2, wob=0.4)
    p.line(800, 104, 800, 716, lw=10, ink=hexc('#6b5412'))
    # seat back in the foreground
    p.poly([(-20, 800), (1620, 800), (1620, 920), (-20, 920)], fill=hexc('#46535f'), lw=6)
    p.rect(-20, 760, 1640, 60, fill=hexc('#e9f1f6'), lw=4)
    p.hatch(-20, 800, 1640, 120, gap=10, a=0.1)
    p.shade(0, 0, W, H, top=(0, 0.03, 0.08, 0.3), bot=(0, 0.02, 0.06, 0.2))
    return s


def street_stop():
    """Bus at a stop, side-on in falling snow. Bus x 220..1180, road y 780. Stop post at 1330 (sign 9). Infected wait per-frame."""
    s, c, p = _bg(hexc('#8a98a8'))
    _grad(c, 0, 0, W, 560, hexc('#6d7f92'), hexc('#cfd9e0'))
    r = random.Random(17)
    x = -20
    while x < W:                                  # snowy buildings behind
        bw = r.randint(110, 230); bh = r.randint(220, 480)
        p.rect(x, 640 - bh, bw, bh, fill=hexc(r.choice(['#7a6f6a', '#6c7480', '#80757a', '#74808a'])), lw=4)
        p.rect(x - 4, 640 - bh - 10, bw + 8, 22, fill=hexc('#f2f6f8'), lw=3, wob=1.2)
        for wy in range(int(640 - bh) + 30, 600, 44):
            for wx in range(int(x) + 16, int(x + bw) - 26, 36):
                p.rect(wx, wy, 20, 26, fill=hexc('#2b3340' if r.random() > 0.08 else '#e9c36a'), lw=2)
        x += bw + r.randint(2, 14)
    c.rectangle(0, 180, W, 460); c.set_source_rgba(0.85, 0.9, 0.93, 0.35); c.fill()
    # pavement + road with snow
    _grad(c, 0, 640, W, 260, hexc('#d7e0e6'), hexc('#aeb9c2'))
    p.line(0, 700, W, 700, lw=4)
    _grad(c, 0, 720, W, 180, hexc('#b8c0c8'), hexc('#8d949c'))
    for k in range(14):
        p.rect(60 + k * 120, 860, 70, 8, fill=hexc('#e8e3c8'), lw=0)
    for _ in range(90):
        c.set_source_rgba(1, 1, 1, r.uniform(0.3, 0.9)); c.arc(r.uniform(0, W), r.uniform(650, 900), r.uniform(2, 6), 0, 6.3); c.fill()
    for tx in (60.0, 1500.0):
        p.ellipse(tx, 770, 60, 14, fill=(0.2, 0.2, 0.25, 0.2), lw=0)
    # the bus (side view, door at the right end)
    bx0, bx1, by0, by1 = 220, 1180, 480, 770
    p.poly([(bx0, by0 + 40), (bx0 + 40, by0), (bx1 - 120, by0), (bx1 - 40, by0 + 60), (bx1, by0 + 120), (bx1, by1), (bx0, by1)], fill=hexc('#e0a923'), lw=6)
    p.rect(bx0 + 6, by0 + 190, bx1 - bx0 - 6, 22, fill=hexc('#17181b'), lw=3)       # black stripe
    p.rect(bx0 + 6, by0 + 120, bx1 - bx0 - 6, 14, fill=hexc('#17181b'), lw=3)
    p.hatch(bx0, by0, bx1 - bx0, by1 - by0, gap=12, a=0.06)
    p.shade(bx0, by0, bx1 - bx0, by1 - by0, top=(1, 1, 1, 0.08), bot=(0, 0, 0, 0.25))
    for k in range(8):
        wx = bx0 + 40 + k * 90
        p.rect(wx, by0 + 36, 74, 70, fill=hexc('#a9bccb'), lw=4)
        p.poly([(wx + 6, by0 + 40), (wx + 18, by0 + 40), (wx + 12, by0 + 56)], fill=hexc('#eaf4fa'), lw=1.2, wob=0.2)
        p.rect(wx, by0 + 30, 74, 10, fill=hexc('#f2f6f8'), lw=2.5, wob=1)
    p.poly([(bx1 - 110, by0 + 20), (bx1 - 50, by0 + 20), (bx1 - 6, by0 + 100), (bx1 - 110, by0 + 100)], fill=hexc('#a9bccb'), lw=4)
    p.rect(bx1 - 200, by0 + 30, 70, 150, fill=hexc('#1b1d22'), lw=5)      # door opening (dark inside)
    p.text('ROUTE 9', bx0 + 200, by0 + 160, 30, col=(0.1, 0.1, 0.1, 1), font='Archivo Black')
    p.text('SCHOOL BUS', bx0 + 520, by0 + 160, 30, col=(0.1, 0.1, 0.1, 1), font='Archivo Black')
    for wxx in (bx0 + 190, bx1 - 280):
        p.ellipse(wxx, by1 - 6, 64, 64, fill=hexc('#17181b'), lw=5); p.ellipse(wxx, by1 - 6, 30, 30, fill=hexc('#8e9298'), lw=3)
        p.poly([(wxx - 70, by1 - 40), (wxx + 70, by1 - 40), (wxx + 60, by1 - 10), (wxx - 60, by1 - 10)], fill=(0.95, 0.97, 1, 0.9), lw=1.5, wob=1.5)
    p.poly([(bx0 - 4, by0 - 8), (bx1 - 120, by0 - 8), (bx1 - 130, by0 + 12), (bx0 + 20, by0 + 18)], fill=hexc('#f2f6f8'), lw=3, wob=1.2)
    p.glow(bx1 - 60, by0 + 130, 120, (1, 0.9, 0.6), 0.5)                    # headlamp
    # bus stop post
    p.line(1330, 780, 1330, 440, lw=9)
    p.rect(1280, 400, 100, 78, fill=hexc('#2c5c8e'), lw=5)
    p.text('9', 1330, 446, 56, col=(1, 1, 1, 1), font='Luckiest Guy')
    p.poly([(1272, 394), (1388, 394), (1380, 372), (1280, 372)], fill=hexc('#f2f6f8'), lw=3, wob=1)
    p.glow(800, 200, 700, (0.9, 0.95, 1), 0.12)
    return s


def bus_aerial():
    """Top-down: the loop of Route 9 round four blocks in snow. Bus + followers are per-frame."""
    s, c, p = _bg(hexc('#e7edf1'))
    r = random.Random(6)
    blocks = [(120, 90, 360, 200), (560, 90, 440, 200), (1080, 90, 400, 200), (120, 370, 360, 190), (560, 370, 440, 190),
              (1080, 370, 400, 190), (120, 640, 360, 190), (560, 640, 440, 190), (1080, 640, 400, 190)]
    for (x, y, w, h) in blocks:
        p.rect(x, y, w, h, fill=hexc(r.choice(['#c7ced4', '#bfc5cb', '#cdd2d6'])), lw=4)
        for _ in range(8):
            p.rect(x + r.randint(10, int(w) - 70), y + r.randint(10, int(h) - 50), r.randint(36, 60), r.randint(26, 40), fill=hexc('#9aa3ad'), lw=2.5)
        for _ in range(40):
            c.set_source_rgba(1, 1, 1, 0.9); c.arc(x + r.uniform(0, w), y + r.uniform(0, h), r.uniform(2, 6), 0, 6.3); c.fill()
    for yy in (320, 600):
        p.line(0, yy, W, yy, lw=1.5, ink=(0.4, 0.45, 0.5, 0.5))
    # parked snow-covered cars
    for k in range(18):
        x = r.choice([40, 520, 1040, 1520]) + r.randint(-10, 10); y = 120 + k * 40
        p.rect(x, y, 26, 54, fill=hexc(r.choice(['#d8dde1', '#c8d0d6', '#e4e8ea'])), lw=3)
    # the loop (route line)
    pts = [(520, 330), (1040, 330), (1040, 610), (520, 610)]
    p.poly(pts, lw=6, closed=True, ink=(0.85, 0.2, 0.15, 0.55), wob=1)
    for k, (x, y) in enumerate([(520, 330), (780, 330), (1040, 330), (1040, 470), (1040, 610), (780, 610), (520, 610), (520, 470)]):
        p.ellipse(x, y, 17, 17, fill=hexc('#2c5c8e'), lw=3)
        p.text(str(k + 1), x, y, 19, col=(1, 1, 1, 1), font='Anton')
    p.rect(330, 300, 170, 40, fill=hexc('#f6d9d4'), lw=3)
    p.text('1 · PIER 4', 415, 320, 26, col=(0.75, 0.15, 0.12, 1), font='Luckiest Guy')
    p.rect(1060, 622, 230, 40, fill=hexc('#d6ecd6'), lw=3)
    p.text('5 · RING ROAD', 1175, 642, 26, col=(0.15, 0.45, 0.2, 1), font='Luckiest Guy')
    p.rect(1060, 440, 220, 40, fill=hexc('#e8e0f2'), lw=3)
    p.text('4 · MAPLE CLOSE', 1170, 460, 26, col=(0.3, 0.2, 0.5, 1), font='Luckiest Guy')
    return s


# ======================================================================= CARDS
def card_food61():
    s, c, p = _bg(CREAM)
    p.text('FOOD vs ROOFS · DAY 61', W / 2, 100, 58, col=DARK, font='Anton')
    rows = [('Food left, two people', '16,800 cal'), ('Ferry is on day 90 (29 days)', ''), ('At 2,400 cal a day', '7 days'),
            ('At 1,200 cal a day (hungry)', '14 days'), ('To last 29 days you need', '34,800 cal')]
    y = 200
    for name, v in rows:
        p.text(name, 260, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1340, y, 42, col=(0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 78
    p.line(260, y - 30, 1340, y - 30, lw=3)
    p.text('Missing: 18,000 calories', W / 2, y + 40, 62, col=RED, font='Anton')
    p.text('Food will not come to the roof. We go to the food.', W / 2, y + 120, 34, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    return s


def card_gaps():
    s, c, p = _bg(CREAM)
    p.text('THE EIGHT GAPS', W / 2, 90, 62, col=DARK, font='Anton')
    gaps = [3.0, 2.4, 4.1, 1.8, 3.6, 5.2, 2.9, 3.3]
    base = 760
    for k, g in enumerate(gaps):
        x = 150 + k * 170
        h = g * 80
        bad = g > 5
        p.rect(x, base - h, 100, h, fill=hexc('#c9453b' if bad else '#6aa86a'), lw=4)
        p.text(f'{g} m', x + 50, base - h - 28, 34, col=DARK, font='Anton')
        p.text(f'GAP {k + 1}', x + 50, base + 30, 24, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    p.line(110, 280, 1500, 280, lw=3, ink=(0.2, 0.35, 0.6, 0.8))
    p.text('OUR LADDER: 6.0 m', 330, 255, 30, col=(0.2, 0.35, 0.6, 1), font='Archivo Black')
    p.text('Total: 26.3 m of nothing  ·  Gap 6 is 5.2 m: 40 cm to spare each side', W / 2, 850, 30, col=RED, font='Archivo Black')
    return s


def card_found():
    s, c, p = _bg(CREAM)
    p.text('FOUND ON THE ROOFS', W / 2, 100, 60, col=DARK, font='Anton')
    items = [('Roof 3 · hotel minibars', 3400), ('Roof 5 · office vending machine', 2700), ('Roof 7 · restaurant dry store (flour, oil)', 21400),
             ('Roof 8 · a janitor\'s lunch lockers', 1800)]
    y = 210
    for name, v in items:
        p.text(name, 200, y, 34, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(f'{v:,} cal', 1400, y, 40, col=(0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 78
    p.line(200, y - 30, 1400, y - 30, lw=3)
    p.text('Found 29,300  +  carried 16,800  =  46,100 cal', W / 2, y + 40, 46, col=DARK, font='Anton')
    p.text('Eaten on the way (24 days × 1,400): 33,600', W / 2, y + 112, 36, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    p.text('Left at Pier 4: 12,500 cal', W / 2, y + 190, 54, col=RED, font='Anton')
    return s


def card_pier():
    s, c, p = _bg(CREAM)
    p.text('PIER 4 · DAY 84 · THREE MOUTHS', W / 2, 100, 58, col=DARK, font='Anton')
    rows = [('Ours', 12500), ("Temi's biscuit tins (ship biscuits)", 9600), ("Temi's tinned peaches", 1900)]
    y = 220
    for name, v in rows:
        p.text(name, 260, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(f'{v:,} cal', 1340, y, 42, col=(0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 78
    p.line(260, y - 30, 1340, y - 30, lw=3)
    p.text('24,000 cal  ÷  3 people × 1,200  =  6.7 days', W / 2, y + 44, 44, col=DARK, font='Anton')
    p.text('Ferry: day 90. Food: day 90 and a half.', W / 2, y + 130, 40, col=RED, font='Anton')
    p.text('Six days. One day of spare.', W / 2, y + 196, 34, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    return s


def card_route():
    s, c, p = _bg(CREAM)
    p.text('ROUTE 9 · THE LOOP', W / 2, 100, 62, col=DARK, font='Anton')
    rows = [('Loop length', '11.6 km'), ('Time round the loop', '38 minutes'), ('Stops', '8'), ('Doors open at each stop', '90 seconds'),
            ('Speed in the snow', '18 km/h')]
    y = 210
    for name, v in rows:
        p.text(name, 330, y, 38, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1270, y, 44, col=(0.15, 0.3, 0.55, 1), font='Anton', anchor='r')
        y += 74
    p.line(330, y - 28, 1270, y - 28, lw=3)
    p.text('Stop 1: Pier 4.   Stop 5: Ring Road, the city edge.', W / 2, y + 40, 40, col=DARK, font='Anton')
    p.text('4 stops × 90 seconds with the doors open = 6 minutes of danger.', W / 2, y + 112, 34, col=RED, font='Archivo Black')
    return s


def card_rule(n, title, line, tag=''):
    s, c, p = _bg(CREAM)
    p.text(f'RULE {n}', W / 2, 260, 70, col=RED, font='Anton')
    p.text(title, W / 2, 400, 90, col=DARK, font='Anton')
    p.text(line, W / 2, 520, 40, col=(0.35, 0.33, 0.33, 1), font='Archivo Black')
    if tag:
        p.text(tag, W / 2, 600, 30, col=(0.5, 0.45, 0.4, 1), font='Archivo Black')
    return s
