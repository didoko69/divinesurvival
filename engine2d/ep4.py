import os, sys, math, json, subprocess, random
import numpy as np, cv2, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ink, hero, scenes, scenes2, scenes3, scenes4, scenes5
from ink import Pen, new_surface, to_np, hexc
from ep4_script import SHOTS
import sample as S
import cairocffi as cairo

FPS = 24
OW, OH = 1920, 1080
OUT = '/home/claude/s3/ep4'
os.makedirs(OUT, exist_ok=True)
W, Hh = scenes.W, scenes.H
RADIO_VOICE = 'af_bella'

BG = {
    'street_stop': scenes4.street_stop(), 'bus_in': scenes4.bus_in(), 'bus_front': scenes4.bus_front(),
    'maple_dusk': scenes5.maple('dusk'), 'maple_dawn': scenes5.maple('dawn'),
    'window_dawn': scenes5.window('dawn'), 'window_dusk': scenes5.window('dusk'), 'window_night': scenes5.window('night'),
    'aerial_maple': scenes5.aerial_maple(), 'peephole': scenes5.peephole(), 'gatepost': scenes5.gatepost(),
    'hall': scenes5.hall(), 'kitchen': scenes5.kitchen(), 'lounge': scenes5.lounge(), 'cellar': scenes5.cellar(),
    'backyard': scenes5.backyard(), 'mall_yard': scenes5.mall_yard(), 'route_map': scenes5.route_map(),
    'supplies90': scenes5.card_supplies90(), 'log': scenes5.card_log(), 'gate': scenes5.card_gate(),
    'decision': scenes5.card_decision(), 'routec': scenes5.card_route(),
    'rule10': scenes5.card_rule(10, 'A CLEAN PATH IS A ROAD', 'They walk where it is easy. Never step on it.', ''),
    'rule11': scenes5.card_rule(11, 'NEVER BE HOME AT SIX', "Walter's shovel is the whole street's alarm clock.", ''),
    'title': scenes.card_title('WHO DUG', 'THIS?'),
    'end': scenes2.card_end('Snowed-In Toy Store  |  S3E5'),
}
for d in (91, 93, 97, 98, 102, 104, 108):
    BG[f'daycard{d}'] = scenes.card_day(d, {91: 'MAPLE CLOSE', 97: 'WHO DUG THIS?', 98: 'NIGHT WATCH', 104: '04:50 AM', 108: 'WESTGATE MALL'}.get(d, ''))


# ---------------------------------------------------------------- characters
def ada(p, x, y, s=0.95, pose='stand', t=0.0, face=-1):
    if pose == 'walk':
        pose = hero.walk_pose(t, 1.3)
    hc = hero.draw(p, x, y, s, pose, t=t, kind='civ', face=face, top=hexc('#4f8a56'))
    c = p.c
    c.save(); c.translate(x, y); c.scale(s * face, s)
    hx, hy = hc; hr = 46
    grey = (0.80, 0.80, 0.82, 1)
    cap = [(hx + math.cos(math.radians(a)) * (hr + 2), hy + math.sin(math.radians(a)) * (hr * 1.04 + 2)) for a in range(188, 353, 12)]
    cap.append((hx + hr - 2, hy - 14)); cap.append((hx - hr + 2, hy - 14))
    p.poly(cap, fill=grey, lw=4, wob=0.7)
    p.ellipse(hx - hr + 2, hy - 26, 17, 17, fill=grey, lw=4)
    p.line(hx - hr + 8, hy - 26, hx - hr - 2, hy - 20, lw=2, ink=(0.4, 0.4, 0.42, 1))
    for dx in (1, 23):
        p.ellipse(hx + dx, hy + 2, 11, 11, fill=(1, 1, 1, 0.25), lw=2.6, wob=0.3)
    p.line(hx + 11, hy + 1, hx + 13, hy + 1, lw=2.5)
    p.poly([(hx + 31, hy + 1), (hx + 46, hy - 4)], lw=2.2, closed=False, wob=0.2)
    c.restore()
    return hc


def temi(p, x, y, s=0.66, pose='stand', t=0.0, face=-1):
    """Temi, 10: yellow raincoat with the hood up, two brown braids, brown boots."""
    if pose == 'walk':
        pose = hero.walk_pose(t, 1.6)
    hc = hero.draw(p, x, y, s, pose, t=t, kind='civ', face=face, top=hexc('#e8c21e'))
    c = p.c
    c.save(); c.translate(x, y); c.scale(s * face, s)
    hx, hy = hc; hr = 46
    yel, yel2 = hexc('#f0cb2a'), hexc('#c99f14')
    for sx in (-1, 1):                                              # braids
        for k in range(3):
            p.ellipse(hx + sx * (hr - 2), hy + 22 + k * 20, 9, 11, fill=hexc('#6a3f26'), lw=2.5, wob=0.4)
    hood = [(hx + math.cos(math.radians(a)) * (hr + 7), hy + math.sin(math.radians(a)) * (hr * 1.06 + 7)) for a in range(165, 376, 12)]
    hood += [(hx + hr + 2, hy + 6), (hx + hr - 12, hy + 28), (hx - hr + 12, hy + 28), (hx - hr - 2, hy + 6)]
    p.poly(hood, fill=yel, lw=4, wob=0.7)
    p.poly([(hx - hr + 6, hy - 8), (hx + hr - 6, hy - 8), (hx + hr - 10, hy + 24), (hx - hr + 10, hy + 24)], fill=(0.985, 0.975, 0.955, 1), lw=0)
    for dx in (-7, 15):
        c.set_source_rgba(0.1, 0.09, 0.1, 1); c.arc(hx + 8 + dx, hy + 2, 4.5, 0, 6.3); c.fill()
    p.ellipse(hx + 14, hy + 20, 4, 5, fill=(0.1, 0.09, 0.1, 1), lw=1)
    p.poly([(hx - hr + 2, hy - 10), (hx + hr - 2, hy - 10), (hx + hr - 4, hy - 2), (hx - hr + 4, hy - 2)], fill=yel2, lw=0)
    c.restore()
    return hc


def zhead(p, x, y, r, t, seed=0, mouth=True, glow=True):
    """Infected face for windows: grey-green, frost, red glowing eyes."""
    p.ellipse(x, y, r, r * 1.08, fill=hexc('#8fa391'), lw=max(2, r * 0.1), wob=0.8)
    p.poly([(x - r * 0.9, y - r * 0.4), (x, y - r * 1.1), (x + r * 0.9, y - r * 0.4)], fill=(0.9, 0.95, 1, 0.8), lw=0, wob=1)
    for dx in (-0.36, 0.36):
        if glow:
            p.glow(x + dx * r, y - r * 0.1, r * 0.7, (1, 0.15, 0.1), 0.9)
        p.c.set_source_rgba(1, 0.25, 0.2, 1); p.c.arc(x + dx * r, y - r * 0.1, r * 0.17, 0, 6.3); p.c.fill()
    if mouth:
        p.ellipse(x, y + r * 0.5, r * 0.28, r * 0.2 + 1.5 * math.sin(t * 3 + seed), fill=(0.08, 0.05, 0.05, 1), lw=1)


