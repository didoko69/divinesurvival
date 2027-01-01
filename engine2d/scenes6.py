"""S3E5 backgrounds: Westgate Mall service corridor, frozen atrium, Tinkertown Toys (aisle, counter, grotto, stockroom,
grille POV, top-down plan, night fort), roof view of the mountain, cards. 1600x900 coords."""
import math, random
import cairocffi as cairo
from ink import Pen, hexc, INK
from scenes import _bg, W, H, SS, CREAM
from scenes3 import _grad
from scenes5 import mound, lamp, card_rule  # noqa

RED = (0.75, 0.15, 0.12, 1)
DARK = (0.12, 0.11, 0.12, 1)
GOLD = '#d9a832'


# ------------------------------------------------------------------ toy props
def teddy(p, x, y, s=1.0, col='#a0683c'):
    """(x,y) = bottom centre."""
    c = col
    p.ellipse(x, y - 30 * s, 26 * s, 30 * s, fill=hexc(c), lw=3.2)
    p.ellipse(x, y - 72 * s, 20 * s, 19 * s, fill=hexc(c), lw=3.2)
    for dx in (-15, 15):
        p.ellipse(x + dx * s, y - 88 * s, 7 * s, 7 * s, fill=hexc(c), lw=2.6)
    p.ellipse(x, y - 66 * s, 8 * s, 6 * s, fill=hexc('#e5c79a'), lw=2)
    for dx in (-7, 7):
        p.ellipse(x + dx * s, y - 76 * s, 2.4 * s, 2.4 * s, fill=(0.05, 0.05, 0.05, 1), lw=0)
    p.poly([(x - 8 * s, y - 52 * s), (x, y - 46 * s), (x + 8 * s, y - 52 * s), (x + 4 * s, y - 44 * s), (x - 4 * s, y - 44 * s)], fill=hexc('#b8312f'), lw=2)


def robot(p, x, y, s=1.0, col='#7fa0b8'):
    p.rect(x - 22 * s, y - 64 * s, 44 * s, 42 * s, fill=hexc(col), lw=3.2)
    p.rect(x - 16 * s, y - 92 * s, 32 * s, 26 * s, fill=hexc('#c9d5de'), lw=3)
    p.ellipse(x - 7 * s, y - 80 * s, 4 * s, 4 * s, fill=hexc('#e8c21e'), lw=1.5)
    p.ellipse(x + 7 * s, y - 80 * s, 4 * s, 4 * s, fill=hexc('#e8c21e'), lw=1.5)
    p.line(x, y - 92 * s, x, y - 104 * s, lw=2.4)
    p.ellipse(x, y - 106 * s, 3 * s, 3 * s, fill=hexc('#c9453b'), lw=1.5)
    p.rect(x - 16 * s, y - 22 * s, 12 * s, 22 * s, fill=hexc('#5d7a90'), lw=2.6)
    p.rect(x + 4 * s, y - 22 * s, 12 * s, 22 * s, fill=hexc('#5d7a90'), lw=2.6)


def toybox(p, x, y, w, h, col='#b98a56', label=True):
    """Cardboard box, (x,y) top-left."""
    p.rect(x, y, w, h, fill=hexc(col), lw=4)
    p.rect(x, y, w, h * 0.16, fill=hexc('#c99d68'), lw=3)
    p.line(x + w / 2, y, x + w / 2, y + h * 0.16, lw=2)
    if label:
        p.text('TOYS', x + w / 2, y + h * 0.58, max(14, w * 0.2), col=(0.4, 0.27, 0.16, 1), font='Archivo Black')
    p.hatch(x, y, w, h, gap=10, a=0.07)


def plane(p, x, y, s=1.0, col='#c9453b'):
    p.line(x, y - 90 * s, x, y - 30 * s, lw=1.5, ink=(0.2, 0.2, 0.2, 0.8))
    p.poly([(x - 56 * s, y), (x + 50 * s, y - 6 * s), (x + 64 * s, y + 4 * s), (x + 50 * s, y + 12 * s), (x - 56 * s, y + 8 * s)], fill=hexc(col), lw=3.2)
    p.poly([(x - 8 * s, y + 6 * s), (x + 10 * s, y - 28 * s), (x + 22 * s, y - 26 * s), (x + 14 * s, y + 6 * s)], fill=hexc('#e9dcc0'), lw=2.6)
    p.poly([(x - 56 * s, y + 2 * s), (x - 70 * s, y - 18 * s), (x - 46 * s, y - 4 * s)], fill=hexc('#e9dcc0'), lw=2.6)


def blocks(p, x, y, s=1.0):
    for k, (dx, dy, col) in enumerate(((0, 0, '#d84a3a'), (32, 0, '#e8c21e'), (16, -30, '#3a7fc1'))):
        p.rect(x + dx * s, y + dy * s - 30 * s, 30 * s, 30 * s, fill=hexc(col), lw=2.8)
        p.text('ABC'[k], x + dx * s + 15 * s, y + dy * s - 14 * s, 15 * s, col=(1, 1, 1, 1), font='Archivo Black')


