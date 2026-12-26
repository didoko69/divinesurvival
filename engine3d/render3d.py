"""Render one background still per unique (set, mood, cam, actors) for an episode.
Run from work/<ep>/ with Blender's python module:  python3 render3d.py
Reads timeline.json (from tl.py). Writes bg/<key>.png and shotmap.json (shot index -> png)."""
import sys, os, json, math, hashlib, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TL = json.load(open('timeline.json'))
os.makedirs('bg', exist_ok=True)

def key_of(s):
    k = json.dumps([s.get('set'), s.get('mood'), s.get('cam'), s.get('actors')], sort_keys=True)
    return hashlib.md5(k.encode()).hexdigest()[:12]

jobs = {}
shotmap = {}
for i, s in enumerate(TL):
    if s.get('set') in (None, 'card'):
        continue
    k = key_of(s)
    shotmap[i] = f'bg/{k}.png'
    sh = os.environ.get('SHARD')
    if sh and int(k, 16) % int(sh.split('/')[1]) != int(sh.split('/')[0]):
        continue
    if os.environ.get('ONLY') and str(i) not in os.environ['ONLY'].split(','):
        continue
    if not os.path.exists(f'bg/{k}.png'):
        jobs.setdefault((s['set'], s.get('mood') or ''), {})[k] = s
json.dump(shotmap, open('shotmap.json', 'w'))
todo = sum(len(v) for v in jobs.values())
print('unique backgrounds to render:', todo, 'in', len(jobs), 'sets')
if not todo:
    sys.exit(0)

import bpy
import kit as K, lib3d as L
from mathutils import Vector

def face_angle(x, y, tx, ty):
    # person front is -Y in local space; rotate so it points at (tx, ty)
    return math.atan2(-(tx - x), (ty - y)) + math.pi

def place_actor(a):
    kind, x, y = a[0], a[1], a[2]
    rot = a[3] if len(a) > 3 else 0
    pose = a[4] if len(a) > 4 else ('zombie' if kind == 'zombie' else 'stand')
    expr = a[5] if len(a) > 5 else 'calm'
    z = a[6] if len(a) > 6 else 0.0
    if isinstance(rot, (list, tuple)):
        r = face_angle(x, y, rot[0], rot[1])
    else:
        r = math.radians(rot)
    K.person((x, y, z), r, kind, pose, expr, seed=int(abs(x * 7 + y * 13)) % 97)
    return (x, y, z, r)

def cam_for(s, placed):
    c = s.get('cam', 'wide')
    if isinstance(c, str):
        return K.CAMS[s['set']][c]
    if isinstance(c, dict):  # {'near': actor_index, 'dist': 3, 'h': 1.6, 'side': 0.4, 'lens': 35}
        x, y, z, r = placed[c.get('near', 0)]
        fwd = Vector((math.sin(r), -math.cos(r), 0))   # person's facing direction (local -Y)
        side = Vector((math.cos(r), math.sin(r), 0))
        tgt = Vector((x, y, z + c.get('th', 1.85)))
        loc = tgt + fwd * (c.get('dist', 3.0) + 1.0) + side * c.get('side', 0.4) + Vector((0, 0, c.get('h', 0.15)))
        if c.get('ots'):  # over the shoulder: behind the actor, looking where they look
            loc = Vector((x, y, z + 1.9)) - fwd * c.get('dist', 1.6) + side * c.get('side', 0.5)
            tgt = Vector((x, y, z + 1.4)) + fwd * 8
        return (tuple(loc), tuple(tgt), c.get('lens', 32))
    return c

t0 = time.time()
for (setname, mood), shots in jobs.items():
    K.setup(w=int(os.environ.get('RW', 1920)), h=int(os.environ.get('RH', 1080)), samples=int(os.environ.get('SAMPLES', 8)), line=float(os.environ.get('LINE', 3.4)))
    if mood:
        K.SETS[setname](mood)
    else:
        K.SETS[setname]()
    base = set(o.name for o in bpy.data.objects)
    for k, s in shots.items():
        placed = [place_actor(a) for a in s.get('actors', [])]
        loc, tgt, lens = cam_for(s, placed)
        K.camera(loc, tgt, lens)
        t = time.time()
        L.render(os.path.abspath(f'bg/{k}.png'))
        print(f'{setname} {k} {time.time() - t:.0f}s', flush=True)
        for o in list(bpy.data.objects):
            if o.name not in base and not o.get('tpl'):
                bpy.data.objects.remove(o, do_unlink=True)
print('rendered', todo, 'in', round(time.time() - t0), 's')