def zhand(p, x, y, s, t, seed=0, ang=0):
    c = p.c
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    p.poly([(-16, 60), (-14, 0), (14, 0), (16, 60)], fill=hexc('#7d8f7e'), lw=4, wob=0.6)
    p.ellipse(0, -8, 24, 20, fill=hexc('#9fb39a'), lw=4, wob=0.6)
    for k in range(5):
        a = -0.9 + k * 0.45 + 0.1 * math.sin(t * 3 + seed + k)
        p.poly([(math.sin(a) * 12, -14), (math.sin(a) * 30, -40 - 12 * math.cos(a)), (math.sin(a) * 36 + 3, -48 - 10 * math.cos(a))], lw=5, closed=False, wob=0.4, ink=(0.28, 0.35, 0.28, 1))
    c.restore()


def bus_driver(p, t, mode):
    """Frozen driver seen from behind at the left front seat of bus_in; 'turn' shows his face."""
    x, y = 684, 428
    p.poly([(x - 44, y + 64), (x - 40, y + 14), (x - 14, y + 2), (x + 14, y + 2), (x + 40, y + 14), (x + 44, y + 64)], fill=hexc('#1f3a45'), lw=3.5, wob=0.5)
    for k in range(5):
        p.poly([(x - 36 + k * 18, y + 10), (x - 32 + k * 18, y + 4), (x - 28 + k * 18, y + 12)], fill=(0.9, 0.96, 1, 0.9), lw=1, wob=0.2)
    if mode == 'turn':
        k = S.ease(t / 1.2)
        hx = x + 10 * k
        p.ellipse(hx, y - 20, 22, 24, fill=hexc('#8fa391'), lw=3, wob=0.5)
        for dx in (-7, 8):
            p.glow(hx + dx, y - 22, 14, (1, 0.15, 0.1), 0.9 * k)
            p.c.set_source_rgba(1, 0.25, 0.2, k); p.c.arc(hx + dx, y - 22, 3, 0, 6.3); p.c.fill()
    else:
        p.ellipse(x, y - 20, 22, 24, fill=hexc('#8fa391'), lw=3, wob=0.5)
    p.rect(x - 24, y - 52, 48, 14, fill=hexc('#17283a'), lw=3)
    p.poly([(x - 26, y - 40), (x + 26, y - 40), (x + 20, y - 34), (x - 20, y - 34)], fill=hexc('#0f1b28'), lw=2)
    p.poly([(x - 22, y - 54), (x + 20, y - 54), (x + 12, y - 60), (x - 14, y - 60)], fill=(0.9, 0.96, 1, 0.9), lw=0, wob=1)


def front_driver(p, t, mode, mirror, radio):
    """Foreground of bus_front: the back of the driver's head, a frosted hand on the wheel, red eyes in the mirror."""
    p.poly([(-30, 920), (-20, 640), (120, 590), (380, 610), (520, 720), (560, 920)], fill=hexc('#1b3340'), lw=5, wob=1)
    for k in range(7):
        p.poly([(30 + k * 60, 604 + (k % 2) * 8), (42 + k * 60, 598), (46 + k * 60, 624)], fill=(0.9, 0.96, 1, 0.9), lw=1.5, wob=0.4)
    p.ellipse(250, 470, 120, 132, fill=hexc('#8fa391'), lw=6, wob=1)
    p.poly([(130, 440), (370, 440), (360, 400), (140, 400)], fill=hexc('#0f1b28'), lw=4)
    p.ellipse(250, 390, 124, 46, fill=hexc('#17283a'), lw=5)
    p.poly([(140, 380), (360, 380), (330, 360), (170, 356)], fill=(0.92, 0.97, 1, 0.9), lw=1.5, wob=1.5)
    for k in range(6):
        p.poly([(150 + k * 38, 396), (156 + k * 38, 396), (153 + k * 38, 414 + (k % 3) * 8)], fill=(0.92, 0.97, 1, 1), lw=1.4, wob=0.3)
    p.poly([(440, 640), (540, 760), (600, 790)], lw=34, closed=False, ink=hexc('#1b3340'), wob=0.5)     # arm
    p.ellipse(600, 790, 36, 28, fill=hexc('#9fb39a'), lw=4, wob=0.6)
    for k in range(4):
        p.poly([(615 + k * 8, 780 + k * 5), (650 + k * 8, 790 + k * 6)], lw=9, closed=False, ink=hexc('#9fb39a'))
        p.poly([(620 + k * 8, 782 + k * 5), (648 + k * 8, 791 + k * 6)], lw=3, closed=False, ink=(0.92, 0.97, 1, 0.9))
    if mirror:
        k = 1.0 if mode == 'turn' else (0.0 if int(t * 2) % 4 else 0.0)
        k = S.ease(t / 1.0) if mode == 'turn' else 0.0
        if mode == 'hands' or mode == 'still':
            k = 0.0
        # reflection: pale face, red eyes only once he turns / on the first cold-open pass
        if mode == 'turn':
            p.ellipse(1310, 128, 40, 42, fill=hexc('#8fa391'), lw=3, wob=0.5)
        for dx in (-14, 14):
            p.glow(1310 + dx, 120, 26, (1, 0.12, 0.08), 0.95 * (k if mode == 'turn' else 0.0))
            p.c.set_source_rgba(1, 0.25, 0.2, k if mode == 'turn' else 0.0); p.c.arc(1310 + dx, 120, 5, 0, 6.3); p.c.fill()
    if radio:
        for j in range(4):
            u = (t * 0.8 + j * 0.25) % 1.0
            p.c.set_source_rgba(0.55, 1, 0.6, (1 - u) * 0.45); p.c.set_line_width(5)
            p.c.arc(1135, 612, 60 + u * 320, 3.7, 5.7); p.c.stroke()
        p.glow(1135, 612, 300, (0.5, 1, 0.55), 0.18 + 0.12 * math.sin(t * 9))


def snow(p, t, amt):
    if amt <= 0:
        return
    r = random.Random(77)
    n = int(260 * amt)
    p.c.set_source_rgba(1, 1, 1, 0.85)
    for i in range(n):
        sp = r.uniform(70, 170); ph = r.uniform(0, 900); xx = r.uniform(-100, 1700); dr = r.uniform(-30, 40); sz = r.uniform(1.6, 5.2)
        y = (ph + t * sp) % 960 - 30
        x = xx + t * dr + math.sin(t * 1.6 + i) * 14
        p.c.arc(x, y, sz, 0, 6.3); p.c.fill()
    p.c.save(); p.c.set_source_rgba(0.85, 0.9, 0.95, 0.12 * amt); p.c.rectangle(0, 0, 1600, 900); p.c.fill(); p.c.restore()


def bridge(p, t, spec, d):
    x0, x1, y, mode = spec['x0'], spec['x1'], spec['y'], spec['mode']
    c = p.c
    sag = 9 * (1 + 0.15 * math.sin(t * 5)) if spec.get('sag') else 2
    shift = 0.0
    ang = 0.0; dy = 0.0
    if mode == 'slip':
        k = S.ease((t - 0.8) / 0.5)
        shift = -26 * k
        sag = 10 + 6 * math.sin(t * 22) * (1 if t > 0.8 else 0.2)
    if mode == 'slip2':
        k = S.ease((t - 1.2) / 1.2)
        ang = 0.06 * k; shift = -30 * k
    if mode == 'fall':
        k = max(0.0, t / 1.3)
        ang = 1.5 * k * k; dy = 260 * k * k
        if t > 1.5:
            return
    c.save()
    c.translate(x1 + shift, y + dy)
    c.rotate(ang)
    L = x1 - x0
    pts = [(-L + L * i / 12, sag * math.sin(math.pi * i / 12) * 1.0) for i in range(13)]
    p.poly(pts, lw=13, closed=False, wob=0.4, ink=(0.05, 0.05, 0.05, 1))
    p.poly(pts, lw=7, closed=False, wob=0.2, ink=(0.62, 0.64, 0.64, 1))
    for i in range(1, 12):
        x, yy = pts[i]
        p.line(x, yy - 7, x, yy + 7, lw=3, ink=(0.1, 0.1, 0.1, 1), wob=0.2)
    p.poly([(-L + 4, -8), (-L + 54, -8), (-L + 54, 8), (-L + 4, 8)], fill=hexc('#d9d3c2'), lw=3)
    p.poly([(-54, -8), (-4, -8), (-4, 8), (-54, 8)], fill=hexc('#d9d3c2'), lw=3) if False else None
    c.restore()


