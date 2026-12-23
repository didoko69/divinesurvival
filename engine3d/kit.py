"""Divine survival 3D toon kit: characters with poses, sets, camera presets.
Used by engine3d/render3d.py. Blender (bpy) + Cycles CPU + Freestyle outlines."""
import bpy, math, random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import lib3d as L
from mathutils import Vector

def tm(name, color, emit=None, estr=1.0):
    return L.mat(name, color, rough=0.95, emit=emit, estr=estr)

def setup(w=1280, h=720, samples=8, line=2.2):
    s = L.reset()
    s.render.resolution_x, s.render.resolution_y = w, h
    s.cycles.samples = samples
    s.cycles.max_bounces = 3
    s.view_settings.exposure = -0.45
    try:
        s.view_settings.look = 'Medium High Contrast'
    except Exception:
        pass
    s.render.use_freestyle = True
    s.render.line_thickness_mode = 'ABSOLUTE'
    s.render.line_thickness = line
    vl = s.view_layers[0]
    vl.use_freestyle = True
    fs = vl.freestyle_settings
    ls = fs.linesets[0] if fs.linesets else fs.linesets.new('L')
    if ls.linestyle is None:
        ls.linestyle = bpy.data.linestyles.new('LS')
    ls.select_by_visibility = True
    ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
    ls.linestyle.color = (0.08, 0.07, 0.08)
    ls.linestyle.thickness = line
    fs.crease_angle = math.radians(135)
    return s

def seg(a, b, r, m, parent=None, verts=12):
    a, b = Vector(a), Vector(b)
    d = b - a
    L_ = d.length
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=L_, location=(a + b) / 2)
    o = bpy.context.active_object
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    if parent:
        o.parent = parent
    # round joints
    for p in (a, b):
        L.sphere(r, p, m, parent=parent)
    return o

# ---------------------------------------------------------------- characters
POSES = {
    #        L shoulder(fwd,side,down)   R shoulder        elbow bend  legs
    'stand':   dict(la=(0.0, 0.25, -1), ra=(0.0, 0.25, -1), bend=0.15, step=0.0, crouch=0.0),
    'walk':    dict(la=(0.5, 0.2, -1), ra=(-0.5, 0.2, -1), bend=0.3, step=0.35, crouch=0.0),
    'run':     dict(la=(1.0, 0.2, -0.6), ra=(-0.9, 0.2, -0.8), bend=0.9, step=0.6, crouch=0.1),
    'point':   dict(la=(0.0, 0.25, -1), ra=(1.0, 0.1, 0.15), bend=0.0, step=0.0, crouch=0.0),
    'hold':    dict(la=(0.8, 0.1, -0.5), ra=(0.8, 0.1, -0.5), bend=0.8, step=0.0, crouch=0.0),
    'scared':  dict(la=(0.5, 0.5, 0.4), ra=(0.5, 0.5, 0.4), bend=1.2, step=0.1, crouch=0.15),
    'crouch':  dict(la=(0.7, 0.2, -0.6), ra=(0.7, 0.2, -0.6), bend=0.8, step=0.1, crouch=0.45),
    'zombie':  dict(la=(1.0, 0.1, 0.05), ra=(1.0, 0.15, -0.05), bend=0.1, step=0.15, crouch=0.05),
    'shh':     dict(la=(0.0, 0.25, -1), ra=(0.4, 0.0, 0.6), bend=2.0, step=0.0, crouch=0.0),
    'wave':    dict(la=(0.0, 0.25, -1), ra=(0.0, 0.6, 1.0), bend=0.4, step=0.0, crouch=0.0),
}

def _norm(v):
    v = Vector(v); return v / max(v.length, 1e-6)

