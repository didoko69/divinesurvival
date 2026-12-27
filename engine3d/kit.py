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

def _person_raw(loc, rotz=0.0, kind='you', pose='stand', expr='calm', s=1.0, seed=0, look=0.0):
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

_TPL = {}
def person(loc, rotz=0.0, kind='you', pose='stand', expr='calm', s=1.0, seed=0, look=0.0):
    """cached clone of _person_raw: the first build of a (kind,pose,expr,seed) is the template, later ones are fast copies."""
    sd = (seed % 6) if kind == 'zombie' else 0
    key = (kind, pose, expr, s, sd, look)
    t = _TPL.get(key)
    try:
        ok = t is not None and t.name in bpy.data.objects
    except ReferenceError:
        ok = False
    if not ok:
        t = _person_raw((0, 0, -500), 0.0, kind, pose, expr, s, seed, look)
        t['tpl'] = True
        for c in t.children_recursive: c['tpl'] = True; c.hide_render = True
        t.hide_render = True
        _TPL[key] = t
    root = L.empty(kind, loc, rotz)
    for c in t.children:
        c2 = c.copy(); c2.hide_render = False
        if 'tpl' in c2: del c2['tpl']
        bpy.context.scene.collection.objects.link(c2)
        c2.parent = root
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


# ================================================================ CINEMA (S2E26)
def beam_mat(color=(1.0, 0.95, 0.8), strength=2.0, alpha=0.10):
    m = bpy.data.materials.new('beam'); m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Color'].default_value = (*color, 1); em.inputs['Strength'].default_value = strength
    tr = nt.nodes.new('ShaderNodeBsdfTransparent')
    mix = nt.nodes.new('ShaderNodeMixShader'); mix.inputs['Fac'].default_value = alpha
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs[0])
    return m

def _no_lines(objs):
    """keep Freestyle outlines off helper objects (the light beam)."""
    vl = bpy.context.view_layer
    coll = bpy.data.collections.new('nolines'); bpy.context.scene.collection.children.link(coll)
    for o in objs:
        for c in list(o.users_collection): c.objects.unlink(o)
        coll.objects.link(o)
        try:
            o.visible_shadow = False
        except Exception:
            pass
    ls = vl.freestyle_settings.linesets[0]
    ls.select_by_collection = True; ls.collection = coll
    try:
        ls.collection_negation = 'EXCLUSIVE'
    except Exception:
        pass

def beam(a, b, r0=0.06, wx=7.0, wz=3.0, alpha=0.10):
    a, b = Vector(a), Vector(b)
    d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=r0, radius2=1.0, depth=d.length, location=(a + b) / 2)
    o = bpy.context.active_object
    o.data.materials.append(beam_mat(alpha=alpha))
    # square-ish pyramid: stretch to the screen size
    o.scale = (wx, wz, 1)
    q = d.to_track_quat('Z', 'Y')
    # rotate so local x stays horizontal
    o.rotation_euler = q.to_euler()
    o.rotation_euler.rotate_axis('Z', math.radians(45))
    return o

ROWS = 10
def row_y(r): return 22 - 1.3 * r
def row_z(r): return 0.28 * r
SEATX = [-8, -7, -6, -5, -4, -3, 3, 4, 5, 6, 7, 8]

@register('cin_aud')
def cin_aud(mood='night'):
    film = mood == 'film'
    light('night')
    carpet = tm('acarpet', (0.34, 0.09, 0.11))
    for r in range(ROWS):
        L.box((19.6, 1.3, row_z(r) + 0.1), (0, row_y(r), (row_z(r) + 0.1) / 2 - 0.05), carpet)
    L.box((19.6, 12, 0.1), (0, 28.5, -0.05), carpet)
    wall = tm('awall', (0.36, 0.13, 0.17))
    L.box((0.4, 24, 8.5), (-10, 20, 4.2), wall); L.box((0.4, 24, 8.5), (10, 20, 4.2), wall)
    L.box((20.4, 0.4, 9), (0, 31.3, 4.4), tm('afront', (0.1, 0.08, 0.1)))
    L.box((20.4, 24, 0.3), (0, 20, 7.8), tm('aceil', (0.2, 0.14, 0.18)))
    # back wall with a projection window (x -0.7..0.7, z 4.3..5.5)
    bw = tm('abw', (0.3, 0.12, 0.16))
    L.box((9.3, 0.4, 9), (-5.35, 9.0, 4.4), bw); L.box((9.3, 0.4, 9), (5.35, 9.0, 4.4), bw)
    L.box((1.4, 0.4, 4.3), (0, 9.0, 2.15), bw); L.box((1.4, 0.4, 3.2), (0, 9.0, 7.4), bw)
    L.box((1.4, 0.3, 1.2), (0, 9.35, 4.9), tm('bwin', (1, 0.9, 0.6), emit=(1, 0.85, 0.5), estr=(3.0 if film else 0.12)))
    # screen
    L.box((15, 0.3, 6.6), (0, 30.9, 3.7), tm('sframe', (0.04, 0.04, 0.05)))
    L.box((14, 0.15, 6.0), (0, 30.65, 3.7), tm('screen', (0.92, 0.93, 1.0), emit=(0.9, 0.92, 1.0), estr=(3.2 if film else 0.12)))
    if film:  # black-and-white train on the screen
        dk = tm('film', (0.06, 0.06, 0.07), emit=(0.05, 0.05, 0.06), estr=1.0)
        L.box((5.5, 0.05, 1.6), (-1.0, 30.55, 2.2), dk); L.box((1.8, 0.05, 2.4), (-3.2, 30.55, 2.6), dk)
        L.cyl(0.35, 0.05, (0.4, 30.55, 3.2), dk, rot=(math.pi / 2, 0, 0)); L.box((3, 0.05, 0.2), (1, 30.55, 1.2), dk)
        for wx in (-3.2, -1.8, -0.4, 1.0):
            L.cyl(0.45, 0.05, (wx, 30.55, 1.4), dk, rot=(math.pi / 2, 0, 0))
        L.box((14, 0.05, 0.3), (0, 30.55, 0.95), dk)
    red = tm('curtain', (0.55, 0.06, 0.08))
    L.box((2.2, 0.5, 7.5), (-8.9, 30.2, 3.8), red); L.box((2.2, 0.5, 7.5), (8.9, 30.2, 3.8), red)
    # seats
    seatc = tm('seat', (0.62, 0.08, 0.1)); seatd = tm('seatd', (0.42, 0.05, 0.08))
    for r in range(ROWS):
        for x in SEATX:
            L.box((0.8, 0.7, 0.45), (x, row_y(r) - 0.02, row_z(r) + 0.22), seatc)
            L.box((0.8, 0.14, 0.95), (x, row_y(r) - 0.4, row_z(r) + 0.7), seatd)
        L.box((0.12, 0.1, 0.05), (-2.05, row_y(r) - 0.3, row_z(r) + 0.05), tm('aisle', (1, 0.7, 0.2), emit=(1, 0.65, 0.2), estr=(1.2 if mood != 'lit' else 0.4)))
        L.box((0.12, 0.1, 0.05), (2.05, row_y(r) - 0.3, row_z(r) + 0.05), tm('aisle', (1, 0.7, 0.2), emit=(1, 0.65, 0.2), estr=(1.2 if mood != 'lit' else 0.4)))
    # exit signs + fire exits on the left wall
    exs = tm('exit', (0.2, 1, 0.3), emit=(0.2, 1, 0.3), estr=2.0)
    L.box((1.0, 0.1, 0.3), (-9.5, 17.5, 3.6 if False else 3.9), exs, rot=(0, 0, 0)); L.box((0.1, 1.0, 0.3), (-9.75, 16.5, 3.3), exs)
    L.box((1.0, 0.1, 0.3), (0, 9.2, 6.4), exs)
    door_c = tm('fdoor', (0.3, 0.32, 0.36))
    if mood == 'open':
        L.box((0.15, 2.4, 2.6), (-8.2, 14.4, 1.4 + 0.1), door_c, rot=(0, 0, math.radians(75)))
        L.box((0.15, 2.4, 2.6), (-8.4, 18.9, 1.4 + 0.1), door_c, rot=(0, 0, math.radians(-75)))
        L.plane((3, 7), (-10.1, 16.6, 1.5), tm('glare', (0.85, 0.92, 1), emit=(0.85, 0.92, 1), estr=3.0), rot=(0, math.pi / 2, 0))
        L.box((3, 6, 0.4), (-9.0, 16.6, 0.2), tm('snowin', (0.93, 0.95, 0.98)))
    else:
        L.box((0.15, 2.4, 2.6), (-9.78, 16.6, 1.4 + 0.1), door_c)
    # lights
    if mood == 'lit':
        area((0, 18, 7.6), (0, 0, 0), 9000, 16, (1, 0.9, 0.7))
    elif film:
        area((0, 29.3, 4.2), (-math.pi / 2 + 0.2, 0, 0), 2000, 12, (0.85, 0.9, 1.0))
        area((0, 16, 7.6), (0, 0, 0), 500, 16, (0.55, 0.62, 1.0))
        o = beam((0, 9.4, 4.9), (0, 30.4, 3.7), wx=5.5, wz=2.6, alpha=0.045)
        _no_lines([o])
    elif mood == 'open':
        area((0, 16, 7.6), (0, 0, 0), 2600, 16, (0.6, 0.7, 1.0))
        area((-9.4, 16.6, 2.5), (0, math.pi / 2, 0), 6000, 5, (0.8, 0.9, 1.0))
    else:
        area((0, 18, 7.6), (0, 0, 0), 2600, 16, (0.5, 0.58, 1.0))
        area((0, 29, 4.0), (-math.pi / 2 + 0.2, 0, 0), 500, 12, (0.6, 0.7, 1.0))