def gap_boots(p, t, shake):
    j = math.sin(t * 40) * 4 if shake else 0
    for sx, ex in ((-1, 760), (1, 840)):
        p.poly([(ex + sx * 62, 900), (ex + sx * 22, 480)], lw=14, closed=False, wob=0.5, ink=(0.05, 0.05, 0.05, 1))
        p.poly([(ex + sx * 62, 900), (ex + sx * 22, 480)], lw=7, closed=False, wob=0.2, ink=(0.62, 0.64, 0.64, 1))
    for k in range(7):
        f = 1 - 0.74 ** (k + 0.4)
        yy = 900 + (480 - 900) * f
        hw = 62 + (22 - 62) * f
        p.line(800 - hw - 60, yy, 800 + hw + 60, yy, lw=max(2.5, 7 - k), ink=(0.1, 0.1, 0.1, 1), wob=0.3)
    for k, (bx, by) in enumerate(((730, 842), (872, 816))):
        p.ellipse(bx + j, by, 66, 26, fill=hexc('#1c2b4a'), lw=5, wob=0.6)
        p.ellipse(bx + 14 + j, by - 18, 38, 22, fill=hexc('#26385e'), lw=4, wob=0.6)
        p.rect(bx - 60 + j, by + 12, 128, 10, fill=hexc('#d9d6cc'), lw=3)
    p.glow(800, 500, 160, (1, 0.9, 0.7), 0.08)


def pier_lamp(p, t):
    u = t % 7.2
    on = any(a <= u <= b for a, b in ((0.2, 1.1), (1.6, 2.5), (3.0, 3.9), (4.5, 4.85)))
    if on:
        c = p.c; c.save()
        c.move_to(1195, 166); c.line_to(160, 560); c.line_to(160, 760); c.line_to(1195, 176); c.close_path()
        g = cairo.LinearGradient(1195, 166, 160, 600)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.5); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.0)
        c.set_source(g); c.fill(); c.restore()
        p.glow(1195, 168, 140, (1, 0.95, 0.75), 0.95)
        p.c.set_source_rgba(1, 1, 0.92, 1); p.c.arc(1195, 168, 9, 0, 6.3); p.c.fill()


def route_path():
    pts = [(x + w / 2, y + h / 2) for (x, y, w, h) in RECTS] + [(605, 700)]
    return pts