def person(loc, rotz=0.0, kind='you', pose='stand', expr='calm', s=1.0, seed=0, look=0.0):
    """kind: you | walt | zombie | woman | kid | man. rotz: facing angle (0 = facing -Y, toward a camera at -Y)."""
    random.seed(seed if kind == 'zombie' else {'you': 1, 'walt': 2, 'woman': 3, 'kid': 4, 'man': 5}.get(kind, 6))
    P = POSES[pose]
    zombie = kind == 'zombie'
    kid = kind == 'kid'
    s = s * (0.72 if kid else 1.0)
    skin = (0.62, 0.74, 0.78) if zombie else random.choice([(0.98, 0.82, 0.68), (0.78, 0.56, 0.4), (0.55, 0.36, 0.24), (0.95, 0.76, 0.6)]) if kind not in ('you',) else (0.97, 0.84, 0.72)
    if zombie:
        top = random.choice([(0.35, 0.38, 0.5), (0.5, 0.3, 0.3), (0.4, 0.45, 0.35), (0.55, 0.5, 0.42), (0.3, 0.3, 0.33)])
        pants = random.choice([(0.25, 0.27, 0.35), (0.3, 0.25, 0.2)])
    else:
        top = {'you': (0.42, 0.44, 0.48), 'walt': (0.12, 0.17, 0.35), 'woman': (0.55, 0.25, 0.3), 'kid': (0.95, 0.75, 0.2), 'man': (0.3, 0.45, 0.3)}.get(kind, (0.4, 0.4, 0.4))
        pants = (0.2, 0.3, 0.55) if kind != 'walt' else (0.12, 0.15, 0.3)
    root = L.empty(kind, loc, rotz)
    mS, mT, mP = tm('sk%s' % str(skin), skin), tm('tp%s' % str(top), top), tm('pa%s' % str(pants), pants)
    shoe = tm('shoe', (0.12, 0.1, 0.1))
    cr = P['crouch']
    hip_z = (0.95 - 0.3 * cr) * s
    # legs
    for sd in (-1, 1):
        hip = Vector((sd * 0.13 * s, 0, hip_z))
        st = P['step'] * sd
        knee = Vector((sd * 0.14 * s, (-0.12 * cr - st * 0.25) * s, hip_z * 0.5 + 0.05 * s))
        foot = Vector((sd * 0.15 * s, (st * 0.35 - 0.05 * cr) * s, 0.08 * s))
        seg(hip, knee, 0.1 * s, mP, root, 10); seg(knee, foot, 0.095 * s, mP, root, 10)
        L.box((0.2 * s, 0.32 * s, 0.14 * s), (foot.x, foot.y - 0.07 * s, 0.07 * s), shoe, root)
    # torso
    lean = 0.15 * cr + (0.12 if zombie else 0)
    chest = Vector((0, -lean * s, hip_z + 0.62 * s))
    seg((0, 0, hip_z), chest, 0.27 * s, mT, root, 16)
    # arms
    for sd, key in ((-1, 'la'), (1, 'ra')):
        sh = chest + Vector((sd * 0.3 * s, 0, 0.02 * s))
        fwd, side, down = P[key]
        d = _norm((sd * side, -fwd, down))
        elbow = sh + d * 0.36 * s
        bend = P['bend']
        d2 = _norm(d + Vector((0, -bend * 0.8, bend * 0.6)))
        hand = elbow + d2 * 0.34 * s
        seg(sh, elbow, 0.085 * s, mT, root, 10); seg(elbow, hand, 0.08 * s, mT, root, 10)
        L.sphere(0.1 * s, hand, mS, parent=root)
    # head
    hc = chest + Vector((0, -0.03 * s, 0.55 * s))
    L.sphere(0.42 * s, hc, mS, parent=root)
    eyeW, pup = tm('eyew', (1, 1, 1)), tm('pup', (0.05, 0.05, 0.06))
    ey = hc.y - 0.37 * s
    for sd in (-1, 1):
        ex = sd * 0.15 * s + look * 0.05 * s
        L.sphere(0.1 * s, (sd * 0.15 * s, ey, hc.z + 0.04 * s), eyeW, parent=root, scale=(1, 0.6, 1.15))
        L.sphere(0.045 * s, (ex, ey - 0.06 * s, hc.z + 0.03 * s), pup if not zombie else tm('zpup', (0.6, 0.15, 0.1)), parent=root)
        # brows
        tilt = {'fear': 0.35, 'det': -0.3, 'sad': 0.4, 'calm': 0.0, 'angry': -0.45}.get(expr, 0) * sd
        b = L.box((0.14 * s, 0.03 * s, 0.035 * s), (sd * 0.15 * s, ey - 0.02 * s, hc.z + 0.19 * s), tm('brow', (0.1, 0.08, 0.08)), root, rot=(0, -tilt, 0))
    # mouth
    mw = {'fear': 0.11, 'scream': 0.16}.get(expr, 0.07)
    L.box((mw * s, 0.03 * s, (0.06 if expr in ('fear', 'scream') else 0.025) * s), (0, ey + 0.02 * s, hc.z - 0.17 * s), tm('mouth', (0.35, 0.08, 0.08)), root)
    # outfits
    if kind == 'you':
        bea = tm('beanie', (0.12, 0.16, 0.32))
        L.sphere(0.44 * s, hc + Vector((0, 0.03 * s, 0.2 * s)), bea, parent=root, scale=(1, 1, 0.68))
        L.cyl(0.445 * s, 0.12 * s, (0, 0.03 * s, hc.z + 0.16 * s), tm('beanieband', (0.22, 0.28, 0.5)), parent=root, verts=20)
        L.sphere(0.1 * s, hc + Vector((0, 0.05 * s, 0.52 * s)), tm('pom', (0.7, 0.7, 0.72)), parent=root)
        red = tm('scarf', (0.82, 0.1, 0.1))
        L.cyl(0.3 * s, 0.13 * s, (0, chest.y, chest.z + 0.1 * s), red, parent=root, verts=18)
        L.box((0.13 * s, 0.05 * s, 0.42 * s), (0.12 * s, chest.y - 0.27 * s, chest.z - 0.15 * s), red, root)
        L.box((0.44 * s, 0.22 * s, 0.55 * s), (0, chest.y + 0.3 * s, chest.z - 0.3 * s), tm('pack', (0.28, 0.45, 0.22)), root)
    elif kind == 'walt':
        L.sphere(0.43 * s, hc + Vector((0, 0.02 * s, 0.12 * s)), tm('grey', (0.75, 0.75, 0.75)), parent=root, scale=(1, 1, 0.6))
        L.cyl(0.45 * s, 0.14 * s, (0, 0, hc.z + 0.3 * s), tm('cap', (0.1, 0.13, 0.28)), parent=root, verts=20)
        L.box((0.5 * s, 0.25 * s, 0.04 * s), (0, -0.4 * s, hc.z + 0.24 * s), tm('cap', (0.1, 0.13, 0.28)), root)
        L.box((0.2 * s, 0.04 * s, 0.05 * s), (0, ey + 0.02 * s, hc.z - 0.1 * s), tm('grey', (0.75, 0.75, 0.75)), root)
    elif kind == 'woman':
        hair = (0.82, 0.82, 0.84)  # grey: the older woman (Rosa); bun on top
        L.sphere(0.45 * s, hc + Vector((0, 0.08 * s, 0.1 * s)), tm('hair%s' % str(hair), hair), parent=root, scale=(1, 1, 0.8))
        L.sphere(0.16 * s, hc + Vector((0, 0.2 * s, 0.42 * s)), tm('hair%s' % str(hair), hair), parent=root)
    elif zombie:
        L.sphere(0.43 * s, hc + Vector((0, 0.05 * s, 0.13 * s)), tm('zhair', (0.25, 0.25, 0.28)), parent=root, scale=(1, 1, 0.5))
        frost = tm('frost', (0.85, 0.93, 1.0))
        L.sphere(0.12 * s, hc + Vector((0.2 * s, -0.2 * s, 0.25 * s)), frost, parent=root, scale=(1.4, 0.6, 0.6))
    else:
        hair = (0.1, 0.08, 0.08) if kind == 'man' else (0.45, 0.26, 0.1)
        L.sphere(0.43 * s, hc + Vector((0, 0.05 * s, 0.13 * s)), tm('hair%s' % str(hair), hair), parent=root, scale=(1, 1, 0.55))
    return root

