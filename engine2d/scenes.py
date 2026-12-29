"""Backgrounds for the S3 sample (drawn once at 1600x900) + per-frame extras."""
import math, random
import cairocffi as cairo
from ink import Pen, hexc, INK, new_surface

W, H = 1600, 900
SS = 1.6  # supersample: surfaces are W*SS x H*SS, drawing coords stay 1600x900
NAVY = hexc('#1b2744')
NAVY2 = hexc('#2b3a60')
LAMP = (1.0, 0.82, 0.45)


def _bg(fill):
    s, c = new_surface(int(W * SS), int(H * SS))
    c.scale(SS, SS)
    c.set_source_rgba(*fill)
    c.paint()
    return s, c, Pen(c, 11)


def skyline(p, x0, y0, w, h, seed=5, lit=0.25, fires=True):
    r = random.Random(seed)
    g = cairo.LinearGradient(0, y0, 0, y0 + h)
    g.add_color_stop_rgba(0, *hexc('#0e1630'))
    g.add_color_stop_rgba(1, *hexc('#2a3561'))
    p.c.rectangle(x0, y0, w, h)
    p.c.set_source(g)
    p.c.fill()
    if fires:
        for fx in (x0 + w * 0.22, x0 + w * 0.71):
            p.glow(fx, y0 + h * 0.85, 160, (1.0, 0.45, 0.15), 0.45)
    x = x0 - 10
    while x < x0 + w:
        bw = r.randint(50, 130)
        bh = r.randint(int(h * 0.25), int(h * 0.8))
        top = y0 + h - bh
        p.rect(x, top, bw, bh + 5, fill=hexc('#202b4d'), lw=2.5, ink=(0.05, 0.06, 0.12, 1))
        for wy in range(int(top) + 12, int(y0 + h) - 8, 18):
            for wx in range(int(x) + 8, int(x + bw) - 10, 16):
                if r.random() < lit:
                    p.c.set_source_rgba(1, 0.78, 0.4, r.uniform(0.6, 0.95))
                    p.c.rectangle(wx, wy, 7, 9)
                    p.c.fill()
        x += bw + r.randint(-6, 8)


