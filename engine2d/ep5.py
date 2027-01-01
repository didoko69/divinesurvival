import os, sys, math, json, subprocess, random
import numpy as np, cv2, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ink, hero, scenes, scenes2, scenes3, scenes4, scenes5, scenes6
from ink import Pen, new_surface, to_np, hexc
from ep5_script import SHOTS
import sample as S
import cairocffi as cairo

FPS = 24
OW, OH = 1920, 1080
OUT = '/home/claude/s3/ep5'
os.makedirs(OUT, exist_ok=True)
W, Hh = scenes.W, scenes.H
RADIO_VOICE = 'af_bella'

BG = {
    'corridor': scenes6.corridor(), 'atrium': scenes6.atrium('dawn'), 'atrium_night': scenes6.atrium('night'),
    'toy_aisle': scenes6.toy_aisle(), 'toy_night': scenes6.toy_aisle(True), 'toy_counter': scenes6.toy_counter(),
    'grotto': scenes6.grotto(), 'stockroom': scenes6.stockroom(), 'grille_pov': scenes6.grille_pov(),
    'aerial_store': scenes6.aerial_store(), 'roofview': scenes6.roofview(), 'mall_yard': scenes5.mall_yard(),
    'supplies108': scenes6.card_supplies108(), 'xmas': scenes6.card_xmas(), 'toys': scenes6.card_toys(),
    'tune': scenes6.card_tune(), 'snow': scenes6.card_snow(),
    'rule12': scenes6.card_rulex(12, 'NEVER WIND THE BOX', 'Twelve notes. Thirty eight seconds. A bell for the whole mall.', ''),
    'rule13': scenes6.card_rulex(13, 'EVERY TOY IS A BELL', 'Pull the batteries. Stop the springs. Silence is a skill.', ''),
    'title': scenes.card_title("DON'T", 'WIND IT'),
    'end': scenes2.card_end('Never Open The Cable Car Door  |  S3E6'),
}
for d, sub in ((108, 'WESTGATE MALL'), (109, 'THE CHRISTMAS AISLE'), (110, 'STOCKROOM'), (113, 'THE FORT'), (116, '02:00 AM'), (124, 'THE ROOF CREAKS'), (127, 'LAST NIGHT'), (128, 'THE CHIMNEY')):
    BG[f'daycard{d}'] = scenes.card_day(d, sub)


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


def crowd(p, t, n, x0, x1, y0, y1, s0, s1, seed=3):
    r = random.Random(seed)
    items = []
    for i in range(n):
        items.append((r.uniform(y0, y1), r.uniform(x0, x1), r.uniform(s0, s1), r.random()))
    for (yy, xx, ss, ph) in sorted(items):
        hero.draw(p, xx + 4 * math.sin(t * 0.7 + ph * 6), yy, ss, hero.zombie_walk(t + ph * 5, 0.25), t=t, kind='zombie', face=-1 if ph < 0.6 else 1)
        p.glow(xx - 6 * ss, yy - 250 * ss, 18 * ss + 6, (1, 0.15, 0.1), 0.7)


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


def breath_puff(p, t, x, y, face=1):
    for j in range(3):
        u = (t * 0.45 + j * 0.33) % 1.0
        p.ellipse(x + face * (24 + u * 50), y - u * 40, 6 + u * 16, 5 + u * 12, fill=(1, 1, 1, 0.5 * (1 - u)), lw=0)



