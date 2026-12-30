"""Season 3 survivor: round white head, small black eyes, mustard knitted beanie,
grey hoodie, thin black stick limbs. Drawn in code so he is identical in every
shot and can move (walk cycle, blink, breathe, poses, expressions)."""
import math
from ink import Pen, hexc, INK

MUSTARD = hexc('#2d4470')   # NAVY beanie since 2026-12-29 (matches Daniel's thumbnails); name kept for compatibility
MUSTARD_D = hexc('#1f3053')
SCARF = hexc('#c8322c')
SCARF_D = hexc('#94221f')
PACK = hexc('#5f7d3c')
HOODIE = hexc('#8d9096')
HOODIE_D = hexc('#6c6f75')
SKIN = (0.985, 0.975, 0.955, 1)

R = math.radians

POSES = {
    #        torso  head  lArm(up,fore) rArm(up,fore)  lLeg(th,sh)  rLeg(th,sh)
    'stand':  dict(lean=0, head=0, la=(-16, 6), ra=(16, -6), ll=(-5, 0), rl=(5, 0)),
    'scared': dict(lean=-6, head=-6, la=(-55, -75), ra=(70, 80), ll=(-10, 4), rl=(12, -2)),
    'pull':   dict(lean=0, head=-12, la=(-165, -10), ra=(165, 10), ll=(-6, 0), rl=(6, 0)),
    'phone':  dict(lean=4, head=14, la=(-10, -6), ra=(25, 125), ll=(-5, 0), rl=(5, 0)),
    'crouch': dict(lean=22, head=8, la=(30, 70), ra=(40, 90), ll=(-70, 120), rl=(-50, 110)),
    'sit':    dict(lean=-4, head=6, la=(-15, 50), ra=(20, 70), ll=(-88, 88), rl=(-82, 84)),
    'push':   dict(lean=14, head=4, la=(-75, -5), ra=(-70, -8), ll=(-18, 6), rl=(20, 6)),
    'fold':   dict(lean=10, head=18, la=(35, 80), ra=(40, 95), ll=(-4, 0), rl=(4, 0)),
}


def walk_pose(t, speed=1.6):
    s = math.sin(t * speed * 2 * math.pi)
    c = math.cos(t * speed * 2 * math.pi)
    return dict(lean=4, head=2, la=(-28 * s, -20 - 10 * s), ra=(28 * s, 20 - 10 * s),
                ll=(26 * s, max(0, -30 * c)), rl=(-26 * s, max(0, 30 * c)), bob=abs(s) * 6)


def blend(a, b, k):
    out = {}
    for key in a:
        va, vb = a[key], b.get(key, a[key])
        if isinstance(va, tuple):
            out[key] = tuple(x + (y - x) * k for x, y in zip(va, vb))
        else:
            out[key] = va + (vb - va) * k
    return out