def laundromat():
    """Interior, night. Machines along the back wall, big front window on the right."""
    s, c, p = _bg(hexc('#2f3a3c'))
    # back wall
    g = cairo.LinearGradient(0, 0, 0, 560)
    g.add_color_stop_rgba(0, *hexc('#3d5352'))
    g.add_color_stop_rgba(1, *hexc('#5c7470'))
    c.rectangle(0, 0, 1080, 600)
    c.set_source(g)
    c.fill()
    # wall tiles
    for yy in range(330, 600, 34):
        p.line(0, yy, 1080, yy, lw=1.3, ink=(0.12, 0.17, 0.17, 0.5))
    for xx in range(0, 1080, 34):
        p.line(xx, 330, xx, 600, lw=1.1, ink=(0.12, 0.17, 0.17, 0.35))
    p.hatch(0, 0, 1080, 330, gap=11, a=0.08)
    # ceiling strip + fluorescent tubes
    p.rect(-10, -10, 1100, 70, fill=hexc('#2a3332'), lw=4)
    for tx in (150, 520, 890):
        p.rect(tx, 52, 200, 16, fill=hexc('#f3f6e6'), lw=3)
        p.glow(tx + 100, 90, 330, (0.85, 1.0, 0.92), 0.22)
    # sign
    p.rect(360, 110, 380, 70, fill=hexc('#cfd8c8'), lw=4)
    p.text('WASH & FOLD  24H', 550, 146, 32, col=(0.15, 0.18, 0.18, 1), font='Archivo Black')
    # dryers (stacked) + washers
    for i in range(6):
        x = 40 + i * 168
        p.rect(x, 230, 150, 150, fill=hexc('#d7dcd6'), lw=4)
        p.ellipse(x + 75, 305, 52, 52, fill=hexc('#20292b'), lw=4)
        p.ellipse(x + 75, 305, 40, 40, fill=hexc('#384547'), lw=2.5)
        p.c.set_source_rgba(1, 1, 1, 0.18)
        p.c.arc(x + 60, 290, 16, 0, 6.28)
        p.c.fill()
        p.rect(x, 390, 150, 190, fill=hexc('#e6e9e2'), lw=4)
        p.rect(x + 10, 400, 130, 24, fill=hexc('#b9c1bb'), lw=2.5)
        p.ellipse(x + 75, 495, 54, 54, fill=hexc('#2c3a3e'), lw=4)
        p.ellipse(x + 75, 495, 42, 42, fill=hexc('#4f6a72'), lw=2.5)
        p.c.set_source_rgba(1, 1, 1, 0.2)
        p.c.arc(x + 58, 480, 15, 0, 6.28)
        p.c.fill()
        p.shade(x, 390, 150, 190, top=(0, 0, 0, 0), bot=(0, 0, 0, 0.18))
    # floor (checker)
    c.rectangle(0, 580, W, 320)
    c.set_source_rgba(*hexc('#c9c3b5'))
    c.fill()
    rows = [(580, 34), (614, 42), (656, 52), (708, 64), (772, 80), (852, 96)]
    for ri, (yy, sz) in enumerate(rows):
        hgt = (rows[ri + 1][0] if ri + 1 < len(rows) else 900) - yy
        for k, xx in enumerate(range(-sz * 2, W + sz, sz)):
            if (k + ri) % 2 == 0:
                c.rectangle(xx, yy, sz, hgt)
                c.set_source_rgba(*hexc('#8f897c'))
                c.fill()
        p.line(0, yy, W, yy, lw=1.2, ink=(0.2, 0.2, 0.2, 0.4))
    p.shade(0, 580, W, 320, top=(0, 0, 0, 0.35), bot=(0, 0, 0, 0.05))
    p.line(0, 580, 1080, 580, lw=5)
    # front window (right)
    skyline(p, 1080, 0, 520, 600, seed=8, lit=0.18)
    # street lamp outside
    p.line(1400, 600, 1400, 210, lw=7, ink=(0.05, 0.06, 0.1, 1))
    p.glow(1400, 210, 190, LAMP, 0.55)
    # window frame
    for xx in (1080, 1340, 1592):
        p.rect(xx - 8, 0, 16, 600, fill=hexc('#262c2f'), lw=3)
    p.rect(1080, 588, 520, 14, fill=hexc('#262c2f'), lw=3)
    c.set_source_rgba(0.8, 0.9, 1.0, 0.07)
    c.move_to(1120, 0); c.line_to(1230, 0); c.line_to(1120, 300); c.close_path(); c.fill()
    # folding table + basket
    p.rect(560, 640, 420, 34, fill=hexc('#a88a62'), lw=4)
    p.line(590, 674, 600, 790, lw=6)
    p.line(950, 674, 940, 790, lw=6)
    p.rect(640, 590, 130, 52, fill=hexc('#6c8ca8'), lw=4)
    for k in range(4):
        p.line(650 + k * 30, 596, 650 + k * 30, 636, lw=2)
    p.rect(800, 612, 120, 28, fill=hexc('#e8e1d2'), lw=3)
    p.rect(805, 592, 110, 22, fill=hexc('#c9a3a3'), lw=3)
    # light pool on floor
    p.glow(700, 720, 420, (0.85, 1, 0.92), 0.15)
    return s