def santa(p, x, y, s, face, mode, t, d=5.0):
    """Nick, the grotto Santa: infected, red suit, white beard, red hat, name badge."""
    if mode == 'sit':
        pose = dict(hero.POSES['sit']); pose['head'] = 30
    elif mode == 'rise':
        k = S.ease(t / 1.6)
        pose = hero.blend(hero.POSES['sit'], hero.ZOMBIE, k)
    elif mode == 'walk':
        pose = hero.zombie_walk(t, 0.38)
    elif mode == 'bang':
        pose = dict(hero.ZOMBIE); pose['la'] = (-95 + 22 * math.sin(t * 9), 15); pose['ra'] = (-85 - 22 * math.sin(t * 9), 10)
    else:
        pose = dict(hero.ZOMBIE)
    hc = hero.draw(p, x, y, s, pose, t=t, kind='zombie', face=face, top=hexc('#b8312f'))
    c = p.c
    c.save(); c.translate(x, y); c.scale(s * face, s)
    hx, hy = hc; hr = 46
    # beard
    p.poly([(hx - 30, hy + 10), (hx + 34, hy + 10), (hx + 42, hy + 40), (hx + 10, hy + 86), (hx - 24, hy + 50)], fill=(0.96, 0.96, 0.95, 1), lw=3.5, wob=1.2)
    p.poly([(hx - 20, hy + 26), (hx + 26, hy + 26), (hx + 12, hy + 38)], fill=hexc('#7d2a2a'), lw=0)          # open mouth
    # hat
    hat = [(hx + math.cos(math.radians(a)) * (hr + 3), hy + math.sin(math.radians(a)) * (hr * 1.0 + 3)) for a in range(188, 353, 14)]
    hat += [(hx + hr + 4, hy - 12), (hx - hr, hy - 14)]
    p.poly(hat, fill=hexc('#c0332d'), lw=4, wob=0.7)
    p.poly([(hx + hr + 6, hy - 6), (hx - hr - 4, hy - 10), (hx - hr - 4, hy - 26), (hx + hr + 6, hy - 22)], fill=(0.97, 0.97, 0.96, 1), lw=3.5, wob=0.8)
    p.ellipse(hx - hr - 14, hy - 66, 14, 14, fill=(0.97, 0.97, 0.96, 1), lw=3)
    p.poly([(hx - hr + 4, hy - 30), (hx - hr - 14, hy - 60), (hx - hr - 4, hy - 64), (hx - 20, hy - 34)], fill=hexc('#c0332d'), lw=3)
    # red eyes
    p.glow(hx + 18, hy + 0, 42, (1, 0.12, 0.08), 0.95)
    c.set_source_rgba(1, 0.25, 0.2, 1); c.arc(hx + 14, hy, 5, 0, 6.3); c.fill(); c.arc(hx + 34, hy, 5, 0, 6.3); c.fill()
    # belt + fur trim + badge
    p.rect(-34, -112, 68, 16, fill=hexc('#2a2422'), lw=3)
    p.rect(-8, -113, 16, 18, fill=hexc(scenes6.GOLD), lw=2.5)
    p.rect(-4, -156, 34, 14, fill=(1, 1, 1, 0.9), lw=1.6)
    p.text('NICK', 13, -149, 10, col=(0.1, 0.1, 0.1, 1), font='Archivo Black')
    c.restore()