def shelf_unit(p, x, y, w, h, rows=4, seed=1, snow=False, bears=True):
    """Shelf bay with toys. (x,y) top-left."""
    r = random.Random(seed)
    p.rect(x, y, w, h, fill=hexc('#6a4a36'), lw=5)
    p.hatch(x, y, w, h, gap=12, a=0.06)
    rh = h / rows
    for k in range(rows):
        yy = y + (k + 1) * rh
        p.rect(x + 4, yy - 10, w - 8, 12, fill=hexc('#8a6446'), lw=3)
        cx = x + 26
        while cx < x + w - 24:
            t = r.random()
            if t < 0.3 and bears:
                teddy(p, cx, yy - 10, rh / 130 * 0.9, r.choice(['#a0683c', '#c99a6a', '#7a5636', '#d8c09a']))
                cx += 46 * rh / 130 + 12
            elif t < 0.55:
                robot(p, cx, yy - 10, rh / 130 * 0.85, r.choice(['#7fa0b8', '#b8785a', '#7eb088']))
                cx += 44 * rh / 130 + 10
            elif t < 0.8:
                bw = r.randint(38, 56)
                bh = rh * r.uniform(0.5, 0.7)
                col = r.choice(['#c9453b', '#3a7fc1', '#e8c21e', '#5aa36a', '#d8893a'])
                p.rect(cx - bw / 2, yy - 10 - bh, bw, bh, fill=hexc(col), lw=3)
                p.rect(cx - bw / 2 + 6, yy - 10 - bh + 8, bw - 12, bh * 0.4, fill=(1, 1, 1, 0.75), lw=1.6)
                cx += bw + 8
            else:
                blocks(p, cx - 24, yy - 10, rh / 130)
                cx += 70 * rh / 130 + 10


def floor_tiles(p, c, y0, y1, a='#b8b2a4', b='#a29c8e'):
    _grad(c, 0, y0, W, y1 - y0, hexc(a), hexc(b))
    p.line(0, y0, W, y0, lw=5)
    for k in range(0, W + 200, 120):
        p.line(800 + (k - 800) * 0.6, y0, 800 + (k - 800) * 1.9, y1, lw=1.3, ink=(0, 0, 0, 0.18))
    for yy in (y0 + (y1 - y0) * 0.25, y0 + (y1 - y0) * 0.6):
        p.line(0, yy, W, yy, lw=1.3, ink=(0, 0, 0, 0.16))


def window_snowy(p, c, x, y, w, h, night=True):
    sky0, sky1 = ('#0b1230', '#27355f') if night else ('#8fa3b5', '#dde4e8')
    _grad(c, x, y, w, h, hexc(sky0), hexc(sky1))
    r = random.Random(x)
    for _ in range(70):
        c.set_source_rgba(1, 1, 1, 0.8); c.arc(x + r.uniform(0, w), y + r.uniform(0, h), r.uniform(1.2, 3.2), 0, 6.3); c.fill()
    p.poly([(x, y + h), (x + w * 0.3, y + h - 40), (x + w * 0.6, y + h - 26), (x + w, y + h - 50), (x + w, y + h)], fill=(0.94, 0.97, 1, 1), lw=3, wob=1.5)
    for k in range(1, 3):
        p.line(x + w * k / 3, y, x + w * k / 3, y + h, lw=6)
    p.line(x, y + h * 0.5, x + w, y + h * 0.5, lw=6)
    p.rect(x, y, w, h, lw=8)
    # frost in the corners
    for (fx, fy, sgn) in ((x, y, 1), (x + w, y, -1)):
        for k in range(8):
            a = 0.2 + k * 0.17
            p.line(fx, fy + k * 6, fx + sgn * (60 - k * 5), fy + 60 * a, lw=1.6, ink=(0.95, 0.98, 1, 0.7), wob=1)