@register('cin_booth')
def cin_booth(mood='night'):
    film = mood == 'film'
    light('night')
    wall = tm('bwall', (0.28, 0.32, 0.3))
    L.box((7, 7, 0.1), (0, 3, -0.05), tm('bfloor', (0.18, 0.16, 0.16)))
    L.box((0.2, 7, 3.2), (-3.4, 3, 1.6), wall); L.box((0.2, 7, 3.2), (3.4, 3, 1.6), wall)
    L.box((7, 0.2, 3.2), (0, -0.4, 1.6), wall)
    L.box((7, 7, 0.2), (0, 3, 3.2), tm('bceil', (0.22, 0.24, 0.24)))
    pw = tm('bpw', (0.3, 0.33, 0.32))
    L.box((2.95, 0.2, 3.2), (-1.95, 6.4, 1.6), pw); L.box((2.95, 0.2, 3.2), (1.95, 6.4, 1.6), pw)
    L.box((1.0, 0.2, 1.2), (0, 6.4, 2.6), pw); L.box((1.0, 0.2, 0.9), (0, 6.4, 0.45), pw)
    L.box((1.2, 0.08, 0.9), (0, 7.5, 1.6), tm('port', (0.9, 0.93, 1), emit=(0.9, 0.93, 1), estr=(3.0 if film else 0.3)))
    # projector
    metal = tm('proj', (0.25, 0.28, 0.3)); dm = tm('projd', (0.12, 0.13, 0.15))
    L.box((1.2, 1.6, 0.9), (0, 3.4, 0.45), dm)
    L.box((1.0, 1.9, 0.8), (0, 3.4, 1.35), metal)
    L.box((0.9, 1.0, 1.0), (0, 2.1, 1.4), tm('lamphouse', (0.2, 0.22, 0.25)))
    L.box((0.5, 0.06, 0.5), (0, 1.57, 1.4), tm('lampglow', (1, 0.9, 0.6), emit=(1, 0.85, 0.5), estr=(4.0 if film else 0.0)))
    L.cyl(0.2, 1.4, (0, 5.0, 1.45), metal, rot=(math.pi / 2, 0, 0))
    L.cyl(0.24, 0.12, (0, 5.7, 1.45), tm('lens', (0.7, 0.85, 1), emit=(0.8, 0.9, 1), estr=(2.0 if film else 0.2)), rot=(math.pi / 2, 0, 0))
    reel = tm('reel', (0.6, 0.62, 0.65))
    L.cyl(0.62, 0.1, (0, 3.0, 2.25), reel, rot=(0, math.pi / 2, 0)); L.cyl(0.62, 0.1, (0, 4.0, 2.25), reel, rot=(0, math.pi / 2, 0))
    L.cyl(0.12, 0.2, (0, 3.0, 2.25), tm('hub', (0.1, 0.1, 0.1)), rot=(0, math.pi / 2, 0)); L.cyl(0.12, 0.2, (0, 4.0, 2.25), tm('hub', (0.1, 0.1, 0.1)), rot=(0, math.pi / 2, 0))
    # chair + shelves of film cans + door
    L.box((0.7, 0.7, 0.5), (-1.9, 2.0, 0.25), tm('chair', (0.5, 0.3, 0.15))); L.box((0.7, 0.1, 0.9), (-1.9, 1.65, 0.95), tm('chair', (0.5, 0.3, 0.15)))
    can = tm('can', (0.55, 0.55, 0.58))
    for i in range(5):
        for j in range(3):
            L.cyl(0.3, 0.12, (-3.1, 1.2 + i * 0.9, 0.4 + j * 0.7), can, rot=(0, math.pi / 2, 0))
    L.box((1.0, 0.1, 2.1), (2.0, -0.25, 1.05), tm('bdoor', (0.45, 0.28, 0.16)))
    if film:
        lamp((0, 2.9, 2.6), 220, (1, 0.88, 0.6), 0.6)
        area((0, 3, 3.0), (0, 0, 0), 150, 5, (1, 0.9, 0.7))
    else:
        area((0, 3, 3.0), (0, 0, 0), 260, 5, (0.55, 0.65, 1.0))
        lamp((2.6, 0.8, 2.2), 60, (1, 0.9, 0.8), 0.5)

@register('cin_lobby')
def cin_lobby(mood='night'):
    light('night')
    L.box((19, 21, 0.1), (0, 0, -0.05), tm('lfloor', (0.38, 0.08, 0.11)))
    L.box((3, 21, 0.02), (0, 0, 0.02), tm('lrun', (0.55, 0.38, 0.12)))
    wall = tm('lwall', (0.3, 0.12, 0.17))
    L.box((0.3, 21, 4.2), (-9.5, 0, 2.1), wall); L.box((0.3, 21, 4.2), (9.5, 0, 2.1), wall)
    L.box((19, 0.3, 4.2), (0, 10.5, 2.1), wall); L.box((19, 0.3, 4.2), (0, -10.5, 2.1), wall)
    L.box((19, 21, 0.2), (0, 0, 4.3), tm('lceil', (0.22, 0.15, 0.18)))
    # glass entrance doors y=-10.4 + snow glare
    L.box((7, 0.1, 3.2), (0, -10.3, 1.7), tm('lglass', (0.75, 0.88, 1), emit=(0.7, 0.85, 1), estr=1.6))
    for x in (-3.5, -1.2, 1.2, 3.5): L.box((0.12, 0.14, 3.3), (x, -10.2, 1.7), tm('lframe', (0.15, 0.12, 0.12)))
    L.box((6, 1.2, 1.4), (0, -9.7, 0.7), tm('drift', (0.93, 0.95, 0.98)))
    # poster light boxes on the left wall (cold light)
    cols = [(0.95, 0.35, 0.2), (0.25, 0.55, 0.95), (0.95, 0.85, 0.25), (0.4, 0.85, 0.5), (0.8, 0.3, 0.8)]
    for i, y in enumerate((-7, -3.5, 0, 3.5, 7)):
        c = cols[i]
        L.box((0.12, 1.7, 2.5), (-9.3, y, 2.2), tm('poster%d' % i, c, emit=c, estr=1.1))
        L.box((0.2, 1.9, 0.12), (-9.3, y, 3.5), tm('pframe', (0.1, 0.08, 0.08)))
    # concession stand at the back (y=8..9) + popcorn machine + menu board
    L.box((8, 1.4, 1.1), (-4.5, 6.5, 0.55), tm('counter', (0.55, 0.2, 0.15)))
    L.box((8.2, 1.5, 0.1), (-4.5, 6.5, 1.15), tm('ctop', (0.85, 0.82, 0.78)))
    L.box((1.2, 1.0, 1.9), (-7.5, 8.4, 1.0), tm('pcm', (0.9, 0.15, 0.12)))
    L.box((1.0, 0.8, 1.0), (-7.5, 8.35, 2.1), tm('pcg', (1, 0.85, 0.3), emit=(1, 0.8, 0.3), estr=0.9))
    L.box((1.8, 0.9, 2.2), (-3.5, 9.6, 1.1), tm('soda', (0.15, 0.3, 0.7), emit=(0.2, 0.4, 0.9), estr=0.25))
    L.box((7.5, 0.1, 1.2), (-4.5, 10.3, 3.2), tm('menu', (1, 0.9, 0.5), emit=(1, 0.85, 0.4), estr=1.0))
    # auditorium doors (right wall, y=-3) and projection door (y=4.5)
    L.box((0.2, 2.6, 2.8), (9.3, -3, 1.4), tm('adoor', (0.7, 0.1, 0.1)))
    L.box((0.12, 1.4, 0.35), (9.15, -3, 3.3), tm('asign', (1, 0.9, 0.5), emit=(1, 0.85, 0.4), estr=1.5))
    L.box((0.2, 1.2, 2.5), (9.3, 4.5, 1.25), tm('pdoor', (0.4, 0.42, 0.45)))
    L.box((0.03, 0.6, 0.85), (9.17, 4.5, 1.6), tm('note', (0.97, 0.95, 0.85), emit=(0.97, 0.95, 0.85), estr=0.5))
    L.box((0.1, 1.5, 0.25), (9.2, 4.5, 2.8), tm('psign', (0.9, 0.3, 0.2), emit=(0.9, 0.3, 0.2), estr=1.2))
    # two sleeping bags
    L.box((0.9, 2.0, 0.18), (-1.0, -4.8, 0.09), tm('bagyou', (0.2, 0.3, 0.55))); L.box((0.8, 1.5, 0.16), (0.3, -4.5, 0.08), tm('bagpia', (0.9, 0.45, 0.65)))
    for i, (x, y) in enumerate(((-8, -8), (7, -7))):
        L.box((1.4, 1.4, 0.6), (x, y, 0.3), tm('chairl', (0.45, 0.14, 0.14)))
    # exit sign
    L.box((1.0, 0.1, 0.3), (0, -10.3, 3.7), tm('exit', (0.2, 1, 0.3), emit=(0.2, 1, 0.3), estr=2.0))
    area((0, 0, 4.1), (0, 0, 0), 1900, 16, (0.55, 0.65, 1.0))
    for y in (-7, -3.5, 0, 3.5, 7):
        lamp((-8.2, y, 2.2), 160, (1, 0.9, 0.85), 0.6)

def _cin_building(msg='THE LAST TRAIN', lit=True, truck=False, mood='night'):
    light(mood)
    snow_ground(); mountains()
    L.box((28, 14, 9), (0, 9, 4.5), tm('brick', (0.5, 0.22, 0.18)))
    L.box((28.6, 14.6, 0.6), (0, 9, 9.3), tm('roofsnow', (0.93, 0.95, 0.98)))
    L.box((12, 4, 0.5), (0, -1.0, 5.6), tm('canopy', (0.3, 0.08, 0.1)))
    L.box((12.3, 4.2, 0.35), (0, -1.0, 5.95), tm('canopysnow', (0.93, 0.95, 0.98)))
    L.box((11, 0.35, 1.6), (0, -3.1, 4.7), tm('board', (0.08, 0.07, 0.08)))
    if lit:
        L.text(msg, (0, -3.32, 4.7), (0, -1, 0), 0.62, tm('letters', (1, 0.95, 0.75), emit=(1, 0.9, 0.5), estr=3.0), font=L.FONT)
        for x in range(-5, 6):
            L.sphere(0.07, (x, -3.35, 5.45), tm('bulb', (1, 0.9, 0.5), emit=(1, 0.85, 0.4), estr=4)); L.sphere(0.07, (x, -3.35, 3.95), tm('bulb', (1, 0.9, 0.5), emit=(1, 0.85, 0.4), estr=4))
        lamp((0, -5.5, 4.2), 900, (1, 0.85, 0.6), 1.0)
    else:
        L.text(msg, (0, -3.32, 4.7), (0, -1, 0), 0.62, tm('lettersoff', (0.3, 0.3, 0.32)), font=L.FONT)
    L.box((5, 0.2, 3.2), (0, 2.05, 1.7), tm('eglass', (0.75, 0.88, 1), emit=(1, 0.9, 0.6), estr=(1.4 if lit else 0.15)))
    L.box((3.5, 2.5, 1.7), (-2.6, -0.4, 0.85), tm('drift', (0.93, 0.95, 0.98))); L.box((3.5, 2.2, 1.3), (2.8, -0.2, 0.65), tm('drift', (0.93, 0.95, 0.98)))
    for x in (-10, 10):
        L.box((2.6, 0.2, 3.4), (x, 2.05, 2.0), tm('poster', (0.9, 0.55, 0.2), emit=(0.9, 0.5, 0.2), estr=0.8 if lit else 0.1))
    L.box((1.6, 0.4, 6), (-13.5, 1.5, 6.5), tm('vsign', (0.8, 0.1, 0.1), emit=(0.9, 0.1, 0.1), estr=1.5 if lit else 0.1))
    K_car = car_snow
    K_car('c1', (-14, -14, 0), 0.3, (0.7, 0.15, 0.15)); K_car('c2', (16, -12, 0), -0.4, (0.2, 0.4, 0.6)); K_car('c3', (-8, -22, 0), 1.2, (0.8, 0.7, 0.2))
    for x in (-34, -26, 28, 36): pine((x, 6, 0), 7)
    if truck:
        L.truck('plow', (10, -18, 0), math.radians(160), (0.95, 0.5, 0.1))
        lamp((6, -16, 2.2), 6000, (1, 0.95, 0.8), 1.2)
        L.box((2.8, 0.3, 1.2), (6.0, -16.3, 1.4), tm('plowblade', (0.95, 0.5, 0.1)))
    area((0, -6, 3.0), (math.pi / 2, 0, 0), 500, 14, (1, 0.9, 0.7)) if lit else None