def street():
    """View out through the laundromat glass at street level."""
    s, c, p = _bg(NAVY)
    skyline(p, 0, 0, W, 560, seed=21, lit=0.22)
    # opposite shops
    for i, (col, name) in enumerate([('#5b3f3a', 'PHARMACY'), ('#3f4a5b', 'NOODLES'), ('#4a5b3f', 'MINI MART')]):
        x = 40 + i * 520
        p.rect(x, 300, 480, 280, fill=hexc(col), lw=4)
        p.rect(x + 40, 330, 400, 50, fill=hexc('#e3d6b8'), lw=3)
        p.text(name, x + 240, 356, 34, col=(0.2, 0.15, 0.12, 1), font='Archivo Black')
        p.rect(x + 40, 400, 400, 170, fill=hexc('#1a2030'), lw=3)
        p.glow(x + 240, 480, 200, (0.95, 0.85, 0.6), 0.18)
    # pavement + road
    c.rectangle(0, 580, W, 70); c.set_source_rgba(*hexc('#5a5f68')); c.fill()
    c.rectangle(0, 650, W, 250); c.set_source_rgba(*hexc('#32363e')); c.fill()
    for xx in range(40, W, 220):
        p.rect(xx, 760, 120, 14, fill=hexc('#cfc9a0'), lw=0)
    p.line(0, 650, W, 650, lw=4)
    # crashed car
    p.poly([(980, 720), (1010, 660), (1180, 650), (1250, 700), (1260, 760), (980, 770)], fill=hexc('#a33b32'), lw=5)
    p.rect(1030, 668, 120, 34, fill=hexc('#1d2433'), lw=3)
    p.ellipse(1030, 772, 30, 30, fill=hexc('#15171c'), lw=4)
    p.ellipse(1210, 772, 30, 30, fill=hexc('#15171c'), lw=4)
    p.glow(1250, 720, 120, (1, 0.9, 0.6), 0.4)
    # street lamps
    for lx in (540, 1060):
        p.glow(lx, 260, 260, LAMP, 0.45)
    # window frame (we are inside)
    for xx in (0, 540, 1060, 1600):
        p.rect(xx - 14, 0, 28, H, fill=hexc('#1e2326'), lw=3)
    p.rect(0, 840, W, 60, fill=hexc('#1e2326'), lw=3)
    c.set_source_rgba(0.8, 0.9, 1.0, 0.06)
    c.move_to(60, 0); c.line_to(240, 0); c.line_to(60, 400); c.close_path(); c.fill()
    p.text('24H', 640, 120, 90, col=(0.95, 0.95, 0.9, 0.22), font='Archivo Black')  # mirrored window lettering ghost
    return s


def aerial():
    """Top-down view of the block at night (crowd moves per frame)."""
    s, c, p = _bg(hexc('#1b2230'))
    r = random.Random(4)
    # roads
    c.rectangle(0, 380, W, 150); c.set_source_rgba(*hexc('#2e333d')); c.fill()
    c.rectangle(700, 0, 160, H); c.set_source_rgba(*hexc('#2e333d')); c.fill()
    for xx in range(0, W, 90):
        if not 690 < xx < 870:
            p.rect(xx, 451, 50, 8, fill=hexc('#bdb68f'), lw=0)
    for k in range(7):  # crosswalks
        p.rect(720 + k * 20, 340, 12, 36, fill=hexc('#d8d4c4'), lw=0)
        p.rect(720 + k * 20, 534, 12, 36, fill=hexc('#d8d4c4'), lw=0)
    # rooftops
    blocks = [(30, 30, 640, 330), (900, 30, 670, 330), (30, 560, 640, 310), (900, 560, 670, 310)]
    for bx, by, bw, bh in blocks:
        x = bx
        while x < bx + bw - 60:
            w = r.randint(110, 220)
            w = min(w, bx + bw - x)
            col = r.choice(['#3a4256', '#434a5e', '#4b4f5a', '#3d4a4a', '#55473f'])
            p.rect(x, by, w - 8, bh, fill=hexc(col), lw=3.5)
            for _ in range(r.randint(1, 3)):
                ax, ay = x + r.randint(14, max(15, w - 60)), by + r.randint(14, bh - 50)
                p.rect(ax, ay, r.randint(26, 50), r.randint(22, 40), fill=hexc('#5d6477'), lw=2.5)
            if r.random() < 0.5:
                p.ellipse(x + w / 2, by + bh / 2, 22, 22, fill=hexc('#6b7080'), lw=2.5)
            p.hatch(x, by, w - 8, bh, gap=12, a=0.08)
            x += w
        for _ in range(5):
            tx, ty = bx + r.randint(0, bw), by + bh + r.randint(-4, 6)
    # trees
    for _ in range(10):
        tx, ty = r.choice([(r.randint(20, 680), r.randint(360, 375)), (r.randint(880, 1580), r.randint(535, 550))])
        p.ellipse(tx, ty, 18, 18, fill=hexc('#2f4a3a'), lw=2.5)
    # the laundromat (lit roof skylight) — marked
    p.rect(470, 560, 190, 120, fill=hexc('#5b5f52'), lw=4)
    p.rect(520, 590, 90, 50, fill=hexc('#e9f3dc'), lw=3)
    p.glow(565, 615, 120, (0.9, 1, 0.9), 0.35)
    # street lights pools
    for lx, ly in ((300, 390), (1200, 520), (690, 200), (870, 760)):
        p.glow(lx, ly, 130, LAMP, 0.35)
    # stuck cars
    for k in range(9):
        cx = 60 + k * 170 + r.randint(-20, 20)
        cy = 400 + r.choice([0, 70])
        if 680 < cx < 880:
            continue
        p.rect(cx, cy, 70, 34, fill=hexc(r.choice(['#a33b32', '#c9b25a', '#5d7a9a', '#d9d9d2'])), lw=3)
        p.rect(cx + 16, cy + 6, 36, 22, fill=hexc('#1b2130'), lw=2)
    return s


