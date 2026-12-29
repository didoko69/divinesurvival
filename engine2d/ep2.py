import os, sys, math, json, subprocess, random
import numpy as np, cv2, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ink, hero, scenes, scenes2, scenes3
from ink import Pen, new_surface, to_np, hexc
from ep2_script import SHOTS
import sample as S

FPS = 24
OW, OH = 1920, 1080
OUT = '/home/claude/s3/ep2'
os.makedirs(OUT, exist_ok=True)
W, Hh = scenes.W, scenes.H
RADIO_VOICE = 'af_bella'

BG = {
    'roof': scenes3.roof(False), 'roof_day': scenes3.roof(True), 'roof_aerial': scenes3.roof_aerial(),
    'radio_close': scenes3.radio_close(), 'below': scenes3.below(), 'alley_down': scenes3.alley_down(),
    'hatch_up': scenes3.hatch_up(), 'flat': scenes3.flat(), 'bench': scenes3.bench(), 'binoc': scenes3.binoc(),
    'backroom': scenes2.backroom(),
    'rule4': scenes3.card_rule6(4, 'FIRE ONLY UNDER THE TARP', 'Smoke fades. Light never does.'),
    'rule5': scenes3.card_rule6(5, 'THREE KNOCKS, OR NOTHING', 'Anyone else, you stay quiet.'),
    'rule6': scenes3.card_rule6(6, 'WATER SWALLOWS SOUND', 'Anything loud goes in the barrel.'),
    'food33': scenes3.card_food33(), 'waterc34': scenes3.card_water34(), 'rain41': scenes3.card_rain41(),
    'foodgap': scenes3.card_gap60(), 'map': scenes3.card_map(),
    'title': scenes.card_title('SOMEONE LIVES', 'ON THE ROOF ABOVE ME'),
    'end': scenes2.card_end('Nine Rooftops To The River  |  S3E3'),
}
for d in (31, 33, 34, 36, 38, 41, 45, 52, 58, 60):
    BG[f'daycard{d}'] = scenes.card_day(d, '30 DAYS SINCE THE ALARM' if d == 31 else '')


# ---------------------------------------------------------------- characters
def ada(p, x, y, s=0.95, pose='stand', t=0.0, face=-1):
    """Mrs. Ada Okafor: grey bun, round glasses, green cardigan, a bit shorter than you."""
    if pose == 'walk':
        pose = hero.walk_pose(t, 1.3)
    hc = hero.draw(p, x, y, s, pose, t=t, kind='civ', face=face, top=hexc('#4f8a56'))
    c = p.c
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    hx, hy = hc
    hr = 46
    grey = (0.80, 0.80, 0.82, 1)
    cap = [(hx + math.cos(math.radians(a)) * (hr + 2), hy + math.sin(math.radians(a)) * (hr * 1.04 + 2)) for a in range(188, 353, 12)]
    cap.append((hx + hr - 2, hy - 14))
    cap.append((hx - hr + 2, hy - 14))
    p.poly(cap, fill=grey, lw=4, wob=0.7)
    p.ellipse(hx - hr + 2, hy - 26, 17, 17, fill=grey, lw=4)          # bun
    p.line(hx - hr + 8, hy - 26, hx - hr - 2, hy - 20, lw=2, ink=(0.4, 0.4, 0.42, 1))
    for dx in (1, 23):                                                  # glasses
        p.ellipse(hx + dx + 0, hy + 2, 11, 11, fill=(1, 1, 1, 0.25), lw=2.6, wob=0.3)
    p.line(hx + 12, hy + 2, hx + 12, hy + 2, lw=2.5)
    p.line(hx + 11, hy + 1, hx + 13, hy + 1, lw=2.5)
    p.poly([(hx + 31, hy + 1), (hx + 46, hy - 4)], lw=2.2, closed=False, wob=0.2)
    c.set_source_rgba(0.1, 0.09, 0.1, 1)                                # eyes sit behind the glasses
    c.restore()
    return hc


def held_radio(p, x, y, s, face):
    rx, ry = x + face * 62 * s, y - 175 * s
    p.rect(rx - 34, ry - 22, 68, 44, fill=hexc('#59603f'), lw=3.5)
    p.rect(rx - 28, ry - 14, 28, 28, fill=hexc('#3f452c'), lw=2)
    p.line(rx + 24, ry - 22, rx + 40 * face + 24, ry - 62, lw=2.5)


