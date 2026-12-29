"""More S3E1 backgrounds: storefront, back room, office, washer close-up, vending,
alley window, shuttered laundromat (night/day), data cards."""
import math, random
import cairocffi as cairo
from ink import Pen, hexc, INK, new_surface
from scenes import W, H, _bg, skyline, LAMP, CREAM, draw_shutter, SS

GREY = hexc('#d7dcd6')


def storefront():
    s, c, p = _bg(hexc('#141b2e'))
    skyline(p, 0, 0, W, 420, seed=41, lit=0.2)
    # building: 5 floors, laundromat at street level
    p.rect(330, 60, 940, 700, fill=hexc('#5a4a44'), lw=5)
    p.hatch(330, 60, 940, 560, gap=10, a=0.12)
    for fl in range(4):
        for k in range(5):
            x, y = 380 + k * 180, 90 + fl * 130
            lit = (fl, k) in ((0, 1), (2, 3))
            p.rect(x, y, 110, 90, fill=hexc('#e8c36a') if lit else hexc('#1b2233'), lw=3.5)
            p.line(x + 55, y, x + 55, y + 90, lw=2.5)
            if lit:
                p.glow(x + 55, y + 45, 90, LAMP, 0.35)
    # roof edge + water tank
    p.rect(320, 50, 960, 24, fill=hexc('#3a302c'), lw=4)
    p.rect(1100, -10, 90, 60, fill=hexc('#6b5f57'), lw=4)
    # shop front
    p.rect(360, 600, 880, 200, fill=hexc('#26313a'), lw=5)
    p.rect(380, 620, 840, 160, fill=hexc('#dff0e2'), lw=4)
    p.glow(800, 700, 420, (0.85, 1.0, 0.9), 0.4)
    for k in range(10):
        x = 400 + k * 82
        p.ellipse(x + 30, 735, 22, 22, fill=hexc('#7d9aa0'), lw=3)
    p.rect(470, 560, 660, 60, fill=hexc('#2c6c5c'), lw=4)
    p.text('WASH & FOLD  24H', 800, 590, 40, col=(0.95, 0.98, 0.9, 1), font='Archivo Black')
    # pavement/road
    c.rectangle(0, 800, W, 100); c.set_source_rgba(*hexc('#4a4f57')); c.fill()
    p.line(0, 800, W, 800, lw=4)
    for lx in (140, 1460):
        p.line(lx, 800, lx, 380, lw=8, ink=(0.05, 0.06, 0.1, 1))
        p.glow(lx, 380, 230, LAMP, 0.5)
    p.text('CARVER ST', 140, 470, 24, col=(1, 1, 1, 1), font='Archivo Black')
    return s


def backroom():
    """Staff back room: sink, kettle, small fridge, water heater tank, roof hatch, office door."""
    s, c, p = _bg(hexc('#4c5a55'))
    p.hatch(0, 0, W, 620, gap=12, a=0.1)
    # ceiling + hatch
    p.rect(-10, -10, W + 20, 60, fill=hexc('#3a4642'), lw=4)
    p.rect(980, 40, 220, 34, fill=hexc('#5d5a52'), lw=4)
    p.text('ROOF', 1090, 57, 20, col=(0.9, 0.9, 0.85, 1), font='Archivo Black')
    p.line(1010, 74, 1010, 330, lw=5); p.line(1170, 74, 1170, 330, lw=5)
    for yy in range(100, 330, 40):
        p.line(1010, yy, 1170, yy, lw=4)
    # bulb
    p.line(560, 50, 560, 120, lw=2.5)
    p.ellipse(560, 135, 18, 20, fill=hexc('#fff3c8'), lw=3)
    p.glow(560, 140, 360, LAMP, 0.35)
    # water heater tank
    p.poly([(70, 220), (250, 220), (250, 620), (70, 620)], fill=hexc('#c9cbc4'), lw=5)
    p.ellipse(160, 220, 90, 26, fill=hexc('#d9dbd4'), lw=4)
    p.rect(110, 360, 100, 60, fill=hexc('#efe9c9'), lw=3)
    p.text('450 L', 160, 390, 26, col=(0.2, 0.2, 0.2, 1), font='Anton')
    p.line(160, 194, 160, 60, lw=6)
    p.rect(140, 560, 40, 20, fill=hexc('#b24b3a'), lw=3)  # drain valve
    p.shade(70, 220, 180, 400, top=(0, 0, 0, 0), bot=(0, 0, 0, 0.25))
    # counter, sink, kettle
    p.rect(300, 470, 520, 150, fill=hexc('#8e7656'), lw=5)
    p.rect(300, 450, 520, 26, fill=hexc('#cfc7b2'), lw=4)
    p.rect(360, 452, 160, 22, fill=hexc('#9aa5a8'), lw=3)
    p.poly([(440, 450), (440, 390), (480, 390)], lw=6, closed=False)
    p.poly([(620, 450), (612, 395), (700, 395), (692, 450)], fill=hexc('#6c8f84'), lw=4)
    p.line(700, 410, 725, 430, lw=4)
    for k in range(4):
        p.rect(330 + k * 120, 500, 100, 100, fill=None, lw=2.5)
    # fridge
    p.rect(840, 330, 140, 290, fill=hexc('#e9ebe5'), lw=5)
    p.line(840, 440, 980, 440, lw=3)
    p.line(960, 360, 960, 420, lw=4); p.line(960, 460, 960, 540, lw=4)
    # office door
    p.rect(1240, 180, 220, 440, fill=hexc('#7a5c3e'), lw=5)
    p.rect(1270, 210, 160, 120, fill=hexc('#2a2a2a'), lw=3)
    p.text('OFFICE', 1350, 270, 30, col=(0.85, 0.85, 0.8, 1), font='Archivo Black')
    p.ellipse(1430, 420, 10, 10, fill=hexc('#d8b45a'), lw=2.5)
    # barred window to alley
    p.rect(560, 230, 220, 140, fill=hexc('#1a2236'), lw=5)
    for xx in range(585, 780, 40):
        p.line(xx, 230, xx, 370, lw=5)
    # floor
    c.rectangle(0, 620, W, 280); c.set_source_rgba(*hexc('#a69f8e')); c.fill()
    p.shade(0, 620, W, 280, top=(0, 0, 0, 0.4), bot=(0, 0, 0, 0.1))
    p.line(0, 620, W, 620, lw=5)
    for xx in range(0, W, 120):
        p.line(xx, 620, xx - 60, 900, lw=1.3, ink=(0.2, 0.2, 0.2, 0.35))
    return s


