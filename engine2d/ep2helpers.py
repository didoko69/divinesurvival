import random, math
import sample as S
from ink import hexc

def scenes_ease(x):
    return S.ease(x)

def faces_up(p, t, n=70, seed=7, box=(330, 180, 1270, 880), rise=True, zoom=1.0, quiet=False):
    r = random.Random(seed)
    x0, y0, x1, y1 = box
    for i in range(n):
        gx = r.uniform(x0, x1); gy = r.uniform(y0, y1)
        sz = (9 + (gy - 150) / 740 * 28) * zoom
        k = scenes_ease((t - r.uniform(0, 1.2)) / 0.9) if rise else 1.0
        if quiet:
            k *= max(0.15, 1 - t / 3.0)
        if k <= 0.02:
            continue
        sway = math.sin(t * 1.3 + i) * 3
        x, y = gx + sway, gy - (1 - k) * 8
        p.ellipse(x, y, sz, sz * 1.05, fill=(0.62, 0.72, 0.6, 0.3 + 0.7 * k), lw=2.6, wob=0.6)
        if k > 0.5:
            for dx in (-0.36, 0.36):
                p.c.set_source_rgba(0.96, 0.96, 0.85, 1); p.c.arc(x + dx * sz, y - sz * 0.12, sz * 0.2, 0, 6.3); p.c.fill()
            p.ellipse(x, y + sz * 0.45, sz * 0.22, sz * 0.14, fill=(0.1, 0.08, 0.08, 1), lw=1)
            for sx in (-1, 1):
                p.line(x + sx * sz * 0.95, y + sz * 0.7, x + sx * sz * 1.5, y - sz * 0.5 + math.sin(t * 3 + i) * 3, lw=max(2, sz * 0.18), ink=(0.5, 0.62, 0.5, 1))


def scenes_ease(x):
    return S.ease(x)


def draw_ladder(p, t, swing, length):
    c = p.c
    c.save()
    c.translate(820, -20)
    ang = (0.075 * math.sin(t * 2 * math.pi * 0.9) * (1 if swing else 0.0))
    c.rotate(ang)
    for sx in (-60, 60):
        p.poly([(sx, 0), (sx, length)], lw=10, closed=False, wob=0.5, ink=(0.04, 0.04, 0.04, 1))
        p.poly([(sx, 0), (sx, length)], lw=5, closed=False, wob=0.2, ink=(0.62, 0.62, 0.58, 1))
    yy = 40
    while yy < length:
        p.line(-66, yy, 66, yy, lw=8, ink=(0.04, 0.04, 0.04, 1), wob=0.4)
        p.line(-66, yy - 1, 66, yy - 1, lw=4, ink=(0.62, 0.62, 0.58, 1), wob=0.3)
        yy += 66
    if length < 400:   # wrapped in a tea towel
        p.rect(-70, length - 30, 140, 34, fill=hexc('#d9d3c2'), lw=4)
        for k in range(5):
            p.line(-60 + k * 30, length - 28, -60 + k * 30, length + 2, lw=2, ink=(0.7, 0.2, 0.2, 0.8))
    c.restore()