# ---------------------------------------------------------------- overlays
def torch_sweep(p, t, ax, ay):
    k = (t % 4.0) / 4.0
    ang = -0.9 + 1.8 * k
    c = p.c
    c.save()
    ox, oy = ax, ay
    L = 900
    dx, dy = math.sin(ang), -math.cos(ang) * 0.5
    c.move_to(ox, oy)
    c.line_to(ox + dx * L - 90, oy + dy * L)
    c.line_to(ox + dx * L + 90, oy + dy * L)
    c.close_path()
    g = __import__('cairocffi').LinearGradient(ox, oy, ox + dx * L, oy + dy * L)
    g.add_color_stop_rgba(0, 1, 1, 0.85, 0.5)
    g.add_color_stop_rgba(1, 1, 1, 0.85, 0.0)
    c.set_source(g)
    c.fill()
    c.restore()


def torch_hood(p, t, ax, ay, face=1):
    # cardboard tube + beam that flashes three long, one short, aimed across the river
    p.rect(ax + face * 30 - 4, ay - 14, 56 * face if face > 0 else -56, 24, fill=hexc('#a98a5c'), lw=3)
    u = t % 7.2
    on = any(a <= u <= b for a, b in ((0.2, 1.1), (1.6, 2.5), (3.0, 3.9), (4.5, 4.85)))
    if on:
        c = p.c
        c.save()
        x0 = ax + face * 86
        c.move_to(x0, ay - 8); c.line_to(1620, ay - 80); c.line_to(1620, ay + 30); c.close_path()
        g = __import__('cairocffi').LinearGradient(x0, ay, 1620, ay)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.65); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.05)
        c.set_source(g); c.fill(); c.restore()
        p.glow(x0, ay - 4, 70, (1, 0.95, 0.7), 0.7)


def rain(p, t, heavy=True):
    r = random.Random(int(t * 14))
    p.c.set_source_rgba(0.75, 0.85, 1, 0.4)
    p.c.set_line_width(2.2)
    for _ in range(260 if heavy else 140):
        x = r.uniform(-50, 1700); y = r.uniform(0, 900)
        p.c.move_to(x, y); p.c.line_to(x - 16, y + 52)
    p.c.stroke()


def flash(p, amount):
    if amount > 0:
        p.c.save()
        p.c.set_source_rgba(0.92, 0.95, 1, min(0.9, amount))
        p.c.rectangle(-10, -10, 1620, 920)
        p.c.fill()
        p.c.restore()


def lightning_amount(t):
    u = t % 3.4
    if 0.35 < u < 0.5:
        return 0.75 * (1 - (u - 0.35) / 0.15)
    if 0.62 < u < 0.7:
        return 0.55
    return 0.0


def splash(p, t):
    # radio flies from her hand into the barrel at (1330, 740); rings + droplets after impact
    t0 = 0.5
    bx, by = 1330, 612
    if t < t0:
        k = t / t0
        x = 1190 + (bx - 1190) * k
        y = 640 - math.sin(k * math.pi) * 110 + (by - 640) * k
        p.rect(x - 30, y - 18, 60, 36, fill=hexc('#59603f'), lw=3)
        p.line(x + 20, y - 18, x + 40, y - 52, lw=2.5)
    else:
        u = t - t0
        for j in range(3):
            rr = 20 + u * 90 + j * 22
            a = max(0, 0.8 - u * 0.7 - j * 0.15)
            p.c.set_source_rgba(0.85, 0.93, 1, a); p.c.set_line_width(4)
            p.c.save(); p.c.translate(bx, by); p.c.scale(1, 0.28)
            p.c.arc(0, 0, rr, 0, 6.3); p.c.restore(); p.c.stroke()
        r = random.Random(3)
        for _ in range(16):
            vx, vy = r.uniform(-90, 90), r.uniform(-340, -120)
            x = bx + vx * u; y = by + vy * u + 520 * u * u
            if u < 1.3:
                p.c.set_source_rgba(0.85, 0.93, 1, 0.9); p.c.arc(x, y, 4, 0, 6.3); p.c.fill()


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