def office(found=False):
    s, c, p = _bg(hexc('#5d5248'))
    p.hatch(0, 0, W, 640, gap=11, a=0.12)
    # shelves with binders, filing cabinet, desk, camping stove
    p.rect(80, 120, 520, 420, fill=hexc('#7d6448'), lw=5)
    for k, yy in enumerate((200, 300, 400, 500)):
        p.line(80, yy, 600, yy, lw=4)
        x = 100
        r = random.Random(k)
        while x < 570:
            w = r.randint(22, 40)
            p.rect(x, yy - r.randint(60, 88), w, r.randint(60, 88), fill=hexc(r.choice(['#3c5a7a', '#7a3c3c', '#3c7a5a', '#c9b25a', '#6a6a6a'])), lw=2.5)
            x += w + 4
    p.rect(1260, 200, 200, 440, fill=hexc('#8b9095'), lw=5)
    for yy in (230, 370, 510):
        p.rect(1280, yy, 160, 110, fill=hexc('#9aa0a5'), lw=3)
        p.rect(1330, yy + 20, 60, 14, fill=hexc('#55595e'), lw=2)
    p.rect(660, 440, 520, 30, fill=hexc('#8a6a46'), lw=5)
    p.line(690, 470, 690, 640, lw=6); p.line(1150, 470, 1150, 640, lw=6)
    p.rect(720, 360, 180, 80, fill=hexc('#2a2f36'), lw=4)  # old monitor
    p.rect(940, 400, 130, 40, fill=hexc('#c4c9cf'), lw=4)  # stove
    p.ellipse(1005, 398, 30, 8, fill=hexc('#4a4f55'), lw=3)
    for k in range(3):
        p.rect(1080 + k * 30, 390, 24, 50, fill=hexc('#2f6fb0'), lw=3)  # gas canisters
    c.rectangle(0, 640, W, 260); c.set_source_rgba(*hexc('#8f8676')); c.fill()
    p.shade(0, 640, W, 260, top=(0, 0, 0, 0.45), bot=(0, 0, 0, 0.1))
    p.line(0, 640, W, 640, lw=5)
    if found:
        # rice sacks pulled out from behind the cabinet
        for k in range(2):
            x = 1060 + k * 120
            p.poly([(x, 760), (x + 10, 640), (x + 100, 640), (x + 110, 760)], fill=hexc('#efe6cf'), lw=4)
            p.text('RICE 5kg', x + 55, 705, 20, col=(0.5, 0.2, 0.15, 1), font='Archivo Black')
    p.glow(800, 300, 500, LAMP, 0.18)
    return s