# ------------------------------------------------------------------ places
def corridor():
    """Service corridor behind the mall: concrete, pipes, a camping lantern at the far end. Floor y~830."""
    s, c, p = _bg(hexc('#1a1c22'))
    _grad(c, 0, 0, W, 760, hexc('#3a3f48'), hexc('#555a62'))
    for xx in range(0, W, 200):
        p.line(xx, 0, xx, 760, lw=2, ink=(0, 0, 0, 0.3))
    p.hatch(0, 0, W, 760, gap=14, a=0.06)
    for yy, col in ((70, '#7a8a9a'), (110, '#b06a4a'), (150, '#6a7a8a')):
        p.rect(0, yy, W, 22, fill=hexc(col), lw=4)
        for xx in range(120, W, 300):
            p.rect(xx, yy - 4, 16, 30, fill=hexc('#8a8f96'), lw=3)
    _grad(c, 0, 760, W, 140, hexc('#6a6e74'), hexc('#3b3e44'))
    p.line(0, 760, W, 760, lw=5)
    for xx in range(0, W, 180):
        p.line(xx, 760, xx - 40, 900, lw=1.6, ink=(0, 0, 0, 0.3))
    # doors: left STAFF ONLY, right far end open with warm light
    p.rect(60, 300, 200, 460, fill=hexc('#4a5560'), lw=6)
    p.rect(80, 320, 160, 200, fill=hexc('#3a4550'), lw=4)
    p.rect(90, 270, 140, 26, fill=hexc('#2a8f4a'), lw=3.5); p.text('STAFF ONLY', 160, 283, 16, col=(1, 1, 1, 1), font='Archivo Black')
    # crates and the lantern
    for (bx, by, bw, bh) in ((1040, 640, 140, 120), (1200, 600, 120, 160), (1320, 660, 160, 100)):
        p.rect(bx, by, bw, bh, fill=hexc('#8a6a44'), lw=4.5)
        for k in range(1, 4):
            p.line(bx, by + bh * k / 4, bx + bw, by + bh * k / 4, lw=2, ink=(0, 0, 0, 0.35))
    p.line(1260, 330, 1260, 560, lw=3, ink=(0.2, 0.2, 0.2, 1))
    p.rect(1240, 560, 40, 40, fill=hexc('#f0c26a'), lw=3.5)
    p.glow(1260, 580, 520, (1, 0.8, 0.45), 0.6)
    p.glow(1260, 700, 340, (1, 0.75, 0.4), 0.35)
    # boot prints in the dust (size 42), going in
    for k in range(9):
        p.ellipse(420 + k * 70, 800 + (k % 2) * 16, 13, 24, fill=(0.2, 0.2, 0.22, 0.85), lw=0)
    p.shade(0, 0, W, H, top=(0, 0, 0.05, 0.4), bot=(0, 0, 0.05, 0.25))
    return s


def atrium(mood='dawn'):
    """Mall atrium seen from a first-floor balcony: fallen skylight, snow heaped on the frozen fountain, shop fronts, TINKERTOWN sign."""
    s, c, p = _bg(hexc('#1a2030'))
    _grad(c, 0, 0, W, 360, hexc('#5a6a8a' if mood == 'dawn' else '#0e1530'), hexc('#c8d2e0' if mood == 'dawn' else '#2a3a60'))
    # broken skylight frame
    for k in range(9):
        x0 = 100 + k * 180
        p.line(x0, 0, 800 + (x0 - 800) * 0.4, 330, lw=7, ink=hexc('#3a4048'), wob=0.8)
    for k in range(5):
        p.line(0, 40 + k * 70, W, 40 + k * 70 + 20, lw=6, ink=hexc('#3a4048'), wob=0.8)
    p.poly([(520, 0), (640, 120), (600, 150), (720, 290), (560, 200), (480, 70)], fill=(0.92, 0.96, 1, 0.95), lw=3, wob=2)   # snow coming through the hole
    p.poly([(1040, 0), (1160, 90), (1110, 160), (1190, 0)], fill=(0.92, 0.96, 1, 0.9), lw=3, wob=2)
    # shop fronts left and right, far wall
    p.rect(0, 250, W, 330, fill=hexc('#6a6f7a'), lw=5)
    for xx in range(0, W, 200):
        p.line(xx, 250, xx, 580, lw=2, ink=(0, 0, 0, 0.3))
    # TINKERTOWN TOYS front (right)
    p.rect(900, 300, 620, 290, fill=hexc('#a8483c'), lw=6)
    p.rect(900, 300, 620, 64, fill=hexc('#2a3a6a'), lw=5)
    p.text('TINKERTOWN TOYS', 1210, 333, 44, col=hexc('#f0d060'), font='Anton')
    p.rect(930, 384, 560, 200, fill=hexc('#2a2f3a'), lw=5)
    for xx in range(934, 1490, 16):
        p.line(xx, 384, xx, 584, lw=2.2, ink=(0.6, 0.62, 0.68, 1))
    p.rect(930, 372, 560, 16, fill=hexc('#8a909a'), lw=3.5)          # grille box
    p.poly([(1060, 440), (1100, 440)], lw=7, closed=False, ink=(0.97, 0.97, 0.92, 0.9), wob=1)  # chalk note on the grille
    p.ellipse(1085, 470, 10, 7, fill=(0.97, 0.97, 0.92, 0.9), lw=0); p.poly([(1095, 468), (1095, 432), (1116, 440)], lw=4, closed=False, ink=(0.97, 0.97, 0.92, 0.9), wob=1)
    p.glow(1210, 500, 220, (1, 0.75, 0.4), 0.18)
    # other shops, dark
    p.rect(120, 340, 560, 244, fill=hexc('#3a4050'), lw=5)
    p.text('SHOE BAR', 400, 376, 30, col=(0.6, 0.62, 0.7, 1), font='Archivo Black')
    p.rect(150, 400, 500, 176, fill=hexc('#1a1e28'), lw=4)
    # floor
    _grad(c, 0, 580, W, 320, hexc('#c8d0da'), hexc('#8a98ac'))
    p.line(0, 580, W, 580, lw=5)
    for k in range(0, W + 200, 140):
        p.line(800 + (k - 800) * 0.5, 580, 800 + (k - 800) * 2.4, 900, lw=1.4, ink=(0, 0, 0, 0.14))
    # fountain hill of snow
    mound(p, 470, 690, 520, 150)
    p.ellipse(730, 686, 230, 40, fill=hexc('#9ab4c8'), lw=4)
    mound(p, 80, 760, 420, 70); mound(p, 1100, 770, 460, 80); mound(p, 500, 860, 700, 60)
    # balcony rail across the foreground
    p.rect(0, 800, W, 22, fill=hexc('#2a2e36'), lw=4)
    for xx in range(20, W, 60):
        p.rect(xx, 822, 12, 90, fill=hexc('#3a3f48'), lw=3)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.08, 0.05), bot=(0, 0.03, 0.1, 0.35))
    return s


