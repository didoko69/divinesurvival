"""Composite the episode: 3D stills + camera moves + snow + word captions + cards -> video.mp4 (no audio).
Run from work/<ep>/: python3 comp3d.py [--still T ...]
Shot keys used: move ('in','out','left','right','up','down','shake','none'), snow (bool), card (dict), day (int), flash."""
import json, os, sys, math, subprocess
import numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 24
TL = json.load(open('timeline.json'))
SM = {int(k): v for k, v in json.load(open('shotmap.json')).items()}
FONT = None
for p in ('../../fonts/Anton-Regular.ttf', '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',
          '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
    if os.path.exists(p):
        FONT = p; break
F_CAP = ImageFont.truetype(FONT, 58)
F_CARD = ImageFont.truetype(FONT, 110)
F_SUB = ImageFont.truetype(FONT, 44)
F_DAY = ImageFont.truetype(FONT, 46)

_img = {}
def bg(i):
    p = SM.get(i)
    if p not in _img:
        im = cv2.imread(p)
        _img.clear(); _img[p] = cv2.resize(im, (1600, 900), interpolation=cv2.INTER_AREA) if im is not None else np.zeros((900, 1600, 3), np.uint8)
    return _img[p]

def ease(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)

def move(img, kind, k, seed):
    z0, z1, dx, dy = 1.0, 1.08, 0, 0
    if kind == 'out': z0, z1 = 1.12, 1.0
    elif kind == 'left': z0 = z1 = 1.1; dx = 1
    elif kind == 'right': z0 = z1 = 1.1; dx = -1
    elif kind == 'up': z0 = z1 = 1.1; dy = 1
    elif kind == 'down': z0 = z1 = 1.1; dy = -1
    elif kind == 'none': z0 = z1 = 1.0
    elif kind == 'fast': z0, z1 = 1.0, 1.22
    e = ease(k)
    z = z0 + (z1 - z0) * e
    mx, my = (z - 1) * W / 2, (z - 1) * H / 2
    tx = -mx + dx * mx * (2 * e - 1)
    ty = -my + dy * my * (2 * e - 1)
    if kind == 'shake':
        z = 1.08; tx = -(z - 1) * W / 2 + 7 * math.sin(k * 90 + seed); ty = -(z - 1) * H / 2 + 5 * math.cos(k * 77 + seed)
    sc = W / img.shape[1]
    M = np.float32([[z * sc, 0, tx], [0, z * sc, ty]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

rng = np.random.default_rng(5)
FLAKES = rng.random((260, 4))  # x, y, size, speed
def snow(img, t, strength=1.0):
    ov = img.copy()
    for fx, fy, fs, sp in FLAKES:
        x = int((fx * W + 40 * math.sin(t * 0.7 + fy * 9) + t * 60 * (0.5 + sp)) % W)
        y = int((fy * H + t * (120 + 220 * sp)) % H)
        cv2.circle(ov, (x, y), int(1 + fs * 3), (255, 255, 255), -1, cv2.LINE_AA)
    return cv2.addWeighted(ov, 0.75 * strength, img, 1 - 0.75 * strength, 0)

def text_img(txt, font, fill=(255, 255, 255), stroke=6):
    d = ImageDraw.Draw(Image.new('L', (1, 1)))
    l, t, r, b = d.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    im = Image.new('RGBA', (r - l + 4, b - t + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((2 - l, 2 - t), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return np.array(im)

_txt = {}
def paste(frame, key, cx, cy, maker):
    if key not in _txt:
        _txt[key] = maker()
    a = _txt[key]
    h, w = a.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    x0 = max(0, min(W - w, x0)); y0 = max(0, min(H - h, y0))
    al = a[:, :, 3:4] / 255.0
    roi = frame[y0:y0 + h, x0:x0 + w]
    roi[:] = (roi * (1 - al) + a[:, :, 2::-1] * al).astype(np.uint8)

# word timings: words spread over the voice clip by length
CAPS = []
for i, s in enumerate(TL):
    if not s.get('text'):
        continue
    d = sf.info(f'vo/{i:03d}.wav').duration
    words = s['text'].replace('—', ' ').split()
    tot = sum(len(w) + 2 for w in words)
    t = s['vo']; groups = []
    j = 0
    while j < len(words):
        two = j + 1 < len(words) and words[j][-1] not in '.,!?;:' and len(words[j]) + len(words[j + 1]) < 14
        g = words[j:j + 2] if two else words[j:j + 1]
        dur = d * sum(len(w) + 2 for w in g) / tot
        CAPS.append((t, t + dur, ' '.join(g).upper().strip('"')))
        t += dur; j += len(g)
CAPS.sort()

def card_frame(s, t):
    c = s.get('card') or {}
    f = np.zeros((H, W, 3), np.uint8)
    k = (t - s['start']) / max(0.01, s['end'] - s['start'])
    a = min(1, k / 0.15, (1 - k) / 0.15)
    paste(f, ('card', c.get('a', '')), W / 2, H / 2 - (30 if c.get('b') else 0), lambda: text_img(c.get('a', ''), F_CARD, stroke=0))
    if c.get('b'):
        paste(f, ('cardb', c['b']), W / 2, H / 2 + 80, lambda: text_img(c['b'], F_SUB, (210, 210, 210), 0))
    return (f * max(0, a)).astype(np.uint8)

def frame(t):
    i = next((j for j, s in enumerate(TL) if s['start'] <= t < s['end']), len(TL) - 1)
    s = TL[i]
    if s.get('set') in (None, 'card'):
        return card_frame(s, t)
    k = (t - s['start']) / max(0.01, s['end'] - s['start'])
    f = move(bg(i), s.get('move', 'in'), k, i)
    if s.get('snow'):
        f = snow(f, t, 1.0 if s['snow'] is True else s['snow'])
    if s.get('flash') and t - s['start'] < 0.25:
        a = 1 - (t - s['start']) / 0.25
        col = np.full_like(f, 255) if s['flash'] == 'white' else np.zeros_like(f) + np.array([30, 30, 200], np.uint8)
        f = cv2.addWeighted(col, a * 0.8, f, 1 - a * 0.8, 0)
    if t - s['start'] < 0.12 and i > 0:  # quick fade from black at each cut
        f = (f * ((t - s['start']) / 0.12)).astype(np.uint8)
    if s.get('day'):
        paste(f, ('day', s['day']), 1160, 50, lambda: text_img('DAY %d' % s['day'], F_DAY, (255, 220, 60), 5))
    for a, b, txt in CAPS:
        if a <= t < b:
            paste(f, ('cap', txt), W / 2, H - 92, lambda: text_img(txt, F_CAP))
            break
        if a > t:
            break
    return f

if __name__ == '__main__':
    if '--still' in sys.argv:
        os.makedirs('chk', exist_ok=True)
        for a in sys.argv[sys.argv.index('--still') + 1:]:
            cv2.imwrite(f'chk/t{a}.jpg', frame(float(a)))
        sys.exit(0)
    T = TL[-1]['end']
    n = int(T * FPS)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', 'video_noaudio.mp4'],
                         stdin=subprocess.PIPE)
    for fi in range(n):
        p.stdin.write(frame(fi / FPS).tobytes())
        if fi % 2400 == 0:
            print('frame', fi, '/', n, flush=True)
    p.stdin.close(); p.wait()
    print('ok', round(T, 1), 's')