def washer_close():
    s, c, p = _bg(hexc('#d7dcd6'))
    p.rect(-20, -20, W + 40, 120, fill=hexc('#c6ccc5'), lw=5)
    for k in range(5):
        p.ellipse(220 + k * 90, 40, 24, 24, fill=hexc('#8c968f'), lw=3)
    p.text('COLD FILL', 1200, 42, 34, col=(0.25, 0.3, 0.3, 1), font='Archivo Black')
    p.ellipse(800, 500, 330, 330, fill=hexc('#9aa3a0'), lw=7)
    p.ellipse(800, 500, 270, 270, fill=hexc('#24313a'), lw=6)
    p.shade(0, 100, W, 800, top=(0, 0, 0, 0), bot=(0, 0, 0, 0.2))
    return s


def draw_water(p, level, t):
    """Water rising behind the washer glass (level 0..1)."""
    c = p.c
    c.save()
    c.arc(800, 500, 262, 0, 2 * math.pi)
    c.clip()
    top = 770 - 520 * level
    c.move_to(520, 900)
    for x in range(520, 1090, 20):
        c.line_to(x, top + math.sin(x / 40 + t * 3) * 8)
    c.line_to(1090, 900)
    c.close_path()
    c.set_source_rgba(0.45, 0.7, 0.85, 0.85)
    c.fill()
    c.set_source_rgba(1, 1, 1, 0.35)
    c.arc(720, 380, 70, 0, 2 * math.pi)
    c.fill()
    c.restore()