def tops(p, t, d, final=False):
    def hero_top(x, y):
        p.ellipse(x, y + 6, 26, 14, fill=hexc('#8d9096'), lw=3.5)
        p.ellipse(x, y, 16, 16, fill=hexc('#fbf9f3'), lw=3.5)
        p.ellipse(x, y - 1, 15, 14, fill=hexc('#d8a23a'), lw=3.5)
        p.ellipse(x, y - 1, 8, 7, fill=hexc('#a97922'), lw=2)
    def ada_top(x, y):
        p.ellipse(x, y + 6, 25, 14, fill=hexc('#4f8a56'), lw=3.5)
        p.ellipse(x, y, 15, 15, fill=(0.82, 0.82, 0.84, 1), lw=3.5)
        p.ellipse(x - 12, y - 7, 8, 8, fill=(0.82, 0.82, 0.84, 1), lw=3)
    if final:
        sw = math.sin(t * 1.4) * 2
        ada_top(1306 + sw, 520)
        hero_top(1262, 540 + sw)
        p.text('FIRST GAP: 3 m', 1482, 470, 32, col=(1, 0.85, 0.5, 1), font='Anton')
        p.c.set_source_rgba(1, 0.85, 0.5, 0.9); p.c.set_line_width(5)
        p.c.move_to(1420, 490); p.c.line_to(1352, 520); p.c.stroke()
        p.glow(1306, 520, 90, (1, 0.9, 0.6), 0.25)
    else:
        k = S.ease(t / max(d, 1))
        ada_top(420 + (610 - 420) * k, 340 + (520 - 340) * k)
        hero_top(620 + (900 - 620) * k, 600 + (470 - 600) * k)


def lid_overlay(p, t, d, face):
    ix0, iy0 = 610, 190
    k = S.ease(t / 1.2)
    slit = 8 + 70 * k
    x, y, w = ix0 + 40, iy0 + 25, 300
    p.rect(x + 20, y + 150 - slit * 0.2, w - 40, slit, fill=(1, 0.95, 0.8, 0.95), lw=0)
    c = p.c
    c.save()
    c.move_to(x + 30, y + 150); c.line_to(x + w - 30, y + 150); c.line_to(1500, 920); c.line_to(100, 920); c.close_path()
    g = __import__('cairocffi').LinearGradient(800, y + 150, 800, 920)
    g.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.5 * k); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.08 * k)
    c.set_source(g); c.fill(); c.restore()
    p.glow(800, y + 150, 260, (1, 0.95, 0.7), 0.5 * k)
    if face and t > 0.9:
        a = min(1, (t - 0.9) / 0.5)
        p.ellipse(800, y + 112, 62 * a, 40 * a, fill=(0.93, 0.85, 0.78, 1), lw=5)
        p.ellipse(800, y + 80, 64 * a, 32 * a, fill=(0.8, 0.8, 0.82, 1), lw=4)
        p.ellipse(760, y + 120, 18, 14, fill=(1, 1, 1, 0.85), lw=3)
        p.ellipse(840, y + 120, 18, 14, fill=(1, 1, 1, 0.85), lw=3)
        p.line(778, y + 120, 822, y + 120, lw=3)


def bucket_overlay(p, t, d):
    k = S.ease(t / max(1, d - 0.8))
    y = 900 - 520 * k
    sc = 1.0 - 0.62 * k
    x = 800
    p.line(x, y - 20 * sc, x, 330, lw=3, ink=(0.9, 0.85, 0.7, 1))
    p.poly([(x - 36 * sc, y - 30 * sc), (x + 36 * sc, y - 30 * sc), (x + 28 * sc, y + 30 * sc), (x - 28 * sc, y + 30 * sc)],
           fill=hexc('#5f8aa8'), lw=4 * sc + 1)
    p.ellipse(x, y - 30 * sc, 36 * sc, 8 * sc, fill=hexc('#8fc0e0'), lw=2.5)