def aerial2_ov(p, t, d, k0):
    pts = route_path()
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    k = min(1.0, k0 + 0.16 * S.ease(t / max(d, 1)))
    cur = k * L[-1]
    drawn = [pts[0]]
    pos = pts[0]
    for i in range(1, len(pts)):
        if L[i] <= cur:
            drawn.append(pts[i]); pos = pts[i]
        else:
            f = (cur - L[i - 1]) / (L[i] - L[i - 1])
            pos = (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            drawn.append(pos)
            break
    if len(drawn) > 1:
        p.poly(drawn, lw=6, closed=False, ink=(0.95, 0.35, 0.2, 0.95), wob=1)
    p.ellipse(pos[0], pos[1] + 5, 26, 14, fill=hexc('#8d9096'), lw=3.5)
    p.ellipse(pos[0], pos[1], 15, 15, fill=hexc('#fbf9f3'), lw=3.5)
    p.ellipse(pos[0], pos[1] - 1, 14, 13, fill=hexc('#2d4470'), lw=3.5)
    p.ellipse(pos[0], pos[1] - 11, 5, 5, fill=hexc('#b9bcc2'), lw=2)
    if k0 < 0.5:
        p.text('GAP 1: 3 m', 460, 330, 28, col=(1, 0.85, 0.5, 1), font='Anton')
    else:
        p.text('ROOF 9', 960, 640, 28, col=(1, 0.85, 0.5, 1), font='Anton')


LOOP = [(520, 330), (1040, 330), (1040, 610), (520, 610)]


def loop_pos(k):
    k = k % 1.0
    per = [abs(LOOP[(i + 1) % 4][0] - LOOP[i][0]) + abs(LOOP[(i + 1) % 4][1] - LOOP[i][1]) for i in range(4)]
    tot = sum(per); s = k * tot
    for i in range(4):
        if s <= per[i]:
            a, b = LOOP[i], LOOP[(i + 1) % 4]
            f = s / per[i]
            return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, math.atan2(b[1] - a[1], b[0] - a[0])
        s -= per[i]
    return LOOP[0][0], LOOP[0][1], 0


def bus_aerial_ov(p, t, d, k0, mob):
    k = k0 + 0.2 * t / max(d, 1)
    x, y, a = loop_pos(k)
    r = random.Random(4)
    for i in range(34):                      # the crowd that follows the engine
        kk = k - 0.012 * (i + 3) - r.uniform(0, 0.02)
        xx, yy, aa = loop_pos(kk)
        xx += r.uniform(-26, 26); yy += r.uniform(-26, 26)
        p.ellipse(xx, yy, 7, 7, fill=(0.55, 0.68, 0.55, 1), lw=2, wob=0.3)
    for (sx, sy) in ((520, 330), (1040, 610), (1040, 470)):
        for j in range(6 if mob else 0):
            p.ellipse(sx + r.uniform(-30, 30), sy + r.uniform(-24, 24), 6, 6, fill=(0.55, 0.68, 0.55, 1), lw=2, wob=0.3)
    c = p.c; c.save(); c.translate(x, y); c.rotate(a)
    p.rect(-38, -15, 76, 30, fill=hexc('#e0a923'), lw=4)
    p.rect(-30, -8, 16, 16, fill=hexc('#a9bccb'), lw=2)
    p.rect(-6, -8, 16, 16, fill=hexc('#a9bccb'), lw=2)
    p.glow(44, 0, 60, (1, 0.9, 0.6), 0.8)
    c.restore()


def street_ov(p, t, spec):
    if spec.get('mob'):
        for i, (x, s) in enumerate(((1400, 0.7), (1470, 0.76), (1540, 0.66), (1210 + 0, 0.7))):
            if spec.get('path') and i > 0:
                continue
            hero.draw(p, x + 6 * math.sin(t * 0.8 + i), 782, s, hero.zombie_walk(t + i * 0.7, 0.3), t=t, kind='zombie', face=-1)
            p.glow(x - 10, 782 - 250 * s, 26, (1, 0.15, 0.1), 0.7)
    if spec.get('doors'):
        p.glow(1000, 640, 170, (1, 0.85, 0.5), 0.25)
    if spec.get('path'):
        p.poly([(1250, 800), (1600, 780), (1600, 760), (1260, 770)], fill=hexc('#b4bcc4'), lw=0, wob=1)
        for xx in range(1260, 1600, 40):
            p.ellipse(xx, 752, 26, 12, fill=hexc('#f2f6f8'), lw=2.5, wob=1)
        hero.draw(p, 1500, 778, 0.95, dict(lean=14, head=18, la=(-70, -20), ra=(-40, 30), ll=(-6, 0), rl=(8, 0)), t=t, kind='zombie', face=-1)
        p.line(1465, 560, 1420, 760, lw=6, ink=hexc('#5b4a36'))
        p.poly([(1395, 750), (1450, 740), (1442, 774), (1400, 778)], fill=hexc('#9aa3ad'), lw=3.5)
        p.glow(1490, 540, 30, (1, 0.15, 0.1), 0.9)
    if spec.get('fog'):
        k = 1 - S.ease(t / 3.0)
        p.c.save(); p.c.set_source_rgba(0.88, 0.92, 0.95, 0.85 * k); p.c.rectangle(0, 0, 1600, 900); p.c.fill(); p.c.restore()


def bus_in_ov(p, t, spec):
    if spec.get('driver'):
        bus_driver(p, t, spec['driver'])
    f_edges = [1 - 0.74 ** k for k in (0.4, 1.4, 2.4, 3.4, 4.4, 5.6, 7.2)]
    for (side, idx) in spec.get('bz', []):
        f0, f1 = f_edges[idx], f_edges[idx + 1]
        q = scenes4.window_quad(side, f0 + (f1 - f0) * 0.06, f1 - (f1 - f0) * 0.06)
        cx = sum(pt[0] for pt in q) / 4; cy = sum(pt[1] for pt in q) / 4 + 6
        rr = max(10, (q[3][1] - q[0][1]) * 0.26)
        c = p.c; c.save()
        c.move_to(*q[0]); [c.line_to(*pt) for pt in q[1:]]; c.close_path(); c.clip()
        zhead(p, cx + math.sin(t * 1.2 + idx) * 3, cy, rr, t, idx)
        c.restore()
    if spec.get('hands'):
        for j, (hx, hy, sc) in enumerate(((505, 376, 0.8), (560, 372, 0.7))):
            zhand(p, hx + 6 * math.sin(t * 0.9 + j), hy + 50 - 22 * S.ease(t / 1.0) - 4 * math.sin(t * 2 + j), sc, t, j, ang=-0.15 + 0.12 * j)


def window_ov(p, t, spec):
    if spec.get('face'):
        k = S.ease(t / 1.0)
        zhead(p, 820, 410, 120 * (0.6 + 0.4 * k), t, 3)
        for j in range(5):
            p.poly([(700 + j * 36, 470 + j % 2 * 6), (704 + j * 36, 520), (712 + j * 36, 525)], lw=6, closed=False, ink=hexc('#7d8f7e'), wob=0.4)
        for j in range(5):
            p.poly([(1010 + j * 30, 520 + j % 2 * 6), (1014 + j * 30, 560), (1022 + j * 30, 565)], lw=6, closed=False, ink=hexc('#7d8f7e'), wob=0.4)
        p.c.save(); p.c.set_source_rgba(0.9, 0.95, 1, 0.22); p.c.rectangle(164, 104, 1272, 612); p.c.fill(); p.c.restore()


def alley_dark(p, t, spec):
    pass


# ---------------------------------------------------------------- overlays
GREY = (0.62, 0.74, 0.62, 1)


def walter(p, x, y, s, face, mode, t, d):
    """Walter Pike, No. 7: retired postman, tan coat, flat cap, red eyes, shovel."""
    ox = 0
    if mode == 'aside':
        ox = 90 * S.ease((t - 0.6) / 1.4)
    pose = dict(lean=24, head=26, la=(-62, -28), ra=(-52, -18), ll=(-10, 4), rl=(14, 8)) if mode == 'dig' else dict(lean=8, head=14, la=(-30, 10), ra=(-20, 6), ll=(-6, 2), rl=(8, 2))
    x += ox
    hc = hero.draw(p, x, y, s, pose, t=t, kind='zombie', face=face, top=hexc('#7a6648'))
    c = p.c
    c.save(); c.translate(x, y); c.scale(s * face, s)
    hx, hy = hc
    hr = 46
    cap = [(hx + math.cos(math.radians(a)) * (hr + 2), hy + math.sin(math.radians(a)) * (hr * 1.0 + 2)) for a in range(185, 356, 14)]
    cap += [(hx + hr + 22, hy - 12), (hx - hr, hy - 14)]
    p.poly(cap, fill=hexc('#6b6355'), lw=4, wob=0.7)
    p.glow(hx + 18, hy + 2, 38, (1, 0.12, 0.08), 0.95)
    c.set_source_rgba(1, 0.25, 0.2, 1); c.arc(hx + 14, hy + 2, 5, 0, 6.3); c.fill(); c.arc(hx + 32, hy + 2, 5, 0, 6.3); c.fill()
    p.poly([(hx - 30, hy + 52), (hx + 10, hy + 64), (hx + 40, hy + 52)], lw=0, fill=hexc('#a33a35'))      # scarf
    c.restore()
    if mode == 'dig':
        ph = (t * 1.1) % 1.0
        sw = math.sin(ph * 2 * math.pi)
        hxw, hyw = x + face * 62 * s, y - 120 * s
        tipx, tipy = x + face * (150 + 36 * sw) * s, y - 4 * s
        p.line(hxw, hyw, tipx, tipy, lw=7 * max(s, 0.5), ink=hexc('#5b4a36'))
        p.poly([(tipx - face * 8 * s, tipy - 14 * s), (tipx + face * 34 * s, tipy - 4 * s), (tipx + face * 30 * s, tipy + 8 * s), (tipx - face * 8 * s, tipy + 6 * s)], fill=hexc('#9aa3ad'), lw=3.5 * max(s, 0.5))
        for k in range(5):
            u = (ph + k * 0.2) % 1.0
            p.ellipse(tipx + face * (30 + u * 50) * s, tipy - 20 * s - u * 40 * s, 4, 4, fill=(1, 1, 1, 1 - u), lw=0)
    else:
        p.line(x + face * 70 * s, y - 120 * s, x + face * 96 * s, y - 2 * s, lw=7 * max(s, 0.5), ink=hexc('#5b4a36'))
        p.poly([(x + face * 84 * s, y - 14 * s), (x + face * 122 * s, y - 4 * s), (x + face * 118 * s, y + 8 * s), (x + face * 84 * s, y + 6 * s)], fill=hexc('#9aa3ad'), lw=3.5 * max(s, 0.5))


def crowd(p, t, n, x0, x1, y0, y1, s0, s1, seed=3):
    r = random.Random(seed)
    items = []
    for i in range(n):
        items.append((r.uniform(y0, y1), r.uniform(x0, x1), r.uniform(s0, s1), r.random()))
    for (yy, xx, ss, ph) in sorted(items):
        hero.draw(p, xx + 4 * math.sin(t * 0.7 + ph * 6), yy, ss, hero.zombie_walk(t + ph * 5, 0.25), t=t, kind='zombie', face=-1 if ph < 0.6 else 1)
        p.glow(xx - 6 * ss, yy - 250 * ss, 18 * ss + 6, (1, 0.15, 0.1), 0.7)


def run_trio(p, t, d, x0, x1, y=788):
    k = min(1.0, max(0.0, t / max(d - 0.6, 1)))
    for who, off, sc in (('ada', 0, 0.95), ('hero', 120, 1.02), ('temi', 240, 0.74)):
        x = x0 + (x1 - x0) * k + off * (0.75 + 0.25 * (1 - k))
        pose = hero.run_pose(t + off * 0.01, 2.2)
        if who == 'hero':
            hero.draw(p, x, y, sc, pose, t=t, expr='fear', face=-1)
        elif who == 'ada':
            ada(p, x, y, sc, pose, t=t, face=-1)
        else:
            temi(p, x, y, sc, pose, t=t, face=-1)


def bucket(p, x, y, s=1.0):
    p.poly([(x - 14 * s, y - 24 * s), (x + 14 * s, y - 24 * s), (x + 10 * s, y), (x - 10 * s, y)], fill=hexc('#c9453b'), lw=3, wob=0.4)
    p.ellipse(x, y - 24 * s, 14 * s, 4 * s, fill=hexc('#7a2a26'), lw=2)


def aerial_dots(p, t, n, walter_dot):
    r = random.Random(41)
    for i in range(n):
        u = abs(r.gauss(0, 0.28))
        x = 790 + min(u, 1.0) * 760 + r.uniform(-14, 14)
        y = 508 + r.uniform(-16, 18)
        if i % 5 == 0:
            x = 770 + r.uniform(-60, 60); y = 440 + r.uniform(-10, 60)
        p.ellipse(x + 2 * math.sin(t * 0.8 + i), y, 11, 11, fill=(0.55, 0.68, 0.55, 1), lw=2.5, wob=0.3)
        p.glow(x, y, 14, (1, 0.15, 0.1), 0.7)
    if walter_dot:
        p.ellipse(1260, 510, 10, 10, fill=hexc('#a33a35'), lw=3, wob=0.3)
        p.text('WALTER', 1260, 478, 20, col=(0.65, 0.15, 0.12, 1), font='Archivo Black')


def digger(p, x, y, s, t, up):
    """The unknown living digger: dark hooded figure, slow long strokes, no rhythm."""
    c = p.c
    pose = dict(lean=16, head=18, la=(-50, -20), ra=(-40, -10), ll=(-8, 4), rl=(10, 4))
    if up:
        k = S.ease(t / 1.2)
        pose = dict(lean=-2, head=-8, la=(-20, -10), ra=(-60 - 90 * k, -40 - 30 * k), ll=(-5, 0), rl=(5, 0))
    hc = hero.draw(p, x, y, s, pose, t=t, kind='civ', face=-1, top=hexc('#2a2f3a'))
    c.save(); c.translate(x, y); c.scale(s * -1, s)
    hx, hy = hc; hr = 46
    hood = [(hx + math.cos(math.radians(a)) * (hr + 8), hy + math.sin(math.radians(a)) * (hr * 1.1 + 8)) for a in range(150, 391, 12)]
    p.poly(hood, fill=hexc('#2a2f3a'), lw=4, wob=0.7)
    p.ellipse(hx + 6, hy + 4, 30, 34, fill=hexc('#0f1218'), lw=0)
    c.restore()
    if not up:
        ph = (t * 0.45) % 1.0
        sw = math.sin(ph * 2 * math.pi)
        p.line(x - 40 * s, y - 100 * s, x - (110 + 30 * sw) * s, y - 4 * s, lw=6 * max(s, 0.5), ink=hexc('#3a3a3e'))
        p.poly([(x - (110 + 30 * sw) * s, y - 14 * s), (x - (80 + 30 * sw) * s, y - 4 * s), (x - (110 + 30 * sw) * s, y + 6 * s)], fill=hexc('#7a828c'), lw=3)


def lens_mask(p, t):
    c = p.c
    c.save()
    c.rectangle(0, 0, 1600, 900); c.new_sub_path(); c.arc(500, 450, 330, 0, 6.3); c.new_sub_path(); c.arc(1100, 450, 330, 0, 6.3)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.set_source_rgba(0, 0, 0, 1); c.fill()
    c.restore()
    c.save(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    c.arc(500, 450, 330, 0, 6.3); c.new_sub_path(); c.arc(1100, 450, 330, 0, 6.3)
    c.set_source_rgba(0.55, 0.78, 0.6, 0.10); c.fill(); c.restore()


def win_fg(p):
    """Wall under the window + sill, drawn after the hero so his legs are hidden."""
    p.rect(-20, 736, 1640, 180, fill=hexc('#2a2e3a'), lw=0)
    p.rect(100, 708, 1400, 36, fill=hexc('#8a7a6a'), lw=6)
    p.poly([(110, 710), (400, 702), (620, 712), (610, 726), (330, 722), (120, 728)], fill=(0.96, 0.98, 1, 1), lw=3, wob=1.5)
    p.poly([(980, 712), (1300, 704), (1490, 714), (1480, 728), (1200, 724), (990, 728)], fill=(0.96, 0.98, 1, 1), lw=3, wob=1.5)
    p.rect(-20, 744, 1640, 160, fill=hexc('#3a3f4e'), lw=0)
    p.hatch(-20, 744, 1640, 160, gap=12, a=0.1)
    p.shade(0, 744, W, 160, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.35))


def breath_puff(p, t, x, y, face=1):
    for j in range(3):
        u = (t * 0.45 + j * 0.33) % 1.0
        p.ellipse(x + face * (24 + u * 50), y - u * 40, 6 + u * 16, 5 + u * 12, fill=(1, 1, 1, 0.5 * (1 - u)), lw=0)


def overlay(p, bgk, spec, t, d):
    if bgk in ('street_stop', 'bus_in', 'bus_front'):
        if bgk == 'street_stop':
            street_ov(p, t, spec)
        if bgk == 'bus_in':
            bus_in_ov(p, t, spec)
        if bgk == 'bus_front':
            front_driver(p, t, spec.get('driver', 'hands'), spec.get('mirror'), spec.get('radio'))
    if bgk in ('maple_dusk', 'maple_dawn'):
        if spec.get('crowd'):
            crowd(p, t, spec['crowd'], 880, 1500, 770, 830, 0.5, 0.58)
        if spec.get('prints'):
            p.poly([(770, 750), (1570, 750), (1570, 792), (760, 792)], fill=(0.93, 0.96, 1, 0.45), lw=0, wob=2)
            for k in range(16):
                px = 1520 - k * 46
                for j, dy in enumerate((0, 16)):
                    p.ellipse(px + j * 14, 764 + dy + (k % 2) * 3, 9, 5.5, fill=(0.2, 0.22, 0.28, 0.95), lw=0)
        if spec.get('walter'):
            wx, wy, ws, wf, wm = spec['walter']
            walter(p, wx, wy, ws, wf, wm, t, d)
        if spec.get('run'):
            run_trio(p, t, d, *spec['run'])
    if bgk == 'aerial_maple':
        aerial_dots(p, t, spec.get('crowd', 0), spec.get('walter_dot'))
    if bgk == 'peephole' and spec.get('face'):
        k = S.ease(t / max(d, 1) * 1.2)
        scenes5_face = 60 + 170 * k
        zhead(p, 800, 450 + 20 * (1 - k), scenes5_face, t, 2)
        c = p.c; c.save(); c.arc(800, 450, 400, 0, 6.3); c.arc(800, 450, 400, 0, 6.3); c.restore()
    if bgk in ('window_dawn', 'window_dusk', 'window_night'):
        if spec.get('crowd') or bgk == 'window_night':
            n = spec.get('crowd', 0) or 0
            if bgk == 'window_night':
                n = 7
            crowd(p, t, n if n else 4, 330, 660, 570, 590, 0.27, 0.33, seed=9) if n else None
        if spec.get('bucket') == 'mid':
            bucket(p, 970, 598, 1.0)
        if spec.get('bucket') == 'mid2':
            bucket(p, 900, 610, 0.9)
        if spec.get('walter'):
            wx, wy, ws, wf, wm = spec['walter']
            walter(p, wx, wy, ws, wf, wm, t, d)
        if spec.get('digger'):
            dx, dy, ds = spec['digger']
            digger(p, dx, dy, ds, t, spec.get('digger_up'))
        if spec.get('temi'):
            pose, x, y, s_, face = spec['temi']
            temi(p, x, y, s_, pose, t=t, face=face)
        if spec.get('ada'):
            pose, x, y, s_, face = spec['ada']
            ada(p, x, y, s_, pose, t=t, face=face)
            if spec.get('raisehand'):
                k = S.ease(t / 1.6) * (1 - 0.0)
                p.line(x - 50, 700, x - 60 - 6 * k, 700 - 140 * min(k, 0.7), lw=14, ink=(0.8, 0.8, 0.82, 1))
        if spec.get('hero'):
            x, y, s_, pose, expr, face = spec['hero']
            hero.draw(p, x, y, s_, pose, t=t, expr=expr, face=face, blink_seed=x / 97)
        win_fg(p)
        if spec.get('hero') and bgk != 'window_night':
            pass
        if spec.get('lens'):
            lens_mask(p, t)
        if spec.get('snow'):
            snow(p, t, spec['snow'])
    if bgk == 'aerial_maple' and False:
        pass
    if bgk == 'route_map' and not spec.get('noroute'):
        route_ov(p, t, d, spec.get('route', 0.0))
    if bgk in ('hall', 'kitchen', 'lounge', 'cellar', 'backyard', 'mall_yard'):
        if bgk == 'lounge' and spec.get('fire'):
            fl = 0.55 + 0.25 * math.sin(t * 9) + 0.15 * math.sin(t * 23.7)
            p.glow(970, 700, 330, (1, 0.55, 0.2), 0.75 * fl)
            p.glow(970, 760, 140, (1, 0.7, 0.3), 0.8 * fl)
            for k in range(3):
                u = (t * 0.8 + k * 0.33) % 1.0
                p.poly([(930 + k * 36, 760), (940 + k * 36, 700 - 30 * u), (952 + k * 36, 760)], fill=(1, 0.65, 0.2, 0.85), lw=0, wob=2)
        if bgk == 'cellar' and spec.get('note'):
            p.rect(1330, 380, 170, 120, fill=hexc('#f4efe0'), lw=3)
            for k, ln in enumerate(('16,800 CAL.', 'TAKE WHAT YOU', 'NEED. CLOSE THE', 'DOOR.  A. OKAFOR', 'No. 4')):
                p.text(ln, 1415, 398 + k * 20, 13, col=(0.2, 0.2, 0.3, 1), font='Archivo Black')
        if bgk == 'mall_yard' and spec.get('notes'):
            for k in range(7):
                u = (t * 0.35 + k / 7.0) % 1.0
                nx, ny = 1130 + math.sin(u * 9 + k) * 40, 600 - u * 300
                p.ellipse(nx, ny, 9, 7, fill=(1, 0.9, 0.55, 1 - u), lw=0)
                p.line(nx + 8, ny, nx + 8, ny - 26, lw=3, ink=(1, 0.9, 0.55, 1 - u))
        if spec.get('ada'):
            pose, x, y, s_, face = spec['ada']
            ada(p, x, y, s_, pose, t=t, face=face)
        if spec.get('temi'):
            pose, x, y, s_, face = spec['temi']
            temi(p, x, y, s_, pose, t=t, face=face)
        if spec.get('hero'):
            x, y, s_, pose, expr, face = spec['hero']
            if pose == 'walk':
                pose = hero.walk_pose(t)
            hero.draw(p, x, y, s_, pose, t=t, expr=expr, face=face, blink_seed=x / 97)
            if spec.get('breath'):
                breath_puff(p, t, x + face * 44 * s_, y - 250 * s_, face)
        if spec.get('torch'):
            hx = spec['hero'][0] if spec.get('hero') else 800
            p.glow(hx + 140, 640, 360, (1, 0.95, 0.75), 0.35)
        if bgk == 'cellar':
            p.shade(0, 0, 1600, 900, top=(0, 0, 0, 0.0), bot=(0, 0, 0, 0.0))
        if spec.get('snow'):
            snow(p, t, spec['snow'])
    if spec.get('dark'):
        pass


def route_ov(p, t, d, k0):
    pts = scenes5.ROUTE
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    k = min(1.0, k0 + 0.3 * S.ease(t / max(d, 1)))
    cur = k * L[-1]
    drawn = [pts[0]]; pos = pts[0]
    for i in range(1, len(pts)):
        if L[i] <= cur:
            drawn.append(pts[i]); pos = pts[i]
        else:
            f = (cur - L[i - 1]) / (L[i] - L[i - 1])
            pos = (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * f, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * f)
            drawn.append(pos); break
    if len(drawn) > 1:
        p.poly(drawn, lw=7, closed=False, ink=(0.95, 0.35, 0.2, 0.95), wob=1)
    for (sx, sy, lab) in scenes5.STOPS:
        done = L[min(range(len(pts)), key=lambda i: math.hypot(pts[i][0] - sx, pts[i][1] - sy))] <= cur
        p.ellipse(sx, sy, 14, 14, fill=hexc('#2c5c8e' if done else '#b9bfc8'), lw=3.5)
        if done:
            p.text(lab, sx, sy - 30, 22, col=(0.15, 0.2, 0.4, 1), font='Archivo Black')
    p.ellipse(pos[0], pos[1], 12, 12, fill=hexc('#2d4470'), lw=3.5)
    p.ellipse(pos[0], pos[1] - 11, 5, 5, fill=hexc('#b9bcc2'), lw=2)


def cam_for(kind, bgk, spec, i):
    pts = []
    for key, yi in (('hero', 1), ('ada', 2), ('temi', 2)):
        if spec.get(key):
            v = spec[key]
            if key == 'hero':
                pts.append((v[0], v[1] - 180 * v[2]))
            else:
                pts.append((v[1], v[2] - 170 * v[3]))
    hx, hy = (sum(a for a, b in pts) / len(pts), sum(b for a, b in pts) / len(pts)) if pts else (800, 450)
    gap = (max(a for a, b in pts) - min(a for a, b in pts)) if len(pts) > 1 else 0
    zc = min(1.5, max(1.05, 1600 / (gap + 420))) if gap else 1.5
    if kind == 'aerial':
        if bgk == 'aerial2':
            return (1.0, 800, 450, 1.35, 520 if spec.get('route', 0) < 0.5 else 760, 300 if spec.get('route', 0) < 0.5 else 520)
        return (1.0, 800, 450, 1.3, 800, 470)
    if kind == 'push':
        return (1.0, 800, 450, 1.16, 0.7 * 800 + 0.3 * hx, 0.7 * 450 + 0.3 * hy)
    if kind == 'close':
        return (1.2 if gap else 1.4, hx, hy, zc, hx, hy + 10)
    if kind == 'pull':
        return (1.35, hx, hy, 1.0, 800, 450)
    if kind == 'pan_r':
        return (1.2, 640, 470, 1.2, 960, 470)
    if kind == 'pan_l':
        return (1.2, 960, 470, 1.2, 640, 470)
    if kind == 'tilt_d':
        return (1.3, 800, 330, 1.3, 800, 570)
    if kind == 'tilt_u':
        return (1.3, 800, 640, 1.3, 800, 330)
    if kind == 'close_w':
        return (1.0, 800, 450, 1.35, 1000, 560)
    if kind == 'shake':
        return (1.1, 800, 460, 1.18, 800, 460)
    return (1.0, 800, 450, 1.04, 800, 450)



def radio_filter(a, sr):
    spec = np.fft.rfft(a)
    fr = np.fft.rfftfreq(len(a), 1 / sr)
    spec[(fr < 380) | (fr > 3300)] = 0
    b = np.fft.irfft(spec, len(a))
    b = np.tanh(b * 3.0) * 0.6
    rng = np.random.default_rng(5)
    n = rng.normal(0, 1, len(a))
    ns = np.fft.rfft(n); ns[(fr < 800) | (fr > 5000)] = 0
    n = np.fft.irfft(ns, len(a)); n /= np.abs(n).max() + 1e-9
    return b + n * 0.05


TEMPO = 1.15


def vfile(i):
    import hashlib
    sh = SHOTS[i]
    h = hashlib.md5(sh[3].encode()).hexdigest()[:12]
    return f'{OUT}/h_{h}.wav', f'{OUT}/t_{h}.wav'


def tts():
    from kokoro_onnx import Kokoro
    k = None
    durs = []
    for i, sh in enumerate(SHOTS):
        f, ft = vfile(i)
        if not os.path.exists(ft):
            if not os.path.exists(f):
                if k is None:
                    k = Kokoro('/home/claude/models/kokoro.onnx', '/home/claude/models/voices.bin')
                if sh[1].get('radio'):
                    a, sr = k.create(sh[3], voice=RADIO_VOICE, speed=0.88, lang='en-us')
                    a = radio_filter(a, sr)
                else:
                    a, sr = k.create(sh[3], voice='am_michael', speed=0.95, lang='en-us')
                sf.write(f, a, sr)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-af', f'atempo={TEMPO}', ft], check=True)
        a, sr = sf.read(ft)
        durs.append(len(a) / sr)
    return durs


def timing(durs):
    pad = 0.5
    times, T = [], 0
    for i, sh in enumerate(SHOTS):
        d = durs[i] + pad + (0.8 if sh[0] in ('title', 'end') else 0) + (0.3 if sh[0].startswith('daycard') else 0)
        times.append((T, d)); T += d
    return times


def render(only=None, part=None):
    durs = tts()
    times = timing(durs)
    json.dump(times, open(f'{OUT}/times.json', 'w'))
    rng = range(len(SHOTS)) if only is None else range(only[0], only[1])
    outf = f'{OUT}/video.mp4' if part is None else f'{OUT}/part{part}.mp4'
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}',
                             '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                             '-pix_fmt', 'yuv420p', outf], stdin=subprocess.PIPE)
    for i, (bgk, spec, camk, text) in enumerate(SHOTS):
        if i not in rng:
            continue
        st, d = times[i]
        cam = cam_for(camk, bgk, spec, i)
        n = int(round(d * FPS))
        bg = BG[bgk]
        fx = 'dark' if spec.get('dark') else ('flicker' if spec.get('flicker') else None)
        for f in range(n):
            t = f / FPS
            s, c = new_surface(int(W * scenes.SS), int(Hh * scenes.SS))
            c.set_source_surface(bg, 0, 0); c.paint()
            c.scale(scenes.SS, scenes.SS)
            p = Pen(c, seed=100 + f // 3)
            overlay(p, bgk, spec, t, d)
            a = to_np(s)[..., :3]
            k = S.ease(t / d)
            z = cam[0] + (cam[3] - cam[0]) * k
            cx = cam[1] + (cam[4] - cam[1]) * k
            cy = cam[2] + (cam[5] - cam[2]) * k
            if camk == 'shake' and t < 1.0:
                cx += math.sin(t * 70) * 8; cy += math.cos(t * 60) * 6
            sc = z * OW / W
            cx = min(max(cx, OW / 2 / sc), W - OW / 2 / sc)
            cy = min(max(cy, OH / 2 / sc), Hh - OH / 2 / sc)
            sp = sc / scenes.SS
            M = np.float32([[sp, 0, OW / 2 - cx * sc], [0, sp, OH / 2 - cy * sc]])
            img = cv2.warpAffine(np.ascontiguousarray(a), M, (OW, OH), flags=cv2.INTER_AREA if sp < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
            img = S.grade(img, fx, t)
            img = S.finish(img)
            fade = min(1, t / 0.18, (d - t) / 0.12)
            if fade < 1:
                img = (img.astype(np.float32) * max(0, fade)).astype(np.uint8)
            proc.stdin.write(img.tobytes())
        if i % 10 == 0:
            print('shot', i, round(st), flush=True)
    proc.stdin.close(); proc.wait()
    return times


def audio(times):
    sr = 24000
    total = times[-1][0] + times[-1][1]
    N = int(total * sr)
    rng = np.random.default_rng(1)
    tt = np.arange(N) / sr
    drone = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((55, .5), (110, .3), (82.4, .2), (164.8, .08)))
    drone *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * tt) ** 2
    noise = rng.normal(0, 1, N)
    spec = np.fft.rfft(noise); fr = np.fft.rfftfreq(N, 1 / sr); del noise
    spec[(fr < 80) | (fr > 500)] = 0
    rumble = np.fft.irfft(spec, N); rumble /= np.abs(rumble).max() + 1e-9; del spec
    bed = 0.045 * drone / np.abs(drone).max() + 0.03 * rumble
    spec2 = np.fft.rfft(rng.normal(0, 1, N)); spec2[(fr < 1500) | (fr > 7000)] = 0
    hiss = np.fft.irfft(spec2, N); hiss /= np.abs(hiss).max() + 1e-9; del spec2
    spec3 = np.fft.rfft(rng.normal(0, 1, N)); spec3[(fr < 200) | (fr > 900)] = 0
    wind = np.fft.irfft(spec3, N); wind /= np.abs(wind).max() + 1e-9; del spec3, fr, drone, rumble

    def add(at, sig):
        i0 = int(at * sr); e = min(N, i0 + len(sig))
        if i0 < N:
            bed[i0:e] += sig[:e - i0]

    def hit(amp=0.3, L=1.6):
        x = np.arange(int(L * sr)) / sr
        return np.sin(2 * np.pi * (55 - 20 * x) * x) * np.exp(-x * 2.6) * amp + rng.normal(0, 1, len(x)) * np.exp(-x * 9) * amp * 0.2

    def thump(amp=0.25):
        x = np.arange(int(0.35 * sr)) / sr
        return np.sin(2 * np.pi * 70 * x) * np.exp(-x * 14) * amp

    def clank(amp=0.2):
        x = np.arange(int(0.5 * sr)) / sr
        return (np.sin(2 * np.pi * 740 * x) + 0.6 * np.sin(2 * np.pi * 1180 * x)) * np.exp(-x * 11) * amp

    def thunder(amp=0.4):
        x = np.arange(int(2.2 * sr)) / sr
        n = rng.normal(0, 1, len(x))
        sp = np.fft.rfft(n); f2 = np.fft.rfftfreq(len(n), 1 / sr); sp[f2 > 160] = 0
        return np.fft.irfft(sp, len(n)) / 0.02 * np.exp(-x * 1.6) * amp * 0.04

    def splash_snd(amp=0.3):
        x = np.arange(int(0.9 * sr)) / sr
        n = rng.normal(0, 1, len(x))
        sp = np.fft.rfft(n); f2 = np.fft.rfftfreq(len(n), 1 / sr); sp[(f2 < 300) | (f2 > 4000)] = 0
        return np.fft.irfft(sp, len(n)) * np.exp(-x * 5) * amp * 0.01

    spec4 = np.fft.rfft(rng.normal(0, 1, N)); fr4 = np.fft.rfftfreq(N, 1 / sr); spec4[(fr4 < 35) | (fr4 > 110)] = 0
    engine = np.fft.irfft(spec4, N); engine /= np.abs(engine).max() + 1e-9; del spec4, fr4
    engine *= 0.7 + 0.3 * np.sin(2 * np.pi * 9 * tt)

    def ding(amp=0.4):
        x = np.arange(int(1.6 * sr)) / sr
        return (np.sin(2 * np.pi * 1320 * x) + 0.5 * np.sin(2 * np.pi * 1980 * x)) * np.exp(-x * 3.2) * amp

    def hiss_burst(amp=0.3, L=0.9):
        x = np.arange(int(L * sr)) / sr
        n = rng.normal(0, 1, len(x))
        sp = np.fft.rfft(n); f2 = np.fft.rfftfreq(len(n), 1 / sr); sp[(f2 < 2000) | (f2 > 9000)] = 0
        return np.fft.irfft(sp, len(n)) * np.exp(-x * 3.0) * amp * 0.02

    def scrape(amp=0.25):
        x = np.arange(int(0.5 * sr)) / sr
        n = rng.normal(0, 1, len(x))
        sp = np.fft.rfft(n); f2 = np.fft.rfftfreq(len(n), 1 / sr); sp[(f2 < 500) | (f2 > 3500)] = 0
        env = np.sin(np.pi * np.clip(x / 0.5, 0, 1)) ** 1.5
        return np.fft.irfft(sp, len(n)) * env * amp * 0.02

    def bell(f, amp=0.2, L=1.4):
        x = np.arange(int(L * sr)) / sr
        return (np.sin(2 * np.pi * f * x) + 0.4 * np.sin(2 * np.pi * f * 2.76 * x)) * np.exp(-x * 4.5) * amp

    for i, (bgk, spec_, camk, text) in enumerate(SHOTS):
        st, d = times[i]
        m = (tt > st) & (tt < st + d)
        w = spec_.get('walter')
        if (w and w[4] == 'dig') or (bgk == 'street_stop' and spec_.get('path')):
            for k in range(int(d / 0.91)):
                add(st + 0.3 + k * 0.91, scrape(0.3))
        if spec_.get('digger') and not spec_.get('digger_up'):
            for k in range(int(d / 2.2)):
                add(st + 0.5 + k * 2.2, scrape(0.12))
        if spec_.get('notes'):
            for k, f in enumerate((659, 784, 880, 784, 659, 523, 587, 659, 784, 880, 988, 880)):
                add(st + 0.15 + k * 0.38, bell(f, 0.16))
        if bgk.startswith('daycard') or bgk.startswith('rule') or bgk in ('title', 'end'):
            add(st, hit(0.28))
        if bgk in ('bus_in', 'bus_front', 'bus_window'):
            bed[m] += engine[m] * 0.06
        if bgk in ('roofs_gap', 'roofs_gap6', 'roofs_gap_day', 'roofs_gap_night', 'pier', 'pierdawn', 'aerial2', 'gap_pov', 'street_stop', 'bus_aerial'):
            bed[m] += wind[m] * 0.04
        if spec_.get('snow'):
            bed[m] += hiss[m] * 0.02
        if bgk == 'street_stop' and spec_.get('doors'):
            add(st + 0.4, hiss_burst(0.5))
            bed[m] += engine[m] * 0.05
        if spec_.get('clang'):
            for k in range(6):
                add(st + 0.1 + k * 0.42, clank(0.3 * (0.8 ** k)))
        if spec_.get('swing'):
            for k in range(int(d / 1.1) + 1):
                add(st + 0.3 + k * 1.1, clank(0.22))
        if spec_.get('radio'):
            bed[m] += hiss[m] * 0.04
        if spec_.get('ding'):
            add(st + 1.8, ding(0.5))
        if spec_.get('dark'):
            bed[m] += wind[m] * 0.02
        if camk == 'shake':
            add(st + 0.1, hit(0.3, 1.2))
    voice = np.zeros(N)
    for i, (st, d) in enumerate(times):
        a, r = sf.read(vfile(i)[1])
        if r != sr:
            a = np.interp(np.arange(int(len(a) * sr / r)) / sr, np.arange(len(a)) / r, a)
        i0 = int((st + 0.25) * sr); e = min(N, i0 + len(a)); voice[i0:e] += a[:e - i0]
    cs = np.cumsum(np.abs(voice)); envv = np.zeros(N); envv[1200:-1200] = (cs[2400:] - cs[:-2400]) / 2400; del cs
    duck = 1 - 0.45 * np.clip(envv / (envv.max() + 1e-9) * 4, 0, 1)
    mix = voice * 0.9 + bed * duck
    sf.write(f'{OUT}/mix.wav', mix / max(1, np.abs(mix).max()) * 0.95, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/video.mp4', '-i', f'{OUT}/mix.wav', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest',
                    '-movflags', '+faststart', f'{OUT}/final.mp4'], check=True)