# ---------------------------------------------------------------- lights / sky
def light(mood='day'):
    if mood == 'day':
        L.sun(rot=(math.radians(50), 0, math.radians(35)), energy=4.2)
        L.sky(top=(0.35, 0.6, 0.95), bottom=(0.95, 0.88, 0.8), strength=0.5)
    elif mood == 'snow':
        L.sun(rot=(math.radians(55), 0, math.radians(20)), energy=2.6, color=(0.92, 0.95, 1.0))
        L.sky(top=(0.6, 0.68, 0.8), bottom=(0.88, 0.9, 0.95), strength=0.75)
    elif mood == 'dusk':
        L.sun(rot=(math.radians(78), 0, math.radians(60)), energy=2.5, color=(1, 0.7, 0.45))
        L.sky(top=(0.25, 0.3, 0.55), bottom=(0.95, 0.6, 0.45), strength=0.45)
    elif mood == 'night':
        L.sun(rot=(math.radians(60), 0, math.radians(-30)), energy=0.5, color=(0.6, 0.7, 1.0))
        L.sky(top=(0.03, 0.05, 0.12), bottom=(0.1, 0.13, 0.25), strength=0.35)

def lamp(loc, energy=300, color=(1, 0.85, 0.6), size=1.0):
    l = bpy.data.lights.new('pt', 'POINT'); l.energy = energy; l.color = color; l.shadow_soft_size = size
    o = bpy.data.objects.new('pt', l); o.location = loc; bpy.context.collection.objects.link(o); return o

def area(loc, rot, energy=500, size=4, color=(1, 1, 1)):
    l = bpy.data.lights.new('ar', 'AREA'); l.energy = energy; l.size = size; l.color = color
    o = bpy.data.objects.new('ar', l); o.location = loc; o.rotation_euler = rot; bpy.context.collection.objects.link(o); return o

def camera(loc, target, lens=28):
    return L.camera(loc, target, lens=lens)


# ---------------------------------------------------------------- sets
SETS = {}
def register(name):
    def deco(f):
        SETS[name] = f; return f
    return deco

def snow_ground():
    L.plane((600, 600), (0, 0, 0), tm('snow', (0.93, 0.95, 0.98)))

def pine(loc, h=6):
    L.cyl(0.2, h * 0.3, (loc[0], loc[1], h * 0.15), tm('trunk', (0.35, 0.22, 0.14)))
    for k, (r, z) in enumerate(((1.8, 0.35), (1.4, 0.55), (0.9, 0.75))):
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=r * h / 6, depth=h * 0.35, location=(loc[0], loc[1], h * z))
        o = bpy.context.active_object; o.data.materials.append(tm('pine', (0.2, 0.42, 0.3)))
        bpy.ops.mesh.primitive_cone_add(vertices=10, radius1=r * h / 6 * 0.6, depth=h * 0.12, location=(loc[0], loc[1], h * z + h * 0.12))
        o = bpy.context.active_object; o.data.materials.append(tm('snow', (0.93, 0.95, 0.98)))

