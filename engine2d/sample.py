import os, sys, math, json, subprocess, random
import numpy as np, cv2, soundfile as sf
sys.path.insert(0, os.path.dirname(__file__))
import ink, hero, scenes
from ink import Pen, new_surface, to_np, hexc

FPS = 24
OW, OH = 1280, 720
OUT = '/home/claude/s3/out'
os.makedirs(OUT, exist_ok=True)

BG = {n: getattr(scenes, n)() for n in ['laundromat', 'street', 'aerial', 'shutter_wall', 'gap_view', 'phone_bg']}
BG['rule1'] = scenes.card_rule(1, 'LIGHT PULLS THEM IN', 'Kill every light. Then stay below the glass.')
BG['supplies'] = scenes.card_supplies_bg()
BG['title'] = scenes.card_title('30 DAYS TRAPPED', 'IN A LAUNDROMAT')

# ---------------- overlays (draw on a 1600x900 canvas, t = seconds into shot) ----------
def ov_fold(p, t, d):
    hero.draw(p, 500, 800, 1.1, 'fold', t=t, expr='tired', blink_seed=0.3)

def ov_phone(p, t, d):
    scenes.draw_phone(p, t, alert=True)

def runners(p, t, n=7, seed=3, zombies=False):
    r = random.Random(seed)
    for i in range(n):
        start = r.uniform(-0.2, 1.0) * 1700
        spd = r.uniform(380, 520) if not zombies else r.uniform(40, 70)
        x = start + spd * t * (1 if zombies else 1)
        x = (x % 2000) - 200
        y = 700 + r.uniform(-20, 40)
        s = r.uniform(0.55, 0.7)
        if zombies:
            hero.draw(p, x, y, s, hero.zombie_walk(t + i, 0.5), t=t, kind='zombie', face=1)
        else:
            top = hexc(r.choice(['#b54a3c', '#4a6fa5', '#7a5a9a', '#d0a040', '#5a8a5a']))
            hero.draw(p, x, y, s, hero.run_pose(t + i * 0.13), t=t, kind='civ', face=1, top=top)

def ov_run(p, t, d):
    runners(p, t, 8, 5)

def ov_zom(p, t, d):
    runners(p, t * 0.6 + 2, 3, 9)
    runners(p, t, 6, 11, zombies=True)

def ov_aerial(p, t, d):
    r = random.Random(2)
    tx, ty = 565, 615
    for i in range(260):
        sx = r.uniform(0, 1600); sy = r.choice([r.uniform(390, 520), r.uniform(0, 900)])
        if sy < 380 or sy > 530:
            sx = r.uniform(710, 850)
        k = min(1, (t / d) * r.uniform(0.25, 0.6))
        x = sx + (tx - sx) * k * 0.5
        y = sy + (ty - sy) * k * 0.5
        p.c.set_source_rgba(0.85, 0.88, 0.8, 0.9)
        p.c.arc(x, y, 3.2, 0, 6.3); p.c.fill()
        p.c.set_source_rgba(0.1, 0.1, 0.1, 1); p.c.set_line_width(1.2)
        p.c.arc(x, y, 3.2, 0, 6.3); p.c.stroke()

def ov_shutter(p, t, d):
    frac = min(0.95, 0.15 + t * 0.55) if t < 1.6 else 0.95 - 0.0
    frac = 0.15 + min(t / 1.4, 1) * 0.8
    jitter = math.sin(t * 40) * 3 if 1.4 < t < 2.0 else 0
    y1 = scenes.draw_shutter(p, frac) + jitter
    # chain
    p.line(1300, 80, 1300, y1 + 120, lw=3, ink=(0.3, 0.3, 0.3, 1))
    pose = 'pull' if t < 1.6 else 'push'
    hero.draw(p, 1330, 860, 1.05, pose, t=t, expr='fear' if t > 1.5 else 'worry', face=-1)

def ov_gap(p, t, d):
    for i in range(4):
        x = (200 + i * 420 + t * 70) % 1800 - 100
        ph = t * 1.2 + i
        for k, off in enumerate((-22, 22)):
            sw = math.sin(ph * 2 * math.pi + k * math.pi) * 18
            p.poly([(x + off, 430), (x + off + sw, 590), (x + off + sw + 30, 620)], fill=None, lw=9, closed=False)
            p.ellipse(x + off + sw + 34, 624, 26, 10, fill=hexc('#9fb39a'), lw=4)
    p.c.set_source_rgba(0, 0, 0, 0.0)

def ov_dark(p, t, d):
    hero.draw(p, 1040, 860, 1.15, 'crouch', t=t, expr='fear', face=-1, look=-1)

