"""S3E2 backgrounds: the roof garden, the hatch shaft, Mrs. Okafor's flat and chemistry bench,
the river through binoculars, the street from the parapet, cards. 1600x900 drawing coords."""
import math, random
import cairocffi as cairo
from ink import Pen, hexc, INK, new_surface
from scenes import _bg, skyline, W, H, SS, CREAM, LAMP

BLUE = hexc('#3f78b8')


def _grad(c, x, y, w, h, top, bot):
    g = cairo.LinearGradient(x, y, x, y + h)
    g.add_color_stop_rgba(0, *top)
    g.add_color_stop_rgba(1, *bot)
    c.rectangle(x, y, w, h)
    c.set_source(g)
    c.fill()


def barrel(p, x, y, w=96, h=140, lvl=0.5, lid=True):
    """x = centre, y = bottom."""
    p.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2 + 4, y), (x - w / 2 - 4, y)], fill=BLUE, lw=4)
    for k in (0.3, 0.68):
        p.line(x - w / 2 - 2, y - h * k, x + w / 2 + 2, y - h * k, lw=2.5, ink=(0.08, 0.15, 0.3, 1))
    p.ellipse(x, y - h, w / 2, 11, fill=hexc('#2f5f98'), lw=3.5)
    if lid:
        p.ellipse(x, y - h - 2, w / 2 - 6, 8, fill=hexc('#8fb6e0'), lw=2.5)
    p.rect(x - 9, y - 26, 18, 14, fill=hexc('#1c3556'), lw=2.5)  # tap
    p.shade(x - w / 2, y - h, w, h, top=(0, 0, 0, 0), bot=(0, 0, 0, 0.3))
    p.hatch(x - w / 2, y - h, w, h, gap=8, a=0.1, ang=1.2)
    p.line(x + w / 2 - 14, y - h + 10, x + w / 2 - 14, y - 10, lw=3, ink=(1, 1, 1, 0.12))


def bucket_planter(p, x, y, kind='tomato', day=False, seed=1):
    r = random.Random(seed)
    col = hexc(r.choice(['#c4443a', '#d99a2b', '#7a8d9a', '#8a5a3c']))
    p.poly([(x - 36, y - 62), (x + 36, y - 62), (x + 28, y), (x - 28, y)], fill=col, lw=3.5)
    p.rect(x - 38, y - 70, 76, 12, fill=col, lw=3)
    p.hatch(x - 36, y - 62, 72, 62, gap=7, a=0.12)
    # stake + plant
    p.line(x, y - 66, x + 4, y - 215, lw=3.5, ink=(0.35, 0.25, 0.15, 1))
    for k in range(7):
        ly = y - 90 - k * 18
        sd = 1 if k % 2 else -1
        p.poly([(x + 3, ly), (x + sd * 38, ly - 14 - r.uniform(0, 8)), (x + sd * 26, ly + 6)], fill=hexc('#4f8a48' if day else '#37603a'), lw=2.5, wob=0.8)
    if kind == 'tomato':
        for k in range(3):
            tx, ty = x + r.choice([-22, -14, 16, 22]), y - 110 - k * 30
            p.ellipse(tx, ty, 11, 11, fill=hexc('#d0412e' if day else '#8a2f27'), lw=2.5)


def bean_line(p, x0, x1, y_top, y_bot, day=False, seed=4):
    r = random.Random(seed)
    p.line(x0, y_top, x1, y_top + 6, lw=3.5)
    p.line(x0, y_top, x0, y_bot, lw=5)
    p.line(x1, y_top + 6, x1, y_bot, lw=5)
    for k in range(10):
        x = x0 + (x1 - x0) * (k + 0.5) / 10
        p.line(x, y_top + 4, x + r.uniform(-6, 6), y_bot - 10, lw=1.6, ink=(0.8, 0.8, 0.7, 0.9))
        for j in range(4):
            ly = y_top + 24 + j * ((y_bot - y_top - 40) / 4) + r.uniform(-6, 6)
            sd = r.choice([-1, 1])
            p.poly([(x, ly), (x + sd * 22, ly - 8), (x + sd * 20, ly + 12)], fill=hexc('#5aa04f' if day else '#3a6b3f'), lw=2, wob=0.6)


def sky_night(p, c, top=0, bot=470):
    _grad(c, 0, top, W, bot - top, hexc('#080d1f'), hexc('#2a3a68'))
    r = random.Random(9)
    for _ in range(90):
        c.set_source_rgba(1, 1, 0.9, r.uniform(0.25, 0.9))
        c.arc(r.uniform(0, W), r.uniform(top, bot * 0.7), r.uniform(0.8, 1.8), 0, 6.3)
        c.fill()
    # moon
    p.glow(1230, 150, 160, (0.85, 0.9, 1), 0.35)
    c.set_source_rgba(0.93, 0.95, 0.9, 1)
    c.arc(1230, 150, 36, 0, 6.3)
    c.fill()
    c.set_source_rgba(0.75, 0.8, 0.82, 0.5)
    c.arc(1218, 142, 9, 0, 6.3); c.fill()
    c.arc(1244, 160, 6, 0, 6.3); c.fill()