def shutter_wall():
    """Inside, facing the front: glass door + window with a metal shutter (drawn per frame)."""
    s, c, p = _bg(hexc('#3b4a4a'))
    p.hatch(0, 0, W, 640, gap=12, a=0.08)
    # outside through glass
    skyline(p, 260, 60, 1080, 560, seed=33, lit=0.2)
    p.glow(800, 330, 300, LAMP, 0.25)
    p.rect(260, 60, 1080, 560, fill=None, lw=6)
    for xx in (620, 980):
        p.rect(xx - 8, 60, 16, 560, fill=hexc('#262c2f'), lw=3)
    # floor
    c.rectangle(0, 640, W, 260); c.set_source_rgba(*hexc('#c9c3b5')); c.fill()
    p.shade(0, 640, W, 260, top=(0, 0, 0, 0.4), bot=(0, 0, 0, 0.05))
    p.line(0, 640, W, 640, lw=5)
    # side machines
    for x in (20, 1400):
        p.rect(x, 360, 180, 280, fill=hexc('#e1e4dd'), lw=4)
        p.ellipse(x + 90, 500, 58, 58, fill=hexc('#2c3a3e'), lw=4)
    # shutter housing
    p.rect(240, 30, 1120, 50, fill=hexc('#7b8288'), lw=5)
    return s


def draw_shutter(p, frac):
    """Ribbed metal shutter covering frac (0..1) of the window from the top."""
    y1 = 80 + 540 * frac
    p.rect(250, 70, 1100, y1 - 70, fill=hexc('#9aa1a6'), lw=5, wob=0.6)
    yy = 84
    while yy < y1 - 6:
        p.line(254, yy, 1346, yy, lw=2.2, ink=(0.25, 0.28, 0.3, 1))
        yy += 22
    p.rect(250, y1 - 16, 1100, 18, fill=hexc('#6d7378'), lw=4)
    p.shade(250, 70, 1100, y1 - 70, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.25))
    return y1


def gap_view():
    """Low angle from the floor: the 30 cm gap under the shutter."""
    s, c, p = _bg(hexc('#0f131c'))
    # outside strip: pavement under lamp light
    c.rectangle(0, 420, W, 220); c.set_source_rgba(*hexc('#4a4f57')); c.fill()
    p.glow(800, 560, 520, LAMP, 0.35)
    p.line(0, 640, W, 640, lw=4)
    # shutter bottom (above) and floor (below)
    p.rect(-10, -10, W + 20, 430, fill=hexc('#878e93'), lw=6)
    yy = 30
    while yy < 410:
        p.line(0, yy, W, yy, lw=3, ink=(0.25, 0.28, 0.3, 1))
        yy += 46
    p.rect(-10, 380, W + 20, 46, fill=hexc('#5e6469'), lw=5)
    c.rectangle(0, 640, W, 260); c.set_source_rgba(*hexc('#bdb6a7')); c.fill()
    p.shade(0, 640, W, 260, top=(0, 0, 0, 0.5), bot=(0, 0, 0, 0.1))
    return s


def phone_bg():
    """Close-up: hands holding a phone over the folding table."""
    s, c, p = _bg(hexc('#26302f'))
    p.rect(-20, 520, W + 40, 420, fill=hexc('#a88a62'), lw=5)
    p.hatch(0, 520, W, 380, gap=14, a=0.12)
    p.rect(150, 560, 420, 170, fill=hexc('#6c8ca8'), lw=4)
    p.glow(800, 420, 520, (0.85, 1, 0.92), 0.12)
    return s