def mountains():
    random.seed(9)
    for i in range(14):
        x = -260 + i * 40 + random.uniform(-10, 10)
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=random.uniform(35, 60), depth=random.uniform(40, 80), location=(x, 230 + random.uniform(-20, 20), 15))
        o = bpy.context.active_object; o.data.materials.append(tm('mtn', (0.72, 0.78, 0.88)))

def car_snow(name, loc, rotz, color):
    c = L.car(name, loc, rotz, color)
    L.box((4.2, 1.9, 0.25), (loc[0], loc[1], 1.55), tm('snow', (0.93, 0.95, 0.98)))
    return c

@register('gas_ext')
def gas_ext(mood='snow'):
    light(mood)
    snow_ground(); mountains()
    L.road(400, 9, (0, -14, 0), along='x', lanes=2)
    L.box((400, 9, 0.02), (0, -14, 0.012), tm('roadsnow', (0.8, 0.82, 0.86)))  # snow-dusted road
    conc = tm('conc', (0.72, 0.72, 0.74))
    L.box((30, 18, 0.1), (0, 2, 0.05), conc)
    # canopy
    for x in (-8, 8):
        for y in (-3, 5):
            L.box((0.6, 0.6, 5), (x, y, 2.5), tm('pillar', (0.9, 0.9, 0.88)))
    L.box((20, 11, 0.9), (0, 1, 5.4), tm('canopy', (0.85, 0.15, 0.12)))
    L.box((20.2, 11.2, 0.25), (0, 1, 5.95), tm('snow', (0.93, 0.95, 0.98)))
    L.box((19, 10, 0.05), (0, 1, 4.93), tm('canlight', (1, 0.95, 0.85), emit=(1, 0.95, 0.8), estr=1.2))
    # pumps
    for x in (-5, 0, 5):
        L.box((1.4, 0.8, 0.25), (x, 1, 0.2), conc)
        L.box((0.9, 0.6, 1.8), (x, 1, 1.2), tm('pump', (0.92, 0.92, 0.9)))
        L.box((0.7, 0.05, 0.5), (x, 0.68, 1.6), tm('pscreen', (0.2, 0.6, 0.5), emit=(0.2, 0.8, 0.6), estr=0.6))
        L.box((0.95, 0.65, 0.25), (x, 1, 2.2), tm('canopy', (0.85, 0.15, 0.12)))
    # store
    L.box((22, 10, 5), (0, 16, 2.5), tm('store', (0.95, 0.9, 0.78)))
    L.box((22.4, 10.4, 0.4), (0, 16, 5.2), tm('snow', (0.93, 0.95, 0.98)))
    L.box((14, 0.1, 2.6), (-2, 10.95, 1.7), tm('shopwin', (1, 0.88, 0.55), emit=(1, 0.85, 0.5), estr=1.5))
    L.box((2.2, 0.12, 2.8), (7, 10.95, 1.4), tm('door', (0.3, 0.45, 0.55)))
    L.box((10, 0.3, 1.2), (0, 10.8, 6.0), tm('canopy', (0.85, 0.15, 0.12)))
    L.text('GAS & GO', (0, 10.6, 6.0), (0, -1, 0), 0.9, tm('signtxt', (1, 1, 1), emit=(1, 1, 0.9), estr=2))
    # tall sign
    L.box((0.5, 0.5, 10), (13, -6, 5), tm('pole', (0.25, 0.25, 0.28)))
    L.box((3.5, 0.6, 2.5), (13, -6, 10.5), tm('canopy', (0.85, 0.15, 0.12)))
    L.box((3.0, 0.1, 1.0), (13, -6.32, 10.7), tm('price', (1, 0.95, 0.6), emit=(1, 0.9, 0.4), estr=2))
    for x, y in ((-22, 22), (-26, 8), (24, 24), (28, 4), (-30, -2), (34, 18), (-18, 30), (18, 32)):
        pine((x, y), random.uniform(6, 10))
    for i, (x, y) in enumerate(((-18, -13), (12, -16))):
        car_snow('c%d' % i, (x, y, 0), 0, (0.2, 0.3, 0.6) if i else (0.7, 0.2, 0.15))
    lamp((0, 1, 4.4), 400, (1, 0.92, 0.75), 3)