def roof(day=False):
    """Roof garden. Parapet across the back, city beyond, stair hut left, tarp + radio crate right-centre,
    6 rain barrels right, planters + bean lines left-centre. Floor y ~ 560..900. Hatch lid at (700..860, 800..880)."""
    s, c, p = _bg(hexc('#3b3d44'))
    if day:
        _grad(c, 0, 0, W, 470, hexc('#7fb2d4'), hexc('#d9e6dc'))
        for k in range(6):
            x = 120 + k * 270
            p.ellipse(x, 90 + (k % 3) * 40, 120, 26, fill=(1, 1, 1, 0.8), lw=0, wob=2)
    else:
        sky_night(p, c)
    # far city
    skyline(p, 0, 190, W, 290, seed=14 if not day else 15, lit=0.12 if not day else 0.0, fires=not day)
    if day:
        c.rectangle(0, 190, W, 290)
        c.set_source_rgba(0.75, 0.85, 0.9, 0.35)
        c.fill()
    # river glint far right between buildings
    p.poly([(1180, 440), (1600, 400), (1600, 470), (1180, 475)], fill=hexc('#1c2c52' if not day else '#6f93b2'), lw=2.5)
    for k in range(6):
        p.line(1220 + k * 60, 452 + (k % 2) * 8, 1250 + k * 60, 450 + (k % 2) * 8, lw=1.8, ink=(0.85, 0.9, 1, 0.5))
    # nearer rooftops, water tower
    p.rect(60, 330, 130, 150, fill=hexc('#2b2f42' if not day else '#7a746f'), lw=4)
    p.rect(110, 300, 14, 40, fill=hexc('#222'), lw=3)
    p.poly([(620, 480), (620, 372), (740, 372), (740, 480)], fill=hexc('#2f2c3b' if not day else '#8a7f76'), lw=4)
    p.rect(980, 340, 120, 140, fill=hexc('#262a3a' if not day else '#7c7a78'), lw=4)
    p.ellipse(1040, 335, 46, 14, fill=hexc('#1e2230' if not day else '#6c6a6a'), lw=3)
    # parapet wall (low brick wall across back)
    p.rect(-10, 470, W + 20, 96, fill=hexc('#9c6f58' if day else '#6d5149'), lw=5)
    for yy in (494, 518, 542):
        p.line(0, yy, W, yy, lw=1.5, ink=(0.1, 0.05, 0.05, 0.45))
    for row, yy in enumerate((470, 494, 518, 542)):
        for xx in range(-20 + (row % 2) * 30, W, 60):
            p.line(xx, yy, xx, yy + 24, lw=1.3, ink=(0.1, 0.05, 0.05, 0.4))
    p.rect(-10, 458, W + 20, 20, fill=hexc('#b9a89a' if day else '#8b7b72'), lw=4)  # coping
    # roof floor
    _grad(c, 0, 566, W, 334, hexc('#555258' if not day else '#6d6a68'), hexc('#2d2c33' if not day else '#575559'))
    r = random.Random(3)
    for _ in range(420):  # gravel
        gx, gy = r.uniform(0, W), r.uniform(575, 900)
        c.set_source_rgba(0.85, 0.85, 0.82, r.uniform(0.07, 0.22))
        c.arc(gx, gy, r.uniform(1.2, 3), 0, 6.3)
        c.fill()
    for xx in range(-100, W + 100, 170):  # tar seams
        p.line(xx, 566, xx - 90, 900, lw=1.6, ink=(0.04, 0.04, 0.05, 0.4))
    p.line(0, 566, W, 566, lw=4)
    # stair hut (left)
    p.rect(-20, 250, 290, 316, fill=hexc('#8c8378' if day else '#625c58'), lw=5)
    p.hatch(-20, 250, 290, 316, gap=10, a=0.1)
    p.rect(-30, 232, 310, 26, fill=hexc('#5c554f'), lw=4)
    p.rect(70, 330, 120, 236, fill=hexc('#4a5a63'), lw=5)  # door
    p.ellipse(172, 450, 7, 7, fill=hexc('#d8b45a'), lw=2)
    p.text('4B', 130, 372, 34, col=(0.9, 0.88, 0.8, 1), font='Archivo Black')
    p.rect(150, 312, 28, 14, fill=hexc('#222'), lw=2)
    # antenna + flag on hut
    p.line(220, 232, 220, 90, lw=4)
    p.line(190, 120, 250, 120, lw=3); p.line(198, 150, 242, 150, lw=3)
    p.poly([(222, 92), (290, 100), (222, 116)], fill=hexc('#c9a35a'), lw=2.5)
    # bean lines (back-left) and planters
    bean_line(p, 330, 700, 330, 566, day=day, seed=2)
    for k, px in enumerate((340, 450, 560, 690)):
        bucket_planter(p, px, 640 + (k % 2) * 14, 'tomato', day, seed=k + 5)
    # tarp lean-to + radio crate (right-centre)
    p.poly([(900, 320), (1260, 300), (1300, 560), (870, 566)], fill=hexc('#3e6a72' if not day else '#5b8e96'), lw=5)
    for k in range(6):
        p.line(900 + k * 66, 316 - k * 3, 886 + k * 76, 566, lw=1.6, ink=(0.04, 0.12, 0.14, 0.5))
    p.line(900, 320, 880, 640, lw=6); p.line(1260, 300, 1300, 640, lw=6)
    p.poly([(900, 318), (1260, 298), (1260, 330), (900, 352)], fill=(0, 0, 0, 0.25), lw=0)
    p.rect(980, 590, 150, 60, fill=hexc('#a7855a'), lw=4)  # crate
    p.rect(1000, 560, 90, 34, fill=hexc('#59603f'), lw=4)  # radio
    p.line(1076, 560, 1110, 470, lw=2.5)
    p.glow(1010, 575, 80, (1, 0.8, 0.5), 0.15 if not day else 0.0)
    # barrels (right side, staggered)
    for k, (bx, by) in enumerate(((1390, 660), (1500, 640), (1330, 740), (1470, 750), (1560, 700), (1250, 690))):
        barrel(p, bx, by, 88, 128)
    # downpipe + hose
    p.line(1580, 300, 1580, 700, lw=8)
    p.poly([(1580, 690), (1540, 735), (1500, 745)], lw=4, closed=False)
    # clothes line with a few items
    p.line(280, 700, 760, 676, lw=2.4, ink=(0.9, 0.9, 0.9, 0.7))
    for k, col in enumerate(('#c9a3a3', '#6c8ca8', '#e1d27a')):
        x = 380 + k * 120
        p.poly([(x, 684), (x + 54, 682), (x + 58, 740), (x - 2, 742)], fill=hexc(col), lw=3)
    # hatch lid on the floor
    p.rect(690, 806, 180, 80, fill=hexc('#6f6a62'), lw=5)
    p.rect(704, 818, 152, 56, fill=hexc('#7d786e'), lw=3)
    p.rect(768, 842, 26, 12, fill=hexc('#2a2a2a'), lw=3)
    p.hatch(690, 806, 180, 80, gap=6, a=0.12, ang=0.5)
    # light
    if not day:
        p.glow(1040, 600, 300, LAMP, 0.1)
        p.shade(0, 566, W, 334, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.15))
    else:
        p.glow(1300, 100, 420, (1, 0.95, 0.75), 0.25)
    return s