def ov_supplies(p, t, d):
    nb = min(38, int(t * 14) * 2)
    for i in range(nb // 2):
        scenes.bottle(p, 560 + (i % 19) * 44, 270)
    p.text(f'{nb * 0.5:.0f} L', 1530, 330, 54, col=(0.15, 0.4, 0.75, 1), font='Anton')
    ns = min(12, int(t * 9))
    for i in range(ns):
        scenes.snack(p, 560 + i * 70, 500)
    p.text(f'{int(ns * 2300 / 12):,} cal', 1530, 560, 54, col=(0.85, 0.45, 0.15, 1), font='Anton')

def none(p, t, d):
    pass

# flicker / darkness post effects per shot
SHOTS = [
    # (bg, overlay, cam (z0,cx0,cy0)->(z1,cx1,cy1), fx, text)
    ('laundromat', ov_fold, (1.0, 800, 450, 1.12, 760, 520), 'flicker',
     "It's eleven forty at night. You're the last person in the Wash and Fold, folding someone else's shirts under one buzzing light."),
    ('phone_bg', ov_phone, (1.25, 800, 450, 1.45, 800, 430), 'shake',
     "Then your phone screams. And every phone in the city screams with it."),
    ('phone_bg', ov_phone, (1.6, 800, 400, 1.75, 800, 420), None,
     "Emergency alert. Stay indoors. Lock all doors."),
    ('street', ov_run, (1.05, 800, 470, 1.15, 760, 500), None,
     "Outside the glass, a woman runs past. Then ten people. Then a hundred."),
    ('street', ov_zom, (1.2, 820, 560, 1.4, 900, 600), None,
     "And behind them, people who aren't running. They're walking. Slowly. Toward the light."),
    ('aerial', ov_aerial, (1.0, 800, 450, 1.5, 565, 600), None,
     "From above, you'd see it. The whole street is moving one way, toward the only shop still lit up. Yours."),
    ('rule1', none, (1.0, 800, 450, 1.04, 800, 450), None,
     "Rule one. Light pulls them in. Kill every light."),
    ('shutter_wall', ov_shutter, (1.0, 800, 450, 1.1, 900, 520), None,
     "You grab the shutter chain and pull. It comes down fast, then jams. Thirty centimeters from the floor."),
    ('gap_view', ov_gap, (1.0, 800, 520, 1.12, 800, 540), None,
     "Through the gap, you see feet. Bare feet. Dragging."),
    ('laundromat', ov_dark, (1.3, 950, 620, 1.45, 980, 640), 'dark',
     "You switch off the light, crawl behind the dryers, and you don't breathe."),
    ('supplies', ov_supplies, (1.0, 800, 450, 1.03, 800, 450), None,
     "Forty washing machines. One vending machine. Thirty-eight bottles of water. That's everything you have."),
    ('title', none, (1.0, 800, 450, 1.06, 800, 450), None,
     "Thirty days trapped in a laundromat. Day zero."),
]


def tts():
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/models/kokoro.onnx', '/home/claude/models/voices.bin')
    durs = []
    for i, sh in enumerate(SHOTS):
        f = f'{OUT}/v{i:02d}.wav'
        if not os.path.exists(f):
            a, sr = k.create(sh[4], voice='am_michael', speed=0.95, lang='en-us')
            sf.write(f, a, sr)
        a, sr = sf.read(f)
        durs.append(len(a) / sr)
    return durs


def ease(x):
    return 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, x)))


def grade(img, fx, t):
    if fx == 'dark':
        img = (img.astype(np.float32) * 0.42 + np.array([18, 6, 0], np.float32)).clip(0, 255).astype(np.uint8)
    if fx == 'flicker':
        k = 1.0 - (0.18 if (int(t * 13) % 17 == 0) else 0)
        img = (img.astype(np.float32) * k).astype(np.uint8)
    return img


VIG = None


def finish(img):
    global VIG
    hh, ww = img.shape[:2]
    if VIG is None or VIG.shape[:2] != (hh, ww):
        yy, xx = np.mgrid[0:hh, 0:ww]
        d = np.sqrt(((xx - ww / 2) / (ww / 2)) ** 2 + ((yy - hh / 2) / (hh / 2)) ** 2)
        VIG = (1 - 0.32 * np.clip(d - 0.45, 0, 1) ** 1.4)[..., None].astype(np.float32)
    g = ink.paper_grain(hh, ww)[..., None] * 0.6
    out = img.astype(np.float32) * VIG + g
    return out.clip(0, 255).astype(np.uint8)