@register('gas_int')
def gas_int(mood='snow'):
    light('night')
    floor = tm('tile', (0.85, 0.85, 0.82))
    L.box((16, 12, 0.1), (0, 0, -0.05), floor)
    wall = tm('iwall', (0.92, 0.88, 0.75))
    L.box((16, 0.3, 4), (0, 6, 2), wall)
    L.box((0.3, 12, 4), (-8, 0, 2), wall)
    L.box((0.3, 12, 4), (8, 0, 2), wall)
    L.box((16, 12, 0.2), (0, 0, 4.1), tm('ceil', (0.95, 0.95, 0.95)))
    # front window wall (y=-6) with blizzard glow
    L.box((5, 0.3, 4), (-5.5, -6, 2), wall); L.box((5, 0.3, 4), (5.5, -6, 2), wall)
    L.box((6, 0.1, 2.6), (0, -6.1, 1.8), tm('blizzard', (0.85, 0.9, 1.0), emit=(0.8, 0.88, 1.0), estr=1.6))
    # shelves
    cols = [(0.85, 0.2, 0.2), (0.2, 0.5, 0.85), (0.95, 0.75, 0.15), (0.3, 0.7, 0.35), (0.9, 0.5, 0.2)]
    for x in (-4, 0):
        L.box((1.0, 7, 1.9), (x, 1, 0.95), tm('shelf', (0.75, 0.75, 0.78)))
        for z in (0.45, 1.05, 1.65):
            for j in range(10):
                c = cols[(j + int(z * 10) + x) % len(cols)]
                L.box((1.15, 0.55, 0.4), (x, -2.2 + j * 0.65, z), tm('prod%s' % str(c), c))
    # counter + register
    L.box((4, 1.2, 1.1), (5, -2, 0.55), tm('counter', (0.55, 0.35, 0.2)))
    L.box((0.7, 0.5, 0.4), (5, -2, 1.3), tm('reg', (0.15, 0.15, 0.18)))
    # fridges along back wall
    for x in (-6, -4, -2, 0, 2):
        L.box((1.9, 0.8, 2.6), (x, 5.4, 1.3), tm('fridge', (0.8, 0.9, 0.95), emit=(0.75, 0.9, 1.0), estr=0.5))
    for x in (-4, 0, 4):
        L.box((2.5, 0.4, 0.06), (x, 0, 4.0), tm('tube', (1, 1, 0.95), emit=(1, 1, 0.95), estr=6))
    area((0, 0, 3.9), (0, 0, 0), 900, 10, (1, 0.97, 0.9))

@register('street')
def street(mood='day'):
    import toon as T
    light(mood)
    T.street(seed=2)


# ---------------------------------------------------------------- hospital (S2E21)
BEDX = [-9, -6, -3, 0, 3, 6, 9]

def _bed(x, warm=False, cot=False):
    frame_c = tm('bedframe', (0.62, 0.66, 0.7))
    L.box((1.15, 2.4, 0.12), (x, 4.6, 0.35), frame_c)
    L.box((1.0, 2.3, 0.28), (x, 4.6, 0.5), tm('mattress', (0.88, 0.9, 0.93)))
    L.box((1.2, 0.12, 1.3), (x, 5.85, 0.95), frame_c)
    L.box((1.2, 0.12, 0.7), (x, 3.38, 0.7), frame_c)
    for sx in (-0.5, 0.5):
        L.cyl(0.07, 0.3, (x + sx, 5.7, 0.15), tm('wheel', (0.1, 0.1, 0.12)))
        L.cyl(0.07, 0.3, (x + sx, 3.5, 0.15), tm('wheel', (0.1, 0.1, 0.12)))
    L.box((0.7, 0.45, 0.14), (x, 5.45, 0.74), tm('pillow', (0.97, 0.97, 0.98)))
    bl = tm('blanketW', (0.95, 0.5, 0.15)) if warm else tm('blanket', (0.5, 0.62, 0.72))
    L.box((1.02, 1.2, 0.22), (x, 4.05, 0.68), bl)
    if not warm:  # frost on the bed
        L.box((1.05, 1.2, 0.03), (x, 4.05, 0.8), tm('bedfrost', (0.92, 0.97, 1.0)))
        for k in range(4):
            L.cyl(0.02, 0.25, (x - 0.45 + k * 0.3, 3.4, 0.5), tm('bedfrost', (0.92, 0.97, 1.0)))