def roof_aerial():
    """Top-down plan of the roof garden (15 m x 10 m) with the neighbouring roofs and Carver Street."""
    s, c, p = _bg(hexc('#181d2a'))
    r = random.Random(12)
    # neighbouring roofs
    for (x, y, w, h, col) in ((-10, -10, 250, 330, '#2a3042'), (-10, 360, 250, 560, '#262c3e'), (1360, -10, 260, 400, '#2d3345'),
                              (1360, 430, 260, 480, '#282e40'), (260, -10, 1080, 100, '#222838'), (260, 820, 1080, 100, '#222838')):
        p.rect(x, y, w, h, fill=hexc(col), lw=3.5)
        p.hatch(x, y, w, h, gap=11, a=0.1)
    for k in range(7):
        x, y = r.choice([(40, 60), (90, 400), (60, 700), (1430, 80), (1420, 520), (1480, 760), (700, 20), (1100, 850)])
        p.rect(x + r.randint(0, 80), y + r.randint(0, 100), r.randint(30, 60), r.randint(24, 44), fill=hexc('#454d63'), lw=2.5)
    # street (bottom) glow
    p.glow(800, 905, 600, LAMP, 0.18)
    # the roof
    p.rect(260, 110, 1080, 700, fill=hexc('#5a5760'), lw=7)
    for _ in range(900):
        c.set_source_rgba(0.85, 0.85, 0.8, r.uniform(0.05, 0.2))
        c.arc(r.uniform(270, 1330), r.uniform(120, 800), r.uniform(1.2, 2.8), 0, 6.3)
        c.fill()
    for xx in range(260, 1340, 135):
        p.line(xx, 110, xx, 810, lw=1.4, ink=(0.04, 0.04, 0.05, 0.4))
    # parapet (thick border)
    for (x, y, w, h) in ((250, 100, 1100, 24), (250, 796, 1100, 24), (250, 100, 24, 720), (1326, 100, 24, 720)):
        p.rect(x, y, w, h, fill=hexc('#7d5c4f'), lw=4)
    # stair hut (top-left)
    p.rect(290, 140, 220, 190, fill=hexc('#7d756c'), lw=5)
    p.hatch(290, 140, 220, 190, gap=9, a=0.14)
    p.rect(330, 300, 70, 26, fill=hexc('#4a5a63'), lw=3)
    p.text('4B', 365, 313, 18, col=(1, 1, 1, 0.9), font='Archivo Black')
    # planters row (top)
    for k in range(8):
        x = 560 + k * 92
        p.ellipse(x, 170, 30, 30, fill=hexc(r.choice(['#c4443a', '#d99a2b', '#7a8d9a'])), lw=3.5)
        p.ellipse(x, 170, 22, 22, fill=hexc('#3d6b3b'), lw=2)
        for j in range(3):
            p.ellipse(x + r.randint(-12, 12), 170 + r.randint(-12, 12), 4.5, 4.5, fill=hexc('#c0392b'), lw=1)
    # bean rows
    for k in range(3):
        y = 250 + k * 46
        p.line(560, y, 1020, y, lw=3.5)
        for j in range(24):
            p.ellipse(565 + j * 19, y + r.randint(-4, 4), 7, 5, fill=hexc('#3f7a3f'), lw=1.2)
    # barrels (6) right side
    for k in range(6):
        bx, by = 1190 + (k % 2) * 90, 200 + (k // 2) * 120
        p.ellipse(bx, by, 36, 36, fill=hexc('#3f78b8'), lw=4)
        p.ellipse(bx, by, 28, 28, fill=hexc('#7fa9d8'), lw=2.5)
        p.ellipse(bx, by, 5, 5, fill=hexc('#1c3556'), lw=2)
    p.text('6 × 200 L', 1235, 135, 26, col=(0.9, 0.95, 1, 0.9), font='Archivo Black')
    # tarp lean-to + crate
    p.poly([(980, 560), (1290, 560), (1290, 740), (980, 740)], fill=hexc('#3e6a72'), lw=5)
    for k in range(5):
        p.line(980 + k * 78, 560, 980 + k * 78, 740, lw=1.8, ink=(0.04, 0.12, 0.14, 0.5))
    p.rect(1180, 640, 60, 50, fill=hexc('#a7855a'), lw=3)
    # hatch (centre-left)
    p.rect(560, 520, 120, 120, fill=hexc('#6f6a62'), lw=5)
    p.rect(574, 534, 92, 92, fill=hexc('#2a2a2f'), lw=3)
    p.line(574, 580, 666, 580, lw=3, ink=(0.8, 0.8, 0.7, 1)); p.line(620, 534, 620, 626, lw=3, ink=(0.8, 0.8, 0.7, 1))
    p.text('HATCH', 620, 664, 22, col=(0.95, 0.95, 0.9, 1), font='Archivo Black')
    # clothes line
    p.line(400, 420, 900, 440, lw=2.4, ink=(0.9, 0.9, 0.9, 0.6))
    for k, col in enumerate(('#c9a3a3', '#6c8ca8', '#e1d27a')):
        p.rect(500 + k * 100, 420 + k * 6, 40, 30, fill=hexc(col), lw=2.5)
    # fire escape ladder (bottom-left edge), drawn on the parapet
    p.rect(300, 790, 70, 40, fill=hexc('#2a2a30'), lw=3)
    for k in range(5):
        p.line(305 + k * 15, 792, 305 + k * 15, 828, lw=2, ink=(0.8, 0.8, 0.8, 1))
    p.text('LADDER (pulled up)', 335, 770, 18, col=(1, 1, 1, 0.8), font='Archivo Black')
    p.text('CARVER STREET', 800, 872, 30, col=(1, 0.85, 0.5, 0.8), font='Archivo Black')
    p.text('ALLEY', 120, 600, 28, col=(0.7, 0.75, 0.85, 0.8), font='Archivo Black')
    p.text('15 m × 10 m = 150 m²', 800, 55, 30, col=(0.9, 0.9, 0.85, 0.9), font='Archivo Black')
    return s


def hatch_up():
    """POV: looking straight up the 14 m service shaft from the ladder. Hatch lid at the top."""
    s, c, p = _bg(hexc('#0a0b0e'))
    r = random.Random(6)
    # tunnel walls in perspective: outer frame -> inner rect
    ox0, oy0, ox1, oy1 = -40, -40, 1640, 940
    ix0, iy0, ix1, iy1 = 610, 190, 990, 400
    walls = [([(ox0, oy0), (ox1, oy0), (ix1, iy0), (ix0, iy0)], '#26282d'),
             ([(ox0, oy1), (ox1, oy1), (ix1, iy1), (ix0, iy1)], '#1b1d22'),
             ([(ox0, oy0), (ix0, iy0), (ix0, iy1), (ox0, oy1)], '#202228'),
             ([(ox1, oy0), (ix1, iy0), (ix1, iy1), (ox1, oy1)], '#22242a')]
    for pts, col in walls:
        p.poly(pts, fill=hexc(col), lw=4)
    # concrete texture: horizontal joints in perspective
    for k in range(1, 9):
        f = 1 - (0.62 ** k)
        x0 = ox0 + (ix0 - ox0) * f; x1 = ox1 + (ix1 - ox1) * f
        y0 = oy0 + (iy0 - oy0) * f; y1 = oy1 + (iy1 - oy1) * f
        p.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=None, lw=2, ink=(0, 0, 0, 0.55), wob=0.8)
    p.hatch(0, 0, 600, 900, gap=12, a=0.1)
    # pipes along left wall
    for yy, wd in ((140, 22), (230, 16)):
        p.poly([(0, yy), (500, yy + 60), (500, yy + 60 + wd), (0, yy + wd * 1.4)], fill=hexc('#4a3b36'), lw=3.5)
    # ladder rails + rungs converging
    for sx in (-1, 1):
        p.poly([(800 + sx * 150, 910), (800 + sx * 28, 400)], lw=9, closed=False, wob=0.5)
        p.poly([(800 + sx * 150, 910), (800 + sx * 28, 400)], lw=4, closed=False, wob=0.2, ink=(0.55, 0.55, 0.52, 1))
    for k in range(9):
        f = 1 - (0.7 ** (k + 0.4))
        y = 910 + (400 - 910) * f
        hw = 150 + (28 - 150) * f
        p.line(800 - hw, y, 800 + hw, y, lw=7 - k * 0.4, ink=(0.05, 0.05, 0.05, 1), wob=0.5)
        p.line(800 - hw, y - 1, 800 + hw, y - 1, lw=3.5 - k * 0.2, ink=(0.6, 0.6, 0.56, 1), wob=0.3)
    # the hatch lid (closed): bright seam
    p.rect(ix0 + 40, iy0 + 25, 300, 150, fill=hexc('#3d3b38'), lw=5)
    p.rect(ix0 + 60, iy0 + 42, 260, 118, fill=hexc('#46433f'), lw=3)
    p.line(ix0 + 40, iy0 + 25, ix0 + 340, iy0 + 25, lw=3, ink=(1, 0.9, 0.7, 0.85))
    p.glow(800, 330, 200, (1, 0.9, 0.7), 0.12)
    return s