def render():
    durs = tts()
    pad = 0.55
    times = []
    T = 0
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}',
                             '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                             '-pix_fmt', 'yuv420p', f'{OUT}/video.mp4'], stdin=subprocess.PIPE)
    for i, (bgn, ov, cam, fx, text) in enumerate(SHOTS):
        d = durs[i] + pad + (0.6 if i == len(SHOTS) - 1 else 0)
        times.append((T, d))
        n = int(round(d * FPS))
        bg = BG[bgn]
        for f in range(n):
            t = f / FPS
            s, c = new_surface(scenes.W, scenes.H)
            c.set_source_surface(bg, 0, 0)
            c.paint()
            p = Pen(c, seed=100 + f // 3)  # boil the ink lines on twos/threes
            ov(p, t, d)
            a = to_np(s)[..., :3]
            k = ease(t / d)
            z = cam[0] + (cam[3] - cam[0]) * k
            cx = cam[1] + (cam[4] - cam[1]) * k
            cy = cam[2] + (cam[5] - cam[2]) * k
            if fx == 'shake' and t < 0.8:
                cx += math.sin(t * 70) * 8; cy += math.cos(t * 60) * 6
            sc = z * OW / scenes.W
            M = np.float32([[sc, 0, OW / 2 - cx * sc], [0, sc, OH / 2 - cy * sc]])
            img = cv2.warpAffine(np.ascontiguousarray(a), M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            img = grade(img, fx, t)
            img = finish(img)
            fade = min(1, t / 0.18, (d - t) / 0.12)
            if fade < 1:
                img = (img.astype(np.float32) * max(0, fade)).astype(np.uint8)
            proc.stdin.write(img.tobytes())
        T += d
    proc.stdin.close(); proc.wait()
    json.dump(times, open(f'{OUT}/times.json', 'w'))
    return times, durs


def audio(times, durs):
    sr = 48000
    total = times[-1][0] + times[-1][1]
    N = int(total * sr)
    rng = np.random.default_rng(1)
    tt = np.arange(N) / sr
    # drone
    drone = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((55, .5), (110, .3), (82.4, .2), (164.8, .08)))
    drone *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * tt) ** 2
    noise = rng.normal(0, 1, N)
    spec = np.fft.rfft(noise); fr = np.fft.rfftfreq(N, 1 / sr)
    spec[(fr < 80) | (fr > 500)] = 0
    rumble = np.fft.irfft(spec, N)
    rumble /= np.abs(rumble).max() + 1e-9
    bed = 0.05 * drone / np.abs(drone).max() + 0.035 * rumble
    # siren during shots 1-5
    s0, s1 = times[1][0], times[5][0] + times[5][1]
    m = (tt > s0) & (tt < s1)
    cyc = (tt % 4.2) / 4.2
    fsw = np.where(cyc < 0.12, 950 + 950 * cyc / 0.12, 1900 - 950 * (cyc - 0.12) / 0.88)
    ph = 2 * np.pi * np.cumsum(fsw) / sr
    siren = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * 0.012
    env = np.clip((tt - s0) / 1.5, 0, 1) * np.clip((s1 - tt) / 1.0, 0, 1)
    bed += siren * env * m
    # hits on card shots + shutter jam
    def hit(at, amp=0.35):
        i0 = int(at * sr); L = int(1.6 * sr)
        x = np.arange(L) / sr
        h = np.sin(2 * np.pi * (55 - 20 * x) * x) * np.exp(-x * 2.6) * amp
        h += rng.normal(0, 1, L) * np.exp(-x * 9) * amp * 0.25
        e = min(N, i0 + L); bed[i0:e] += h[:e - i0]
    for i, sh in enumerate(SHOTS):
        if sh[0] in ('rule1', 'title', 'supplies'):
            hit(times[i][0], 0.3)
    hit(times[7][0] + 1.45, 0.4)
    # phone alert beeps
    a0 = times[1][0]
    for k in range(6):
        i0 = int((a0 + k * 0.45) * sr); L = int(0.3 * sr)
        x = np.arange(L) / sr
        bed[i0:i0 + L] += 0.06 * np.sign(np.sin(2 * np.pi * 853 * x)) * (x < 0.25)
    # voice
    voice = np.zeros(N)
    for i, (st, d) in enumerate(times):
        a, r = sf.read(f'{OUT}/v{i:02d}.wav')
        if r != sr:
            a = np.interp(np.arange(int(len(a) * sr / r)) / sr, np.arange(len(a)) / r, a)
        i0 = int((st + 0.25) * sr)
        e = min(N, i0 + len(a)); voice[i0:e] += a[:e - i0]
    # duck
    envv = np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same')
    duck = 1 - 0.45 * np.clip(envv / (envv.max() + 1e-9) * 4, 0, 1)
    mix = voice * 0.9 + bed * duck
    sf.write(f'{OUT}/mix.wav', mix / max(1, np.abs(mix).max()) * 0.95, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/video.mp4', '-i', f'{OUT}/mix.wav', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest',
                    f'{OUT}/sample.mp4'], check=True)


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'still':
        # quick stills: shot index, t
        for arg in sys.argv[2:]:
            i, t = arg.split(':'); i = int(i); t = float(t)
            bgn, ov, cam, fx, text = SHOTS[i]
            s, c = new_surface(scenes.W, scenes.H)
            c.set_source_surface(BG[bgn], 0, 0); c.paint()
            ov(Pen(c, 100), t, 5)
            s.write_to_png(f'{OUT}/still_{i}.png')
    else:
        times, durs = render()
        audio(times, durs)
        print('done', times[-1][0] + times[-1][1])