def radio_overlay(p, t, spec, d):
    if spec.get('crank'):
        scenes3.draw_crank(p, t, 0.8 if spec.get('slow') else 2.4)
    lit = 0.35 if not spec.get('radiovoice') else 0.6
    p.glow(990, 375, 220, (1, 0.9, 0.5), lit)
    if not spec.get('blare'):
        # tuning needle drifts
        nx = 880 + 220 * (0.5 + 0.5 * math.sin(t * 0.9))
        p.line(nx, 336, nx, 414, lw=3.5, ink=(0.8, 0.1, 0.1, 1))
    else:
        p.line(1090, 336, 1090, 414, lw=3.5, ink=(0.8, 0.1, 0.1, 1))
        for j in range(5):
            u = (t * 1.4 + j * 0.2) % 1.0
            rr = 80 + u * 520
            p.c.set_source_rgba(1, 0.95, 0.7, (1 - u) * 0.6)
            p.c.set_line_width(6)
            p.c.arc(640, 450, rr, 2.4, 3.9)
            p.c.stroke()
        p.glow(640, 450, 330, (1, 0.3, 0.2), 0.12 + 0.1 * math.sin(t * 20) ** 2)
    if spec.get('radiovoice'):
        for j in range(4):
            u = (t * 0.7 + j * 0.25) % 1.0
            p.c.set_source_rgba(1, 0.95, 0.7, (1 - u) * 0.35); p.c.set_line_width(4)
            p.c.arc(640, 450, 80 + u * 380, 2.5, 3.8); p.c.stroke()


def overlay(p, bgk, spec, t, d):
    if bgk == 'below':
        faces_up(p, t, 70, 7)
        flash(p, lightning_amount(t)) if spec.get('lightning') else None
    if bgk == 'alley_down':
        pile = spec.get('pile')
        quiet = spec.get('quiet')
        draw_ladder(p, t, bool(spec.get('swing')), 250 if quiet else 660)
        if pile:
            faces_up(p, t, 26, 5, box=(380, 760, 1240, 900), zoom=1.9, quiet=bool(quiet))
    if bgk == 'radio_close':
        radio_overlay(p, t, spec, d)
    if bgk == 'bench':
        if spec.get('flame'):
            scenes3.draw_flame(p, 750, 500, t)
        if spec.get('drip'):
            scenes3.draw_drip(p, t)
    if bgk == 'binoc' and spec.get('lamp'):
        scenes3.lamp_flash(p, t + 0.0)
    if bgk == 'hatch_up':
        if spec.get('lid'):
            lid_overlay(p, t, d, spec.get('face'))
        if spec.get('bucket'):
            bucket_overlay(p, t, d)
    if bgk == 'roof_aerial' and spec.get('tops'):
        tops(p, t, d, spec.get('final'))
    if bgk == 'flat':
        p.glow(905, 570, 380 + 18 * math.sin(t * 9) + 10 * math.sin(t * 23), (1, 0.7, 0.35), 0.1)
    if bgk in ('roof', 'roof_day'):
        if spec.get('storm'):
            p.c.save(); p.c.set_source_rgba(0.04, 0.06, 0.12, 0.38); p.c.rectangle(0, 0, 1600, 900); p.c.fill(); p.c.restore()
    if spec.get('adawalk'):
        x0, x1, y, s = spec['adawalk']
        k = S.ease(t / max(d - 0.6, 1))
        ada(p, x0 + (x1 - x0) * k, y, s, 'walk', t=t, face=1 if x1 > x0 else -1)
    if spec.get('ada'):
        pose, x, y, s, face = spec['ada']
        ada(p, x, y, s, pose, t=t, face=face)
    if spec.get('torch') and spec.get('ada'):
        torch_sweep(p, t, spec['ada'][1] + 40, 700)
    if spec.get('torchhood') and spec.get('ada'):
        torch_hood(p, t, spec['ada'][1], 700, spec['ada'][4])
    if spec.get('hero'):
        x, y, s, pose, expr, face = spec['hero']
        if pose == 'walk':
            pose = hero.walk_pose(t)
        hero.draw(p, x, y, s, pose, t=t, expr=expr, face=face, blink_seed=x / 97)
        if spec.get('hold'):
            held_radio(p, x, y, s, face)
    if spec.get('splash'):
        splash(p, t)
    if spec.get('storm'):
        rain(p, t)
        flash(p, lightning_amount(t))