def below():
    """POV over the parapet: Carver Street four floors down, steep view. Crowd drawn per frame."""
    s, c, p = _bg(hexc('#10131c'))
    # street plane
    _grad(c, 0, 110, W, 800, hexc('#1c212c'), hexc('#2a2f3b'))
    # kerbs + building fronts either side in perspective
    p.poly([(-20, 110), (330, 110), (-20, 900)], fill=hexc('#2a2430'), lw=4)
    p.poly([(W + 20, 110), (W - 330, 110), (W + 20, 900)], fill=hexc('#2a2832'), lw=4)
    for k in range(6):  # window rows on side buildings
        for sx in (0, 1):
            y = 140 + k * 70
            x = (30 + k * 12) if sx == 0 else (W - 90 - k * 12)
            p.rect(x, y, 44, 32, fill=hexc('#171a26'), lw=2.5)
    # road markings (perspective)
    for k in range(10):
        f = (k / 10) ** 1.7
        y = 150 + f * 740
        wd = 6 + f * 22
        p.poly([(800 - wd, y), (800 + wd, y), (800 + wd * 1.2, y + 24 + f * 30), (800 - wd * 1.2, y + 24 + f * 30)],
               fill=hexc('#a9a283'), lw=0)
    # stuck cars
    r = random.Random(8)
    for k in range(8):
        x = r.choice([260, 330, 1250, 1320]) + r.randint(-30, 30)
        y = 250 + k * 80
        w = 110 + k * 8
        p.rect(x, y, w, w * 0.46, fill=hexc(r.choice(['#7d3a35', '#8d8450', '#486178', '#8c8c86'])), lw=3.5)
        p.rect(x + w * 0.2, y + 6, w * 0.6, w * 0.26, fill=hexc('#141826'), lw=2)
    # laundromat awning (dark) bottom centre
    p.rect(460, 740, 680, 110, fill=hexc('#233a36'), lw=5)
    p.text('WASH & FOLD  24H', 800, 795, 46, col=(0.5, 0.62, 0.56, 1), font='Archivo Black')
    p.glow(300, 300, 220, LAMP, 0.18); p.glow(1300, 300, 220, LAMP, 0.18)
    # parapet foreground edge (top)
    p.rect(-20, -30, W + 40, 150, fill=hexc('#7a5b4f'), lw=6)
    for xx in range(-20, W + 20, 70):
        p.line(xx, -30, xx, 120, lw=1.5, ink=(0.05, 0.02, 0.02, 0.45))
    for yy in (22, 66):
        p.line(0, yy, W, yy, lw=1.5, ink=(0.05, 0.02, 0.02, 0.45))
    p.rect(-20, 96, W + 40, 34, fill=hexc('#a89488'), lw=5)
    p.shade(0, 130, W, 60, top=(0, 0, 0, 0.5), bot=(0, 0, 0, 0))
    return s


def alley_down():
    """Looking down the alley wall from the roof corner: ladder rails fall away, bins far below."""
    s, c, p = _bg(hexc('#0e1018'))
    _grad(c, 0, 0, W, H, hexc('#1a1d28'), hexc('#07080c'))
    # brick wall (right) in steep perspective
    p.poly([(900, -20), (W + 20, -20), (W + 20, 920), (560, 920)], fill=hexc('#40322f'), lw=5)
    for k in range(14):
        y = k * 70
        p.line(900 - k * 25, y, W, y, lw=1.6, ink=(0, 0, 0, 0.45))
    p.hatch(560, 0, 1040, 900, gap=11, a=0.12)
    # opposite wall (left) dark
    p.poly([(-20, -20), (700, -20), (320, 920), (-20, 920)], fill=hexc('#23242f'), lw=4)
    # alley floor at bottom: bins + puddles
    p.rect(320, 800, 420, 130, fill=hexc('#171a22'), lw=3)
    for x in (380, 540, 640):
        p.rect(x, 780, 80, 100, fill=hexc('#2f4a37'), lw=3.5)
    p.ellipse(500, 880, 120, 18, fill=hexc('#1c2740'), lw=2)
    # latch + counterweight at top
    p.rect(730, -10, 180, 60, fill=hexc('#333238'), lw=4)
    p.text('PULL UP', 820, 22, 22, col=(0.9, 0.3, 0.25, 1), font='Archivo Black')
    p.glow(820, 880, 300, (0.5, 0.6, 0.8), 0.1)
    return s


def radio_close():
    s, c, p = _bg(hexc('#10131a'))
    _grad(c, 0, 0, W, 600, hexc('#1b3037'), hexc('#10171c'))  # tarp behind
    for k in range(9):
        p.line(k * 200, 0, k * 200 - 90, 620, lw=1.8, ink=(0.02, 0.07, 0.08, 0.6))
    p.hatch(0, 0, W, 620, gap=14, a=0.08)
    # crate top
    p.poly([(0, 640), (W, 640), (W, 900), (0, 900)], fill=hexc('#a7855a'), lw=5)
    for yy in (700, 780, 850):
        p.line(0, yy, W, yy, lw=3, ink=(0.2, 0.12, 0.05, 0.6))
    p.hatch(0, 640, W, 260, gap=8, a=0.1, ang=0.2)
    p.shade(0, 640, W, 260, top=(0, 0, 0, 0.25), bot=(0, 0, 0, 0.05))
    # radio body
    p.poly([(430, 250), (1170, 236), (1190, 660), (410, 670)], fill=hexc('#59603f'), lw=7)
    p.poly([(450, 262), (1150, 250), (1166, 300), (452, 312)], fill=hexc('#3f452c'), lw=3)
    # speaker grille
    for k in range(10):
        p.line(470, 350 + k * 20, 800, 345 + k * 20, lw=4, ink=(0.08, 0.1, 0.06, 1), wob=0.6)
    p.poly([(462, 336), (810, 330), (812, 556), (466, 562)], fill=None, lw=4)
    # dial window
    p.rect(850, 330, 290, 90, fill=hexc('#e8dfae'), lw=5)
    for k in range(14):
        h = 26 if k % 3 == 0 else 14
        p.line(868 + k * 19.5, 376, 868 + k * 19.5, 376 + h, lw=2.4)
    p.text('88', 884, 350, 18, col=(0.15, 0.1, 0.05, 1), font='Archivo Black')
    p.text('108', 1114, 350, 18, col=(0.15, 0.1, 0.05, 1), font='Archivo Black')
    # knobs
    for kx, lab in ((910, 'TUNE'), (1060, 'VOL')):
        p.ellipse(kx, 520, 52, 52, fill=hexc('#1c1c1c'), lw=5)
        p.ellipse(kx, 520, 36, 36, fill=hexc('#333'), lw=3)
        p.line(kx, 520, kx + 3, 482, lw=5, ink=(0.9, 0.9, 0.85, 1))
        p.text(lab, kx, 596, 22, col=(0.9, 0.9, 0.8, 1), font='Archivo Black')
    p.ellipse(1100, 290, 10, 10, fill=hexc('#2c2c2c'), lw=3)  # led
    # antenna
    p.poly([(1120, 244), (1380, 20)], lw=8, closed=False, wob=0.4)
    p.poly([(1120, 244), (1380, 20)], lw=3.5, closed=False, wob=0.2, ink=(0.75, 0.75, 0.7, 1))
    p.ellipse(1382, 18, 9, 9, fill=hexc('#bbb'), lw=3)
    # crank housing (right)
    p.poly([(1190, 440), (1280, 440), (1280, 540), (1190, 540)], fill=hexc('#2d2d2a'), lw=5)
    p.text('HAND CRANK', 640, 620, 26, col=(0.95, 0.9, 0.7, 0.9), font='Archivo Black')
    return s