@register('cin_ext')
def cin_ext(mood='night'):
    _cin_building('THE LAST TRAIN', True, False, mood if mood in ('night', 'snow', 'dusk') else 'night')

@register('cin_ext_off')
def cin_ext_off(mood='night'):
    _cin_building('THE LAST TRAIN', False, False, 'night')

@register('cin_ext_plow')
def cin_ext_plow(mood='dusk'):
    _cin_building('THE LAST TRAIN', False, True, 'dusk')

@register('cin_ext_sold')
def cin_ext_sold(mood='night'):
    _cin_building('SOLD OUT', True, False, 'night')

CAMS.update({
    'cin_aud': {
        'back': ((0, 9.9, 4.9), (0, 26, 2.4), 22), 'front': ((-4, 28.5, 1.9), (0, 12.5, 2.3), 24), 'aisle': ((0.6, 11.4, 3.2), (-0.4, 24, 1.4), 24),
        'side': ((-9.4, 12, 4.2), (4, 20, 1.5), 24), 'beam': ((0, 27, 1.6), (0, 9.3, 4.9), 26), 'top': ((0, 12, 7.2), (0, 22, 0.4), 28),
        'exit': ((-1.0, 13.2, 4.4), (-9.8, 16.6, 1.8), 26), 'row': ((0.3, 16.8, 3.0), (-4.5, 21.5, 1.6), 30), 'front2': ((3, 27.5, 1.5), (-3, 19, 2.0), 30),
        'wide': ((-8.5, 11, 5.6), (2, 24, 1.6), 20), 'low': ((0, 12.5, 1.2), (0, 28, 2.0), 24), 'screen': ((0, 12, 3.5), (0, 31, 3.6), 28),
    },
    'cin_booth': {
        'in': ((0.9, 0.2, 2.1), (-1.0, 3.0, 1.2), 26), 'abel': ((-1.4, 4.5, 1.8), (-1.9, 2.0, 1.4), 32), 'proj': ((2.6, 1.8, 1.9), (0, 4.6, 1.4), 28),
        'wide': ((2.9, 0.1, 2.6), (-1, 4, 1.0), 19), 'lamp': ((1.7, 0.3, 1.7), (0, 2.1, 1.4), 32), 'port': ((0.4, 3.0, 1.8), (0, 8, 1.6), 30),
        'reels': ((1.8, 4.6, 2.5), (0, 3.4, 2.2), 30), 'lamp2': ((2.6, 0.2, 1.9), (-0.3, 2.2, 1.4), 30),
    },
    'cin_lobby': {
        'wide': ((0, -9.4, 2.8), (0, 5, 1.3), 22), 'counter': ((2.5, -2.5, 1.7), (-5, 8, 1.4), 28), 'doors': ((-6, -5, 1.7), (9.2, -1, 1.6), 26),
        'bdoor': ((3, 0, 1.7), (9.2, 4.5, 1.6), 30), 'entry': ((0, 8, 2.0), (0, -10, 1.6), 24), 'bags': ((4, -8.5, 2.4), (-0.2, -4.6, 0.3), 28),
        'low': ((0, -8, 0.5), (0, 6, 1.4), 22), 'posters': ((5, -1, 1.8), (-9, 2, 2.1), 28), 'machine': ((-4, 2.5, 1.6), (-7.5, 8.4, 1.4), 30),
        'soda': ((-1.5, 3, 1.5), (-3.5, 9.6, 1.2), 32),
    },
})
for _n in ('cin_ext', 'cin_ext_off', 'cin_ext_plow', 'cin_ext_sold'):
    CAMS[_n] = {'wide': ((-24, -30, 7), (0, 6, 4), 26), 'front': ((0, -15, 2.4), (0, 0, 4.4), 26), 'marquee': ((-3, -9, 2.2), (0, -3, 4.5), 32),
                'aerial': ((0, -28, 26), (0, 6, 2), 30), 'road': ((-30, -12, 1.8), (0, 0, 3), 30), 'low': ((4, -8, 0.6), (0, 0, 3.5), 24),
                'plow': ((-7, -4.5, 1.9), (8, -16, 1.6), 28)}


# ================================================================ LIBRARY (S2E31)
import random as _rnd

class Batch:
    """merge many axis-aligned boxes into one mesh per material (fast set building)."""
    def __init__(self): self.d = {}
    def box(self, size, loc, m):
        self.d.setdefault(m.name + str(id(m)), (m, []))[1].append((size, loc))
    def flush(self):
        import bmesh
        for m, items in self.d.values():
            me = bpy.data.meshes.new('batch')
            verts, faces = [], []
            for (sx, sy, sz), (x, y, z) in items:
                b = len(verts)
                for dx in (-.5, .5):
                    for dy in (-.5, .5):
                        for dz in (-.5, .5):
                            verts.append((x + dx * sx, y + dy * sy, z + dz * sz))
                for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
                    faces.append(tuple(b + i for i in f))
            me.from_pydata(verts, [], faces); me.update()
            o = bpy.data.objects.new('batch', me); me.materials.append(m)
            bpy.context.scene.collection.objects.link(o)
        self.d = {}

_BOOKC = [(0.7, 0.12, 0.12), (0.12, 0.3, 0.6), (0.15, 0.5, 0.3), (0.85, 0.65, 0.15), (0.45, 0.2, 0.5), (0.8, 0.4, 0.15), (0.2, 0.2, 0.25), (0.6, 0.55, 0.4)]

def _shelf(x, y0, y1, z0, tiers=2, face=1, depth=0.9, rows=5, seed=1, h=2.1, bt=None):
    """bookcase along x=const wall: face=+1 faces +x (left wall), -1 faces -x. books as coloured slabs (batched)."""
    r = _rnd.Random(seed)
    wood = tm('shelfwood', (0.4, 0.25, 0.14))
    bt = bt or Batch(); own = bt is None
    for t in range(tiers):
        zb = z0 + t * (h + 0.1)
        bt.box((depth, y1 - y0, h), (x, (y0 + y1) / 2, zb + h / 2), wood)
        fx = x + face * (depth / 2 + 0.01)
        for rw in range(rows):
            zr = zb + 0.12 + rw * (h - 0.2) / rows
            y = y0 + 0.1
            while y < y1 - 0.2:
                w = r.uniform(0.18, 0.55)
                bh = r.uniform(0.3, min(0.42, (h - 0.2) / rows - 0.06))
                bt.box((0.06, w * 0.92, bh), (fx, y + w / 2, zr + bh / 2), tm('bk', r.choice(_BOOKC)))
                y += w
            bt.box((0.1, y1 - y0, 0.05), (fx, (y0 + y1) / 2, zr - 0.01), wood)
    return bt