@register('hosp_ward')
def hosp_ward(mood='night'):
    light('night')
    L.box((30, 14, 0.1), (0, 0, -0.05), tm('wtile', (0.6, 0.68, 0.7)))
    wall = tm('wwall', (0.62, 0.72, 0.74))
    L.box((30, 0.3, 4.2), (0, 6.15, 2.1), wall)
    L.box((0.3, 14, 4.2), (-14, 0, 2.1), wall); L.box((0.3, 14, 4.2), (14, 0, 2.1), wall)
    L.box((30, 14, 0.2), (0, 0, 4.3), tm('wceil', (0.7, 0.76, 0.78)))
    L.box((30, 0.3, 4.2), (0, -6.3, 2.1), wall)
    # frosted windows high on the back wall
    for x in (-10.5, -7.5, -4.5, -1.5, 1.5, 4.5, 7.5, 10.5):
        L.box((1.8, 0.1, 1.3), (x, 5.95, 2.9), tm('wwin', (0.7, 0.82, 1.0), emit=(0.55, 0.7, 1.0), estr=1.1))
        L.box((1.9, 0.14, 0.12), (x, 5.93, 2.25), tm('wfrost', (0.95, 0.98, 1.0)))
    # curtains between beds
    for x in (-10.5, -4.5, 4.5, 10.5):
        L.box((0.06, 0.5, 1.2), (x, 5.6, 2.4), tm('curtain', (0.7, 0.78, 0.86)))
    for i, x in enumerate(BEDX):
        _bed(x, warm=(x == 0))
    # the warm bed: cot with foil tent, baby bundle, lamp
    L.box((0.85, 1.25, 0.12), (0, 4.3, 0.74), tm('cot', (0.92, 0.9, 0.85)))
    for sx in (-0.42, 0.42):
        L.box((0.05, 1.25, 0.3), (sx, 4.3, 0.92), tm('cotside', (0.85, 0.75, 0.55)))
    L.box((0.85, 0.05, 0.3), (0, 3.68, 0.92), tm('cotside', (0.85, 0.75, 0.55)))
    L.box((0.85, 0.05, 0.3), (0, 4.92, 0.92), tm('cotside', (0.85, 0.75, 0.55)))
    L.sphere(0.3, (0, 4.3, 0.98), tm('baby', (0.98, 0.78, 0.68)), scale=(1, 1.35, 0.8))
    L.sphere(0.28, (0, 4.45, 1.0), tm('babyblanket', (1.0, 0.9, 0.5)), scale=(1.1, 1.5, 0.9))
    foil = L.mat('foil', (0.85, 0.85, 0.9), rough=0.25, metal=0.9)
    L.box((1.0, 1.4, 0.04), (0, 4.3, 1.55), foil, rot=(0.0, 0.0, 0.0))
    for sx in (-0.5, 0.5):
        L.box((0.04, 1.4, 0.65), (sx, 4.3, 1.25), foil)
    L.cyl(0.03, 2.2, (0.7, 5.7, 1.6), tm('lamparm', (0.2, 0.2, 0.22)))
    L.box((0.9, 0.04, 0.04), (0.35, 5.6, 2.7), tm('lamparm', (0.2, 0.2, 0.22)), rot=(0, 0, 0.3))
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.4, radius2=0.1, depth=0.35, location=(0, 4.9, 2.75))
    o = bpy.context.active_object; o.data.materials.append(tm('shade', (0.9, 0.7, 0.2))); o.rotation_euler = (0.4, 0, 0)
    L.sphere(0.13, (0, 4.75, 2.6), tm('lampbulb', (1, 0.8, 0.4), emit=(1, 0.65, 0.2), estr=14))
    lamp((0, 4.3, 2.4), 260, (1, 0.62, 0.28), 0.6)
    # IV stands + monitors
    for x in (-7.5, -1.5, 4.5):
        L.cyl(0.03, 2.1, (x, 4.2, 1.05), tm('iv', (0.7, 0.7, 0.75)))
        L.box((0.18, 0.04, 0.3), (x, 4.2, 2.0), tm('ivbag', (0.85, 0.92, 0.95)))
    # door + thermometer on left wall
    L.box((0.12, 1.8, 2.8), (-13.8, -1.5, 1.4), tm('wdoor', (0.35, 0.45, 0.55)))
    L.box((0.08, 0.2, 0.9), (-13.8, 1.5, 1.8), tm('thermo', (0.95, 0.95, 0.95)))
    L.box((0.1, 0.1, 0.5), (-13.75, 1.5, 1.6), tm('thermored', (0.85, 0.1, 0.1), emit=(1, 0.1, 0.1), estr=2))
    L.box((0.1, 0.6, 0.25), (-13.7, -1.5, 3.3), tm('exitsign', (0.1, 0.9, 0.3), emit=(0.1, 1, 0.3), estr=3))
    # linen shelf on the right wall
    L.box((0.8, 3.5, 0.1), (13.4, -0.5, 1.2), tm('shelfw', (0.5, 0.4, 0.3)))
    L.box((0.8, 3.5, 0.1), (13.4, -0.5, 2.0), tm('shelfw', (0.5, 0.4, 0.3)))
    for k in range(6):
        L.box((0.7, 0.5, 0.3), (13.35, -2 + k * 0.55, 1.4), tm('towel%d' % (k % 3), [(0.85, 0.85, 0.9), (0.6, 0.75, 0.9), (0.9, 0.8, 0.6)][k % 3]))
        L.box((0.7, 0.5, 0.3), (13.35, -2 + k * 0.55, 2.2), tm('towel%d' % ((k + 1) % 3), [(0.85, 0.85, 0.9), (0.6, 0.75, 0.9), (0.9, 0.8, 0.6)][(k + 1) % 3]))
    L.box((0.4, 0.4, 0.1), (13.3, -0.5, 1.3), tm('hotplate', (0.2, 0.2, 0.22)))
    # ceiling tubes (dead) + dim ambient
    for x in (-8, -2, 4, 10):
        L.box((2.2, 0.3, 0.06), (x, 1.0, 4.15), tm('tubeoff', (0.8, 0.85, 0.9)))
    area((0, 0, 4.1), (0, 0, 0), 520, 22, (0.5, 0.68, 1.0))