def musicbox(p, x, y, s=1.0, open_=True, playing=False, t=0.0, key=False, dome=False):
    """Golden music box. (x,y) = bottom centre. Sparkles + notes float up while it plays."""
    w, h = 150 * s, 70 * s
    if playing:
        p.glow(x, y - 60 * s, 240 * s, (1, 0.8, 0.35), 0.5 + 0.15 * math.sin(t * 9))
    p.rect(x - w / 2, y - h, w, h, fill=hexc(scenes6.GOLD), lw=4.5)
    p.rect(x - w / 2 + 8 * s, y - h + 8 * s, w - 16 * s, h - 16 * s, fill=hexc('#eec35a'), lw=2.5)
    for k in range(5):
        p.ellipse(x - w / 2 + (24 + k * 25) * s, y - h / 2, 6 * s, 6 * s, fill=hexc('#a8761e'), lw=1.6)
    p.rect(x - w / 2 - 4 * s, y - 10 * s, w + 8 * s, 10 * s, fill=hexc('#a8761e'), lw=3)
    if open_:
        p.poly([(x - w / 2, y - h), (x - w / 2 + 8 * s, y - h - 66 * s), (x + w / 2 - 8 * s, y - h - 66 * s), (x + w / 2, y - h)], fill=hexc('#c99526'), lw=4.5, wob=0.6)
        p.ellipse(x, y - h - 4 * s, 46 * s, 9 * s, fill=hexc('#3a2a1a'), lw=2.6)          # the drum
        p.line(x, y - h - 4 * s, x + 26 * s, y - h - 26 * s, lw=3, ink=hexc('#eeeeee'))
    else:
        p.poly([(x - w / 2, y - h), (x - w / 2 + 4 * s, y - h - 16 * s), (x + w / 2 - 4 * s, y - h - 16 * s), (x + w / 2, y - h)], fill=hexc('#c99526'), lw=4.5)
    if key:
        ang = t * 6.0
        kx, ky = x + w / 2 + 16 * s, y - h / 2
        p.line(x + w / 2, ky, kx, ky, lw=4, ink=hexc('#6a5a2a'))
        p.ellipse(kx + 4 * s, ky + math.sin(ang) * 16 * s, 8 * s, 15 * s, fill=hexc('#d8c070'), lw=3)
    if playing:
        for k in range(8):
            u = (t * 0.55 + k / 8.0) % 1.0
            nx = x + math.sin(u * 7 + k * 1.7) * 90 * s
            ny = y - h - 40 * s - u * 260 * s
            a = 1 - u
            p.ellipse(nx, ny, 9 * s, 7 * s, fill=(1, 0.88, 0.4, a), lw=0)
            p.line(nx + 8 * s, ny, nx + 8 * s, ny - 28 * s, lw=3, ink=(1, 0.88, 0.4, a))
            p.poly([(nx + 8 * s, ny - 28 * s), (nx + 24 * s, ny - 20 * s)], lw=3, closed=False, ink=(1, 0.88, 0.4, a))
        for k in range(10):
            u = (t * 0.8 + k * 0.37) % 1.0
            p.ellipse(x + math.sin(k * 2.3 + t) * 70 * s, y - h - 10 * s - u * 120 * s, 3, 3, fill=(1, 1, 0.8, 1 - u), lw=0)
    if dome:
        p.ellipse(x, y - h - 30 * s, w * 0.62, h * 1.7, fill=(0.85, 0.95, 1, 0.22), lw=3, ink=(0.8, 0.9, 1, 0.8))


def note_strip(p, x, y, txt="DON'T WIND IT", tilt=-4, col=(0.15, 0.15, 0.25, 1), s=1.0):
    c = p.c
    c.save(); c.translate(x, y); c.rotate(math.radians(tilt)); c.scale(s, s)
    p.rect(-130, -22, 260, 44, fill=hexc('#f4efe0'), lw=3)
    p.text(txt, 0, -4, 26, col=col, font='Archivo Black')
    c.restore()


def hbox(p, hx, hy, s, face):
    """Toy box carried in both arms in front of the chest."""
    bw, bh = 130 * s, 100 * s
    toybox(p, hx + face * 34 * s - bw / 2, hy - 172 * s, bw, bh)


def toybox(p, x, y, w, h):
    scenes6.toybox(p, x, y, w, h)


def atrium_crowd(p, t, n, vb=False):
    """Frozen infected standing in the snow of the atrium (background drawn without them)."""
    r = random.Random(5)
    items = []
    for i in range(n):
        items.append((r.uniform(640, 790), r.uniform(90, 1500), r.uniform(0.2, 0.3), r.random()))
    for (yy, xx, ss, ph) in sorted(items):
        if 430 < xx < 980 and yy < 720:
            continue
        hero.draw(p, xx + (3 * math.sin(t * 0.7 + ph * 6) if vb else 0), yy, ss, dict(hero.ZOMBIE), t=t, kind='zombie', face=-1 if ph < 0.5 else 1)
        p.glow(xx - 5 * ss, yy - 250 * ss, 14 * ss + 5, (1, 0.15, 0.1), 0.6)
        p.ellipse(xx, yy - 275 * ss, 22 * ss, 10 * ss, fill=(0.95, 0.98, 1, 0.85), lw=0)