def _lib_hall_shell(mood):
    warm = mood == 'warm'; lamp_on = mood in ('lamp', 'warm'); day = mood == 'lit'
    light('day' if day else 'night')
    floor = tm('lfloorw', (0.62, 0.36, 0.17))
    L.box((22, 33, 0.1), (0, 15, -0.05), floor)
    wall = tm('lwallc', (0.85, 0.62, 0.35))
    L.box((0.4, 33, 9.6), (-10.7, 15, 4.8), wall); L.box((0.4, 33, 9.6), (10.7, 15, 4.8), wall)
    L.box((22, 0.4, 9.6), (0, -0.2, 4.8), wall); L.box((22, 0.4, 9.6), (0, 31.4, 4.8), wall)
    L.box((22, 33, 0.3), (0, 15, 9.7), tm('lceilw', (0.35, 0.25, 0.18)))
    for y in (3, 9, 15, 21, 27):
        L.box((22, 0.5, 0.5), (0, y, 9.3), tm('beamw', (0.28, 0.18, 0.1)))
    # bookcases on both walls + balcony with upper tier
    BT = Batch()
    for side, x, face in ((-1, -10.0, 1), (1, 10.0, -1)):
        _shelf(x, 1.5, 29.5, 0.0, tiers=1, face=face, seed=3 + side, h=3.6, rows=8, bt=BT)
        L.box((2.0, 28, 0.25), (x + face * 0.5, 15.5, 3.75), tm('balc', (0.5, 0.32, 0.18)))
        _shelf(x, 1.5, 29.5, 3.9, tiers=1, face=face, seed=9 + side, h=3.6, rows=8, bt=BT)
        L.box((0.12, 28, 0.9), (x + face * 1.5, 15.5, 4.25), tm('rail', (0.3, 0.19, 0.11)))
        for yy in range(2, 30, 3):
            L.box((0.2, 0.2, 3.8), (x + face * 1.5, yy, 1.9), tm('rail', (0.3, 0.19, 0.11)))
    BT.flush()
    # tall arched window on the far wall
    glow = (0.55, 0.65, 1.0)
    L.box((4.4, 0.15, 6.2), (0, 31.1, 5.0), tm('winglow', glow, emit=glow, estr=(2.4 if not day else 3.0)))
    L.cyl(2.2, 0.15, (0, 31.1, 8.1), tm('winglow', glow, emit=glow, estr=(2.4 if not day else 3.0)), rot=(math.pi / 2, 0, 0))
    mull = tm('mull', (0.2, 0.14, 0.1))
    for x in (-1.1, 1.1): L.box((0.14, 0.2, 7.6), (x, 31.0, 5.2), mull)
    L.box((4.4, 0.2, 0.14), (0, 31.0, 4.4), mull); L.box((4.4, 0.2, 0.14), (0, 31.0, 6.4), mull)
    # entrance door (front wall, y=-0.2) with snow glare
    L.box((3.6, 0.15, 3.6), (0, -0.05, 1.9), tm('lglare', (0.8, 0.9, 1.0), emit=(0.75, 0.88, 1.0), estr=(1.2 if not day else 2.0)))
    L.box((0.15, 0.2, 3.7), (0, -0.0, 1.9), mull); L.box((3.8, 0.2, 0.15), (0, 0.0, 3.8), mull)
    L.box((3.4, 1.0, 0.9), (0, 0.6, 0.45), tm('ldrift', (0.93, 0.95, 0.98)))
    # reading tables + chairs (batched)
    tw = tm('tablew', (0.55, 0.35, 0.18)); cw = tm('chairw', (0.4, 0.22, 0.12)); pg = tm('pagew', (0.95, 0.92, 0.8)); due = tm('duer', (0.8, 0.08, 0.08))
    TB = Batch()
    for tx in (-7.3, -3.3, 3.3, 7.3):
        for ty in (7, 11, 15, 19, 23):
            TB.box((3.0, 1.2, 0.12), (tx, ty, 0.8), tw)
            for lx in (-1.3, 1.3):
                for ly in (-0.5, 0.5): TB.box((0.1, 0.1, 0.8), (tx + lx, ty + ly, 0.4), tw)
            for cx, cy in ((tx - 0.7, ty - 1.0), (tx + 0.7, ty + 1.0)):
                TB.box((0.6, 0.6, 0.08), (cx, cy, 0.5), cw)
                TB.box((0.6, 0.08, 0.7), (cx, cy + (-0.3 if cy < ty else 0.3), 0.85), cw)
                for dx in (-0.25, 0.25):
                    for dy in (-0.25, 0.25): TB.box((0.06, 0.06, 0.5), (cx + dx, cy + dy, 0.25), cw)
            TB.box((0.7, 0.5, 0.05), (tx - 0.7, ty - 0.3, 0.88), pg); TB.box((0.7, 0.5, 0.05), (tx + 0.7, ty + 0.3, 0.88), pg)
            TB.box((0.3, 0.12, 0.012), (tx - 0.7, ty - 0.3, 0.915), due); TB.box((0.3, 0.12, 0.012), (tx + 0.7, ty + 0.3, 0.915), due)
    TB.flush()
    for (tx, ty) in ((3.3, 15), (-3.3, 15), (3.3, 11)):
        L.text('DUE 16', (tx - 0.7, ty - 0.3, 0.925), (0, 0, 1), 0.1, tm('duer2', (1.0, 0.9, 0.9)), font=L.FONT)
    # round centre table + banker's lamp + the open book
    L.cyl(1.0, 0.12, (0, 15, 0.8), tw)
    L.cyl(0.12, 0.8, (0, 15, 0.4), tw)
    L.cyl(0.55, 0.06, (0, 15, 0.02), tw)
    L.box((0.5, 0.2, 0.06), (0.35, 15.3, 0.88), tm('pagew', (0.95, 0.92, 0.8)))
    L.box((0.5, 0.2, 0.04), (-0.15, 15.3, 0.89), tm('pagew', (0.95, 0.92, 0.8)), rot=(0, -0.5, 0.0))
    L.box((0.5, 0.3, 0.04), (0.1, 15.3, 0.86), tm('coverr', (0.45, 0.1, 0.1)))
    L.cyl(0.12, 0.08, (-0.5, 14.6, 0.9), tm('lampbase', (0.1, 0.35, 0.2)))
    L.cyl(0.05, 0.4, (-0.5, 14.6, 1.1), tm('lampbase', (0.1, 0.35, 0.2)))
    L.box((0.4, 0.22, 0.14), (-0.5, 14.6, 1.38), tm('lampshade', (0.1, 0.45, 0.28), emit=((1, 0.85, 0.5) if lamp_on else None), estr=2.0))
    # front desk + Mum's chair + signs + catalog cabinet
    dk = tm('deskw', (0.45, 0.28, 0.15))
    L.box((4.2, 1.0, 1.1), (5.2, 3.0, 0.55), dk); L.box((4.4, 1.2, 0.1), (5.2, 3.0, 1.15), tm('desktop', (0.3, 0.18, 0.1)))
    L.box((0.5, 0.5, 0.06), (5.2, 3.0, 1.23), tm('stamp', (0.15, 0.15, 0.2)))
    L.box((0.9, 0.7, 0.8), (-5.0, 3.0, 0.4), tm('cabinet', (0.4, 0.3, 0.2)))
    for k in range(3):
        for j in range(3):
            L.box((0.25, 0.04, 0.2), (-5.0 + (j - 1) * 0.28, 2.62, 0.2 + k * 0.25), tm('drawerf', (0.6, 0.45, 0.25)))
    L.box((1.8, 0.08, 0.7), (5.2, 3.54, 0.7), tm('signbd', (0.97, 0.95, 0.85), emit=(0.97, 0.95, 0.85), estr=0.35))
    L.text('SILENCE', (5.2, 3.6, 0.88), (0, 1, 0), 0.3, tm('signink', (0.1, 0.1, 0.12)), font=L.FONT)
    L.text('NEVER TURN A PAGE AFTER DARK', (5.2, 3.6, 0.58), (0, 1, 0), 0.09, tm('signink', (0.7, 0.08, 0.08)), font=L.FONT)
    # lights
    if day:
        area((0, 15, 9.2), (0, 0, 0), 6000, 18, (1, 0.92, 0.75))
    elif warm:
        area((0, 15, 9.0), (0, 0, 0), 1400, 18, (0.55, 0.62, 1.0))
        for x in (-7.3, -3.3, 3.3, 7.3):
            for y in (7, 11, 15, 19, 23): L.box((1.4, 0.3, 0.02), (x, y, 0.01), tm('grille', (1, 0.55, 0.15), emit=(1, 0.5, 0.1), estr=2.2))
        lamp((0, 15, 0.6), 400, (1, 0.55, 0.2), 1.5); lamp((0, 8, 0.6), 250, (1, 0.55, 0.2), 1.5); lamp((0, 22, 0.6), 250, (1, 0.55, 0.2), 1.5)
    else:
        area((0, 15, 9.0), (0, 0, 0), 3600, 18, (0.55, 0.62, 1.0))
        area((0, 30.5, 5), (math.pi / 2 + 0.2, 0, 0), 1400, 8, (0.6, 0.7, 1.0))
        for yy in (5, 14, 23):
            lamp((-9.0, yy, 2.5), 260, (1, 0.7, 0.4), 0.8); lamp((9.0, yy, 2.5), 260, (1, 0.7, 0.4), 0.8)
    if lamp_on or mood == 'lamp':
        lamp((-0.5, 14.6, 1.6), 500, (1, 0.8, 0.45), 0.4)
        o = beam((0, 24, 9.0), (0, 15.2, 0.9), r0=0.1, wx=1.6, wz=1.6, alpha=0.04) if mood == 'lamp' else None
        if o is not None: _no_lines([o])

@register('lib_hall')
def lib_hall(mood='night'): _lib_hall_shell(mood)

@register('lib_boiler')
def lib_boiler(mood='night'):
    warm = mood == 'warm'
    light('night')
    L.box((10, 11, 0.1), (0, 4, -0.05), tm('bfloorc', (0.3, 0.3, 0.32)))
    wall = tm('bwallc', (0.42, 0.44, 0.46))
    L.box((0.3, 11, 3.6), (-5, 4, 1.8), wall); L.box((0.3, 11, 3.6), (5, 4, 1.8), wall)
    L.box((10, 0.3, 3.6), (0, 9.5, 1.8), wall); L.box((10, 0.3, 3.6), (0, -1.5, 1.8), wall)
    L.box((10, 11, 0.2), (0, 4, 3.7), tm('bceilc', (0.25, 0.26, 0.28)))
    # boiler
    L.cyl(1.4, 2.6, (0, 6.4, 1.3), tm('boilerred', (0.62, 0.15, 0.12)), verts=24)
    L.cyl(1.45, 0.15, (0, 6.4, 2.65), tm('boilercap', (0.25, 0.25, 0.28)), verts=24)
    L.box((1.6, 0.8, 1.4), (0, 4.9, 0.7), tm('burner', (0.2, 0.2, 0.22)))
    L.box((0.5, 0.06, 0.4), (0, 4.46, 0.9), tm('fire', (1, 0.5, 0.1), emit=((1, 0.5, 0.1) if warm else (0.1, 0.05, 0.02)), estr=(5.0 if warm else 0.1)))
    pipe = tm('pipe', (0.55, 0.57, 0.6))
    L.cyl(0.18, 6, (0, 6.4, 3.3), pipe, rot=(0, 0, 0)); L.cyl(0.14, 10, (0, 8.9, 3.0), pipe, rot=(0, math.pi / 2, 0))
    L.cyl(0.14, 9, (-4.5, 4, 3.0), pipe, rot=(math.pi / 2, 0, 0)); L.cyl(0.14, 9, (4.5, 4, 2.8), pipe, rot=(math.pi / 2, 0, 0))
    # valve wheel
    L.cyl(0.3, 0.06, (2.6, 8.9, 1.5), tm('valvew', (0.8, 0.15, 0.1)), rot=(math.pi / 2, 0, 0)); L.cyl(0.04, 0.5, (2.6, 8.9, 1.5), tm('valvew', (0.8, 0.15, 0.1)), rot=(math.pi / 2, 0, 0))
    # thermostat sensor on the left wall + a tiny light
    L.box((0.12, 0.5, 0.7), (-4.8, 3.0, 1.5), tm('thermo', (0.9, 0.9, 0.85)))
    L.box((0.04, 0.3, 0.12), (-4.72, 3.0, 1.7), tm('therm_d', (0.1, 0.9, 0.3) if not warm else (1.0, 0.3, 0.1), emit=((0.1, 0.9, 0.3) if not warm else (1.0, 0.3, 0.1)), estr=2.0))
    L.cyl(0.05, 0.3, (-4.6, 3.0, 1.25), tm('sensor', (0.7, 0.7, 0.72)), rot=(0, math.pi / 2, 0))
    # stairs up (right back) + work table with a candle and a metal cup
    for i in range(7):
        L.box((1.4, 0.45, 0.28 * (i + 1)), (3.6, -0.8 + i * 0.45, 0.14 * (i + 1)), tm('stairc', (0.45, 0.45, 0.47)))
    L.box((1.6, 0.8, 0.8), (-3.0, 7.5, 0.4), tm('tablec', (0.5, 0.33, 0.18)))
    L.cyl(0.18, 0.18, (-3.3, 7.4, 0.9), L.mat('cup', (0.75, 0.78, 0.8), 0.3, 0.8))
    L.cyl(0.05, 0.14, (-2.9, 7.4, 0.87), tm('candle', (0.95, 0.9, 0.7)))
    L.sphere(0.03, (-2.9, 7.4, 0.98), tm('flame', (1, 0.8, 0.3), emit=(1, 0.7, 0.2), estr=6.0))
    if warm:
        area((0, 4, 3.4), (0, 0, 0), 500, 8, (1, 0.6, 0.3)); lamp((0, 4.0, 1.0), 900, (1, 0.5, 0.2), 1.0)
    else:
        area((0, 4, 3.4), (0, 0, 0), 450, 8, (0.55, 0.65, 1.0)); lamp((-2.9, 7.2, 1.0), 120, (1, 0.7, 0.35), 0.3)