def draw(pen: Pen, x, y, s=1.0, pose='stand', t=0.0, expr='calm', face=1, blink_seed=0.0, look=0.0, kind='hero', top=None):
    """x,y = point between the feet on the floor. s = scale (1 => ~340 px tall).
    face: 1 = facing right-ish, -1 = facing left. look: eye offset -1..1."""
    P = POSES[pose] if isinstance(pose, str) else pose
    c = pen.c
    skin = SKIN if kind != 'zombie' else hexc('#9fb39a')
    hood = top or (HOODIE if kind == 'hero' else hexc('#6f7a6a'))
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    lw = 5.0
    bob = P.get('bob', 0)
    breathe = math.sin(t * 2 * math.pi * 0.35) * 2.0
    thigh, shin = 78, 74
    hip = (0, -(thigh + shin) + bob)
    torso_len = 92 + breathe * 0.5
    lean = R(P['lean'])
    neck = (hip[0] + math.sin(lean) * torso_len, hip[1] - math.cos(lean) * torso_len)
    shoulder = (hip[0] + math.sin(lean) * (torso_len - 14), hip[1] - math.cos(lean) * (torso_len - 14))

    def limb(origin, a1, a2, l1, l2, base_down=True):
        ang1 = R(a1) + (0 if base_down else 0)
        x1 = origin[0] + math.sin(ang1) * l1
        y1 = origin[1] + math.cos(ang1) * l1
        ang2 = ang1 + R(a2)
        x2 = x1 + math.sin(ang2) * l2
        y2 = y1 + math.cos(ang2) * l2
        return (x1, y1), (x2, y2)

    def stroke_limb(o, a, b, w=lw):
        pen.poly([o, a, b], fill=None, lw=w, closed=False, wob=0.6)

    # legs
    lk, lf = limb(hip, P['ll'][0], P['ll'][1], thigh, shin)
    rk, rf = limb(hip, P['rl'][0], P['rl'][1], thigh, shin)
    # arms (angles measured from straight down)
    lel, lh = limb(shoulder, P['la'][0], P['la'][1], 62, 58)
    rel, rh = limb(shoulder, P['ra'][0], P['ra'][1], 62, 58)

    # back limbs first
    stroke_limb(hip, lk, lf)
    pen.poly([(lf[0] - 2, lf[1]), (lf[0] + 16, lf[1])], lw=lw + 1, closed=False, wob=0.3)
    stroke_limb(shoulder, lel, lh)
    # torso: slim hoodie
    tw = 30
    ex, ey = math.cos(lean), math.sin(lean)
    hx0, hy0 = hip
    nx, ny = shoulder
    body = [(hx0 - tw * ex * 0.85, hy0 - tw * ey * 0.85 + 6), (nx - tw * ex, ny - tw * ey),
            (nx + tw * ex, ny + tw * ey), (hx0 + tw * ex * 0.85, hy0 + tw * ey * 0.85 + 6)]
    if kind == 'hero':
        bpx = -ex * 0.0
        bx1 = nx - tw - 30
        pack = [(bx1 - 4, ny + 6), (bx1 + 38, ny + 2), (bx1 + 42, hy0 - 12), (bx1 + 2, hy0 - 8)]
        pen.poly(pack, fill=PACK, lw=lw - 0.5, wob=0.6)
        pen.line(bx1 + 8, ny + 40, bx1 + 38, ny + 36, lw=2.2)
    pen.poly(body, fill=hood, lw=lw, wob=0.8)
    if kind == 'hero':
        sx, sy = nx, ny
        pen.poly([(sx - 30 * ex, sy - 30 * ey - 4), (sx + 30 * ex, sy + 30 * ey - 4), (sx + 28 * ex, sy + 28 * ey + 14), (sx - 28 * ex, sy - 28 * ey + 14)], fill=SCARF, lw=lw - 1, wob=0.5)
        pen.poly([(sx + 6, sy + 8), (sx + 22, sy + 10), (sx + 16, sy + 62), (sx + 2, sy + 58)], fill=SCARF_D, lw=lw - 1.5, wob=0.5)
    # hoodie pocket + zip shading
    pen.line(hx0 + 2 * ex - 10, hy0 - 22, hx0 + 16, hy0 - 22, lw=2.2)
    # front limbs
    stroke_limb(hip, rk, rf)
    pen.poly([(rf[0] - 2, rf[1]), (rf[0] + 16, rf[1])], lw=lw + 1, closed=False, wob=0.3)
    stroke_limb(shoulder, rel, rh)
    pen.ellipse(rh[0], rh[1], 6, 6, fill=skin, lw=3)
    pen.ellipse(lh[0], lh[1], 6, 6, fill=skin, lw=3)

    # head
    hr = 46
    ht = R(P['head'])
    hc = (neck[0] + math.sin(lean + ht) * (hr - 10), neck[1] - math.cos(lean + ht) * (hr - 10))
    pen.ellipse(hc[0], hc[1], hr, hr * 1.04, fill=skin, lw=lw, wob=0.7)
    if kind == 'zombie':
        for dx in (-7, 15):
            pen.ellipse(hc[0] + 8 + dx, hc[1] + 2, 6, 6, fill=(0.95, 0.95, 0.85, 1), lw=2.5)
        pen.poly([(hc[0] + 4, hc[1] + 24), (hc[0] + 12, hc[1] + 20), (hc[0] + 22, hc[1] + 25)], lw=2.6, closed=False)
        pen.line(hc[0] - 22, hc[1] - 18, hc[0] - 8, hc[1] - 10, lw=2, ink=(0.4, 0.1, 0.1, 0.8))
        c.restore()
        return hc
    if kind == 'civ':
        c.set_source_rgba(*INK, 1)
        for dx in (-7, 15):
            c.arc(hc[0] + 8 + dx, hc[1] + 2, 4.5, 0, 2 * math.pi); c.fill()
        pen.ellipse(hc[0] + 14, hc[1] + 20, 4, 5, fill=INK + (1,), lw=1)
        c.restore()
        return hc
    # face
    ex0 = hc[0] + 8 + look * 6
    ey0 = hc[1] + 2
    blink = ((t + blink_seed) % 3.7) < 0.12
    sep = 22
    for dx in (-sep / 2 + 4, sep / 2 + 6):
        if blink:
            pen.line(ex0 + dx - 4, ey0, ex0 + dx + 4, ey0, lw=3)
        else:
            r_e = 5.2 if expr != 'fear' else 4.2
            c.set_source_rgba(*INK, 1)
            c.arc(ex0 + dx, ey0, r_e, 0, 2 * math.pi)
            c.fill()
            if expr == 'fear':
                c.set_source_rgba(1, 1, 1, 1)
                c.arc(ex0 + dx + 1.5, ey0 - 1.5, 1.4, 0, 2 * math.pi)
                c.fill()
    # brows + mouth by expression
    bx = ex0
    if expr == 'fear':
        pen.line(bx - 10, ey0 - 14, bx - 1, ey0 - 18, lw=2.6)
        pen.line(bx + 13, ey0 - 18, bx + 22, ey0 - 14, lw=2.6)
        pen.ellipse(bx + 8, ey0 + 20, 5, 6.5, fill=INK + (1,) if len(INK) == 3 else INK, lw=1.5)
    elif expr == 'worry':
        pen.line(bx - 10, ey0 - 13, bx - 1, ey0 - 16, lw=2.4)
        pen.line(bx + 13, ey0 - 16, bx + 22, ey0 - 13, lw=2.4)
        pen.poly([(bx + 1, ey0 + 21), (bx + 8, ey0 + 18), (bx + 15, ey0 + 21)], lw=2.6, closed=False, wob=0.3)
    elif expr == 'tired':
        pen.line(bx - 10, ey0 - 11, bx - 1, ey0 - 11, lw=2.4)
        pen.line(bx + 13, ey0 - 11, bx + 22, ey0 - 11, lw=2.4)
        pen.line(bx + 2, ey0 + 20, bx + 14, ey0 + 20, lw=2.6)
    elif expr == 'relief':
        pen.poly([(bx + 1, ey0 + 17), (bx + 8, ey0 + 22), (bx + 15, ey0 + 17)], lw=2.6, closed=False, wob=0.3)
    else:  # calm
        pen.line(bx + 2, ey0 + 19, bx + 13, ey0 + 18, lw=2.6)

    # mustard knitted beanie (sits above the eyes)
    bx0, by0 = hc[0], hc[1]
    cap = []
    for i in range(0, 181, 12):
        a = math.radians(180 + i)
        cap.append((bx0 + math.cos(a) * (hr + 3), by0 - 14 + math.sin(a) * (hr + 10)))
    pen.poly(cap, fill=MUSTARD, lw=lw, wob=0.8)
    # rib lines
    for k in range(-4, 5):
        xx = bx0 + k * 9
        pen.line(xx, by0 - 22, xx + k * 1.5, by0 - 14 - math.sqrt(max(0, (hr + 8) ** 2 - (k * 9) ** 2)) * 0.95,
                 lw=1.5, ink=(MUSTARD_D[0] * 0.7, MUSTARD_D[1] * 0.7, MUSTARD_D[2] * 0.7, 1))
    # folded band
    pen.poly([(bx0 - hr - 5, by0 - 26), (bx0 + hr + 5, by0 - 26), (bx0 + hr + 4, by0 - 10), (bx0 - hr - 4, by0 - 10)],
             fill=MUSTARD_D, lw=lw - 0.5, wob=0.6)
    for k in range(-5, 6):
        pen.line(bx0 + k * 8.5, by0 - 24, bx0 + k * 8.5, by0 - 12, lw=1.3,
                 ink=(0.55, 0.62, 0.75, 1))
    # grey pompom
    pen.ellipse(bx0, by0 - hr - 22, 13, 12, fill=hexc('#b9bcc2'), lw=3.5)
    c.restore()
    return hc


ZOMBIE = dict(lean=10, head=24, la=(-95, 15), ra=(-85, 10), ll=(-8, 6), rl=(10, 4))


def zombie_walk(t, speed=0.6):
    s = math.sin(t * speed * 2 * math.pi)
    c = math.cos(t * speed * 2 * math.pi)
    return dict(lean=12, head=22 + 6 * s, la=(-95 + 6 * s, 15), ra=(-85 - 6 * s, 10),
                ll=(14 * s, max(0, -16 * c)), rl=(-14 * s, max(0, 16 * c)), bob=abs(s) * 3)


def run_pose(t, speed=2.6):
    s = math.sin(t * speed * 2 * math.pi)
    c = math.cos(t * speed * 2 * math.pi)
    return dict(lean=16, head=4, la=(-55 * s, -60), ra=(55 * s, -60),
                ll=(45 * s, max(0, -60 * c)), rl=(-45 * s, max(0, 60 * c)), bob=abs(s) * 10)