def draw_phone(p, t, alert=True):
    cx, cy = 800, 470
    # hands/arms
    for sx in (-1, 1):
        p.poly([(cx + sx * 160, 900), (cx + sx * 150, cy + 120), (cx + sx * 120, cy + 60)], lw=10, closed=False, wob=0.5)
    p.poly([(cx - 150, cy - 300), (cx + 150, cy - 300), (cx + 150, cy + 300), (cx - 150, cy + 300)],
           fill=hexc('#15171c'), lw=6, wob=0.4)
    on = alert and (int(t * 2.2) % 2 == 0)
    scr = hexc('#d63a32') if on else hexc('#7e1f1b')
    p.rect(cx - 130, cy - 270, 260, 540, fill=scr, lw=3, wob=0.3)
    if alert:
        p.poly([(cx, cy - 190), (cx + 70, cy - 70), (cx - 70, cy - 70)], fill=(1, 1, 1, 1), lw=4)
        p.text('!', cx, cy - 108, 70, col=hexc('#d63a32'), font='Archivo Black')
        p.text('EMERGENCY', cx, cy - 10, 40, col=(1, 1, 1, 1), font='Archivo Black')
        p.text('ALERT', cx, cy + 40, 40, col=(1, 1, 1, 1), font='Archivo Black')
        p.text('STAY INDOORS', cx, cy + 110, 28, col=(1, 0.9, 0.88, 1), font='Archivo Black')
        p.text('LOCK ALL DOORS', cx, cy + 150, 28, col=(1, 0.9, 0.88, 1), font='Archivo Black')
    for sx in (-1, 1):
        p.ellipse(cx + sx * 150, cy + 60, 34, 46, fill=(0.985, 0.975, 0.955, 1), lw=5)
    if on:
        p.glow(cx, cy, 520, (1, 0.25, 0.2), 0.25)


CREAM = hexc('#f1ece2')


def card_rule(n, title, line):
    s, c, p = _bg(CREAM)
    p.text(f'RULE {n}', W / 2, 260, 70, col=(0.75, 0.15, 0.12, 1), font='Anton')
    p.text(title, W / 2, 400, 96, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text(line, W / 2, 520, 42, col=(0.35, 0.33, 0.33, 1), font='Archivo Black')
    return s


def card_title(a, b):
    s, c, p = _bg((0.03, 0.03, 0.04, 1))
    p.text(a, W / 2, 380, 120, col=(1, 1, 1, 1), font='Anton')
    p.text(b, W / 2, 520, 120, col=hexc('#d8a23a'), font='Anton')
    return s


def card_day(n, sub=''):
    s, c, p = _bg((0.03, 0.03, 0.04, 1))
    p.text(f'DAY {n}', W / 2, 420, 150, col=(1, 1, 1, 1), font='Anton')
    if sub:
        p.text(sub, W / 2, 560, 44, col=(0.8, 0.8, 0.8, 1), font='Archivo Black')
    return s


def card_supplies_bg():
    s, c, p = _bg(CREAM)
    p.text('SUPPLIES · DAY 0', W / 2, 150, 64, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text('WATER', 360, 330, 46, col=(0.2, 0.2, 0.2, 1), font='Archivo Black', anchor='l')
    p.text('FOOD', 360, 560, 46, col=(0.2, 0.2, 0.2, 1), font='Archivo Black', anchor='l')
    p.text('1 vending machine · 38 bottles × 0.5 L (1 icon = 2 bottles) · 12 snacks = 2,300 cal', W / 2, 800, 30,
           col=(0.4, 0.38, 0.36, 1), font='Archivo Black')
    return s


def bottle(p, x, y):
    p.rect(x + 12, y - 8, 16, 14, fill=hexc('#2a6fb0'), lw=2.5)
    p.poly([(x, y + 10), (x + 40, y + 10), (x + 40, y + 100), (x, y + 100)], fill=hexc('#59a9e6'), lw=3.5)
    p.rect(x + 4, y + 40, 32, 26, fill=(1, 1, 1, 0.75), lw=1.5)


def snack(p, x, y):
    p.poly([(x, y + 10), (x + 54, y), (x + 60, y + 80), (x + 4, y + 90)], fill=hexc('#e9873a'), lw=3.5)
    p.rect(x + 12, y + 30, 34, 22, fill=hexc('#f6e0b8'), lw=2)
