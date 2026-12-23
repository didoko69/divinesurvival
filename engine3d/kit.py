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
    'street': {'wide': ((-7.2, -8, 1.3), (-3, 20, 2.5), 24)},
}