@register('hosp_corr')
def hosp_corr(mood='night'):
    light('night')
    L.box((5, 40, 0.1), (0, -4, -0.05), tm('ctile', (0.55, 0.62, 0.65)))
    wall = tm('cwall', (0.6, 0.7, 0.72))
    L.box((0.3, 40, 3.4), (-2.6, -4, 1.7), wall); L.box((0.3, 40, 3.4), (2.6, -4, 1.7), wall)
    L.box((5.5, 40, 0.2), (0, -4, 3.5), tm('cceil', (0.7, 0.76, 0.78)))
    L.box((5.5, 0.3, 3.4), (0, 10, 1.7), wall)
    L.box((5.5, 0.3, 3.4), (0, -24, 1.7), wall)
    for y in (-18, -12, -5, 2):
        for sx in (-1, 1):
            L.box((0.1, 1.3, 2.4), (sx * 2.42, y, 1.2), tm('cdoor', (0.3, 0.42, 0.55)))
            L.box((0.1, 0.5, 0.5), (sx * 2.4, y, 1.9), tm('cwin', (0.7, 0.85, 1.0), emit=(0.5, 0.7, 1.0), estr=0.8))
    for y in (-16, -8, 0, 6):
        L.box((0.3, 1.8, 0.05), (0, y, 3.38), tm('ctube', (0.8, 0.85, 0.9)))
    # frost on the floor + walls
    L.box((4.6, 36, 0.02), (0, -4, 0.015), tm('cfrost', (0.85, 0.92, 0.97)))
    # stairwell door at the far end (y=9.8)
    L.box((2.2, 0.2, 2.8), (0, 9.8, 1.4), tm('steel', (0.45, 0.5, 0.55)))
    L.box((0.7, 0.05, 0.6), (0, 9.68, 2.0), tm('swin', (0.7, 0.85, 1.0), emit=(0.5, 0.7, 1.0), estr=1.0))
    L.box((0.9, 0.1, 0.3), (0, 9.7, 3.15), tm('exitsign', (0.1, 0.9, 0.3), emit=(0.1, 1, 0.3), estr=1.5))
    # valve wheel on the left wall (sluice room feed) y=-8
    L.cyl(0.05, 2.0, (-2.3, -8, 1.0), tm('pipe', (0.55, 0.45, 0.35)), rot=(0, 0, 0))
    L.cyl(0.35, 0.06, (-2.35, -8, 1.4), tm('valve', (0.85, 0.12, 0.1)), rot=(0, math.pi / 2, 0))
    L.box((0.1, 0.9, 0.3), (-2.4, -8, 2.3), tm('label', (0.95, 0.9, 0.3)))
    area((0, 0, 3.3), (0, 0, 0), 700, 14, (0.5, 0.68, 1.0))

def _hospital(mood, lit=False, helo=False):
    light(mood)
    snow_ground(); mountains()
    L.road(400, 9, (0, -8, 0), along='x', lanes=2)
    L.box((400, 9, 0.02), (0, -8, 0.012), tm('roadsnow', (0.8, 0.82, 0.86)))
    L.box((60, 16, 18), (0, 22, 9), tm('hosp', (0.85, 0.82, 0.76)))
    L.box((60.4, 16.4, 0.7), (0, 22, 18.3), tm('snow', (0.93, 0.95, 0.98)))
    L.box((60.4, 0.5, 1.2), (0, 14.1, 17.5), tm('hosp2', (0.7, 0.72, 0.78)))
    for z in (2.6, 6.6, 10.6, 14.6):
        for x in range(-26, 27, 4):
            on = lit and z == 14.6 and x == -2
            L.box((2.0, 0.1, 1.8), (x, 13.95, z), tm('hwinon', (1, 0.8, 0.45), emit=(1, 0.65, 0.25), estr=4) if on else tm('hwin', (0.25, 0.32, 0.4)))
    L.box((8, 4, 4.5), (0, 11.5, 2.25), tm('entry', (0.85, 0.15, 0.12)))
    L.box((8.4, 4.4, 0.4), (0, 11.5, 4.7), tm('snow', (0.93, 0.95, 0.98)))
    L.box((3, 0.1, 3), (0, 9.45, 1.5), tm('hwin', (0.25, 0.32, 0.4)))
    L.box((0.8, 0.12, 2.2), (0, 9.4, 6.0), tm('red', (0.85, 0.12, 0.1)))
    L.box((2.2, 0.12, 0.8), (0, 9.4, 6.0), tm('red', (0.85, 0.12, 0.1)))
    # helipad on the roof
    L.cyl(5.5, 0.25, (14, 22, 18.8), tm('pad', (0.5, 0.55, 0.6)))
    L.box((0.7, 3.8, 0.1), (12.4, 22, 19.0), tm('padH', (1, 0.9, 0.2))); L.box((0.7, 3.8, 0.1), (15.6, 22, 19.0), tm('padH', (1, 0.9, 0.2)))
    L.box((3.2, 0.7, 0.1), (14, 22, 19.0), tm('padH', (1, 0.9, 0.2)))
    # ambulance bay
    L.box((20, 14, 0.1), (-22, 0, 0.05), tm('conc', (0.72, 0.72, 0.74)))
    L.ambulance('amb', (-20, 2, 0), math.radians(90), True, False)
    L.box((12, 0.5, 4), (-22, -5, 2), tm('bay', (0.6, 0.62, 0.66)))
    for x, y in ((-30, 18), (-34, 6), (34, 10), (38, 26), (-38, 30), (30, -2), (44, 16)):
        pine((x, y), random.uniform(6, 10))
    if helo:
        hx, hy, hz = 12, 5, 26
        red = tm('helored', (0.85, 0.12, 0.1)); wht = tm('helowht', (0.92, 0.92, 0.9)); dk = tm('helodark', (0.1, 0.1, 0.12))
        L.sphere(2.0, (hx, hy, hz), wht, scale=(1.0, 1.7, 1.0))
        L.box((0.5, 4.5, 0.5), (hx, hy + 4.5, hz + 0.3), wht)
        L.box((0.12, 1.2, 1.2), (hx, hy + 6.7, hz + 0.9), red)
        L.cyl(0.18, 0.8, (hx, hy, hz + 1.9), dk)
        L.box((9, 0.25, 0.04), (hx, hy, hz + 2.35), dk, rot=(0, 0, 0.5))
        L.box((9, 0.25, 0.04), (hx, hy, hz + 2.35), dk, rot=(0, 0, 0.5 + math.pi / 2))
        L.box((1.6, 1.2, 0.9), (hx, hy - 1.3, hz + 0.1), tm('helowin', (0.45, 0.7, 0.9), emit=(0.3, 0.5, 0.7), estr=0.5))
        for sx in (-1, 1):
            L.box((0.1, 3.0, 0.1), (hx + sx * 1.3, hy, hz - 1.6), dk)
            L.box((0.1, 0.1, 1.2), (hx + sx * 1.3, hy + 0.6, hz - 1.0), dk)
            L.box((0.1, 0.1, 1.2), (hx + sx * 1.3, hy - 0.8, hz - 1.0), dk)