def _toy_wall(p, c, night=False, window=True):
    p.rect(0, 0, W, 740, fill=hexc('#d7c9a8' if not night else '#8a8478'), lw=0)
    for xx in range(0, W, 64):
        c.set_source_rgba(0.5, 0.7, 0.7, 0.22); c.rectangle(xx, 0, 28, 740); c.fill()
    p.hatch(0, 0, W, 740, gap=16, a=0.05)
    # ceiling tiles + light panels
    p.rect(0, 0, W, 80, fill=hexc('#a9a597' if not night else '#55524a'), lw=0)
    for xx in range(0, W, 200):
        p.line(xx, 0, xx, 80, lw=1.6, ink=(0, 0, 0, 0.3))
    p.line(0, 80, W, 80, lw=4)
    p.rect(0, 734, W, 18, fill=hexc('#ece6d6' if not night else '#8a8678'), lw=3)


def toy_aisle(night=False):
    """Tinkertown aisle: shelves both sides, planes on wires, snowy window at the left end. Floor y~840."""
    s, c, p = _bg(hexc('#222428'))
    _toy_wall(p, c, night)
    window_snowy(p, c, 40, 150, 320, 380, night=True)
    shelf_unit(p, 420, 190, 480, 540, rows=4, seed=4)
    shelf_unit(p, 940, 190, 480, 540, rows=4, seed=9)
    p.rect(1440, 180, 160, 560, fill=hexc('#6a4a36'), lw=5)
    for k in range(4):
        toybox(p, 1452, 200 + k * 134, 136, 116, col='#c4a070')
    for (px, py, ps, col) in ((560, 120, 0.9, '#c9453b'), (1040, 104, 0.8, '#3a7fc1'), (1300, 126, 1.0, '#e8c21e'), (240, 110, 0.8, '#5aa36a')):
        plane(p, px, py, ps, col)
    floor_tiles(p, c, 740, 900, '#b9b09c', '#8f8776')
    # front-of-shelf floor stock: stacked boxes left + right
    toybox(p, 1240, 720, 150, 120); toybox(p, 1300, 620, 130, 100)
    toybox(p, 20, 720, 140, 120)
    p.glow(800, 120, 700, (1, 0.95, 0.8), 0.18 if not night else 0.05)
    if night:
        p.shade(0, 0, W, H, top=(0.02, 0.04, 0.14, 0.55), bot=(0.02, 0.04, 0.14, 0.62))
    else:
        p.shade(0, 0, W, H, top=(0, 0.03, 0.1, 0.22), bot=(0, 0.03, 0.1, 0.14))
    return s


def toy_counter():
    """The counter: wooden till counter centre with the music box spot at (800,560), bears behind, window left. Floor y~850."""
    s, c, p = _bg(hexc('#222428'))
    _toy_wall(p, c)
    window_snowy(p, c, 60, 140, 360, 400, night=True)
    shelf_unit(p, 520, 180, 420, 520, rows=4, seed=21)
    shelf_unit(p, 1000, 180, 400, 520, rows=4, seed=22)
    floor_tiles(p, c, 740, 900, '#b9b09c', '#8f8776')
    # counter
    p.rect(560, 590, 640, 40, fill=hexc('#9a6a44'), lw=5)
    p.rect(570, 630, 620, 210, fill=hexc('#7a5236'), lw=5)
    p.hatch(570, 630, 620, 210, gap=12, a=0.08)
    for xx in (640, 880, 1120):
        p.rect(xx - 50, 650, 100, 150, fill=hexc('#8a6446'), lw=3.5)
        p.ellipse(xx, 720, 6, 6, fill=hexc(GOLD), lw=2)
    # till
    p.rect(1010, 520, 130, 70, fill=hexc('#8a9098'), lw=4.5)
    p.rect(1030, 490, 90, 40, fill=hexc('#2a3a3a'), lw=4); p.text('0.00', 1075, 512, 22, col=(0.4, 1, 0.6, 1), font='Archivo Black')
    # glass dome base + note strip spot (note drawn in overlay)
    p.ellipse(800, 590, 70, 14, fill=hexc('#6a4a36'), lw=3)
    # stacks of boxes left, TOYS
    toybox(p, 40, 700, 180, 140); toybox(p, 230, 720, 160, 120); toybox(p, 90, 590, 150, 120)
    toybox(p, 1380, 700, 190, 140)
    p.glow(800, 500, 420, (1, 0.85, 0.5), 0.2)
    p.shade(0, 0, W, H, top=(0, 0.03, 0.1, 0.22), bot=(0, 0.03, 0.1, 0.14))
    return s