def draw_crank(p, t, speed=2.0):
    a = t * speed * 2 * math.pi
    cx, cy = 1280, 490
    ex, ey = cx + math.cos(a) * 80, cy + math.sin(a) * 80
    p.line(cx, cy, ex, ey, lw=12, ink=(0.04, 0.04, 0.04, 1), wob=0.3)
    p.line(cx, cy, ex, ey, lw=6, ink=(0.7, 0.7, 0.66, 1), wob=0.2)
    p.ellipse(ex, ey, 18, 18, fill=hexc('#a33b32'), lw=4)
    p.ellipse(cx, cy, 14, 14, fill=hexc('#555'), lw=4)


def flat():
    """Mrs. Okafor's flat 4B, candle-lit. Table + 2 chairs centre, shelves of jars left, cupboard right, window."""
    s, c, p = _bg(hexc('#3a2e2a'))
    _grad(c, 0, 0, W, 640, hexc('#5a463a'), hexc('#7a6250'))
    # wallpaper pattern
    r = random.Random(2)
    for yy in range(30, 620, 52):
        for xx in range(20 + (yy // 52 % 2) * 26, W, 52):
            p.ellipse(xx, yy, 7, 5, fill=(0.85, 0.7, 0.45, 0.16), lw=0, wob=0.4)
    p.hatch(0, 0, W, 620, gap=14, a=0.07)
    # ceiling
    p.rect(-10, -10, W + 20, 42, fill=hexc('#2e2420'), lw=4)
    # window with blackout curtain (left-centre)
    p.rect(110, 110, 250, 330, fill=hexc('#0f1830'), lw=6)
    p.line(235, 110, 235, 440, lw=4)
    p.line(110, 275, 360, 275, lw=4)
    p.poly([(60, 90), (300, 100), (270, 470), (70, 480)], fill=hexc('#4a2f35'), lw=5)  # curtain
    for k in range(5):
        p.line(80 + k * 44, 100, 90 + k * 40, 470, lw=2, ink=(0.1, 0.02, 0.05, 0.5))
    p.rect(300, 120, 60, 300, fill=None, lw=0)
    p.line(282, 106, 282, 440, lw=3, ink=(1, 0.9, 0.7, 0.55))  # moonlight crack
    p.line(60, 90, 380, 90, lw=6, ink=(0.3, 0.2, 0.1, 1))
    # periodic table poster (centre-left back wall)
    p.rect(500, 90, 330, 220, fill=hexc('#efe6d0'), lw=5)
    cols = ['#d86b5a', '#e0a24a', '#5fa1c4', '#79b36b', '#a780c4', '#cccc66']
    for row in range(5):
        for col in range(11):
            if row < 2 and 1 < col < 9:
                continue
            p.rect(512 + col * 28, 130 + row * 34, 25, 30, fill=hexc(cols[(row * 3 + col) % 6]), lw=1.5, wob=0.3)
    p.text('PERIODIC TABLE', 665, 112, 22, col=(0.15, 0.1, 0.1, 1), font='Archivo Black')
    # child's drawing (ferry + red 4) beside it
    p.rect(900, 120, 190, 150, fill=hexc('#f4f0dc'), lw=4)
    p.poly([(925, 205), (1060, 205), (1045, 235), (940, 235)], fill=hexc('#6fa0d8'), lw=2.5, wob=0.8)
    p.rect(965, 176, 54, 30, fill=hexc('#e8d18a'), lw=2.5, wob=0.8)
    p.line(990, 176, 990, 150, lw=2.5)
    for k in range(4):
        p.line(912 + k * 40, 252, 932 + k * 40, 246, lw=2, ink=(0.2, 0.4, 0.8, 1), wob=2)
    p.ellipse(1040, 150, 28, 28, fill=None, lw=3.5, ink=(0.85, 0.15, 0.15, 1), wob=2.5)
    p.text('4', 1040, 150, 28, col=(0.85, 0.15, 0.15, 1), font='Luckiest Guy')
    p.line(912, 125, 920, 118, lw=3, ink=(0.8, 0.3, 0.3, 1))
    # shelves of labelled jars (right back wall)
    for sy in (160, 290, 420):
        p.rect(1180, sy + 52, 360, 14, fill=hexc('#4a3626'), lw=3.5)
        for k in range(6):
            x = 1196 + k * 58
            jh = r.randint(36, 50)
            p.rect(x, sy + 52 - jh, 44, jh, fill=hexc(r.choice(['#d8cfa8', '#9bb5a5', '#c4b08a', '#a7b8c9'])), lw=3)
            p.rect(x + 6, sy + 52 - jh + 12, 32, 14, fill=hexc('#f3eedc'), lw=1.5, wob=0.3)
            p.rect(x + 6, sy + 52 - jh - 8, 32, 9, fill=hexc('#333'), lw=2)
    p.text('Na  Cl  C  Ca', 1360, 128, 20, col=(0.9, 0.85, 0.7, 0.7), font='Archivo Black')
    # floor + rug
    c.rectangle(0, 640, W, 260); c.set_source_rgba(*hexc('#6a4a32')); c.fill()
    for xx in range(0, W, 130):
        p.line(xx, 640, xx - 70, 900, lw=2, ink=(0.1, 0.05, 0.02, 0.5))
    for yy in (700, 770, 840):
        p.line(0, yy, W, yy, lw=1.2, ink=(0.1, 0.05, 0.02, 0.35))
    p.shade(0, 640, W, 260, top=(0, 0, 0, 0.35), bot=(0, 0, 0, 0.0))
    p.line(0, 640, W, 640, lw=5)
    p.ellipse(800, 800, 480, 60, fill=hexc('#7d3b3b'), lw=4)
    p.ellipse(800, 800, 400, 42, fill=None, lw=2.5, ink=(0.95, 0.8, 0.5, 0.7))
    # table (centre) + chairs
    p.rect(700, 610, 400, 22, fill=hexc('#c9b98e'), lw=4)
    p.poly([(720, 632), (1080, 632), (1060, 660), (740, 660)], fill=hexc('#a3936a'), lw=3)
    p.line(740, 660, 730, 840, lw=8); p.line(1060, 660, 1070, 840, lw=8)
    p.rect(640, 690, 78, 14, fill=hexc('#7a5a3a'), lw=4); p.line(646, 704, 640, 840, lw=7); p.line(712, 704, 716, 840, lw=7)
    p.line(640, 690, 636, 560, lw=7)
    p.rect(1086, 690, 78, 14, fill=hexc('#7a5a3a'), lw=4); p.line(1092, 704, 1090, 840, lw=7); p.line(1158, 704, 1162, 840, lw=7)
    p.line(1164, 690, 1168, 560, lw=7)
    # mugs, bowls, candle in biscuit tin
    p.rect(740, 590, 34, 24, fill=hexc('#d9d1bc'), lw=3)
    p.rect(1010, 590, 34, 24, fill=hexc('#7ba3b0'), lw=3)
    p.ellipse(905, 604, 40, 12, fill=hexc('#e8e0cc'), lw=3)
    p.poly([(860, 600), (860, 538), (950, 538), (950, 600)], fill=hexc('#b8402f'), lw=4)  # tin
    p.rect(856, 530, 98, 12, fill=hexc('#8a2f22'), lw=3)
    for k in range(5):
        c.set_source_rgba(1, 0.85, 0.5, 0.95)
        c.arc(878 + k * 15, 570, 3, 0, 6.3)
        c.fill()
    p.glow(905, 570, 480, (1, 0.72, 0.38), 0.4)
    # cupboard open (far left foreground floor) w/ food
    p.rect(1210, 500, 330, 340, fill=hexc('#7a5c3e'), lw=5)
    p.rect(1226, 516, 298, 150, fill=hexc('#2b1f16'), lw=3)
    p.rect(1226, 676, 298, 150, fill=hexc('#2b1f16'), lw=3)
    for k in range(3):
        p.rect(1240 + k * 40, 590, 32, 74, fill=hexc('#efe6cf'), lw=2.5)  # rice/flour bags
    for k in range(5):
        p.rect(1420 + k * 18, 626, 14, 38, fill=hexc('#9b9b92'), lw=2)  # tins
    p.rect(1240, 748, 80, 78, fill=hexc('#e0d6b9'), lw=3)
    p.rect(1340, 770, 60, 56, fill=hexc('#d4a93a'), lw=3)
    p.rect(1420, 750, 90, 76, fill=hexc('#f2edd8'), lw=3)
    return s


def bench():
    """Chemistry bench (close): filter bottle, spirit burner, jars, pill bottle. Drip + flame animated."""
    s, c, p = _bg(hexc('#241e1c'))
    _grad(c, 0, 0, W, 520, hexc('#43362f'), hexc('#5f4b3d'))
    p.hatch(0, 0, W, 520, gap=13, a=0.08)
    # shelf with jars on wall
    p.rect(60, 190, 1480, 16, fill=hexc('#4a3626'), lw=4)
    r = random.Random(11)
    for k in range(17):
        x = 80 + k * 86
        jh = r.randint(70, 120)
        p.rect(x, 190 - jh, 60, jh, fill=hexc(r.choice(['#d8cfa8', '#9bb5a5', '#c4b08a', '#a7b8c9', '#c98f7a'])), lw=3.5)
        p.rect(x + 8, 190 - jh + 24, 44, 24, fill=hexc('#f3eedc'), lw=1.8, wob=0.3)
        p.rect(x + 6, 190 - jh - 12, 48, 12, fill=hexc('#333'), lw=2.5)
    p.glow(800, 120, 600, (1, 0.75, 0.4), 0.2)
    # bench top
    p.rect(-10, 560, W + 20, 40, fill=hexc('#a3866a'), lw=6)
    p.rect(-10, 600, W + 20, 310, fill=hexc('#6d533f'), lw=5)
    for xx in range(0, W, 200):
        p.line(xx, 600, xx, 900, lw=3, ink=(0.05, 0.02, 0.02, 0.6))
    p.shade(0, 600, W, 300, top=(0, 0, 0, 0.35), bot=(0, 0, 0, 0.05))
    # filter stack: cut bottle with layers (left)
    p.poly([(240, 270), (440, 270), (410, 420), (270, 420)], fill=hexc('#cfe3ee', 0.55), lw=5)
    p.rect(260, 280, 160, 16, fill=hexc('#d9d9d9'), lw=2)       # cloth
    for lay, col in ((300, '#7e7a74'), (340, '#d8c89a'), (380, '#2a2a2a')):
        p.rect(272, lay, 136, 40, fill=hexc(col), lw=2)
        for _ in range(26):
            c.set_source_rgba(0, 0, 0, 0.25)
            c.arc(r.uniform(278, 402), r.uniform(lay + 4, lay + 36), 1.6, 0, 6.3)
            c.fill()
    p.text('GRAVEL', 345, 320, 15, col=(1, 1, 1, 0.85), font='Archivo Black')
    p.text('SAND', 345, 360, 15, col=(0.2, 0.15, 0.05, 0.9), font='Archivo Black')
    p.text('CHARCOAL', 345, 400, 15, col=(1, 1, 1, 0.85), font='Archivo Black')
    p.poly([(300, 420), (380, 420), (372, 440), (308, 440)], fill=hexc('#555'), lw=3)
    p.rect(250, 440, 190, 120, fill=hexc('#dfeaf0', 0.6), lw=5)   # catch jar
    p.rect(256, 500, 178, 54, fill=hexc('#7fb5d9', 0.75), lw=0)
    # spirit burner + pot (centre)
    p.rect(700, 500, 100, 60, fill=hexc('#9aa5a8'), lw=5)
    p.rect(660, 410, 180, 90, fill=hexc('#8f8f8a'), lw=5)
    p.ellipse(750, 410, 90, 14, fill=hexc('#b9b9b3'), lw=4)
    p.line(660, 440, 620, 430, lw=7)
    p.text('BOIL 5 MIN', 750, 462, 22, col=(0.1, 0.1, 0.1, 1), font='Archivo Black')
    # test-tube rack + flasks (right)
    p.rect(1060, 520, 220, 38, fill=hexc('#8a6a48'), lw=4)
    for k in range(5):
        p.rect(1076 + k * 40, 410, 24, 118, fill=hexc(['#bfe3c5', '#f0d68a', '#c3d3f0', '#f0b8b8', '#d6f0e0'][k], 0.8), lw=3)
    p.poly([(1340, 560), (1470, 560), (1430, 450), (1400, 450), (1390, 380), (1420, 380), (1420, 360), (1380, 360), (1380, 450), (1380, 450)],
           fill=None, lw=0)
    p.poly([(1330, 560), (1480, 560), (1420, 450), (1390, 450)], fill=hexc('#d8ecd6', 0.7), lw=4)
    p.rect(1385, 380, 36, 74, fill=hexc('#d8ecd6', 0.7), lw=4)
    # orange pill bottle (foreground right)
    p.poly([(1400, 700), (1500, 700), (1496, 860), (1404, 860)], fill=hexc('#e08a2a', 0.9), lw=5)
    p.rect(1394, 672, 112, 34, fill=hexc('#f4efe0'), lw=4)
    p.rect(1410, 740, 80, 74, fill=hexc('#f6f4ea'), lw=2.5)
    p.text('A. OKAFOR', 1450, 760, 14, col=(0.1, 0.1, 0.1, 1), font='Archivo Black')
    p.text('1 DAILY', 1450, 784, 14, col=(0.1, 0.1, 0.1, 1), font='Archivo Black')
    p.text('× 61', 1450, 806, 18, col=(0.7, 0.1, 0.1, 1), font='Anton')
    # notebook
    p.poly([(900, 700), (1160, 690), (1170, 820), (910, 830)], fill=hexc('#efe7cf'), lw=4)
    for k in range(6):
        p.line(920, 725 + k * 17, 1150, 716 + k * 17, lw=1.4, ink=(0.3, 0.4, 0.7, 0.55))
    return s


def draw_flame(p, x, y, t):
    h = 38 + math.sin(t * 17) * 6
    p.poly([(x - 14, y), (x, y - h), (x + 14, y)], fill=hexc('#4f9be8'), lw=2.5, wob=0.6)
    p.poly([(x - 7, y), (x, y - h * 0.55), (x + 7, y)], fill=hexc('#bfe0ff'), lw=0, wob=0.4)
    p.glow(x, y - 10, 90, (0.5, 0.7, 1), 0.35)


def draw_drip(p, t):
    # drips from filter into catch jar
    k = (t * 1.6) % 1.0
    p.ellipse(340, 446 + k * 70, 4, 6, fill=hexc('#7fb5d9'), lw=1.5)
    k2 = (t * 1.6 + 0.5) % 1.0
    p.ellipse(340, 446 + k2 * 70, 4, 6, fill=hexc('#7fb5d9'), lw=1.5)


def binoc():
    """Binocular POV (circles drawn per-lens): river at dusk, far bank, crane with lamp at Pier 4."""
    s, c, p = _bg((0, 0, 0, 1))
    # scene fills a centred wide frame, then masked into two overlapping circles
    s2, c2, p2 = _bg(hexc('#1b1a33'))
    _grad(c2, 0, 0, W, 560, hexc('#241d3f'), hexc('#d98a58'))
    p2.glow(300, 520, 500, (1, 0.7, 0.4), 0.25)
    # far bank skyline
    r = random.Random(21)
    x = -20
    while x < W:
        bw = r.randint(60, 150); bh = r.randint(60, 220)
        p2.rect(x, 560 - bh, bw, bh + 4, fill=hexc('#1b1626'), lw=2.5)
        for wy in range(int(560 - bh) + 10, 548, 20):
            for wx in range(int(x) + 8, int(x + bw) - 10, 18):
                if r.random() < 0.07:
                    c2.set_source_rgba(1, 0.8, 0.45, 0.8); c2.rectangle(wx, wy, 6, 8); c2.fill()
        x += bw + r.randint(-5, 5)
    # pier + crane (right)
    c2.save(); c2.translate(-380, 0)
    p2.rect(1000, 548, 520, 22, fill=hexc('#120f1c'), lw=3)
    for k in range(9):
        p2.line(1010 + k * 58, 560, 1010 + k * 58, 600, lw=3.5, ink=(0.05, 0.04, 0.08, 1))
    p2.line(1210, 548, 1210, 160, lw=11, ink=(0.07, 0.05, 0.1, 1))
    p2.line(1270, 548, 1230, 160, lw=11, ink=(0.07, 0.05, 0.1, 1))
    for k in range(7):
        p2.line(1210 + k * 2, 548 - k * 55, 1270 - k * 6, 548 - k * 55 - 30, lw=3, ink=(0.07, 0.05, 0.1, 1))
    p2.line(1100, 190, 1480, 170, lw=10, ink=(0.07, 0.05, 0.1, 1))
    p2.line(1480, 170, 1480, 240, lw=3, ink=(0.07, 0.05, 0.1, 1))
    p2.rect(1465, 238, 30, 26, fill=hexc('#2a2430'), lw=3)  # lamp housing (lamp lit per frame)
    p2.rect(1050, 450, 110, 70, fill=hexc('#3a3340'), lw=3)
    p2.text('4', 1105, 486, 44, col=(0.9, 0.85, 0.7, 1), font='Luckiest Guy')
    c2.restore()
    # river
    _grad(c2, 0, 560, W, 340, hexc('#241a32'), hexc('#0a0912'))
    for k in range(34):
        y = 580 + k * 9
        x = r.uniform(0, W)
        p2.line(x, y, x + r.uniform(60, 220), y + r.uniform(-2, 2), lw=1.8, ink=(1, 0.8, 0.55, 0.12 + 0.2 * (1 - k / 34)))
    # empty slip where a ferry would dock
    p2.text('NO FERRY', 880, 640, 20, col=(0.7, 0.6, 0.55, 0.4), font='Archivo Black')
    # mask: two lenses
    c.save()
    c.arc(500, 450, 330, 0, 6.3); c.new_sub_path(); c.arc(1100, 450, 330, 0, 6.3)
    c.clip()
    c.set_source_surface(s2, 0, 0); c.paint()
    c.restore()
    # lens rims
    for cx in (500, 1100):
        c.set_source_rgba(0.02, 0.02, 0.03, 1); c.set_line_width(26)
        c.arc(cx, 450, 330, 0, 6.3); c.stroke()
        c.set_source_rgba(0.25, 0.25, 0.28, 1); c.set_line_width(4)
        c.arc(cx, 450, 318, 0, 6.3); c.stroke()
    # crosshair ticks
    for cx in (500, 1100):
        for k in range(-5, 6):
            c.set_source_rgba(0.05, 0.05, 0.05, 0.6); c.set_line_width(2)
            c.move_to(cx - 90 + k * 18, 446); c.line_to(cx - 90 + k * 18, 454); c.stroke()
    return s


def lamp_flash(p, t):
    """Pier lamp: three long, one short, dark, repeat (period 7.2 s). Positions in 1600x900 coords."""
    u = t % 7.2
    seq = [(0.2, 1.1), (1.6, 2.5), (3.0, 3.9), (4.5, 4.85)]
    on = any(a <= u <= b for a, b in seq)
    if on:
        p.glow(1100, 250, 150, (1, 0.95, 0.75), 0.95)
        p.c.set_source_rgba(1, 1, 0.9, 1); p.c.arc(1100, 252, 9, 0, 6.3); p.c.fill()
    return on


# ------------------------------------------------------------- cards
def card_rule6(n, title, line, color=(0.75, 0.15, 0.12, 1)):
    s, c, p = _bg(CREAM)
    p.text(f'RULE {n}', W / 2, 260, 70, col=color, font='Anton')
    p.text(title, W / 2, 400, 90, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text(line, W / 2, 520, 40, col=(0.35, 0.33, 0.33, 1), font='Archivo Black')
    p.text("(her roof, her rule)" if n in (4, 5, 6) else '', W / 2, 600, 30, col=(0.5, 0.45, 0.4, 1), font='Archivo Black')
    return s


def card_food33():
    s, c, p = _bg(CREAM)
    p.text('FOOD · DAY 33 · TWO PEOPLE', W / 2, 100, 56, col=(0.12, 0.11, 0.12, 1), font='Anton')
    items = [('Your rice, 4 kg', 14400), ('Her flour, 8 kg', 29100), ('Her pasta, 5 kg', 18000), ('Her lentils, 3 kg', 10500),
             ('Dried beans', 6800), ('14 tins of sardines', 2800)]
    y = 190
    for name, v in items:
        p.text(name, 300, y, 34, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(f'{v:,} cal', 1300, y, 38, col=(0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 72
    p.line(300, y - 28, 1300, y - 28, lw=3)
    p.text('81,600 cal  ÷  2,400 a day  =  34 days', W / 2, y + 36, 50, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text('Food lasts until day 67.', W / 2, y + 112, 40, col=(0.75, 0.15, 0.12, 1), font='Anton')
    return s


def card_water34():
    s, c, p = _bg(CREAM)
    p.text('WATER · DAY 34', W / 2, 110, 60, col=(0.12, 0.11, 0.12, 1), font='Anton')
    rows = [('Her 6 barrels (340 of 1,200 L)', 340, '#3d7fc0'), ('Your tank + drums, downstairs', 700, '#59a9e6')]
    y = 220
    for name, v, col in rows:
        p.text(name, 200, y + 30, 32, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.rect(200, y + 60, v * 1.2, 56, fill=hexc(col), lw=4)
        p.text(f'{v} L', 220 + v * 1.2, y + 88, 38, col=(0.15, 0.3, 0.55, 1), font='Anton', anchor='l')
        y += 170
    p.text('Garden 18 L + drinking 6 L  =  24 L a day', W / 2, 600, 40, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    p.text('1,040 L  ÷  24  =  43 days', W / 2, 700, 60, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text('Dry spell. No rain for 3 weeks.', W / 2, 790, 34, col=(0.75, 0.15, 0.12, 1), font='Archivo Black')
    return s


def card_rain41():
    s, c, p = _bg(CREAM)
    p.text('RAIN MATH · DAY 41', W / 2, 110, 60, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text('1 mm of rain  ×  150 m² of roof  =  150 L', W / 2, 230, 46, col=(0.2, 0.35, 0.6, 1), font='Anton')
    p.text('8 mm  =  1,200 L  =  six full barrels', W / 2, 330, 46, col=(0.2, 0.35, 0.6, 1), font='Anton')
    for k in range(6):
        x = 330 + k * 150
        p.poly([(x - 40, 430), (x + 40, 430), (x + 44, 600), (x - 44, 600)], fill=hexc('#3f78b8'), lw=4)
        p.ellipse(x, 430, 40, 10, fill=hexc('#2f5f98'), lw=3)
    p.text('BEFORE: 1,040 L ÷ 24 = 43 days', W / 2, 700, 38, col=(0.45, 0.4, 0.38, 1), font='Archivo Black')
    p.text('AFTER: 1,900 L ÷ 24 = 79 days', W / 2, 780, 50, col=(0.12, 0.11, 0.12, 1), font='Anton')
    return s


def card_gap60():
    s, c, p = _bg(CREAM)
    p.text('FOOD vs FERRY · DAY 60', W / 2, 100, 60, col=(0.12, 0.11, 0.12, 1), font='Anton')
    x0, x1 = 200, 1400
    y = 430
    def X(d): return x0 + (d - 60) / 30 * (x1 - x0)
    p.rect(X(60), y, X(67) - X(60), 70, fill=hexc('#6aa86a'), lw=4)
    p.rect(X(67), y, X(90) - X(67), 70, fill=hexc('#c9453b'), lw=4)
    for d in (60, 67, 90):
        p.line(X(d), y - 20, X(d), y + 100, lw=4)
        p.text(f'DAY {d}', X(d), y + 140, 34, col=(0.15, 0.15, 0.15, 1), font='Archivo Black')
    p.text('16,800 cal left', (X(60) + X(67)) / 2, y + 36, 24, col=(1, 1, 1, 1), font='Archivo Black')
    p.text('NO FOOD · 23 DAYS', (X(67) + X(90)) / 2, y + 36, 34, col=(1, 1, 1, 1), font='Anton')
    p.text('FERRY', X(90), y - 60, 36, col=(0.75, 0.15, 0.12, 1), font='Anton')
    p.text('16,800 ÷ 2,400 = 7 days', W / 2, 700, 44, col=(0.25, 0.25, 0.25, 1), font='Archivo Black')
    p.text('Pier 4 is 30 days away. Food is 7 days away.', W / 2, 790, 36, col=(0.75, 0.15, 0.12, 1), font='Archivo Black')
    return s


def card_map():
    s, c, p = _bg(hexc('#ecdfba'))
    # paper + Temi-style map
    p.text("TEMI'S MAP", W / 2, 90, 60, col=(0.2, 0.15, 0.1, 1), font='Luckiest Guy')
    # river
    p.poly([(0, 640), (500, 700), (1000, 600), (1600, 680), (1600, 900), (0, 900)], fill=hexc('#7fb0d8'), lw=5, wob=2)
    p.text('THE RIVER', 800, 790, 50, col=(0.12, 0.3, 0.55, 1), font='Luckiest Guy')
    # nine roofs as boxes along a path
    pts = [(200, 230), (330, 290), (470, 250), (610, 320), (740, 280), (880, 360), (1020, 330), (1150, 420), (1280, 470)]
    p.poly(pts, lw=5, closed=False, ink=(0.75, 0.15, 0.12, 0.9), wob=2)
    for k, (x, y) in enumerate(pts):
        p.rect(x - 32, y - 26, 64, 52, fill=hexc('#d8c8a0' if k else '#e9a43a'), lw=4, wob=1.5)
        p.text(str(k + 1) if k else 'US', x, y, 24, col=(0.15, 0.1, 0.1, 1), font='Luckiest Guy')
    p.text('CARVER ST', 200, 330, 26, col=(0.3, 0.2, 0.1, 1), font='Archivo Black')
    # pier 4
    p.rect(1380, 560, 120, 80, fill=hexc('#b0875a'), lw=5)
    p.text('PIER 4', 1440, 600, 28, col=(0.9, 0.2, 0.2, 1), font='Luckiest Guy')
    p.poly([(1280, 500), (1400, 560)], lw=5, closed=False, ink=(0.75, 0.15, 0.12, 0.9), wob=2)
    p.text('9 rooftops · 8 gaps · about 1.4 km', W / 2, 520, 38, col=(0.2, 0.15, 0.1, 1), font='Archivo Black')
    return s