@register('hosp_ext')
def hosp_ext(mood='snow'):
    _hospital(mood)

@register('hosp_lit')
def hosp_lit(mood='night'):
    _hospital(mood, lit=True)

@register('hosp_helo')
def hosp_helo(mood='snow'):
    _hospital(mood, helo=True)


CAMS = {
    'gas_ext': {
        'wide': ((-26, -34, 9), (2, 6, 2), 26), 'road': ((-40, -16, 1.6), (0, 2, 3), 30), 'pumps': ((-9, -8, 2.2), (2, 4, 1.6), 30),
        'aerial': ((0, -30, 32), (0, 6, 0), 30), 'door': ((10, 2, 1.7), (6, 12, 1.6), 30), 'sign': ((6, -16, 2), (13, -6, 9), 30),
        'low': ((-3, -6, 0.5), (0, 8, 2.5), 22),
    },
    'gas_int': {
        'wide': ((-7, -5.2, 3.2), (3, 3, 0.8), 22), 'counter': ((2, -5, 1.7), (5, -1, 1.3), 28), 'window': ((2, 3, 1.6), (0, -6, 1.6), 26),
        'aisle': ((-2, -5, 1.4), (-2, 5, 1.2), 26), 'fridge': ((-1, 1, 1.6), (-2, 6, 1.4), 26), 'low': ((3, -4, 0.4), (3, 3, 1.4), 22),
    },
    'hosp_ward': {
        'wide': ((0, -5.4, 3.0), (0, 5, 1.3), 19), 'bed4': ((-2.4, -0.5, 2.0), (0.4, 4.5, 1.2), 30),
        'row': ((-11.5, -4, 1.9), (3, 5, 1.2), 22), 'low': ((0, -1.5, 0.5), (0, 5, 1.5), 24),
        'door': ((6, -1, 1.8), (-13.8, 0, 1.6), 24), 'shelf': ((6, -1.5, 1.7), (13.4, -0.5, 1.5), 26),
        'right': ((10.5, -4, 1.9), (-3, 5, 1.2), 22), 'top': ((0, -4, 4.0), (0, 5, 0.8), 24),
    },
    'hosp_corr': {
        'down': ((0, -20, 1.7), (0, 8, 1.5), 24), 'door': ((0, 3, 1.7), (0, 9.8, 1.5), 30),
        'back': ((0, 7, 1.7), (0, -18, 1.4), 24), 'valve': ((0.8, -5.5, 1.7), (-2.4, -8, 1.3), 30),
    },
    'hosp_ext': {
        'wide': ((-42, -40, 14), (2, 16, 8), 26), 'front': ((0, -14, 3), (0, 20, 8), 28), 'bay': ((-8, -6, 1.8), (-17, 4, 1.5), 30),
        'aerial': ((0, -32, 60), (0, 16, 8), 30), 'roofclose': ((7, 13, 21.5), (13.6, 21.8, 19.9), 32), 'roof': ((2, 8, 23), (14, 22, 20.5), 30), 'road': ((-40, -12, 1.8), (0, 14, 6), 30),
    },
    'hosp_lit': {'wide': ((-42, -40, 14), (2, 16, 8), 26), 'win': ((-12, -6, 13), (-2, 14, 14.6), 30), 'front': ((0, -14, 3), (0, 20, 8), 28)},
    'hosp_helo': {'helo': ((-6, -8, 22), (12, 8, 26), 28), 'roof': ((2, 8, 23), (14, 22, 20.5), 30), 'lift': ((-10, -30, 34), (8, 16, 22), 28), 'up': ((10, 14, 21), (12, 5, 26), 26)},
    'street': {'wide': ((-7.2, -8, 1.3), (-3, 20, 2.5), 24)},
}