def _lib_building(mood='night', sign='PUBLIC LIBRARY', lit=False, truck=False):
    light(mood)
    snow_ground(); mountains()
    stone = tm('lstone', (0.58, 0.58, 0.62))
    L.box((30, 14, 11), (0, 11, 5.5), stone)
    L.box((30.6, 14.6, 0.7), (0, 11, 11.3), tm('lroofsnow', (0.93, 0.95, 0.98)))
    L.box((12, 1.2, 9.4), (0, 3.6, 4.7), tm('lstone2', (0.66, 0.66, 0.7)))
    for x in (-5, -2.5, 2.5, 5):
        L.cyl(0.55, 8, (x, 2.6, 4.0), tm('lcol', (0.8, 0.8, 0.84)), verts=16)
    L.box((12.6, 2.2, 0.8), (0, 2.8, 8.5), tm('lstone2', (0.66, 0.66, 0.7)))
    L.box((12.8, 2.4, 0.4), (0, 2.8, 9.1), tm('lroofsnow', (0.93, 0.95, 0.98)))
    for k in range(4):
        L.box((14 - k * 0.5, 1.0, 0.28), (0, 1.0 - k * 0.95, 0.14 + k * 0.0), tm('lstep', (0.86, 0.88, 0.92)))
    L.text(sign, (0, 2.1, 8.5), (0, -1, 0), 0.55, tm('lsign', (0.97, 0.9, 0.7), emit=(1, 0.9, 0.5), estr=(2.5 if lit else 0.2)), font=L.FONT)
    L.box((2.6, 0.2, 3.6), (0, 3.0, 2.0), tm('ldoor', (0.4, 0.22, 0.12)))
    L.box((1.0, 0.04, 0.8), (-1.0, 2.9, 2.2), tm('ldoorsign', (0.97, 0.95, 0.85), emit=(0.97, 0.95, 0.85), estr=0.35))
    L.box((0.7, 0.25, 0.25), (3.3, 2.9, 1.5), tm('slot', (0.25, 0.25, 0.28)))
    for x in (-12, -9, 9, 12):
        L.box((1.6, 0.2, 4.4), (x, 4.1, 5.2), tm('lwin', (0.7, 0.82, 1.0), emit=((1, 0.8, 0.45) if lit else (0.5, 0.6, 0.9)), estr=(1.6 if lit else 0.15)))
    L.box((3, 2, 1.3), (-5.5, -0.3, 0.65), tm('drift', (0.93, 0.95, 0.98))); L.box((3, 1.8, 1.1), (6, -0.2, 0.55), tm('drift', (0.93, 0.95, 0.98)))
    car_snow('c1', (-14, -12, 0), 0.3, (0.7, 0.15, 0.15)); car_snow('c2', (16, -10, 0), -0.4, (0.2, 0.4, 0.6))
    for x in (-32, -24, 26, 34): pine((x, 8, 0), 7)
    if truck:
        L.box((0.55, 0.04, 0.38), (0.6, 0.95, 1.35), tm('card', (1, 1, 0.95), emit=(1, 1, 0.9), estr=0.8))
        L.truck('cat', (10, -14, 0), math.radians(160), (0.95, 0.5, 0.1))
        lamp((6, -12, 2.2), 6000, (1, 0.95, 0.8), 1.2)
    if truck is False and sign == 'PUBLIC LIBRARY' and mood == 'dusk':
        pass
    area((0, -8, 3.0), (math.pi / 2, 0, 0), 450, 14, (1, 0.9, 0.7)) if lit else None

@register('lib_ext')
def lib_ext(mood='night'): _lib_building('night' if mood not in ('dusk', 'snow') else mood, lit=False)

@register('lib_ext_dusk')
def lib_ext_dusk(mood='dusk'): _lib_building('dusk', lit=False, truck=True)

@register('lib_ext_lamp')
def lib_ext_lamp(mood='night'): _lib_building('night', lit=True)

CAMS.update({
    'lib_hall': {
        'wide': ((-8.8, 1.6, 5.6), (1.0, 20, 1.2), 21), 'down': ((-6.5, 5.5, 6.2), (0, 15, 0.8), 26), 'table': ((-0.3, 9.0, 2.3), (0, 15, 0.9), 30),
        'far': ((0, 29.5, 3.4), (0, 2, 1.5), 22), 'desk': ((1.5, 9, 1.8), (5.2, 2.6, 1.3), 30), 'aisle': ((-0.2, 3.4, 1.5), (0.4, 24, 1.5), 24),
        'top': ((0, 6, 8.6), (0, 17, 0.2), 30), 'stacks': ((-9.2, 2.6, 1.6), (-2, 11, 1.1), 26), 'window': ((0, 13, 3.0), (0, 31, 5.2), 28),
        'door': ((0, 12, 2.0), (0, 0, 1.8), 26), 'low': ((0.6, 4.5, 0.7), (0, 18, 1.2), 24), 'mum': ((3.2, 8.0, 1.8), (5.2, 1.9, 1.5), 36),
        'lampc': ((1.6, 12.6, 1.7), (-0.1, 15.2, 1.0), 34), 'right': ((9.0, 6, 2.0), (-3, 18, 1.2), 22),
    },
    'lib_boiler': {
        'wide': ((3.6, 0.4, 2.2), (-1, 6, 1.2), 22), 'boiler': ((2.6, 1.5, 1.6), (0, 6.4, 1.4), 28), 'thermo': ((-3.0, 5.4, 1.8), (-4.5, 3.0, 1.5), 34),
        'pipes': ((0, 1, 2.0), (0, 8, 2.8), 24), 'boiler2': ((-3.6, 1.2, 1.7), (0.6, 6.0, 1.4), 26), 'stairs': ((-1.5, 3.5, 2.0), (3.6, 0.2, 1.0), 26), 'table': ((-1.2, 3.6, 1.7), (-3.0, 7.5, 0.9), 34),
    },
})
for _n in ('lib_ext', 'lib_ext_dusk', 'lib_ext_lamp'):
    CAMS[_n] = {'wide': ((-22, -26, 7), (0, 8, 5), 26), 'front': ((0, -14, 2.4), (0, 3, 4.6), 28), 'door': ((-1, -4, 1.8), (0.8, 3, 1.8), 34),
                'aerial': ((0, -26, 24), (0, 8, 3), 30), 'low': ((4, -8, 0.6), (0, 3, 4.5), 24), 'road': ((-26, -10, 1.8), (0, 3, 4), 30),
                'cat': ((24, -22, 3.2), (3, -2, 3.0), 26)}


# ================================================================ POST OFFICE (S2E29)
def _hand(loc, held=True):
    """a grey frozen hand poking out of a mailbag slit, holding an envelope (drawn big so it reads at a glance)."""
    g = tm('ghand', (0.55, 0.72, 0.82), emit=(0.25, 0.4, 0.5), estr=0.6); x, y, z = loc; k = 1.9
    L.sphere(0.13 * k, (x, y, z), g, scale=(1.0, 0.8, 0.6))
    for i, dx in enumerate((-0.09, -0.03, 0.03, 0.09)):
        L.box((0.04 * k, 0.04 * k, (0.17 + 0.02 * (i % 2)) * k), (x + dx * k, y - 0.08, z + 0.15 * k), g, rot=(0.25, 0, dx * 3))
    L.box((0.045 * k, 0.04 * k, 0.1 * k), (x - 0.16 * k, y - 0.05, z + 0.05 * k), g, rot=(0, 0.5, 0))
    if held:
        L.box((0.62, 0.03, 0.42), (x + 0.04, y - 0.2, z + 0.4), tm('env', (0.98, 0.96, 0.88)), rot=(0.1, 0, 0.18))
        L.box((0.4, 0.02, 0.05), (x + 0.04, y - 0.22, z + 0.42), tm('envink', (0.75, 0.08, 0.08)), rot=(0.1, 0, 0.18))
        L.box((0.3, 0.02, 0.04), (x + 0.04, y - 0.22, z + 0.33), tm('envink', (0.75, 0.08, 0.08)), rot=(0.1, 0, 0.18))