def cam_for(kind, bgk, spec, i):
    pts = []
    if spec.get('hero'):
        pts.append((spec['hero'][0], spec['hero'][1] - 180))
    if spec.get('ada'):
        pts.append((spec['ada'][1], spec['ada'][2] - 170))
    hx, hy = (sum(a for a, b in pts) / len(pts), sum(b for a, b in pts) / len(pts)) if pts else (800, 450)
    gap = (max(a for a, b in pts) - min(a for a, b in pts)) if len(pts) > 1 else 0
    zc = min(1.6, max(1.05, 1600 / (gap + 420))) if gap else 1.6
    if bgk == 'roof_aerial' and kind == 'aerial':
        return (1.0, 800, 450, 1.38, 640, 520)
    if bgk == 'roof_aerial' and kind == 'close':
        return (1.3, 1250, 520, 1.7, 1320, 520)
    if bgk == 'roof_aerial' and kind == 'pull':
        return (1.5, 1280, 520, 1.0, 800, 450)
    if kind == 'push':
        return (1.0, 800, 450, 1.14, 0.7 * 800 + 0.3 * hx, 0.7 * 450 + 0.3 * hy)
    if kind == 'close':
        return (1.2 if gap else 1.4, hx, hy, zc, hx, hy + 10)
    if kind == 'pan_r':
        return (1.2, 640, 470, 1.2, 960, 470)
    if kind == 'pan_l':
        return (1.2, 960, 470, 1.2, 640, 470)
    if kind == 'aerial':
        return (1.0, 800, 450, 1.45, 565, 600)
    if kind == 'tilt_u':
        return (1.3, 800, 640, 1.3, 800, 330)
    if kind == 'pull':
        return (1.35, hx, hy, 1.0, 800, 450)
    if kind == 'to_bottle':
        return (1.0, 800, 450, 1.9, 1380, 740)
    if kind == 'bottle_hold':
        return (1.9, 1380, 740, 2.3, 1430, 770)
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


def tts():
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/models/kokoro.onnx', '/home/claude/models/voices.bin')
    durs = []
    for i, sh in enumerate(SHOTS):
        f = f'{OUT}/v{i:03d}.wav'
        if not os.path.exists(f):
            if sh[1].get('radiovoice'):
                a, sr = k.create(sh[3], voice=RADIO_VOICE, speed=0.88, lang='en-us')
                a = radio_filter(a, sr)
            else:
                a, sr = k.create(sh[3], voice='am_michael', speed=0.95, lang='en-us')
            sf.write(f, a, sr)
        a, sr = sf.read(f)
        durs.append(len(a) / sr)
    return durs


def timing(durs):
    pad = 0.72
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

    for i, (bgk, spec_, camk, text) in enumerate(SHOTS):
        st, d = times[i]
        m = (tt > st) & (tt < st + d)
        if bgk.startswith('daycard') or bgk.startswith('rule') or bgk in ('title', 'end'):
            add(st, hit(0.28))
        if bgk in ('roof', 'roof_day', 'roof_aerial') or bgk == 'below':
            bed[m] += wind[m] * 0.035
        if spec_.get('knock'):
            for k in range(3):
                add(st + 1.6 + k * 0.55, thump(0.45))
        if spec_.get('blare'):
            x = tt[m]
            tone = np.where((x * 2.2) % 1.0 < 0.5, 853.0, 960.0)
            ph = 2 * np.pi * np.cumsum(tone) / sr
            bed[m] += np.sign(np.sin(ph)) * 0.045 + np.sin(ph) * 0.05
        if spec_.get('splash'):
            add(st + 0.5, splash_snd(0.5))
        if spec_.get('storm') or spec_.get('lightning'):
            bed[m] += hiss[m] * 0.05
            for k in range(int(d / 3.4) + 1):
                add(st + k * 3.4 + 0.35, thunder(0.7))
        if spec_.get('swing'):
            for k in range(int(d / 1.1) + 1):
                add(st + 0.3 + k * 1.1, clank(0.22))
        if spec_.get('crank'):
            bed[m] += hiss[m] * 0.03
            for k in range(int(d / 0.7)):
                add(st + 0.1 + k * 0.7, thump(0.05))
        if spec_.get('camk') == 'shake' or camk == 'shake':
            add(st + 0.1, hit(0.3, 1.2))
    voice = np.zeros(N)
    for i, (st, d) in enumerate(times):
        a, r = sf.read(f'{OUT}/v{i:03d}.wav')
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
