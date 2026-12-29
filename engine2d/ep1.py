import os, sys, math, json, subprocess, random
import numpy as np, cv2, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ink, hero, scenes, scenes2
from ink import Pen, new_surface, to_np, hexc
from ep1_script import SHOTS
import sample as S

FPS = 24
OW, OH = 1920, 1080
OUT = '/home/claude/s3/ep1'
os.makedirs(OUT, exist_ok=True)
W, Hh = scenes.W, scenes.H


def note_card(lines, sub=None):
    s, c, p = scenes._bg(hexc('#2a2622'))
    p.poly([(420, 170), (1180, 150), (1200, 760), (400, 740)], fill=hexc('#efe8d6'), lw=5)
    for k in range(9):
        p.line(440, 240 + k * 58, 1170, 230 + k * 58, lw=1.5, ink=(0.4, 0.5, 0.7, 0.35))
    y = 360
    for ln in lines:
        p.text(ln, 800, y, 92, col=(0.12, 0.12, 0.2, 1), font='Luckiest Guy')
        y += 140
    return s


BG = {
    'laundromat': scenes.laundromat(), 'street': scenes.street(), 'aerial': scenes.aerial(),
    'shutter': scenes.shutter_wall(), 'gap': scenes.gap_view(), 'phone': scenes.phone_bg(),
    'storefront': scenes2.storefront(), 'backroom': scenes2.backroom(), 'office': scenes2.office(),
    'office_found': scenes2.office(True), 'washer': scenes2.washer_close(), 'vending': scenes2.vending(),
    'alley': scenes2.alley_window(), 'shut_night': scenes2.laundromat_shut(False), 'shut_day': scenes2.laundromat_shut(True),
    'rule1': scenes.card_rule(1, 'LIGHT PULLS THEM IN', 'Kill every light.'),
    'rule2': scenes.card_rule(2, 'STAY BELOW THE GLASS', 'Never stand where the street can see you.'),
    'rule3': scenes.card_rule(3, 'NEVER MAKE A RHYTHM', 'One noise, they forget. A pattern, they follow.'),
    'supplies': scenes.card_supplies_bg(), 'food': scenes2.card_food_bg(), 'waterc': scenes2.card_water(),
    'pressure': scenes2.card_pressure_bg(),
    'title': scenes.card_title('30 DAYS TRAPPED', 'IN A LAUNDROMAT'),
    'note': note_card(['I SEE', 'YOUR LIGHT']),
    'note2': note_card(['ROOF. 2 AM.', 'BRING WATER']),
    'end': scenes2.card_end('Someone Lives On The Roof Above Me  |  S3E2'),
}
for d in (0, 1, 3, 6, 8, 11, 12, 14, 16, 19, 24, 30):
    BG[f'daycard{d}'] = scenes.card_day(d, 'CARVER STREET' if d == 0 else '')