def _po_hall(mood='night'):
    day = mood == 'lit'; warm = mood == 'warm'; hand = mood in ('hand', 'open'); lamp_on = mood in ('lamp', 'hand', 'warm', 'open')
    light('day' if day else 'night')
    floor = tm('pofloor', (0.55, 0.36, 0.2))
    L.box((14, 16, 0.1), (0, 8, -0.05), floor)
    wall = tm('powall', (0.42, 0.5, 0.42))
    wood = tm('powood', (0.45, 0.28, 0.15)); dwood = tm('podwood', (0.3, 0.18, 0.1))
    L.box((0.4, 16, 4.2), (-7.2, 8, 2.1), wall); L.box((0.4, 16, 4.2), (7.2, 8, 2.1), wall)
    L.box((14.8, 0.4, 4.2), (0, 16.2, 2.1), wall)
    # front wall with an open doorway (x -1.2..1.2)
    L.box((5.9, 0.4, 4.2), (-4.15, -0.2, 2.1), wall); L.box((5.9, 0.4, 4.2), (4.15, -0.2, 2.1), wall); L.box((2.4, 0.4, 1.4), (0, -0.2, 3.5), wall)
    L.box((14.8, 16.8, 0.3), (0, 8, 4.35), tm('poceil', (0.3, 0.2, 0.14)))
    for y in (3, 7, 11, 15): L.box((14, 0.4, 0.4), (0, y, 4.0), dwood)
    L.box((0.18, 0.3, 2.8), (-1.25, -0.2, 1.4), dwood); L.box((0.18, 0.3, 2.8), (1.25, -0.2, 1.4), dwood); L.box((2.7, 0.3, 0.18), (0, -0.2, 2.8), dwood)
    glare = (0.65, 0.78, 1.0)
    L.box((2.4, 0.1, 2.8), (0, -0.55, 1.4), tm('poglare', glare, emit=glare, estr=(1.4 if not day else 3.0)))
    L.box((2.6, 1.6, 0.8), (0, -1.0, 0.4), tm('podrift', (0.93, 0.95, 0.98)))
    L.box((0.9, 0.06, 2.6), (1.9, 0.9, 1.4), tm('podoor', (0.4, 0.24, 0.12)), rot=(0, 0, 1.2))   # door leaf swung open
    L.cyl(0.04, 1.2, (-1.0, 0.5, 0.6), tm('shovel', (0.55, 0.55, 0.6)), rot=(0, 0.2, 0))          # the shovel wedging the door
    # windows (glowing snow-blue) left + right
    for x in (-7.0, 7.0):
        for yy in (4.5, 11.5):
            L.box((0.12, 2.0, 1.7), (x, yy, 2.2), tm('powin', glare, emit=glare, estr=(1.7 if not day else 3.0)))
            L.box((0.16, 0.12, 1.8), (x, yy, 2.2), dwood); L.box((0.16, 2.1, 0.12), (x, yy, 2.2), dwood)
            L.box((0.3, 2.2, 0.15), (x * 0.99, yy, 1.3), tm('posill', (0.93, 0.95, 0.98)))
    # counter across the middle, with a hatch gap on the left
    L.box((9.0, 1.1, 1.1), (3.0, 9.0, 0.55), wood); L.box((9.4, 1.4, 0.1), (3.0, 9.0, 1.15), dwood)
    L.box((1.2, 1.4, 0.06), (-2.2, 9.0, 1.05), tm('poflap', (0.35, 0.2, 0.12)))
    for x in (-1.2, 1.6, 4.4, 7.0):
        L.box((0.08, 0.04, 0.9), (x, 8.45, 0.55), dwood)
    # brass bars window on the counter
    for x in (0.2, 0.9, 1.6, 2.3):
        L.box((0.04, 0.04, 1.0), (x, 9.0, 1.7), tm('brass', (0.8, 0.62, 0.2)))
    L.box((2.6, 0.06, 0.06), (1.25, 9.0, 2.2), tm('brass', (0.8, 0.62, 0.2)))
    # rule taped to the counter front + sign above
    L.box((1.9, 0.03, 0.8), (3.2, 8.42, 0.75), tm('rulepaper', (0.97, 0.95, 0.85)))
    L.text('NOTHING IS', (3.2, 8.4, 0.95), (0, -1, 0), 0.14, tm('ruleink', (0.7, 0.08, 0.08)), font=L.FONT)
    L.text('DELIVERED', (3.2, 8.4, 0.78), (0, -1, 0), 0.14, tm('ruleink', (0.7, 0.08, 0.08)), font=L.FONT)
    L.text('AFTER DARK', (3.2, 8.4, 0.6), (0, -1, 0), 0.14, tm('ruleink', (0.7, 0.08, 0.08)), font=L.FONT)
    L.box((3.6, 0.1, 0.7), (0, 0.05, 3.3), tm('posign', (0.75, 0.1, 0.1), emit=((0.9, 0.2, 0.2) if lamp_on else None), estr=0.5))
    L.text('POST OFFICE', (0, 0.12, 3.3), (0, 1, 0), 0.32, tm('posignink', (0.97, 0.95, 0.85)), font=L.FONT)
    # pigeonholes on the back wall (rows of tiny boxes) + right wall
    BT = Batch()
    for y0, x0 in ((15.9, None),):
        for r in range(5):
            for c in range(14):
                x = -6.3 + c * 0.9
                BT.box((0.85, 0.5, 0.44), (x, 15.6, 0.7 + r * 0.55), dwood)
                BT.box((0.62, 0.06, 0.3), (x, 15.38, 0.7 + r * 0.55), tm('lt', (0.95, 0.93, 0.85)))
    BT.flush()
    # sorting table behind the counter, bunk of mail sacks, parcel boxes
    L.box((3.0, 1.4, 0.1), (-3.5, 12.5, 0.9), wood)
    for lx in (-4.8, -2.2):
        for ly in (11.9, 13.1): L.box((0.1, 0.1, 0.9), (lx, ly, 0.45), wood)
    for k, (bx, by) in enumerate(((-5.6, 7.2), (5.9, 4.0), (-1.8, 5.5), (4.6, 2.3), (-6.0, 4.0))):
        L.box((0.8, 0.7, 0.5), (bx, by, 0.25), tm('parcel', (0.7, 0.52, 0.3)), rot=(0, 0, k * 0.4))
        L.box((0.82, 0.12, 0.02), (bx, by, 0.51), tm('tape', (0.85, 0.7, 0.4)), rot=(0, 0, k * 0.4))
    sack = tm('sackc', (0.46, 0.38, 0.27))
    for sx, sy in ((-6.0, 13.8), (-5.2, 14.2), (-4.4, 13.9)):
        L.sphere(0.5, (sx, sy, 0.45), sack, scale=(1, 0.9, 0.9))
    L.sphere(0.5, (-5.5, 13.0, 0.35), tm('sleepbag', (0.4, 0.45, 0.55)), scale=(1.1, 1.9, 0.6))
    # red post box by the door, parcel hatch (chute) in the left wall, wall clock
    L.cyl(0.4, 1.4, (-5.6, 1.6, 0.7), tm('postbox', (0.75, 0.12, 0.12)), verts=16); L.box((0.5, 0.08, 0.08), (-5.6, 1.18, 1.1), tm('slot', (0.1, 0.1, 0.1)))
    L.box((0.12, 1.1, 0.85), (-6.95, 11.0, 1.1), tm('hatchf', (0.55, 0.57, 0.6)))
    L.box((0.06, 0.8, 0.06), (-6.88, 11.0, 1.55), tm('hatchh', (0.9, 0.9, 0.9)))
    L.cyl(0.45, 0.08, (0, 15.7, 3.4), tm('clockf', (0.95, 0.93, 0.85)), rot=(math.pi / 2, 0, 0))
    L.box((0.04, 0.05, 0.34), (0, 15.63, 3.5), tm('hand', (0.05, 0.05, 0.05))); L.box((0.26, 0.05, 0.04), (0.1, 15.63, 3.4), tm('hand', (0.05, 0.05, 0.05)))
    # the mailbag on the counter
    sx, sy, sz = 3.9, 9.0, 1.2
    L.sphere(0.55, (sx, sy, sz + 0.5), sack, scale=(0.9, 0.78, 1.15))
    L.cyl(0.22, 0.4, (sx, sy, sz + 1.25), sack, verts=12); L.cyl(0.26, 0.05, (sx, sy, sz + 1.12), tm('cord', (0.75, 0.1, 0.1)), verts=12)
    L.box((0.2, 0.04, 0.14), (sx - 0.3, sy - 0.42, sz + 0.3), tm('tag', (0.9, 0.85, 0.6)), rot=(0, 0, 0.15))
    if hand:
        L.box((0.5, 0.05, 0.08), (sx, sy - 0.44, sz + 0.7), tm('slit', (0.03, 0.03, 0.03)), rot=(0, 0, 0.1))
        _hand((sx, sy - 0.5, sz + 0.62))
    # letters scattered on the counter and floor
    ps = tm('paper', (0.97, 0.95, 0.9)); rr = _rnd.Random(4)
    for i in range(40):
        L.box((0.26, 0.18, 0.008), (rr.uniform(-5.5, 5.5), rr.uniform(1.6, 8.0), 0.012 + i * 0.0002), ps, rot=(0, 0, rr.uniform(0, 3.1)))
    for i in range(7):
        L.box((0.26, 0.18, 0.008), (rr.uniform(0.4, 6.5), rr.uniform(8.7, 9.3), 1.215 + i * 0.001), ps, rot=(0, 0, rr.uniform(0, 3.1)))
    # a hanging lantern over the counter
    if lamp_on:
        L.cyl(0.14, 0.3, (3.0, 8.0, 3.6), tm('lant', (0.2, 0.2, 0.2), emit=(1, 0.8, 0.45), estr=3.0), verts=10)
        lamp((3.0, 7.9, 3.4), 140, (1, 0.75, 0.4), 0.5)
    # lights
    if day:
        area((0, 8, 4.1), (0, 0, 0), 1500, 14, (1, 0.92, 0.78))
    elif warm:
        area((0, 8, 4.1), (0, 0, 0), 350, 12, (0.9, 0.3, 0.25)); lamp((2.0, 5.0, 2.0), 160, (1, 0.35, 0.2), 1.2)
    else:
        area((0, 8, 4.1), (0, 0, 0), 420, 14, (0.5, 0.58, 1.0))
        area((0, -0.5, 1.8), (math.pi / 2, 0, 0), 260, 5, (0.6, 0.72, 1.0))

@register('po_hall')
def po_hall(mood='night'): _po_hall(mood)

def _po_building(mood='night', lit=False):
    light(mood)
    snow_ground(); mountains()
    wall = tm('powallx', (0.72, 0.36, 0.28))
    L.box((14, 10, 6), (0, 10, 3), wall)
    L.box((15, 11, 0.5), (0, 10, 6.3), tm('porsnow', (0.93, 0.95, 0.98)))
    L.box((15, 6, 0.5), (0, 7.2, 6.7), tm('porsnow', (0.93, 0.95, 0.98)), rot=(0.3, 0, 0))
    L.box((3.0, 0.3, 3.6), (0, 4.9, 1.8), tm('podark', (0.08, 0.1, 0.16), emit=((1.0, 0.8, 0.45) if lit else (0.35, 0.45, 0.7)), estr=(1.8 if lit else 0.5)))
    L.box((4.4, 0.4, 0.7), (0, 4.7, 4.1), tm('posignx', (0.75, 0.1, 0.1), emit=((0.9, 0.2, 0.2) if lit else None), estr=0.6))
    L.text('POST', (0, 4.45, 4.1), (0, -1, 0), 0.5, tm('posignink', (0.97, 0.95, 0.85)), font=L.FONT)
    for x in (-5, 5): L.box((2.0, 0.2, 1.7), (x, 4.95, 2.6), tm('powinx', (0.5, 0.6, 0.9), emit=((1, 0.8, 0.45) if lit else (0.5, 0.6, 0.9)), estr=(1.6 if lit else 0.2)))
    L.box((3.4, 1.8, 1.0), (-5.8, 3.4, 0.5), tm('drift', (0.93, 0.95, 0.98))); L.box((3.0, 1.6, 0.9), (5.5, 3.4, 0.45), tm('drift', (0.93, 0.95, 0.98)))
    L.cyl(0.4, 1.4, (-8.5, 1.5, 0.7), tm('postbox', (0.75, 0.12, 0.12)), verts=16)
    L.truck('mail', (11, -6, 0), math.radians(160), (0.8, 0.1, 0.1)) if lit is None else None
    for x in (-26, -18, 20, 28): pine((x, 12, 0), 7)
    for x in (-12, 14): car_snow('c%d' % x, (x, -6, 0), 0.2, (0.3, 0.35, 0.5))
    if lit: area((0, -6, 2.8), (math.pi / 2, 0, 0), 450, 14, (1, 0.9, 0.7))

@register('po_ext')
def po_ext(mood='night'): _po_building('night' if mood not in ('dusk', 'snow') else mood, lit=False)

@register('po_ext_lit')
def po_ext_lit(mood='night'): _po_building('night', lit=True)

@register('po_ext_dusk')
def po_ext_dusk(mood='dusk'): _po_building('dusk', lit=False)

@register('po_back')
def po_back(mood='night'):
    """the alley outside the parcel hatch: wall, steel chute, deep drift."""
    light('night')
    snow_ground(); mountains()
    wall = tm('powallx', (0.72, 0.36, 0.28))
    L.box((0.5, 14, 6), (-0.25, 8, 3), wall)
    L.box((0.1, 1.3, 1.0), (0.05, 8, 1.2), tm('hatchf', (0.55, 0.57, 0.6)))
    L.box((1.0, 1.3, 0.12), (0.5, 8, 0.7), tm('chute', (0.6, 0.62, 0.66)), rot=(0, 0.5, 0))
    L.box((6, 14, 0.7), (4.0, 8, 0.35), tm('drift', (0.93, 0.95, 0.98)))
    L.box((2.0, 2.0, 1.2), (2.4, 8, 0.6), tm('drift', (0.93, 0.95, 0.98)))
    for x in (14, 22): pine((x, 4, 0), 7)
    area((4, 8, 6), (0, 0, 0), 200, 14, (0.6, 0.7, 1.0))
    lamp((1.0, 8, 2.4), 90, (1, 0.7, 0.4), 0.6)