def grotto():
    """Santa's Grotto: cotton-wool snow arch, red velvet chair, sack, fake reindeer, a brick chimney that is really a shaft. Floor y~850."""
    s, c, p = _bg(hexc('#222428'))
    _toy_wall(p, c)
    _grad(c, 0, 80, W, 660, hexc('#3a2a5a'), hexc('#1a1a3a'))
    for k in range(120):
        r = random.Random(k)
        c.set_source_rgba(1, 1, 0.8, 0.55); c.arc(r.uniform(0, W), r.uniform(90, 640), r.uniform(1.2, 2.6), 0, 6.3); c.fill()
    # arch
    p.poly([(60, 740), (60, 240), (200, 120), (800, 80), (1400, 120), (1540, 240), (1540, 740), (1480, 740), (1480, 260), (1380, 170), (800, 130), (220, 170), (120, 260), (120, 740)], fill=hexc('#e8eef4'), lw=4.5, wob=2)
    for k in range(16):
        p.ellipse(120 + k * 90, 150 + (k % 3) * 10, 40, 24, fill=(0.97, 0.98, 1, 1), lw=3)
    p.text('SANTA IS HERE!', 800, 104, 38, col=hexc('#c9453b'), font='Anton')
    # brick chimney (right) with real iron rungs behind the fire
    p.rect(1080, 260, 330, 480, fill=hexc('#a9553f'), lw=6)
    for yy in range(270, 740, 30):
        p.line(1080, yy, 1410, yy, lw=1.8, ink=(0, 0, 0, 0.35))
        for xx in range(1090 + (yy // 30 % 2) * 30, 1410, 60):
            p.line(xx, yy, xx, yy + 30, lw=1.8, ink=(0, 0, 0, 0.35))
    p.rect(1150, 400, 190, 340, fill=hexc('#1a1212'), lw=6)
    p.glow(1245, 620, 200, (1, 0.5, 0.2), 0.4)
    for k in range(5):
        p.rect(1220, 420 + k * 66, 50, 10, fill=hexc('#7a7f88'), lw=2.6)          # rungs inside
    p.rect(1060, 250, 370, 24, fill=hexc('#6a4a36'), lw=5)
    for k in range(3):
        p.rect(1110 + k * 100, 190, 42, 60, fill=hexc(['#c9453b', '#3a7fc1', '#e8c21e'][k]), lw=3.5)          # stockings
    # chair
    p.rect(440, 300, 220, 300, fill=hexc('#a82f32'), lw=6, wob=1)
    p.rect(420, 500, 270, 150, fill=hexc('#b8393a'), lw=6)
    p.rect(400, 440, 50, 210, fill=hexc('#8a2628'), lw=5); p.rect(670, 440, 50, 210, fill=hexc('#8a2628'), lw=5)
    p.rect(440, 650, 40, 90, fill=hexc('#5a3a26'), lw=4); p.rect(640, 650, 40, 90, fill=hexc('#5a3a26'), lw=4)
    for k in range(7):
        p.ellipse(470 + k * 30, 320 + (k % 2) * 8, 6, 6, fill=hexc(GOLD), lw=2)
    # sack + reindeer + tree
    p.ellipse(860, 690, 110, 96, fill=hexc('#a8825a'), lw=5)
    p.poly([(810, 610), (870, 560), (920, 610)], fill=hexc('#8a6a44'), lw=4)
    for k, (tx, ty) in enumerate(((800, 660), (880, 630), (900, 700))):
        p.rect(tx, ty, 34, 34, fill=hexc(['#3a7fc1', '#e8c21e', '#5aa36a'][k]), lw=3)
        p.line(tx, ty + 17, tx + 34, ty + 17, lw=3, ink=(0.9, 0.3, 0.3, 1))
    p.poly([(230, 740), (250, 560), (330, 560), (350, 740)], fill=hexc('#8a6446'), lw=4.5)          # reindeer (cardboard)
    p.ellipse(300, 530, 40, 32, fill=hexc('#8a6446'), lw=4.5)
    p.line(280, 500, 250, 440, lw=6, ink=hexc('#5a4030')); p.line(320, 500, 350, 440, lw=6, ink=hexc('#5a4030'))
    p.ellipse(316, 536, 7, 7, fill=hexc('#c9453b'), lw=2)
    floor_tiles(p, c, 740, 900, '#c8cdd4', '#9aa2ac')
    p.glow(300, 300, 360, (0.6, 0.5, 1), 0.2)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.08, 0.3), bot=(0, 0.02, 0.08, 0.3))
    return s


