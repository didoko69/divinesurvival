"""Toon 3D city kit for Divine survival (Blender bpy, Cycles CPU + Freestyle outlines).
Look target: bright cel-shaded low-poly city, thick dark outlines, varied camera angles
(low street angle, over-shoulder, aerial crowd). Backgrounds/crowds are 3D; the hero can be
3D (toon_person) or a 2D overlay."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import lib3d as L
from mathutils import Vector

PAL_BLD = [(0.98, 0.85, 0.45), (0.95, 0.6, 0.35), (0.95, 0.65, 0.75), (0.7, 0.85, 0.95),
           (0.85, 0.9, 0.7), (0.98, 0.95, 0.85), (0.75, 0.75, 0.8)]
SHIRTS = [(0.2, 0.35, 0.7), (0.8, 0.2, 0.2), (0.95, 0.75, 0.2), (0.3, 0.6, 0.3), (0.6, 0.3, 0.7),
          (0.9, 0.9, 0.9), (0.95, 0.5, 0.2), (0.35, 0.35, 0.4)]

def setup(w=1280, h=720, samples=12, line=2.4):
    s = L.reset()
    s.render.resolution_x, s.render.resolution_y = w, h
    s.cycles.samples = samples
    s.view_settings.exposure = 0.0
    s.render.use_freestyle = True
    s.render.line_thickness_mode = 'ABSOLUTE'
    s.render.line_thickness = line
    vl = s.view_layers[0]
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new('L')
    ls.select_by_visibility = True
    ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new('LS')
    ls.linestyle.color = (0.1, 0.09, 0.1)
    ls.linestyle.thickness = line
    fs.crease_angle = math.radians(140)
    return s

def tmat(name, color):
    return L.mat(name, color, rough=0.9)

def street(length=160, road_w=9, walk_w=5, bike_w=1.6, seed=1, blocks=True):
    random.seed(seed)
    L.ground((0.82, 0.82, 0.8))
    L.road(length, road_w, (0, 0, 0), along='y', lanes=2)
    side = tmat('walk', (0.9, 0.9, 0.88)); bike = tmat('bike', (0.35, 0.85, 0.6)); kerb = tmat('kerb', (0.7, 0.7, 0.7))
    for sg in (-1, 1):
        x0 = sg * (road_w / 2)
        L.box((bike_w, length, 0.05), (x0 + sg * bike_w / 2, 0, 0.025), bike)
        L.box((walk_w, length, 0.18), (x0 + sg * (bike_w + walk_w / 2), 0, 0.09), side)
        L.box((0.2, length, 0.2), (x0 + sg * bike_w, 0, 0.1), kerb)
        # lamp posts
        for y in range(-length // 2, length // 2, 18):
            px = x0 + sg * (bike_w + 0.6)
            L.cyl(0.08, 6, (px, y, 3.1), tmat('pole', (0.15, 0.15, 0.17)))
            L.box((1.2, 0.15, 0.15), (px - sg * 0.5, y, 6.1), tmat('pole', (0.15, 0.15, 0.17)))
        # trees/hedges
        for y in range(-length // 2 + 9, length // 2, 18):
            L.sphere(1.3, (x0 + sg * (bike_w + 1.0), y, 2.6), tmat('leaf', (0.3, 0.7, 0.25)), scale=(1, 1, 0.9))
            L.cyl(0.15, 1.8, (x0 + sg * (bike_w + 1.0), y, 0.9), tmat('trunk', (0.4, 0.25, 0.15)))
        if blocks:
            y = -length / 2
            while y < length / 2:
                bw = random.uniform(8, 16); bh = random.uniform(9, 26)
                bx = x0 + sg * (bike_w + walk_w + 6)
                L.building((bx, y + bw / 2, 0), (bw - 0.4, 12, bh), random.choice(PAL_BLD), rotz=-math.pi / 2 if sg > 0 else math.pi / 2)
                y += bw
    for i in range(10):
        sg = random.choice((-1, 1))
        L.car('car%d' % i, (sg * road_w / 4, random.uniform(-length / 2, length / 2), 0),
              math.pi / 2 if sg > 0 else -math.pi / 2, random.choice(SHIRTS))

def person(loc, rotz=0, shirt=(0.4, 0.4, 0.45), skin=(0.98, 0.82, 0.68), pants=(0.2, 0.3, 0.55),
           zombie=False, hair=(0.08, 0.08, 0.1), s=1.0, arms_out=False):
    if zombie:
        skin = (0.55, 0.75, 0.5)
    root = L.empty('p', loc, rotz)
    m_skin = tmat('skin%s' % str(skin), skin); m_sh = tmat('sh%s' % str(shirt), shirt); m_p = tmat('pa%s' % str(pants), pants)
    for dx in (-0.12, 0.12):
        L.cyl(0.09 * s, 0.8 * s, (dx * s, 0, 0.4 * s), m_p, parent=root, verts=10)
    L.cyl(0.24 * s, 0.75 * s, (0, 0, 1.15 * s), m_sh, parent=root, verts=14)
    for dx in (-0.3, 0.3):
        if arms_out:
            L.cyl(0.07 * s, 0.6 * s, (dx * s, -0.3 * s, 1.35 * s), m_sh, rot=(math.radians(90), 0, 0), parent=root, verts=8)
        else:
            L.cyl(0.07 * s, 0.65 * s, (dx * s, 0, 1.15 * s), m_sh, parent=root, verts=8)
    L.sphere(0.32 * s, (0, 0, 1.85 * s), m_skin, parent=root)
    if not zombie:
        L.sphere(0.33 * s, (0, 0.05 * s, 1.97 * s), tmat('hair%s' % str(hair), hair), parent=root, scale=(1, 1, 0.55))
    eye = tmat('eyew', (1, 1, 1)); pup = tmat('pup', (0.05, 0.05, 0.05))
    for dx in (-0.11, 0.11):
        L.sphere(0.075 * s, (dx * s, -0.28 * s, 1.88 * s), eye, parent=root)
        L.sphere(0.035 * s, (dx * s, -0.345 * s, 1.88 * s), pup, parent=root)
    return root

def crowd(cx, cy, nx, ny, gap=1.1, seed=3, rotz=0.0):
    random.seed(seed)
    # instancing: one template per shirt colour, linked duplicates for speed
    for i in range(nx):
        for j in range(ny):
            x = cx + (i - nx / 2) * gap + random.uniform(-0.3, 0.3)
            y = cy + (j - ny / 2) * gap + random.uniform(-0.3, 0.3)
            person((x, y, 0), rotz + random.uniform(-0.3, 0.3), shirt=random.choice(SHIRTS), zombie=True,
                   arms_out=random.random() < 0.5)