def stills(idx):
    for i in idx:
        bgk, spec, camk, text = SHOTS[i]
        s, c = new_surface(int(W * scenes.SS), int(Hh * scenes.SS))
        c.set_source_surface(BG[bgk], 0, 0); c.paint()
        c.scale(scenes.SS, scenes.SS)
        overlay(Pen(c, 100), bgk, spec, 1.5, 5)
        a = to_np(s)[..., :3]
        if spec.get('dark'):
            a = S.grade(a, 'dark', 0)
        cv2.imwrite(f'{OUT}/s{i:02d}.jpg', cv2.resize(a, (480, 270), interpolation=cv2.INTER_AREA))


def sheets():
    import glob
    fs = sorted(glob.glob(f'{OUT}/s[0-9][0-9].jpg'))
    for n in range(0, len(fs), 16):
        grp = fs[n:n + 16]
        rows = []
        for r in range(0, len(grp), 4):
            row = [cv2.imread(f) for f in grp[r:r + 4]]
            while len(row) < 4:
                row.append(np.zeros((270, 480, 3), np.uint8))
            for j, im in enumerate(row):
                idx = os.path.basename(grp[r + j])[1:3] if r + j < len(grp) else ''
                cv2.putText(im, idx, (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
            rows.append(np.hstack(row))
        cv2.imwrite(f'{OUT}/sheet{n // 16}.jpg', np.vstack(rows))


if __name__ == '__main__':
    if sys.argv[1:2] == ['part']:
        a, b, k = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render((a, b), k)
    elif sys.argv[1:2] == ['finish']:
        times = json.load(open(f'{OUT}/times.json'))
        open(f'{OUT}/parts.txt', 'w').write("file 'partA.mp4'\nfile 'partB.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        audio(times)
    elif sys.argv[1:2] == ['stills']:
        stills([int(x) for x in sys.argv[2:]] or range(len(SHOTS)))
        sheets()
    elif sys.argv[1:2] == ['tts']:
        durs = tts(); times = timing(durs)
        json.dump(times, open(f'{OUT}/times.json', 'w'))
        print('total', times[-1][0] + times[-1][1])
    else:
        times = render()
        audio(times)
        print('done', times[-1][0] + times[-1][1])