CAMS['po_hall'] = {
    'wide': ((-6.2, 14.6, 3.7), (1.0, 3, 1.3), 22), 'counter': ((0.0, 5.0, 1.7), (3.6, 9.0, 1.4), 34), 'sack': ((2.2, 5.4, 2.0), (3.9, 8.7, 2.0), 36),
    'door': ((0, 7.5, 1.9), (0, 0, 1.7), 28), 'pigeon': ((0.5, 8.0, 2.0), (0, 15.8, 1.8), 30), 'top': ((0, 3.5, 4.0), (0, 11, 0.4), 30),
    'low': ((0, 3, 0.6), (0, 12, 1.2), 24), 'hatch': ((-1.0, 7.4, 1.9), (-6.9, 11.0, 1.1), 26), 'bunk': ((1.4, 10.4, 2.3), (-4.4, 13.0, 0.9), 30),
    'lampc': ((1.6, 6.4, 1.8), (3.3, 9.0, 1.4), 36), 'back': ((6.2, 14.5, 3.4), (-2, 4, 1.4), 24), 'behind': ((-3.6, 14.6, 2.7), (3.2, 9.4, 1.3), 27),
    'floor': ((-2, 3.2, 1.4), (2, 9, 0.1), 32), 'side': ((-6.5, 5, 2.2), (3, 9, 1.2), 26),
}
CAMS['po_back'] = {'wide': ((9, 3, 3.0), (0, 8, 1.0), 28), 'hatch': ((4.6, 5.6, 2.4), (0.3, 8, 1.0), 32), 'low': ((7.0, 5.0, 2.0), (0, 8, 1.2), 26), 'top': ((4, 8, 8), (0, 8, 0.5), 30)}
for _n in ('po_ext', 'po_ext_lit', 'po_ext_dusk'):
    CAMS[_n] = {'wide': ((-20, -16, 6), (0, 8, 3), 26), 'front': ((0, -9, 2.2), (0, 5, 3.0), 30), 'door': ((-1, -1, 1.8), (0.4, 5, 1.8), 34),
                'aerial': ((0, -22, 20), (0, 8, 2), 30), 'low': ((4, -6, 0.6), (0, 5, 3.0), 24), 'road': ((-22, -8, 1.8), (0, 5, 3), 30)}


# ================================================================ ICE-LOCKED SHIP (S2E23)
def _ship(mood='night', hatch_open=False):
    light('night' if mood not in ('dusk',) else 'dusk')
    ice = tm('seaice', (0.78, 0.88, 0.98)); snow = tm('snow', (0.93, 0.95, 0.98))
    L.plane((900, 900), (0, 0, 0), ice)
    random.seed(23)
    for i in range(26):                       # pressure-ridge slabs + floes around the hull
        side = random.choice((-1, 1)); x = side * random.uniform(7.5, 20); y = random.uniform(-6, 62)
        L.box((random.uniform(1.5, 4.5), random.uniform(1.2, 3.5), random.uniform(0.5, 1.6)), (x, y, 0.35), tm('slab', (0.62, 0.78, 0.95)),
              rot=(random.uniform(-.3, .3), random.uniform(-.3, .3), random.uniform(0, 3)))
    for i in range(10):
        L.box((random.uniform(3, 7), random.uniform(2, 5), random.uniform(0.6, 1.2)), (random.uniform(-40, 40), random.uniform(70, 160), 0.3), tm('slab', (0.72, 0.85, 0.98)),
              rot=(random.uniform(-.2, .2), random.uniform(-.2, .2), random.uniform(0, 3)))
    rust = tm('rusthull', (0.55, 0.24, 0.13)); rust2 = tm('rusthull2', (0.42, 0.18, 0.1))
    L.box((12, 48, 6.2), (0, 24, 2.0), rust)
    L.box((8.5, 8.5, 6.2), (0, 48, 2.0), rust, rot=(0, 0, math.pi / 4))
    L.box((12.1, 48, 0.6), (0, 24, -0.2), rust2); L.box((12.2, 48, 0.5), (0, 24, 4.2), tm('hullstripe', (0.7, 0.62, 0.5)))
    deck = tm('deckm', (0.3, 0.2, 0.17))
    L.box((11.8, 48, 0.2), (0, 24, 5.1), deck); L.box((8.4, 8.4, 0.2), (0, 48, 5.13), deck, rot=(0, 0, math.pi / 4))
    L.box((11.2, 43, 0.12), (0, 22, 5.22), snow); L.box((7.6, 7.6, 0.12), (0, 48, 5.30), snow, rot=(0, 0, math.pi / 4))
    rail = tm('railm', (0.55, 0.28, 0.16))
    for sx in (-1, 1):                         # bulwark + rail
        L.box((0.18, 48, 1.0), (sx * 5.85, 24, 5.7), rust2); L.box((0.3, 48, 0.12), (sx * 5.85, 24, 6.26), snow)
        for y in range(1, 48, 3): L.box((0.1, 0.1, 0.9), (sx * 5.7, y, 6.3), rail)
        L.box((0.07, 48, 0.07), (sx * 5.7, 24, 6.7), rail); L.box((0.07, 48, 0.07), (sx * 5.7, 24, 6.2), rail)
        L.box((8.5, 0.18, 1.0), (sx * 3, 51, 5.7), rust2, rot=(0, 0, -sx * math.pi / 4)); L.box((8.5, 0.07, 0.07), (sx * 3, 51, 6.7), rail, rot=(0, 0, -sx * math.pi / 4))
    # superstructure at the stern
    wall = tm('ssw', (0.78, 0.78, 0.74)); roofm = tm('ssr', (0.3, 0.32, 0.36))
    L.box((11, 9, 6), (0, 6.5, 8.2), wall); L.box((9.5, 7, 3.2), (0, 6.5, 12.8), wall); L.box((10, 7.6, 0.4), (0, 6.5, 14.6), snow)
    L.box((11.2, 9.2, 0.3), (0, 6.5, 11.3), snow)
    lit = mood in ('night', 'dusk')
    L.box((9.0, 0.12, 1.3), (0, 10.0, 12.9), tm('brwin', (0.12, 0.16, 0.22), emit=(1.0, 0.72, 0.35), estr=2.2))
    for x in (-4, -2, 2, 4): L.box((1.0, 0.12, 1.0), (x, 11.05, 8.7), tm('dkwin', (0.1, 0.12, 0.18), emit=(0.45, 0.6, 0.9), estr=0.25))
    L.box((1.6, 0.12, 2.4), (0, 11.05, 7.0), tm('dkdoor', (0.5, 0.22, 0.12)))
    L.cyl(1.5, 4.2, (0, 3.2, 16.8), tm('funnel', (0.75, 0.12, 0.1)), verts=20); L.cyl(1.55, 0.7, (0, 3.2, 18.8), tm('funneltop', (0.08, 0.08, 0.1)), verts=20)
    L.cyl(0.15, 9, (0, 6.5, 19.2), tm('mast', (0.35, 0.35, 0.38)), verts=8)
    L.sphere(0.22, (0, 6.5, 23.8), tm('redlight', (1, 0.1, 0.1), emit=(1, 0.1, 0.1), estr=5.0))
    # derricks
    for y, mx in ((18, 4.2), (40, -4.2)):
        sg = 1 if mx > 0 else -1
        L.cyl(0.28, 9, (mx, y, 9.6), tm('derrick', (0.5, 0.5, 0.52)), verts=10)
        L.cyl(0.14, 9, (mx - sg * 3.0, y, 11.0), tm('derrick', (0.5, 0.5, 0.52)), rot=(0, sg * 0.9, 0), verts=8)
    # cargo hatch amidships
    cm = tm('coaming', (0.22, 0.25, 0.3))
    if hatch_open:
        for (s, loc) in (((8.2, 0.4, 1.1), (0, 24.2, 5.8)), ((8.2, 0.4, 1.1), (0, 35.8, 5.8)), ((0.4, 12, 1.1), (-4.0, 30, 5.8)), ((0.4, 12, 1.1), (4.0, 30, 5.8))):
            L.box(s, loc, cm)
        L.box((7.6, 11.4, 0.1), (0, 30, 5.25), tm('holdglow', (1.0, 0.5, 0.15), emit=(1.0, 0.35, 0.08), estr=0.35))
        L.box((7.6, 4.0, 0.3), (0.6, 38.8, 5.9), tm('cover', (0.3, 0.4, 0.5)), rot=(0.05, 0, 0.1))
        lamp((0, 30, 8.0), 220, (1.0, 0.6, 0.3), 1.5)
    else:
        L.box((8.2, 12.2, 1.1), (0, 30, 5.8), cm); L.box((7.6, 11.6, 0.2), (0, 30, 6.4), tm('cover', (0.3, 0.4, 0.5))); L.box((7.4, 11.4, 0.15), (0, 30, 6.56), snow)
    # portholes on both sides, one warm and lit (the Captain's lamp)
    for y in range(4, 47, 4):
        for sx in (-1, 1):
            on = (sx == 1 and y == 24)
            L.cyl(0.42 if on else 0.32, 0.22, (sx * 6.05, y, 2.9), tm('portlit' if on else 'portdk', (1, 0.75, 0.4) if on else (0.1, 0.13, 0.2), emit=((1, 0.62, 0.2) if on else None), estr=(1.6 if on else 1.0)), rot=(0, math.pi / 2, 0), verts=16)
            if on: L.cyl(0.55, 0.12, (sx * 6.0, y, 2.9), L.mat('brass', (0.55, 0.45, 0.2), 0.3, 0.6), rot=(0, math.pi / 2, 0), verts=16)
    if hatch_open is False: lamp((8.5, 24, 3.0), 70, (1, 0.7, 0.4), 1.0)
    # boarding ladder on the starboard hull
    lad = L.mat('ladder', (0.55, 0.58, 0.62), 0.5, 0.5)
    L.box((0.08, 0.08, 6.3), (6.15, 27.7, 3.15), lad); L.box((0.08, 0.08, 6.3), (6.15, 28.3, 3.15), lad)
    for k in range(14): L.box((0.08, 0.6, 0.07), (6.15, 28.0, 0.35 + k * 0.45), lad)
    # icicles on rails
    random.seed(4)
    for i in range(30):
        sx = random.choice((-1, 1)); y = random.uniform(3, 46)
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.09, depth=random.uniform(.5, 1.5), location=(sx * 5.95, y, 5.4), rotation=(math.pi, 0, 0))
        bpy.context.active_object.data.materials.append(tm('icicle', (0.8, 0.92, 1.0)))
    # moon
    L.sphere(7, (-120, 230, 120), tm('moon', (0.95, 0.97, 1), emit=(0.9, 0.95, 1.0), estr=4.0))
    area((0, 24, 30), (0, 0, 0), 9000, 40, (0.55, 0.65, 1.0))
    area((0, 30, 12), (0, 0, 0), 2500, 30, (0.6, 0.7, 1.0))

@register('sh_ext')
def sh_ext(mood='night'): _ship(mood, False)
@register('sh_ext_open')
def sh_ext_open(mood='night'): _ship(mood, True)

_SH = {
    'wide': ((-36, -16, 13), (0, 26, 6), 26), 'hull': ((15, 15, 2.6), (6, 25, 3.2), 32), 'ladder': ((12.5, 19, 3.6), (5.6, 28, 5.6), 30),
    'deck': ((0, 14, 8.2), (0, 44, 6.5), 28), 'deckback': ((0, 44, 8.2), (0, 14, 8.5), 28), 'bow': ((0, 38, 7.2), (0, 52, 6.3), 32),
    'low': ((2, 18, 5.6), (0, 38, 6.6), 26), 'aerial': ((0, -14, 70), (0, 28, 0), 30), 'hatch': ((6, 22, 8.2), (0, 30, 5.6), 30),
    'ice': ((14, 38, 1.6), (0, 26, 4.5), 24), 'port': ((-16, 24, 3.4), (-6, 26, 5), 30), 'stern': ((-10, -10, 8), (0, 10, 10), 28),
    'rail': ((2.4, 46, 7.4), (5.0, 12, 6.0), 28), 'cabin': ((3, 18, 6.6), (0, 10.5, 8.5), 30), 'ice2': ((16, 4, 1.8), (4, 24, 4.2), 26),
}
CAMS['sh_ext'] = dict(_SH); CAMS['sh_ext_open'] = dict(_SH)