def vending():
    s, c, p = _bg(hexc('#3a4847'))
    p.rect(470, 40, 660, 820, fill=hexc('#b23b33'), lw=6)
    p.rect(510, 80, 440, 640, fill=hexc('#1b2228'), lw=5)
    r = random.Random(3)
    for row in range(5):
        yy = 110 + row * 122
        p.line(510, yy + 100, 950, yy + 100, lw=3, ink=(0.6, 0.6, 0.6, 1))
        for k in range(5):
            x = 530 + k * 84
            if row < 2:
                p.poly([(x + 18, yy + 10), (x + 44, yy + 10), (x + 46, yy + 98), (x + 16, yy + 98)], fill=hexc('#59a9e6'), lw=3)
            else:
                p.poly([(x + 6, yy + 30), (x + 60, yy + 24), (x + 64, yy + 98), (x + 4, yy + 98)],
                       fill=hexc(r.choice(['#e9873a', '#d6c04a', '#7a3c9a', '#3c8a5a'])), lw=3)
    p.rect(980, 120, 120, 300, fill=hexc('#2a2a2a'), lw=4)
    for k in range(9):
        p.rect(995 + (k % 3) * 34, 140 + (k // 3) * 40, 26, 30, fill=hexc('#c9c9c9'), lw=2)
    p.rect(560, 760, 340, 70, fill=hexc('#111'), lw=4)
    p.glow(730, 380, 420, (0.8, 0.9, 1), 0.2)
    c.rectangle(0, 860, W, 40); c.set_source_rgba(*hexc('#8f897c')); c.fill()
    return s


def alley_window():
    """Looking out the back room's barred window into the alley (torch beam drawn per frame)."""
    s, c, p = _bg(hexc('#0c1220'))
    p.rect(-10, 100, 640, 900, fill=hexc('#2b2a33'), lw=5)  # opposite wall left
    p.hatch(0, 100, 630, 800, gap=10, a=0.2)
    p.rect(980, 60, 640, 900, fill=hexc('#302d35'), lw=5)
    p.hatch(980, 60, 640, 840, gap=10, a=0.2)
    # bins, puddle, fire escape
    p.rect(180, 640, 180, 170, fill=hexc('#3e5b45'), lw=4)
    p.rect(170, 620, 200, 30, fill=hexc('#2e4535'), lw=4)
    p.ellipse(760, 820, 200, 26, fill=hexc('#2b3550'), lw=2)
    for yy in (220, 420):
        p.rect(1000, yy, 300, 16, fill=hexc('#1a1a1f'), lw=3)
        for xx in range(1000, 1300, 30):
            p.line(xx, yy, xx, yy - 60, lw=2)
    c.rectangle(630, 0, 350, 900)
    g = cairo.LinearGradient(0, 0, 0, 900)
    g.add_color_stop_rgba(0, *hexc('#1a2440')); g.add_color_stop_rgba(1, *hexc('#0d1322'))
    c.set_source(g); c.fill()
    # window bars frame (we are inside)
    p.rect(0, 0, W, 60, fill=hexc('#4c5a55'), lw=4)
    p.rect(0, 840, W, 60, fill=hexc('#4c5a55'), lw=4)
    for xx in range(80, W, 160):
        p.rect(xx - 10, 60, 20, 780, fill=hexc('#1c1c1f'), lw=3)
    return s


def laundromat_shut(day=False):
    """Interior with the shutter down: thin strip of street light under it."""
    from scenes import laundromat
    s = laundromat()
    c = cairo.Context(s)
    from scenes import SS
    c.scale(SS, SS)
    p = Pen(c, 77)
    # cover front window with shutter
    p.rect(1080, 0, 520, 586, fill=hexc('#8e959a'), lw=5)
    yy = 14
    while yy < 570:
        p.line(1084, yy, 1596, yy, lw=2, ink=(0.25, 0.28, 0.3, 1))
        yy += 22
    col = (0.95, 0.92, 0.8) if day else LAMP
    c.rectangle(1080, 560, 520, 26)
    c.set_source_rgba(*col, 0.9); c.fill()
    p.glow(1340, 600, 380, col, 0.35 if not day else 0.5)
    # barricade washers stacked against the gap (rule 3)
    for k in range(3):
        p.rect(1120 + k * 160, 470, 150, 140, fill=GREY, lw=4)
        p.ellipse(1195 + k * 160, 540, 44, 44, fill=hexc('#2c3a3e'), lw=3.5)
    return s


# ------------------------------ data cards --------------------------------
def card_water():
    s, c, p = _bg(CREAM)
    p.text('WATER · DAY 11', W / 2, 130, 64, col=(0.12, 0.11, 0.12, 1), font='Anton')
    rows = [('Water heater tank', 450, '#3d7fc0'), ('20 washer drums × 15 L', 300, '#59a9e6'), ('Bottles', 19, '#9cc9ef')]
    y = 270
    for name, v, col in rows:
        p.text(name, 250, y + 30, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.rect(760, y, v * 1.4, 60, fill=hexc(col), lw=4)
        p.text(f'{v} L', 780 + v * 1.4, y + 30, 40, col=(0.15, 0.3, 0.55, 1), font='Anton', anchor='l')
        y += 130
    p.line(250, 660, 1350, 660, lw=3)
    p.text('769 L  ÷  3 L a day  =  256 days', W / 2, 740, 54, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.text('Boil the tank water. Drink the bottles last.', W / 2, 830, 32, col=(0.4, 0.38, 0.36, 1), font='Archivo Black')
    return s


def card_pressure_bg():
    s, c, p = _bg(CREAM)
    p.text('TAP PRESSURE', W / 2, 120, 64, col=(0.12, 0.11, 0.12, 1), font='Anton')
    p.line(220, 760, 1420, 760, lw=4)
    p.line(220, 760, 220, 220, lw=4)
    for k, d in enumerate((0, 3, 6, 9, 11)):
        x = 220 + d * 100
        p.text(f'DAY {d}', x, 800, 28, col=(0.3, 0.3, 0.3, 1), font='Archivo Black')
    p.text('Water stops on day 11. Fill everything before then.', W / 2, 870, 32, col=(0.4, 0.38, 0.36, 1), font='Archivo Black')
    return s


def draw_pressure(p, k):
    pts = [(220 + d * 100, 760 - v * 5) for d, v in ((0, 100), (2, 96), (4, 88), (6, 72), (8, 50), (9, 36), (10, 18), (11, 0))]
    n = min(len(pts), max(2, int(len(pts) * k) + 1))
    p.poly(pts[:n], lw=7, ink=(0.2, 0.45, 0.75, 1), closed=False, wob=0.6)
    x, y = pts[n - 1]
    p.ellipse(x, y, 10, 10, fill=hexc('#2f6fb0'), lw=3)


def card_food_bg():
    s, c, p = _bg(CREAM)
    p.text('FOOD', W / 2, 120, 64, col=(0.12, 0.11, 0.12, 1), font='Anton')
    items = [('Vending snacks', 2300), ('2 sandwiches', 700), ('1 L milk', 640), ('9 instant noodles', 3420)]
    y = 230
    for name, v in items:
        p.text(name, 300, y, 36, col=(0.25, 0.25, 0.25, 1), font='Archivo Black', anchor='l')
        p.text(f'{v:,} cal', 1300, y, 40, col=(0.85, 0.45, 0.15, 1), font='Anton', anchor='r')
        y += 90
    p.line(300, y - 30, 1300, y - 30, lw=3)
    p.text('7,060 cal  ÷  1,200 a day  =  5 days', W / 2, y + 40, 54, col=(0.12, 0.11, 0.12, 1), font='Anton')
    return s


def card_end(next_title):
    s, c, p = _bg((0.03, 0.03, 0.04, 1))
    p.text('TO BE CONTINUED', W / 2, 330, 90, col=(1, 1, 1, 1), font='Anton')
    p.text('NEXT:', W / 2, 470, 40, col=(0.7, 0.7, 0.7, 1), font='Archivo Black')
    p.text(next_title, W / 2, 560, 56, col=hexc('#d8a23a'), font='Anton')
    return s