def stockroom():
    """Back stockroom: steel racks, cartons, a steel door with a padlock (left), strip light. Floor y~850."""
    s, c, p = _bg(hexc('#1a1c20'))
    _grad(c, 0, 0, W, 760, hexc('#474c54'), hexc('#626870'))
    p.hatch(0, 0, W, 760, gap=14, a=0.06)
    for k, xx in enumerate((300, 720, 1140)):
        p.rect(xx, 140, 340, 600, fill=hexc('#4a6a8a'), lw=5)
        for yy in (320, 520, 720):
            p.rect(xx - 6, yy - 20, 352, 18, fill=hexc('#c9692a'), lw=3.5)
            cx = xx + 10
            while cx < xx + 320:
                bw = random.Random(cx + yy).randint(70, 110)
                toybox(p, cx, yy - 20 - 150 + (yy - 320) // 40 * 0, min(bw, xx + 330 - cx), 150 - (yy - 320) // 80, col='#b98a56', label=(cx % 3 == 0))
                cx += bw + 4
    p.rect(20, 220, 220, 520, fill=hexc('#7a828c'), lw=6)
    p.rect(40, 240, 180, 480, fill=hexc('#6a727c'), lw=4)
    p.line(40, 480, 220, 480, lw=4)
    p.rect(168, 470, 30, 40, fill=hexc('#c9a24a'), lw=3.5)
    p.ellipse(183, 530, 12, 14, fill=hexc('#c9a24a'), lw=3.5)
    p.text('STOCK', 130, 290, 40, col=hexc('#e9d9a0'), font='Anton')
    floor_tiles(p, c, 740, 900, '#8a8f96', '#5a5f66')
    p.rect(300, 60, 1000, 20, fill=hexc('#eef6ff'), lw=4)
    p.glow(800, 80, 700, (0.85, 0.95, 1), 0.3)
    p.shade(0, 0, W, H, top=(0, 0.02, 0.08, 0.25), bot=(0, 0.02, 0.08, 0.3))
    return s


def grille_pov():
    """POV from behind the shutter: thick vertical bars, frosted atrium beyond."""
    s, c, p = _bg(hexc('#18202e'))
    _grad(c, 0, 0, W, 520, hexc('#4a5a7a'), hexc('#b8c4d4'))
    for k in range(7):
        x0 = 120 + k * 220
        p.line(x0, 0, 800 + (x0 - 800) * 0.5, 300, lw=8, ink=hexc('#3a4048'), wob=0.8)
    p.poly([(500, 0), (620, 110), (580, 150), (700, 300), (540, 190), (470, 60)], fill=(0.92, 0.96, 1, 0.95), lw=3, wob=2)
    _grad(c, 0, 440, W, 460, hexc('#c8d0da'), hexc('#8a98ac'))
    mound(p, 500, 610, 560, 140)
    mound(p, 20, 700, 400, 90); mound(p, 1140, 700, 440, 100)
    # the grille: bars
    for xx in range(0, W, 38):
        p.rect(xx, 0, 14, 900, fill=hexc('#50565e'), lw=3)
    p.rect(0, 0, W, 60, fill=hexc('#3a4048'), lw=5)
    p.rect(0, 820, W, 80, fill=hexc('#3a4048'), lw=5)
    for k in range(4):
        p.line(0, 240 + k * 160, W, 240 + k * 160, lw=2.6, ink=(0.3, 0.32, 0.36, 0.9))
    p.shade(0, 0, W, H, top=(0, 0.02, 0.08, 0.15), bot=(0, 0.03, 0.1, 0.35))
    return s


def aerial_store():
    """Top-down plan of Tinkertown Toys. Grille (south/bottom) to the atrium, counter centre, grotto NE, stockroom NW, staff door W."""
    s, c, p = _bg(hexc('#e6e9ee'))
    p.rect(200, 90, 1200, 720, fill=hexc('#d9d2c0'), lw=8)
    p.hatch(200, 90, 1200, 720, gap=22, a=0.05)
    for k in range(0, 1200, 60):
        p.line(200 + k, 90, 200 + k, 810, lw=1.2, ink=(0, 0, 0, 0.1))
    # stockroom NW
    p.rect(200, 90, 300, 240, fill=hexc('#a9b2bc'), lw=6)
    p.text('STOCK', 350, 205, 40, col=DARK, font='Anton')
    p.rect(200, 240, 20, 70, fill=hexc('#7a828c'), lw=3)
    # grotto NE
    p.rect(1030, 90, 370, 270, fill=hexc('#c9b8dc'), lw=6)
    p.text("SANTA'S", 1215, 190, 40, col=DARK, font='Anton'); p.text('GROTTO', 1215, 240, 40, col=DARK, font='Anton')
    p.ellipse(1180, 140, 24, 24, fill=hexc('#b8393a'), lw=4)
    p.rect(1300, 100, 90, 60, fill=hexc('#a9553f'), lw=4); p.text('FLUE', 1345, 130, 20, col=(1, 1, 1, 1), font='Archivo Black')
    # aisles (shelf rows)
    for k, xx in enumerate((560, 760, 960)):
        p.rect(xx, 140, 70, 330, fill=hexc('#8a6446'), lw=4.5)
        for yy in range(150, 460, 30):
            p.ellipse(xx + 35, yy, 20, 11, fill=hexc(['#c9453b', '#3a7fc1', '#e8c21e'][k]), lw=2)
        p.text(f'AISLE {k + 4}', xx + 35, 500, 22, col=DARK, font='Archivo Black')
    # counter
    p.rect(640, 590, 330, 70, fill=hexc('#9a6a44'), lw=5)
    p.ellipse(805, 626, 20, 20, fill=hexc(GOLD), lw=4)
    p.text('MUSIC BOX', 805, 690, 24, col=(0.5, 0.35, 0.1, 1), font='Archivo Black')
    # boxes fort (SW)
    for k in range(5):
        p.rect(260 + (k % 3) * 60, 560 + (k // 3) * 60, 52, 52, fill=hexc('#b98a56'), lw=3.5)
    p.text('YOUR CAMP', 340, 720, 22, col=DARK, font='Archivo Black')
    # grille (south wall)
    p.rect(420, 800, 760, 22, fill=hexc('#50565e'), lw=5)
    for xx in range(430, 1180, 20):
        p.line(xx, 800, xx, 822, lw=2)
    p.text('GRILLE  →  ATRIUM', 800, 846, 26, col=RED, font='Archivo Black')
    # staff door W
    p.rect(190, 440, 22, 90, fill=hexc('#2a8f4a'), lw=4)
    p.text('STAFF', 130, 482, 22, col=DARK, font='Archivo Black')
    return s


def roofview():
    """Mall roof at dawn looking north to the mountain; cable line with a red cabin halfway up. Floor (roof snow) y~800."""
    s, c, p = _bg(hexc('#2a3050'))
    _grad(c, 0, 0, W, 520, hexc('#3a4272'), hexc('#f2b08c'))
    p.glow(1250, 470, 620, (1, 0.7, 0.45), 0.55)
    # far ridge
    p.poly([(0, 500), (180, 380), (330, 440), (520, 300), (740, 420), (960, 220), (1180, 400), (1400, 300), (1600, 420), (1600, 560), (0, 560)], fill=hexc('#7a84a6'), lw=4.5, wob=1.5)
    p.poly([(520, 300), (580, 344), (540, 360), (480, 340)], fill=(1, 1, 1, 0.95), lw=2.6)
    p.poly([(960, 220), (1030, 284), (990, 300), (920, 280)], fill=(1, 1, 1, 0.95), lw=2.6)
    # the mountain (main) with cable line
    p.poly([(700, 560), (1020, 180), (1160, 120), (1300, 200), (1600, 520), (1600, 600), (700, 600)], fill=hexc('#596a8a'), lw=5, wob=1.5)
    p.poly([(1020, 180), (1160, 120), (1300, 200), (1240, 230), (1150, 190), (1080, 240)], fill=(0.96, 0.98, 1, 1), lw=3, wob=1.5)
    p.hatch(700, 180, 900, 420, gap=16, a=0.08)
    # pylons and cable
    pts = [(760, 560), (930, 430), (1090, 300), (1200, 180)]
    for (px, py) in pts:
        p.line(px, py, px, py + 50, lw=6, ink=hexc('#2a2e36'))
        p.line(px - 16, py, px + 16, py, lw=5, ink=hexc('#2a2e36'))
    p.poly([(pts[0][0], pts[0][1]), (pts[1][0], pts[1][1]), (pts[2][0], pts[2][1]), (pts[3][0], pts[3][1])], lw=3, closed=False, ink=hexc('#1a1c22'), wob=0.4)
    # red cabin hanging at (1010, 368)
    p.line(1010, 348, 1010, 370, lw=3, ink=hexc('#1a1c22'))
    p.rect(984, 370, 52, 36, fill=hexc('#c0332d'), lw=3.5)
    p.rect(992, 378, 16, 14, fill=hexc('#ffe9a0'), lw=2); p.rect(1014, 378, 16, 14, fill=hexc('#2a3a5a'), lw=2)
    # snowy foreground town/roof
    _grad(c, 0, 560, W, 340, hexc('#dfe7ee'), hexc('#9aaac0'))
    p.line(0, 560, W, 560, lw=4)
    for (bx, bw, bh) in ((60, 260, 120), (380, 200, 90), (1240, 300, 140), (1000, 160, 70)):
        p.rect(bx, 560 - bh + 20, bw, bh, fill=hexc('#5a6070'), lw=4.5)
        p.poly([(bx - 6, 560 - bh + 20), (bx + bw + 6, 560 - bh + 20), (bx + bw, 560 - bh + 6), (bx, 560 - bh + 4)], fill=(0.97, 0.98, 1, 1), lw=3)
    # roof: vents and a hatch
    p.rect(1150, 690, 150, 90, fill=hexc('#6a707a'), lw=5); p.rect(1120, 676, 210, 24, fill=hexc('#8a909a'), lw=4)
    p.poly([(1110, 690), (1340, 690), (1320, 672), (1130, 672)], fill=(0.97, 0.98, 1, 1), lw=3, wob=1.5)
    for (vx, vy) in ((260, 720), (520, 740)):
        p.rect(vx, vy, 60, 50, fill=hexc('#7a808a'), lw=4); p.ellipse(vx + 30, vy, 40, 12, fill=hexc('#555b63'), lw=4)
    mound(p, 20, 840, 500, 70); mound(p, 880, 860, 600, 80)
    p.shade(0, 560, W, 340, top=(0.4, 0.5, 0.7, 0), bot=(0.1, 0.15, 0.3, 0.25))
    return s


# ------------------------------------------------------------------ cards
def _row_card(title, rows, foot, big=None, colw=1360, vcol=(0.85, 0.45, 0.15, 1)):
    s, c, p = _bg(CREAM)
    p.text(title, W / 2, 100, 54, col=DARK, font='Anton')
    y = 210
    for name, v in rows:
        b = name == big
        p.text(name, 230, y, 34, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, colw, y, 46 if b else 40, col=RED if b else vcol, font='Anton', anchor='r')
        y += 76
    p.line(230, y - 30, colw, y - 30, lw=3)
    p.text(foot, W / 2, y + 44, 34, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    return s


def card_supplies108():
    return _row_card('SUPPLIES · DAY 108 · WESTGATE MALL', [
        ('Carried from Maple Close (Day 104)', '18,000 cal'), ('Three people × 5 days × 1,200 cal', '− 18,000 cal'),
        ('Crumbs left in the packs', '1,100 cal'), ('Three people eat', '3,600 / day'), ('1,100 ÷ 3,600', '7 hours'),
        ('Water in the bottles', '2.5 L')],
        'Seven hours of food. Three litres of water. One shop with its lights on.', big='1,100 ÷ 3,600')


def card_xmas():
    return _row_card('THE CHRISTMAS AISLE · TINKERTOWN TOYS', [
        ('190 advent calendars × 24 chocolates × 13 cal', '59,280 cal'), ('400 bags of chocolate coins × 90 cal', '36,000 cal'),
        ('TOTAL', '95,280 cal'), ('Three people eat', '3,600 / day'), ('95,280 ÷ 3,600', '26.5 days'),
        ('Junior Explorer stoves + lanterns', '4 + 11')],
        'Enough sugar to wait out the winter. Not enough protein to stay strong.', big='TOTAL')


def card_toys():
    return _row_card('EVERY TOY IS A BELL · AISLE AUDIT', [
        ('Wind-up toys (spring ticks)', '212'), ('Battery toys (beeps, drums, songs)', '106'),
        ('Total that can make a steady sound', '318'), ('Batteries pulled, 4 per toy, average', '≈ 1,270'),
        ('Three people, two hours a day', 'Days 110–112')],
        'Three hundred and eighteen possible alarms. Every one of them silenced by hand.', big='Total that can make a steady sound')


def card_tune():
    s, c, p = _bg(CREAM)
    p.text('THE TUNE · ONE WIND', W / 2, 100, 58, col=DARK, font='Anton')
    rows = [('Notes in the tune', '12'), ('Seconds for one full wind', '38 s'), ('Infected in the atrium before', '60'),
            ('At the grille 10 minutes later', '23'), ('At the grille after 3 hours', '4'), ('Cold sleeps them again at', '− 6 °C')]
    y = 210
    for name, v in rows:
        p.text(name, 250, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(v, 1350, y, 42, col=(0.15, 0.3, 0.55, 1), font='Anton', anchor='r')
        y += 76
    p.line(250, y - 30, 1350, y - 30, lw=3)
    p.text('One wind wakes a third of the atrium. The cold puts them back to sleep.', W / 2, y + 44, 34, col=RED, font='Archivo Black')
    return s


def card_snow():
    return _row_card('THE ROOF · DAY 124 · SNOW LOAD', [
        ('Atrium glass still standing', '540 m²'), ('Snow on it (70 cm × 200 kg/m³)', '140 kg / m²'),
        ('Total weight', '75,600 kg'), ('What the frame is rated for', '60,000 kg'), ('Over the limit by', '15,600 kg'),
        ('Snowfall forecast (radio)', '4 more days')],
        'When the glass goes, it goes all at once. Every head in the mall will turn.', big='Over the limit by')


def card_rulex(n, title, line, tag=''):
    return card_rule(n, title, line, tag)