@register('sh_mess')
def sh_mess(mood='night'):
    cold = mood == 'cold'
    light('night')
    wall = tm('mwall', (0.34, 0.4, 0.38)); wall2 = tm('mwall2', (0.28, 0.33, 0.32))
    L.box((8.4, 8, 0.1), (0, 3.4, -0.05), tm('mfloor', (0.22, 0.17, 0.14)))
    L.box((0.2, 8, 3.0), (-4.2, 3.4, 1.5), wall); L.box((0.2, 8, 3.0), (4.2, 3.4, 1.5), wall)
    L.box((8.4, 0.2, 3.0), (0, 7.4, 1.5), wall2); L.box((8.4, 0.2, 3.0), (0, -0.6, 1.5), wall2)
    L.box((8.4, 8, 0.2), (0, 3.4, 3.0), tm('mceil', (0.25, 0.28, 0.27)))
    L.box((8.4, 0.12, 0.3), (0, 7.28, 0.15), tm('mbase', (0.16, 0.18, 0.18)))
    # rule painted on the back wall
    pw = tm('paint', (0.95, 0.92, 0.8), emit=(0.95, 0.92, 0.8), estr=0.5)
    L.text('COUNT THE CREW AT DAWN.', (0, 7.27, 2.4), (0, -1, 0), 0.42, pw, font=L.FONT)
    L.text('ELEVEN. IF TEN - SOMEONE IS INSIDE.', (0, 7.27, 1.8), (0, -1, 0), 0.3, tm('paintred', (0.95, 0.25, 0.18), emit=(0.95, 0.25, 0.18), estr=0.5), font=L.FONT)
    # porthole + frost
    L.cyl(0.5, 0.2, (-3.2, 7.2, 0.95), tm('mport', (0.55, 0.62, 0.8), emit=(0.5, 0.6, 0.9), estr=0.8), rot=(math.pi / 2, 0, 0), verts=20)
    L.cyl(0.62, 0.12, (-3.2, 7.2, 0.95), L.mat('mbrass', (0.55, 0.45, 0.2), 0.3, 0.6), rot=(math.pi / 2, 0, 0), verts=20)
    # long table with twelve cups and plates
    wood = tm('mtable', (0.5, 0.33, 0.18))
    L.box((1.5, 4.2, 0.1), (0, 3.9, 0.9), wood)
    for lx in (-0.6, 0.6):
        for ly in (2.2, 5.6): L.box((0.1, 0.1, 0.9), (lx, ly, 0.45), wood)
    plate = tm('plate', (0.9, 0.92, 0.95)); cup = L.mat('cupm', (0.72, 0.78, 0.8), 0.3, 0.6)
    for i in range(6):
        for sx in (-1, 1):
            L.cyl(0.17, 0.03, (sx * 0.42, 2.45 + i * 0.62, 0.97), plate, verts=14)
            L.cyl(0.07, 0.1, (sx * 0.42 + sx * 0.0, 2.45 + i * 0.62 + 0.2, 1.0), cup, verts=10)
    for i in range(6):
        for sx in (-1, 1):
            L.box((0.45, 0.4, 0.06), (sx * 1.2, 2.45 + i * 0.62, 0.55), tm('stool', (0.38, 0.25, 0.14)))
            L.box((0.08, 0.08, 0.5), (sx * 1.2, 2.45 + i * 0.62, 0.27), tm('stool', (0.38, 0.25, 0.14)))
    # oil lamp (the only warm light) + stove
    L.cyl(0.14, 0.26, (0, 4.1, 1.08), L.mat('lampb', (0.55, 0.45, 0.2), 0.3, 0.6), verts=12)
    L.sphere(0.12, (0, 4.1, 1.32), tm('lampg', (1, 0.8, 0.4), emit=(1, 0.75, 0.3), estr=(0.6 if cold else 7.0)))
    L.box((1.0, 1.0, 1.2), (3.3, 6.5, 0.6), tm('stove', (0.1, 0.1, 0.12))); L.cyl(0.12, 2, (3.3, 6.7, 2.2), tm('stovep', (0.2, 0.2, 0.22)), verts=10)
    L.box((0.5, 0.04, 0.3), (3.3, 5.98, 0.5), tm('stoveglow', (1, 0.4, 0.1), emit=(1, 0.45, 0.1), estr=(0.0 if cold else 2.5)))
    # bunk with a blanket (Captain's bed) on the left
    L.box((1.1, 2.2, 0.35), (-3.4, 3.0, 0.5), tm('bunk', (0.45, 0.3, 0.17))); L.box((1.0, 1.8, 0.2), (-3.4, 3.1, 0.78), tm('blanket', (0.55, 0.15, 0.15)))
    # steel door (right wall, toward you) with a frosted window
    L.box((0.1, 1.1, 2.2), (4.05, 1.2, 1.1), tm('mdoor', (0.45, 0.2, 0.12))); L.box((0.06, 0.4, 0.4), (4.0, 1.2, 1.7), tm('doorwin', (0.6, 0.7, 0.9), emit=(0.5, 0.65, 0.95), estr=0.5))
    if cold: area((0, 4, 2.9), (0, 0, 0), 900, 7, (0.55, 0.65, 1.0)); lamp((0, 4.1, 1.5), 40, (1, 0.75, 0.4), 0.5)
    else:
        lamp((0, 4.1, 1.5), 120, (1, 0.75, 0.4), 0.5); area((0, 4, 2.9), (0, 0, 0), 150, 6, (1, 0.8, 0.55)); lamp((3.3, 6.0, 0.6), 40, (1, 0.5, 0.2), 0.4)
CAMS['sh_mess'] = {
    'wide': ((3.8, 0.1, 2.3), (-1.0, 5.2, 1.0), 20), 'table': ((0, 0.4, 1.7), (0, 5, 0.95), 26), 'lamp': ((0.9, 2.2, 1.4), (0, 4.6, 1.55), 30),
    'wall': ((0, 2.4, 1.8), (0, 7.3, 1.9), 26), 'door': ((-2.6, 2.8, 1.6), (4.1, 1.2, 1.4), 30), 'bunk': ((3.0, 0.5, 1.7), (-2.4, 3.4, 1.2), 30),
    'low': ((0.6, 1.0, 0.5), (0, 5.4, 1.6), 24), 'top': ((0, 3.5, 2.8), (0, 4.6, 0.6), 30), 'stove': ((-0.5, 3.0, 1.6), (3.3, 6.2, 0.8), 30),
    'port': ((-1.6, 3.8, 1.4), (-3.2, 7.2, 0.95), 32),
}

@register('sh_hold')
def sh_hold(mood='night'):
    light('night')
    rust = tm('hrust', (0.38, 0.18, 0.11)); rust2 = tm('hrust2', (0.3, 0.15, 0.1))
    L.box((14, 26, 0.1), (0, 11, -0.05), tm('hfloor', (0.2, 0.15, 0.12)))
    L.box((0.3, 26, 9), (-7, 11, 4.5), rust); L.box((0.3, 26, 9), (7, 11, 4.5), rust)
    L.box((14, 0.3, 9), (0, 24, 4.5), rust2); L.box((14, 0.3, 9), (0, -2, 4.5), rust2)
    # ceiling with a hatch opening over y=9..13
    L.box((14, 11, 0.3), (0, 3.5, 9), rust2); L.box((14, 12, 0.3), (0, 19, 9), rust2); L.box((4.5, 4, 0.3), (-4.75, 11, 9), rust2); L.box((4.5, 4, 0.3), (4.75, 11, 9), rust2)
    L.box((5, 4.4, 0.1), (0, 11, 9.4), tm('hskyglow', (0.5, 0.6, 0.9), emit=(0.5, 0.62, 0.95), estr=1.6))
    # drums in rows, ladder to the hatch, a hot-plate and chair in the corner
    drum = tm('drum', (0.2, 0.3, 0.5)); drum2 = tm('drum2', (0.5, 0.15, 0.12))
    for col, x in enumerate((-5.6, -4.4, 4.4, 5.6)):
        for r in range(9):
            y = 0.6 + r * 2.6
            if 8 < y < 14 and abs(x) < 6: pass
            L.cyl(0.5, 1.1, (x, y, 0.55), drum if (col + r) % 2 else drum2, verts=14)
            if r % 2 == 0: L.cyl(0.5, 1.1, (x, y, 1.65), drum2 if (col + r) % 2 else drum, verts=14)
    lad = L.mat('hladder', (0.55, 0.58, 0.62), 0.5, 0.5)
    L.box((0.08, 0.08, 9), (-0.35, 9.2, 4.5), lad); L.box((0.08, 0.08, 9), (0.35, 9.2, 4.5), lad)
    for k in range(19): L.box((0.7, 0.07, 0.07), (0, 9.2, 0.3 + k * 0.46), lad)
    L.box((1.4, 1.0, 0.5), (4.0, 19.5, 0.25), tm('plate', (0.18, 0.18, 0.2))); L.box((1.0, 0.7, 0.04), (4.0, 19.5, 0.52), tm('hotplate', (1, 0.4, 0.1), emit=(1, 0.42, 0.1), estr=4.0))
    L.box((0.5, 0.5, 0.5), (2.7, 19.5, 0.25), tm('hchair', (0.4, 0.27, 0.15))); L.box((0.5, 0.08, 0.6), (2.7, 19.8, 0.7), tm('hchair', (0.4, 0.27, 0.15)))
    L.box((0.3, 0.3, 0.25), (4.9, 19.5, 0.12), L.mat('flask', (0.55, 0.58, 0.6), 0.4, 0.6))
    L.box((0.9, 0.9, 0.5), (-1.0, 4.0, 0.25), tm('crate', (0.5, 0.38, 0.2)))
    area((0, 11, 8.4), (0, 0, 0), 1800, 5, (0.55, 0.65, 1.0))
    lamp((4.0, 19.2, 1.2), 200, (1, 0.5, 0.2), 0.8); lamp((-6.3, 4, 5.0), 160, (1, 0.5, 0.2), 0.6); lamp((6.3, 14, 5.0), 160, (1, 0.5, 0.2), 0.6)
    area((0, 12, 4), (0, 0, 0), 260, 14, (0.6, 0.55, 0.5))
CAMS['sh_hold'] = {
    'wide': ((0, -1.4, 3.2), (0, 14, 1.4), 22), 'ladder': ((-2.6, 3.4, 1.8), (0, 9.2, 4.0), 28), 'plate': ((0.0, 14.5, 1.8), (4.0, 19.5, 0.7), 32),
    'down': ((0, 6.5, 8.0), (0, 12, 0.5), 30), 'up': ((0.4, 6.0, 0.6), (0, 11, 9.0), 26), 'back': ((0, 23.4, 2.6), (0, 8, 1.2), 22), 'drums': ((-2.0, 2.0, 1.6), (-5, 14, 1.0), 26),
    'corner': ((-1.0, 14.0, 2.0), (4.0, 19.5, 0.8), 32),
}