def foodrice():
    s, c, p = scenes._bg(scenes.CREAM)
    p.text('FOOD · DAY 12', W / 2, 140, 64, col=(0.12, 0.11, 0.12, 1), font='Anton')
    for k in range(2):
        x = 520 + k * 300
        p.poly([(x, 560), (x + 20, 280), (x + 220, 280), (x + 240, 560)], fill=hexc('#efe6cf'), lw=5)
        p.text('RICE 5kg', x + 120, 420, 36, col=(0.5, 0.2, 0.15, 1), font='Archivo Black')
    p.text('10 kg × 3,600 cal  =  36,000 cal', W / 2, 680, 54, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text('÷ 1,200 a day  =  30 days', W / 2, 780, 54, col=(0.85, 0.45, 0.15, 1), font='Anton')
    return s


BG['foodrice'] = foodrice()

# ---------------------------------------------------------------- overlays
def hands(p, t):
    for i in range(6):
        x = 160 + i * 240 + math.sin(t * 1.3 + i) * 20
        reach = 470 + 60 * (0.5 + 0.5 * math.sin(t * 1.7 + i * 1.3))
        p.poly([(x - 14, 430), (x + 14, 430), (x + 16, reach), (x - 16, reach)], fill=hexc('#7f9479'), lw=4)
        for f in range(4):
            fx = x - 15 + f * 10
            p.poly([(fx, reach - 6), (fx + math.sin(t * 6 + f + i) * 5, reach + 28)], lw=6, closed=False, ink=(0.1, 0.1, 0.1, 1))
            p.poly([(fx, reach - 6), (fx + math.sin(t * 6 + f + i) * 5, reach + 28)], lw=3.5, closed=False, ink=hexc('#9fb39a'))


def feet(p, t, many=False):
    n = 7 if many else 4
    for i in range(n):
        x = (200 + i * (1600 / n) + t * (40 if many else 70)) % 1800 - 100
        ph = t * 1.2 + i
        for k, off in enumerate((-22, 22)):
            sw = math.sin(ph * 2 * math.pi + k * math.pi) * (6 if many else 18)
            p.poly([(x + off, 430), (x + off + sw, 590), (x + off + sw + 30, 620)], fill=None, lw=9, closed=False)
            p.ellipse(x + off + sw + 34, 624, 26, 10, fill=hexc('#9fb39a'), lw=4)


def torch(p, t, d):
    k = (t % 3.0) / 3.0
    if (t % 3.0) < 2.4:
        x = 300 + 1000 * (k / 0.8)
        c = p.c
        c.save()
        c.move_to(x - 30, -10); c.line_to(x + 30, -10); c.line_to(x + 220, 900); c.line_to(x - 220, 900); c.close_path()
        g = __import__('cairocffi').LinearGradient(0, 0, 0, 900)
        g.add_color_stop_rgba(0, 1, 1, 0.9, 0.55); g.add_color_stop_rgba(1, 1, 1, 0.9, 0.05)
        c.set_source(g); c.fill()
        c.restore()
        p.glow(x, 820, 260, (1, 1, 0.9), 0.35)


def note(p, t, d):
    y = min(520, -80 + t * 420)
    sw = math.sin(t * 2.2) * 14 * (1 if y >= 520 else 0.3)
    p.line(800, -10, 800 + sw * 0.3, y, lw=2.5, ink=(0.9, 0.9, 0.85, 1))
    p.poly([(760 + sw, y), (840 + sw, y + 4), (836 + sw, y + 70), (756 + sw, y + 66)], fill=hexc('#efe8d6'), lw=4)


def dryer(p, t):
    cx, cy = 40 + 3 * 168 + 75, 305
    c = p.c
    c.save(); c.arc(cx, cy, 40, 0, 6.3); c.clip()
    for k in range(5):
        a = t * 5 + k * 1.25
        p.ellipse(cx + math.cos(a) * 18, cy + math.sin(a) * 18, 16, 10, fill=hexc(['#c9a3a3', '#6c8ca8', '#e1d27a', '#9ac08a', '#d0d0d0'][k]), lw=2)
    c.restore()
    p.glow(cx, cy, 110, (1, 0.9, 0.6), 0.25)


def rain(p, t):
    r = random.Random(int(t * 12))
    p.c.set_source_rgba(0.75, 0.85, 1, 0.35)
    p.c.set_line_width(2)
    for _ in range(140):
        x = r.uniform(0, 1700); y = r.uniform(0, 900)
        p.c.move_to(x, y); p.c.line_to(x - 12, y + 40)
    p.c.stroke()


def phone_variant(p, t, kind):
    if kind is None:
        scenes.draw_phone(p, t, alert=True)
        return
    cx, cy = 800, 470
    for sx in (-1, 1):
        p.poly([(cx + sx * 160, 900), (cx + sx * 150, cy + 120), (cx + sx * 120, cy + 60)], lw=10, closed=False, wob=0.5)
    p.poly([(cx - 150, cy - 300), (cx + 150, cy - 300), (cx + 150, cy + 300), (cx - 150, cy + 300)], fill=hexc('#15171c'), lw=6, wob=0.4)
    if kind == 'voicemail':
        p.rect(cx - 130, cy - 270, 260, 540, fill=hexc('#e9eef2'), lw=3, wob=0.3)
        p.text('VOICEMAIL', cx, cy - 190, 34, col=(0.2, 0.2, 0.25, 1), font='Archivo Black')
        p.ellipse(cx, cy - 70, 60, 60, fill=hexc('#d8a23a'), lw=4)
        p.text('M', cx, cy - 70, 54, col=(1, 1, 1, 1), font='Anton')
        p.text('Mum', cx, cy + 30, 44, col=(0.15, 0.15, 0.2, 1), font='Archivo Black')
        p.text('0:14', cx, cy + 80, 30, col=(0.4, 0.4, 0.45, 1), font='Archivo Black')
        w = 200 * min(1, t / 4)
        p.rect(cx - 100, cy + 140, 200, 12, fill=hexc('#c8ccd2'), lw=0)
        p.rect(cx - 100, cy + 140, w, 12, fill=hexc('#3a7bd5'), lw=0)
    else:
        p.rect(cx - 130, cy - 270, 260, 540, fill=hexc('#050506'), lw=3, wob=0.3)
        if int(t * 2) % 2 == 0:
            p.rect(cx - 40, cy - 20, 80, 40, fill=None, lw=4, ink=(0.8, 0.2, 0.2, 1))
            p.rect(cx - 36, cy - 16, 12, 32, fill=hexc('#c33'), lw=0)
    for sx in (-1, 1):
        p.ellipse(cx + sx * 150, cy + 60, 34, 46, fill=(0.985, 0.975, 0.955, 1), lw=5)


def overlay(p, bgk, spec, t, d):
    if bgk == 'phone':
        phone_variant(p, t, spec.get('phone'))
    if bgk == 'shutter':
        S.ov_shutter(p, t, d)
    if bgk == 'gap':
        if spec.get('hands'):
            hands(p, t)
        else:
            feet(p, t, spec.get('many'))
    if spec.get('run') or spec.get('zom'):
        if spec.get('run'):
            S.runners(p, t, spec['run'], 5)
        if spec.get('zom'):
            S.runners(p, t, spec['zom'], 11, zombies=True)
    if spec.get('crowd'):
        S.ov_aerial(p, t, d)
    if spec.get('torch'):
        torch(p, t, d)
    if spec.get('note'):
        note(p, t, d)
    if spec.get('dryer'):
        dryer(p, t)
    if spec.get('water'):
        scenes2.draw_water(p, min(1, t / max(1, d - 1)), t)
    if spec.get('pressure'):
        scenes2.draw_pressure(p, min(1, t / max(1, d - 1.5)))
    if bgk == 'supplies':
        S.ov_supplies(p, t, d)
    if spec.get('hero'):
        x, y, s, pose, expr, face = spec['hero']
        if pose == 'walk':
            pose = hero.walk_pose(t)
        hero.draw(p, x, y, s, pose, t=t, expr=expr, face=face, blink_seed=x / 97)
    if spec.get('rain'):
        rain(p, t)


def cam_for(kind, spec, i):
    hx, hy = (spec['hero'][0], spec['hero'][1] - 180) if spec.get('hero') else (800, 450)
    if kind == 'push':
        return (1.0, 800, 450, 1.14, 0.7 * 800 + 0.3 * hx, 0.7 * 450 + 0.3 * hy)
    if kind == 'close':
        return (1.45, hx, hy, 1.6, hx, hy + 10)
    if kind == 'pan_r':
        return (1.2, 640, 470, 1.2, 960, 470)
    if kind == 'pan_l':
        return (1.2, 960, 470, 1.2, 640, 470)
    if kind == 'aerial':
        return (1.0, 800, 450, 1.45, 565, 600)
    if kind == 'shake':
        return (1.1, 800, 460, 1.18, 800, 460)
    return (1.0, 800, 450, 1.04, 800, 450)


def tts():
    from kokoro_onnx import Kokoro
    k = Kokoro('/home/claude/models/kokoro.onnx', '/home/claude/models/voices.bin')
    durs = []
    for i, sh in enumerate(SHOTS):
        f = f'{OUT}/v{i:03d}.wav'
        if not os.path.exists(f):
            a, sr = k.create(sh[3], voice='am_michael', speed=0.95, lang='en-us')
            sf.write(f, a, sr)
        a, sr = sf.read(f)
        durs.append(len(a) / sr)
    return durs


def render(only=None, part=None):
    durs = tts()
    pad = 0.72
    times, T = [], 0
    for i, sh in enumerate(SHOTS):
        d = durs[i] + pad + (0.8 if sh[0] in ('title', 'end') else 0) + (0.3 if sh[0].startswith('daycard') else 0)
        times.append((T, d)); T += d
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
        cam = cam_for(camk, spec, i)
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
    sr = 48000
    total = times[-1][0] + times[-1][1]
    N = int(total * sr)
    rng = np.random.default_rng(1)
    tt = np.arange(N) / sr
    drone = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((55, .5), (110, .3), (82.4, .2), (164.8, .08)))
    drone *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * tt) ** 2
    noise = rng.normal(0, 1, N)
    spec = np.fft.rfft(noise); fr = np.fft.rfftfreq(N, 1 / sr)
    spec[(fr < 80) | (fr > 500)] = 0
    rumble = np.fft.irfft(spec, N); rumble /= np.abs(rumble).max() + 1e-9
    bed = 0.045 * drone / np.abs(drone).max() + 0.03 * rumble
    spec2 = np.fft.rfft(rng.normal(0, 1, N)); spec2[(fr < 1500) | (fr > 7000)] = 0
    hiss = np.fft.irfft(spec2, N); hiss /= np.abs(hiss).max() + 1e-9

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

    for i, (bgk, spec_, camk, text) in enumerate(SHOTS):
        st, d = times[i]
        if bgk.startswith('daycard') or bgk.startswith('rule') or bgk in ('title', 'end'):
            add(st, hit(0.28))
        if bgk == 'phone' and spec_.get('phone') is None:
            for k in range(int(d / 0.45)):
                x = np.arange(int(0.3 * sr)) / sr
                add(st + k * 0.45, 0.05 * np.sign(np.sin(2 * np.pi * 853 * x)) * (x < 0.25))
        if spec_.get('dryer'):
            for k in range(int(d / 0.75)):
                add(st + k * 0.75, thump(0.3))
        if spec_.get('knock'):
            for k in range(3):
                add(st + 1.6 + k * 0.55, thump(0.45))
        if spec_.get('bang') or camk == 'shake':
            add(st + 0.1, hit(0.35, 1.2))
        if spec_.get('rain'):
            m = (tt > st) & (tt < st + d)
            bed[m] += hiss[m] * 0.05
        if bgk in ('street', 'aerial') and i < 20:
            m = (tt > st) & (tt < st + d)
            cyc = (tt[m] % 4.2) / 4.2
            fsw = np.where(cyc < 0.12, 950 + 950 * cyc / 0.12, 1900 - 950 * (cyc - 0.12) / 0.88)
            ph = 2 * np.pi * np.cumsum(fsw) / sr
            bed[m] += (np.sin(ph) + 0.4 * np.sin(2 * ph)) * 0.01
    voice = np.zeros(N)
    for i, (st, d) in enumerate(times):
        a, r = sf.read(f'{OUT}/v{i:03d}.wav')
        if r != sr:
            a = np.interp(np.arange(int(len(a) * sr / r)) / sr, np.arange(len(a)) / r, a)
        i0 = int((st + 0.25) * sr); e = min(N, i0 + len(a)); voice[i0:e] += a[:e - i0]
    envv = np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same')
    duck = 1 - 0.45 * np.clip(envv / (envv.max() + 1e-9) * 4, 0, 1)
    mix = voice * 0.9 + bed * duck
    sf.write(f'{OUT}/mix.wav', mix / max(1, np.abs(mix).max()) * 0.95, sr)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{OUT}/video.mp4', '-i', f'{OUT}/mix.wav', '-c:v', 'copy',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest',
                    '-movflags', '+faststart', f'{OUT}/final.mp4'], check=True)


def stills(idx):
    for i in idx:
        bgk, spec, camk, text = SHOTS[i]
        s, c = new_surface(W, Hh)
        c.set_source_surface(BG[bgk], 0, 0); c.paint()
        overlay(Pen(c, 100), bgk, spec, 1.5, 5)
        a = to_np(s)[..., :3]
        if spec.get('dark'):
            a = S.grade(a, 'dark', 0)
        cv2.imwrite(f'{OUT}/s{i:02d}.jpg', cv2.resize(a, (480, 270)))


if __name__ == '__main__':
    if sys.argv[1:2] == ['part']:
        a, b, k = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        render((a, b), k)
    elif sys.argv[1:2] == ['finish']:
        times = json.load(open(f'{OUT}/times.json'))
        open(f'{OUT}/parts.txt', 'w').write(f"file 'partA.mp4'\nfile 'partB.mp4'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/parts.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        audio(times)
    elif sys.argv[1:2] == ['stills']:
        stills([int(x) for x in sys.argv[2:]])
    else:
        times = render()
        audio(times)
        print('done', times[-1][0] + times[-1][1])