def grille_faces(p, t, n, k0=0.0):
    r = random.Random(8)
    for i in range(n):
        x = 170 + (i % 7) * 200 + r.uniform(-30, 30)
        y = 330 + (i // 7) * 190 + r.uniform(-20, 20)
        rr = 70 + r.uniform(-8, 20)
        zhead(p, x, y + 6 * math.sin(t * 1.3 + i), rr, t, i)
        if i % 2 == 0:
            zhand(p, x + 40, y + 100, 1.3, t, i)


def lamp_flash(p, t, x, y, period=5.4):
    """3 long + 1 short flash, repeating."""
    u = t % period
    on = (0 <= u < 0.6) or (0.9 <= u < 1.5) or (1.8 <= u < 2.4) or (2.7 <= u < 2.95)
    if on:
        p.glow(x, y, 120, (1, 0.95, 0.6), 0.95)
        p.glow(x, y, 40, (1, 1, 0.9), 1.0)


def overlay(p, bgk, spec, t, d):
    chars = bgk in ('toy_aisle', 'toy_night', 'toy_counter', 'grotto', 'stockroom', 'corridor', 'atrium', 'atrium_night', 'roofview', 'mall_yard')
    if bgk in ('atrium', 'atrium_night') and spec.get('crowd'):
        atrium_crowd(p, t, spec['crowd'], spec.get('vb', False))
    if bgk == 'grille_pov':
        if spec.get('faces'):
            grille_faces(p, t, spec['faces'])
        if spec.get('lens'):
            lens_mask(p, t)
    if bgk == 'roofview':
        if spec.get('flash'):
            lamp_flash(p, t, 1010, 388)
    if bgk == 'aerial_store':
        aerial_ov(p, t, d, spec)
    if bgk == 'toy_counter' or spec.get('mbox'):
        if spec.get('mbox'):
            mx, my, ms, mo, mp = spec['mbox']
            if spec.get('santa'):
                sx, sy, ss_, sf_, sm = spec['santa']
                santa(p, sx, sy, ss_, sf_, sm, t, d)
            if spec.get('temi'):
                pose, x, y, s_, face = spec['temi']
                temi(p, x, y, s_, pose, t=t, face=face)
            if spec.get('ada'):
                pose, x, y, s_, face = spec['ada']
                ada(p, x, y, s_, pose, t=t, face=face)
            if spec.get('hero'):
                x, y, s_, pose, expr, face = spec['hero']
                hero.draw(p, x, y, s_, pose, t=t, expr=expr, face=face, blink_seed=x / 97)
                if spec.get('hbox'):
                    hbox(p, x, y, s_, face)
            musicbox(p, mx, my, ms, mo, mp, t, key=spec.get('key', False), dome=spec.get('dome', False))
            if spec.get('note'):
                note_strip(p, 800, 650)
            if spec.get('snow'):
                snow(p, t, spec['snow'])
            return
    if bgk == 'grotto' and spec.get('santa'):
        sx, sy, ss_, sf_, sm = spec['santa']
        santa(p, sx, sy, ss_, sf_, sm, t, d)
    if bgk == 'stockroom' and spec.get('santa'):
        sx, sy, ss_, sf_, sm = spec['santa']
        santa(p, sx, sy, ss_, sf_, sm, t, d)
    if chars:
        if spec.get('ada'):
            pose, x, y, s_, face = spec['ada']
            if pose == 'walk':
                pose = hero.walk_pose(t, 1.3)
            ada(p, x, y, s_, pose, t=t, face=face)
        if spec.get('temi'):
            pose, x, y, s_, face = spec['temi']
            if pose == 'walk':
                pose = hero.walk_pose(t, 1.6)
            temi(p, x, y, s_, pose, t=t, face=face)
        if spec.get('hero'):
            x, y, s_, pose, expr, face = spec['hero']
            if pose == 'walk':
                pose = hero.walk_pose(t)
            hero.draw(p, x, y, s_, pose, t=t, expr=expr, face=face, blink_seed=x / 97)
            if spec.get('hbox'):
                hbox(p, x, y, s_, face)
            if spec.get('breath'):
                breath_puff(p, t, x + face * 44 * s_, y - 250 * s_, face)
        if spec.get('torch'):
            hx = spec['hero'][0] if spec.get('hero') else 800
            p.glow(hx + 140, 640, 360, (1, 0.95, 0.75), 0.35)
        if spec.get('lantern'):
            lx, ly = spec['lantern']
            fl = 0.85 + 0.1 * math.sin(t * 7) + 0.05 * math.sin(t * 19)
            p.glow(lx, ly, 420, (1, 0.78, 0.4), 0.7 * fl)
            p.glow(lx, ly, 120, (1, 0.9, 0.6), 0.9 * fl)
            p.rect(lx - 16, ly - 20, 32, 40, fill=hexc('#f0c26a'), lw=3.5)
        if spec.get('lens'):
            lens_mask(p, t)
        if spec.get('snow'):
            snow(p, t, spec['snow'])


def aerial_ov(p, t, d, spec):
    """Dots on the plan: us (blue/green/yellow), Nick (red), atrium crowd outside the grille."""
    c = p.c
    for (dx, dy, col) in spec.get('dots', ()):
        p.ellipse(dx, dy, 13, 13, fill=hexc(col), lw=3.5)
    if spec.get('nick'):
        nx, ny = spec['nick']
        k = S.ease(t / max(d, 1))
        if spec.get('nick_to'):
            tx, ty = spec['nick_to']; nx, ny = nx + (tx - nx) * k, ny + (ty - ny) * k
        p.glow(nx, ny, 40, (1, 0.15, 0.1), 0.9)
        p.ellipse(nx, ny, 14, 14, fill=hexc('#c0332d'), lw=3.5)
        p.text('NICK', nx, ny - 28, 20, col=RED_T, font='Archivo Black')
    n = spec.get('outside', 0)
    r = random.Random(3)
    for i in range(n):
        ox = 420 + (i * 37) % 760 + r.uniform(-10, 10)
        oy = 872 + ((i * 53) % 22)
        p.ellipse(ox, oy, 7, 7, fill=hexc('#8fa391'), lw=2)
    if spec.get('ring'):
        rr = 20 + 160 * ((t * 0.5) % 1.0)
        p.ellipse(805, 626, rr, rr, fill=None, lw=4, ink=(0.85, 0.6, 0.1, 1 - (t * 0.5) % 1.0))


RED_T = (0.75, 0.15, 0.12, 1)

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


TEMPO = 1.10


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
    pad = 0.6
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
        mb = spec_.get('mbox')
        if mb and mb[4]:
            for k, f in enumerate((659, 784, 880, 784, 659, 523, 587, 659, 784, 880, 988, 880)):
                add(st + 0.1 + k * (0.36 + 0.012 * k), bell(f, 0.17))
        if spec_.get('tune'):
            for k, f in enumerate((659, 784, 880, 784, 659, 523, 587, 659, 784, 880, 988, 880)):
                add(st + 0.1 + k * 0.38, bell(f, 0.15))
        if bgk.startswith('daycard') or bgk.startswith('rule') or bgk in ('title', 'end'):
            add(st, hit(0.28))
        if spec_.get('bang') or (spec_.get('santa') and spec_['santa'][4] == 'bang'):
            for k in range(int(d / 0.5)):
                add(st + 0.2 + k * 0.5, thump(0.3))
        if bgk in ('atrium', 'atrium_night', 'roofview', 'grille_pov', 'mall_yard'):
            bed[m] += wind[m] * 0.05
        if spec_.get('snow'):
            bed[m] += hiss[m] * 0.02
        if bgk == 'grille_pov':
            for k in range(int(d / 0.9)):
                add(st + 0.3 + k * 0.9, clank(0.08))
        if spec_.get('creak'):
            add(st + 0.6, thunder(0.5))
            for k in range(3):
                add(st + 0.3 + k * 0.7, scrape(0.18))
        if spec_.get('clang'):
            for k in range(5):
                add(st + 0.1 + k * 0.42, clank(0.28 * (0.8 ** k)))
        if bgk == 'roofview' and spec_.get('flash'):
            for u in (0.0, 0.9, 1.8, 2.7):
                add(st + u, ding(0.08))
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