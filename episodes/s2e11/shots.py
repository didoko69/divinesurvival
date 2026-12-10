# S2E11 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Church"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('you', x, y, s, p, f, e, **k)
Z = lambda x, y=1000, s=1, p='shamble', f=1, v=0, **k: A('inf', x, y, s, p, f, None, v=v, **k)
def fc(a, z=2.4, z1=None, shake=0, dx=0):
    return dict(cam=(a['x'] + dx, a['y'] - 210 * a['s'] + 40, z, z1 or z * 1.08, 0, 0, shake), actors=[a])
S = []
def V(text, env, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, fc_=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
wat = lambda L: ['WATER', L, ' L', 'bottle', min(10, max(1, int(L / 2)))]
SUP = lambda day, rows, note=None, instant=0: C(t='sup', day=day, rows=rows, note=note, instant=instant)
R = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('ruth', x, y, s, p, f, e, **k)

# ---------- S2E11 helpers ----------
OD = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('oda', x, y, s, p, f, e, **k)
LU = lambda x, y=1000, s=.8, p='stand', f=0, e='det', **k: A('luka', x, y, s, p, f, e, **k)
CN, CD, NIGHT, DUSK, DAYL = 'cnight', 'cday', 'snight', 'sdusk', 'sday'
ROPE = lambda rs=0, **k: dict(fx=['crope'] + k.pop('fx', []), rs=rs, **k)   # bell rope in the nave, rs = swing (deg)
TOW = lambda an=0, ae='shut', **k: dict(fx=['anton'] + k.pop('fx', []), an=an, ae=ae, **k)   # Anton in the bell chamber

# ================= COLD OPEN — DAY 24 =================
V("The rope hangs perfectly still. Nobody has touched it in twenty-four days.", 'chnave', CN, (1150, 520, 1.5, 1.7, 0, 0), au={'tension': 1, 'wind': .6, 'hb': 1}, day=24, flash='white', **ROPE(0))
V("Thirty days trapped in a snowed-in church. Forty-one frozen people in the pews.", 'chnave', CN, (960, 560, 1.0, 1.12, 0, 0), [Y(820, 1060, 1.1, 'still', 0, 'fear')], au={'tension': 1, 'wind': .5, 'hb': .8}, **ROPE(0))
V("And up in the tower, a tower nobody can get into, the bell rings.", 'chnave', CN, (1150, 420, 1.3, 1.55, 0, 0, 4), au={'tension': 1, 'bell': 1, 'hb': 1}, flash='white', **ROPE(9))
V("The rope jerks. Once. Twice. Swinging by itself in the dark.", 'chnave', CN, (1150, 600, 1.6, 1.9, 0, 0, 3), au={'tension': 1, 'bell': 2, 'bellgap': 1.7, 'hb': 1}, **ROPE(14))
V("In the front pew, a frozen woman lifts her head toward the sound.", 'chnavet', CN, (560, 850, 2.4, 2.8, 0, 0), au={'tension': 1, 'sting': 1, 'groan': .5, 'hb': 1}, flash='red', **ROPE(10))
V("So who is ringing a bell in a tower locked from the inside?", 'chnavew', CN, (960, 600, 1.15, 1.35, 0, 0, 3), [Y(820, 1060, 1.1, 'scared', 0, 'fear')], au={'tension': 1, 'bell': 1, 'riser': .8, 'hb': 1, 'drop_after': 1}, gap=.5, **ROPE(12))
CARD(C(t='title', a='23 DAYS EARLIER'), 1.3, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. The outbreak reaches the mountain village of Larchwald. By night, the snow is chest deep, and they're right behind you.", 'chext', NIGHT, (960, 760, 1.0, 1.12, 0, 0, 4), [Y(1000, 1000, .9, 'run', 0, 'fear', mv=110), Z(500, 1010, .95, 'run', 0, mv=120), Z(260, 1020, 1.0, 'run', 0, 2, mv=130)], fx=['snow'], au={'tension': 1, 'run': 1, 'groan': 1, 'hb': 1})
V("The only stone building in the village is the church. And it's buried to the windows.", 'chext', NIGHT, (900, 560, 1.15, 1.3, 0, 0), fx=['snow'], au={'tension': .7, 'wind': .8})
V("You kick in the top of a window and drop into the dark.", 'chextk', NIGHT, (560, 700, 1.6, 1.85, 0, 0, 8), [Y(560, 770, .55, 'crouch', 0, 'fear')], fx=['snow'], au={'tension': 1, 'glass': 1, 'crash': .6, 'hb': 1}, flash='white')
V("You land on wooden boards. An old woman stands over you, an iron candlestick raised like an axe.", 'chloft', CN, (1000, 760, 1.2, 1.35, 0, 0, 6), [OD(1180, 1000, 1.05, 'lift', 1, 'det', stick=1), Y(860, 1000, 1.05, 'fallen', 0, 'fear')], au={'tension': 1, 'thud': 1, 'breath': 1, 'hb': 1})
V("Quiet. Now look down. Slowly.", 'chloft', CN, fc_=fc(OD(1180, 1000, 1.05, 'shh', 1, 'det'), 2.4, 2.65), voice='oda', au={'tension': .8, 'hb': .7})
V("Below the organ loft, the pews are full. Sunday coats. Hymn books in their hands. White with frost.", 'chnave', CN, (960, 600, 1.0, 1.15, 0, 0), au={'tension': 1, 'mystery': 1, 'silence': .3}, **ROPE(0))
V("They came to Sunday service when the news broke. One of them was already bitten.", 'chnave', CN, (700, 760, 1.6, 1.75, 0, 0), au={'tension': .8, 'mystery': .8}, **ROPE(0))
V("Then the storm blew the windows in, and the cold froze them where they sat.", 'chnave', CN, (1250, 720, 1.5, 1.65, 0, 0), au={'tension': .8, 'wind': .8}, **ROPE(0, fx=['snow']))
V("Your landing is still echoing. Down in the pews, a man's head turns. One inch. Toward you.", 'chnavet2', CN, (800, 745, 2.6, 2.95, 0, 0), au={'tension': 1, 'sting': 1, 'groan': .4, 'hb': 1}, flash='white', **ROPE(0))
V("Below minus ten, they freeze. Just below it, they only sleep. And a sleeper can hear you.", 'card', card=C(t='therm', title='THE CHURCH · NIGHT 1', from_=-9, temp=-13, note='NOISE MAKES THEM TURN · WARMTH MAKES THEM WALK', dark=1), au={'tension': .8, 'tick': 1, 'pops': .5})
V("A small face peeks out from behind the organ pipes. Luka. Her grandson. Eleven.", 'chloft', CN, (520, 760, 1.4, 1.55, 0, 0), [LU(560, 1000, .8, 'peek', 0, 'fear'), OD(1100, 1000, 1.05, 'stand', 1, 'soft')], au={'tension': .3, 'mystery': .4})
V("Are you the rescue?", 'chloft', CN, fc_=fc(LU(560, 1000, .8, 'stand', 0, 'soft'), 2.6, 2.8), voice='luka', au={'tension': .2})
V("He hands you a hymn book anyway. To sit on.", 'chloft', CN, (720, 800, 1.3, 1.45, 0, 0), [LU(560, 1000, .8, 'hold', 0, 'soft'), Y(860, 1000, 1.05, 'sit', 1, 'soft')], au={'tension': .1, 'paper': .6})
V("Oda points at the ceiling. A thick rope hangs down through a hole into the nave. The bell rope.", 'chnave', CN, (1150, 400, 1.4, 1.6, 0, 0), au={'tension': .6, 'mystery': 1}, **ROPE(0))
V("My husband Anton went up to ring the alarm. The bell stopped in the middle. He never came down.", 'chloft', CN, fc_=fc(OD(1100, 1000, 1.05, 'stand', 1, 'sad'), 2.4, 2.6), voice='oda', au={'tension': .4, 'sad': 1})
V("The tower door is at the back of the church. Locked. From the inside.", 'chdoor', CN, (960, 600, 1.1, 1.25, 0, 0), [LU(1080, 1000, .8, 'pull', 0, 'det')], au={'tension': .8, 'handle': 1, 'mystery': 1, 'hb': .6}, gap=.6)
CARD(C(t='day', n=2), 1.2)

# ================= DAY 2 =================
V("Day two. In the vestry, you find the village's Christmas food-bank boxes. Forty of them.", 'chvest', CD, (900, 640, 1.1, 1.25, 0, 0), [Y(700, 1000, 1.05, 'stand', 0, 'det'), OD(1080, 1000, 1.05, 'point', 1, 'det')], au={'tension': .3, 'paper': .5})
V("Thirty days of food. Barely.", 'card', card=SUP(2, [['FOOD BANK · 40 BOXES', 126000, ' cal', 'cbox', 10], ['3 PEOPLE A DAY', 4200, ' cal', 'cbox', 3]], 'YOU BURN 7,500 A DAY · YOU WILL GET THIN'), au={'tension': .5, 'pops': 1})
V("To get there, you walk the aisle. Between them. Close enough to see the frost on their eyelashes.", 'chnave', CN, (960, 760, 1.3, 1.5, 0, 0), [Y(960, 1000, .95, 'crouchwalk', 0, 'fear', mv=-30)], au={'tension': 1, 'stepssoft': 1, 'hb': .8}, **ROPE(0))
V("The first night, Luka lit one candle. The man in pew three stood up.", 'chloft', CN, fc_=fc(OD(1100, 1000, 1.05, 'stand', 1, 'fear'), 2.4, 2.6), voice='oda', au={'tension': .9, 'sting': .6, 'hb': .8})
V("Rule one. No flame inside. Not even a candle.", 'card', card=C(t='rule', n=1, icon='flame', a='NO FLAME INSIDE', b='Not a match. Not a candle. Warmth wakes them.'), au={'tension': .5, 'hit': .8})
V("Water means melting snow. And melting snow means fire.", 'chloft', CN, (1500, 420, 1.2, 1.35, 0, 0), [Y(1500, 1000, 1.05, 'lookup', 0, 'det')], au={'tension': .4, 'wind': .5})
V("So you climb out the high window, thirty meters downwind, and light a fire in a biscuit tin.", 'chout', DAYL, (700, 760, 1.2, 1.35, 0, 0), [Y(560, 1000, 1.05, 'crouch', 0, 'det'), LU(860, 1000, .8, 'stand', 1, 'soft')], fx=['cfire'], au={'tension': .2, 'wind': .6, 'campfire': 1})
V("The fuel is hymn books. One book melts two liters. There are a hundred and eighty.", 'card', card=SUP(2, [['HYMN BOOKS (FUEL)', 180, '', 'cbook', 10], ['WATER PER BOOK', 2, ' L', 'bottle', 2]], 'THREE BOOKS A DAY · SIX LITERS'), au={'tension': .4, 'pops': 1})
V("And every hymn book is in the hands of a frozen person.", 'chnave', CN, (700, 860, 2.6, 2.9, 0, 0), au={'tension': 1, 'sting': .8, 'hb': .8}, gap=.6, **ROPE(0))
CARD(C(t='day', n=5), 1.2)

# ================= DAY 5 =================
V("Day five. You learn to take a book like a pickpocket. Thumb. Finger. Slide.", 'chnave', CN, (860, 860, 2.0, 2.2, 0, 0), [Y(960, 1060, 1.0, 'reach', 1, 'fear')], au={'tension': .9, 'paper': .6, 'hb': .8}, **ROPE(0))
V("Luka names them while you work. The baker. The mayor. Frau Huber, who gave him sweets after school.", 'chnave', CN, (960, 700, 1.4, 1.55, 0, 0), [LU(1020, 1040, .8, 'point', 1, 'sad')], au={'tension': .4, 'sad': .6}, **ROPE(0))
V("She always smelled like oranges. Now she smells like nothing.", 'chnave', CN, fc_=fc(LU(1020, 1040, .8, 'stand', 1, 'sad'), 2.6, 2.8), voice='luka', au={'tension': .3, 'sad': 1})
V("Then, in pew three, the book won't come. The fingers have closed around it.", 'chnave', CN, (700, 860, 2.8, 3.1, 0, 0, 2), au={'tension': 1, 'strain': .6, 'hb': 1}, **ROPE(0))
V("The thermometer on the organ says minus twelve. On day one, it said minus thirteen.", 'chloft', CN, (420, 560, 2.0, 2.2, 0, 0), au={'tension': .8, 'tick': 1, 'hb': .6})
V("Rule two. The high window stays open every night. Let the mountain in.", 'card', card=C(t='rule', n=2, icon='cwin', a='THE HIGH WINDOW STAYS OPEN', b='Every night. Minus twenty pours down the walls.'), au={'tension': .5, 'hit': .8, 'wind': .6})
V("Luka shows you his secret. Behind the organ, a little hatch into the roof. Too small for a grown-up.", 'chloft', CN, (520, 820, 1.5, 1.7, 0, 0), [LU(640, 1000, .8, 'point', 0, 'soft'), Y(900, 1000, 1.05, 'crouch', 1, 'det')], au={'tension': .3, 'creak': .6, 'mystery': .6})
V("It goes to the tower. There's a grate. You can see the bell, but nothing else.", 'chloft', CN, fc_=fc(LU(640, 1000, .8, 'stand', 0, 'det'), 2.6, 2.8), voice='luka', au={'tension': .5, 'mystery': 1}, gap=.6)
CARD(C(t='day', n=9), 1.2)

# ================= DAY 9 — THE ROPE MOVES =================
V("Day nine. Rule three. Nobody touches the bell rope.", 'card', card=C(t='rule', n=3, icon='cbell', a='NOBODY TOUCHES THE ROPE', b='One ring and forty-one people hear it.'), au={'tension': .5, 'hit': .8}, day=9)
V("So Luka chalks a line on the pillar beside it, level with the red grip.", 'chnave', CN, (1150, 660, 1.8, 2.0, 0, 0), au={'tension': .5, 'chalk': 1}, mark=0, **ROPE(0))
V("Next morning, the grip is twenty centimeters above the line.", 'chnave', CN, (1150, 640, 2.2, 2.5, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1}, flash='white', mark=20, **ROPE(0))
V("The wind gets into the tower. It pulls on the rope. That's all.", 'chloft', CN, fc_=fc(OD(1100, 1000, 1.05, 'stand', 1, 'det'), 2.4, 2.6), voice='oda', au={'tension': .6, 'wind': .5})
V("She doesn't look at the rope when she says it.", 'chloft', CN, (1100, 760, 1.6, 1.7, 0, 0), [OD(1100, 1000, 1.05, 'turn', 1, 'sad')], au={'tension': .5, 'mystery': 1}, gap=.6)
CARD(C(t='day', n=12), 1.2)

# ================= DAY 12 — PLAN ONE =================
V("Day twelve. Plan one. The next village, Kreuzbach, is eight kilometers down the valley.", 'chout', DAYL, (960, 640, 1.0, 1.1, 0, 0), [Y(800, 1000, 1.05, 'point', 1, 'det'), LU(1000, 1000, .8, 'stand', 1, 'det')], au={'tension': .4, 'wind': .6}, day=12)
V("You and Luka tie pew boards to your boots as snowshoes.", 'chout', DAYL, (900, 760, 1.2, 1.35, 0, 0), [Y(800, 1000, 1.05, 'crouch', 0, 'det'), LU(1060, 1000, .8, 'crouch', 1, 'det'), OD(1400, 1000, 1.0, 'stand', 1, 'sad')], au={'tension': .3, 'wood': .8})
V("Two and a half meters of soft snow. Every step, you sink to your hips.", 'chdeep', DAYL, (960, 760, 1.15, 1.3, 0, 0), [Y(800, 1000, 1.05, 'walk', 0, 'det', mv=20), LU(1060, 1000, .8, 'walk', 0, 'det', mv=20)], fx=['deep', 'snow'], au={'tension': .5, 'stepssoft': 1, 'breath': 1, 'wind': .6})
V("Then, from the forest below, you hear it. Not wind. Groaning.", 'choutv', DUSK, (1200, 640, 1.3, 1.5, 0, 0), [Y(600, 1000, 1.05, 'still', 0, 'fear'), LU(780, 1000, .8, 'still', 0, 'fear')], fx=['deep'], au={'tension': 1, 'groan': 1, 'silence': .3, 'hb': 1})
V("Down there, it's warmer. Down there, they're awake.", 'choutv', DUSK, (1450, 560, 1.8, 2.1, 0, 0), au={'tension': 1, 'groan': .8, 'hb': .8})
V("Back in the loft, Luka's toes are white. You rub them until he cries.", 'chloft', CN, (800, 820, 1.4, 1.55, 0, 0), [LU(700, 1000, .8, 'sit', 0, 'sad'), Y(900, 1000, 1.05, 'crouch', 1, 'sad'), OD(1180, 1000, 1.0, 'stand', 1, 'sad')], au={'tension': .4, 'sad': 1})
V("Plan one cost a day of food and a frostbitten toe. The valley is closed.", 'card', card=SUP(12, [['FOOD', 75600, ' cal', 'cbox', 6], ['HYMN BOOKS', 147, '', 'cbook', 7]], 'THE VALLEY IS AWAKE · NO WAY DOWN'), au={'tension': .6, 'pops': 1}, gap=.6)
CARD(C(t='day', n=16), 1.2)

# ================= DAY 16 — ANTON'S RING =================
V("Day sixteen is a Sunday. At ten o'clock, Oda goes very quiet.", 'chloft', CD, (1000, 700, 1.2, 1.35, 0, 0), [OD(1100, 1000, 1.05, 'sit', 1, 'sad'), LU(820, 1000, .8, 'sit', 0, 'soft')], au={'tension': .1, 'sad': .8}, day=16)
V("Forty years, Anton rang that bell at ten every Sunday. Three short, one long. So I'd know it was him.", 'chloft', CD, fc_=fc(OD(1100, 1000, 1.05, 'sit', 1, 'soft'), 2.4, 2.6), voice='oda', au={'tension': .05, 'sad': 1})
V("Three short. One long.", 'card', card=C(t='ring', title="ANTON'S RING"), au={'tension': .2, 'bellat': [.3, .95, 1.6, 2.6], 'bellg': .45, 'bellfar': 1, 'sad': .6}, gap=1.0)
V("He rang it at their wedding himself. He was late to his own wedding.", 'chloft', CD, fc_=fc(LU(820, 1000, .8, 'sit', 0, 'soft'), 2.6, 2.8), voice='luka', au={'tension': .05, 'warm': .6})
V("That night, the thermometer reads minus eleven. Even with the window open.", 'card', card=C(t='therm', title='THE CHURCH · NIGHT 16', from_=-12, temp=-11, note='ONE DEGREE FROM WAKING', dark=1), au={'tension': .8, 'tick': 1, 'hb': .6})
V("And in the front pew, Frau Huber's hands aren't folded anymore.", 'chnavet', CN, (560, 860, 2.6, 2.9, 0, 0), au={'tension': 1, 'sting': .8, 'hb': 1}, gap=.6, **ROPE(0))
CARD(C(t='day', n=20), 1.2)

# ================= DAY 20 — LIGHTS ON THE RIDGE =================
V("Day twenty. Minus twenty-six. The church drops to minus fourteen. For once, you sleep.", 'chext', DAYL, (900, 560, 1.0, 1.12, 0, 0), au={'tension': .1, 'wind': .3}, day=20)
V("That night, on the far ridge, you see lights. Snowmobiles. A rescue team, sweeping the valleys.", 'chextl', NIGHT, (900, 560, 1.0, 1.15, 0, 0), [Y(760, 780, .5, 'point', 1, 'det')], au={'tension': .5, 'enginefar': 1, 'riser': .4})
V("You wave a burning hymn book. The lights never stop.", 'chextl', NIGHT, (760, 640, 1.8, 2.0, 0, 0), [Y(760, 780, .5, 'lift', 0, 'fear')], fx=['torch'], au={'tension': .6, 'enginefar': .6, 'wind': .6})
V("When someone was lost in the snow, we rang the storm bell all night. So they could find us.", 'chloft', CN, fc_=fc(OD(1100, 1000, 1.05, 'stand', 1, 'sad'), 2.4, 2.6), voice='oda', au={'tension': .3, 'sad': .6})
V("Next morning, the red grip is forty centimeters above Luka's chalk line.", 'chnave', CN, (1150, 620, 2.2, 2.5, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1}, flash='white', gap=.6, mark=40, **ROPE(0))
CARD(C(t='day', n=23), 1.2)

# ================= DAY 23 — THE WARM WIND =================
V("Day twenty-three. The wind turns south. Warm. Plus four outside.", 'chext', DUSK, (900, 560, 1.0, 1.12, 0, 0, 3), fx=['wind'], au={'tension': .8, 'wind': 1, 'hb': .5}, day=23)
V("Inside, the thermometer climbs. Minus twelve. Minus eleven. Minus ten and a half.", 'card', card=C(t='therm', title='THE CHURCH · DAY 23', from_=-12, temp=-10.5, note='HALF A DEGREE', dark=1), au={'tension': 1, 'tick': 1, 'riser': .6, 'hb': .8})
V("You shut the high window. Rule two, upside down. Keep the warm out.", 'chlofto', CN, (1500, 600, 1.2, 1.35, 0, 0, 3), [Y(1500, 1000, 1.05, 'push', 0, 'det')], au={'tension': .7, 'slam': .6, 'wind': .8})
CARD(C(t='day', n=24), 1.2)

# ================= DAY 24 — THE BELL RANG =================
V("Day twenty-four. Two in the morning. The wind is screaming through the tower.", 'chnave', CN, (960, 520, 1.0, 1.1, 0, 0), [Y(820, 1060, 1.1, 'still', 0, 'fear')], au={'tension': 1, 'wind': 1, 'hb': .8}, day=24, **ROPE(2))
V("And the bell rings.", 'chnave', CN, (1150, 420, 1.3, 1.55, 0, 0, 5), au={'tension': 1, 'bell': 1, 'hb': 1}, flash='white', gap=.6, **ROPE(10))
V("The rope swings by itself. Again. And again.", 'chnave', CN, (1150, 600, 1.6, 1.9, 0, 0, 3), au={'tension': 1, 'bell': 2, 'bellgap': 1.6, 'hb': 1}, **ROPE(14))
V("All along the pews, heads lift. Forty-one faces turn up toward the sound.", 'chnavew', CN, (960, 640, 1.2, 1.4, 0, 0, 3), au={'tension': 1, 'bell': 1, 'groan': .8, 'hb': 1}, flash='red', **ROPE(12))
V("Luka is already in the hatch. You crawl after him, through dust and frozen bird nests.", 'chattic', CN, (900, 820, 1.2, 1.35, 0, 0), [Y(700, 1000, 1.05, 'crawl', 0, 'fear', mv=60), LU(1150, 1000, .8, 'crawl', 0, 'fear', mv=50)], au={'tension': 1, 'scrape': .8, 'bell': 1, 'hb': 1})
V("At the end, through the iron grate, you look into the bell chamber.", 'chtower', CN, (960, 560, 1.0, 1.1, 0, 0), au={'tension': 1, 'wind': .9, 'hb': 1}, **TOW(3, 'shut', fx=['grate']))
V("There's a man in a long coat and a flat cap, leaning against the slats. Frozen. Grey.", 'chtower', CN, (1400, 700, 1.7, 1.9, 0, 0), au={'tension': 1, 'sting': .8, 'hb': 1}, **TOW(3, 'shut', fx=['grate']))
V("His wrist is tied to the bell rope. With his own scarf.", 'chtower', CN, (1340, 700, 2.4, 2.7, 0, 0), au={'tension': 1, 'hb': 1}, **TOW(3, 'shut'))
V("He knew he was bitten. So he locked the door below him, tied himself to the rope, and rang the alarm until he turned.", 'chtower', CN, (1100, 560, 1.2, 1.3, 0, 0), au={'tension': .6, 'sad': 1, 'wind': .6}, **TOW(2, 'shut'))
V("The warm wind pours through the slats and rocks his frozen body. Every sway pulls the rope.", 'chtower', CN, (1100, 540, 1.1, 1.25, 0, 0, 3), au={'tension': 1, 'wind': 1, 'bell': 2, 'bellgap': 2.2, 'hb': .8}, **TOW(8, 'shut'))
V("He's still ringing it. Twenty-four days later.", 'chtower', CN, (1420, 700, 1.8, 2.0, 0, 0), au={'tension': .8, 'sad': 1, 'bell': 1}, gap=.6, **TOW(8, 'shut'))
V("Grandpa.", 'chattic', CN, fc_=fc(LU(1150, 1000, .8, 'crouch', 0, 'sad'), 2.6, 2.8), voice='luka', au={'tension': .4, 'sad': 1}, gap=.6)
V("In the grey face, one eye opens.", 'chtower', CN, (1450, 720, 2.8, 3.2, 0, 0, 3), au={'tension': 1, 'sting': 1, 'hit': .8, 'hb': 1}, flash='red', gap=.5, **TOW(5, 'one'))
V("The grate is bolted. But the bell hangs right beside it. Luka pushes his arm through the bars.", 'chtower', CN, (900, 620, 1.5, 1.65, 0, 0), au={'tension': 1, 'hb': 1, 'wind': .8}, **TOW(8, 'one', fx=['grate', 'lukarm']))
V("He wraps his scarf around the bell's iron tongue. Three times. Tight.", 'chtower', CN, (920, 700, 2.0, 2.2, 0, 0), au={'tension': 1, 'cloth': 1, 'hb': 1}, muffle=1, **TOW(8, 'one', fx=['lukarm']))
V("The next swing, the bell doesn't ring. It thuds. A dull, soft thud.", 'chtower', CN, (960, 520, 1.3, 1.4, 0, 0), au={'tension': .8, 'thump': 1, 'silence': .4}, muffle=1, gap=.6, **TOW(8, 'one'))
V("Then, below in the nave, a long creak of wood. Nine of them are standing up.", 'chnavee', CN, (960, 620, 1.1, 1.25, 0, 0), [Z(760, 980, .95, 'still', 0, 1), Z(1180, 960, .9, 'still', 1, 2), Z(980, 880, .7, 'still', 0, 0), Z(640, 860, .66, 'still', 0, 3), Z(1300, 850, .64, 'still', 1, 1)], au={'tension': 1, 'creak': 1, 'groan': .8, 'hb': 1}, flash='red', **ROPE(1))
V("At dawn, the wind dies. The nine freeze again, standing in the aisle. Between you and the food.", 'chnavee', CN, (960, 700, 1.3, 1.45, 0, 0), [Z(760, 980, .95, 'still', 0, 1, fz=1), Z(1180, 960, .9, 'still', 1, 2, fz=1), Z(980, 880, .7, 'still', 0, 0, fz=1), Z(640, 860, .66, 'still', 0, 3, fz=1), Z(1300, 850, .64, 'still', 1, 1, fz=1)], au={'tension': .8, 'wind': .4, 'hb': .7}, gap=.6, **ROPE(0))
CARD(C(t='day', n=26), 1.2)

# ================= DAY 26 — THE FOOD RUN =================
V("Day twenty-six. You creep to the vestry along the wall, past the front pew.", 'chnavee', CN, (960, 720, 1.15, 1.3, 0, 0), [Y(380, 1040, 1.0, 'crouchwalk', 0, 'fear', mv=40), Z(980, 880, .7, 'still', 0, 0, fz=1), Z(1180, 960, .9, 'still', 1, 2, fz=1)], au={'tension': 1, 'stepssoft': 1, 'hb': 1}, day=26, **ROPE(0))
V("On the way back, a box catches the end of a pew.", 'chnavee', CN, (520, 820, 1.7, 1.9, 0, 0), [Y(480, 1040, 1.0, 'hold', 1, 'fear', mv=-30)], au={'tension': 1, 'hb': 1, 'strain': .6}, **ROPE(0))
V("Cans spill across the stone floor. Nine heads turn at once.", 'chnaveb', CN, (960, 760, 1.2, 1.4, 0, 0, 8), [Y(420, 1040, 1.0, 'scared', 0, 'fear'), Z(980, 880, .7, 'still', 1, 0), Z(1180, 960, .9, 'still', 1, 2), Z(760, 980, .95, 'still', 1, 1)], au={'tension': 1, 'cans': 1, 'metalcrash': .6, 'groan': .8, 'hb': 1}, flash='red', **ROPE(0))
V("You leave it. Fourteen thousand calories, lying in the aisle.", 'chnaveb', CN, (960, 900, 1.8, 2.0, 0, 0), au={'tension': .7, 'sad': .6, 'hb': .6}, **ROPE(0))
V("That evening, Oda splits a can of peaches three ways. She gives Luka the biggest piece, and pretends she didn't.", 'chloft', CN, (960, 780, 1.3, 1.45, 0, 0), [OD(1100, 1000, 1.05, 'sit', 1, 'soft'), LU(820, 1000, .8, 'sit', 0, 'soft'), Y(600, 1000, 1.05, 'sit', 0, 'soft')], au={'tension': .05, 'warm': .8, 'sad': .4}, gap=.7)
CARD(C(t='day', n=29), 1.2)

# ================= DAY 29 — CLIMAX =================
V("Day twenty-nine. Night. On the far ridge, the snowmobile lights are back.", 'chextl', NIGHT, (900, 560, 1.0, 1.15, 0, 0), au={'tension': .6, 'enginefar': 1, 'riser': .4}, day=29)
V("They'll be gone by morning. They don't know anyone is up here.", 'chloft', CN, fc_=fc(OD(1100, 1000, 1.05, 'stand', 1, 'sad'), 2.4, 2.6), voice='oda', au={'tension': .5})
V("Then the wind turns south again. Warm. The church climbs past minus ten.", 'card', card=C(t='therm', title='THE CHURCH · NIGHT 29', from_=-12, temp=-9, note='THEY WAKE', dark=1), au={'tension': 1, 'wind': 1, 'tick': 1, 'riser': .8, 'hb': 1})
V("In the tower, Luka's scarf slips off the iron tongue. The bell starts ringing. And it doesn't stop.", 'chtower', CN, (960, 520, 1.2, 1.4, 0, 0, 6), au={'tension': 1, 'bell': 3, 'bellgap': 1.5, 'wind': 1, 'hb': 1}, flash='white', **TOW(12, 'open'))
V("Down in the nave, every pew creaks at once. They're standing. All of them. Following the sound.", 'chnaves', 'sred', (960, 640, 1.0, 1.15, 0, 0, 4), [Z(int(960 + (-1) ** i * (120 + 170 * (i % 5)) * (.95 * .84 ** (i // 3))), int(420 + 640 * .95 * .84 ** (i // 3)) - 10, .9 * .84 ** (i // 3), 'shamble', i % 2, i % 4, mv=(-1) ** (i + 1) * 25) for i in range(16)], au={'tension': 1, 'bell': 2, 'bellgap': 1.6, 'stepsmany': 1, 'groan': 1, 'hb': 1}, flash='red', **ROPE(12))
V("The first one reaches the loft. Oda swings the candlestick, and it tumbles back down.", 'chloft', 'sred', (1300, 760, 1.2, 1.4, 0, 0, 10), [OD(1300, 1000, 1.05, 'push', 0, 'det', stick=1), Z(1640, 1000, 1.0, 'reach', 1, 1, mv=-30), Y(900, 1000, 1.05, 'scared', 0, 'fear')], au={'tension': 1, 'hit': 1, 'thud': 1, 'groan': 1, 'bell': 1, 'hb': 1}, flash='white')
V("Into the hatch. Oda last. She jams the candlestick through the handle behind her.", 'chattic', CN, (900, 820, 1.2, 1.35, 0, 0, 4), [OD(420, 1000, 1.0, 'crawl', 0, 'fear', mv=50), Y(800, 1000, 1.05, 'crawl', 0, 'fear', mv=60), LU(1150, 1000, .8, 'crawl', 0, 'fear', mv=50)], au={'tension': 1, 'scrape': 1, 'pound': .8, 'bell': 1, 'hb': 1})
V("You kick the rusted grate. Three kicks. Four. It falls in.", 'chtower', CN, (900, 620, 1.4, 1.6, 0, 0, 10), au={'tension': 1, 'doorhits': 1, 'metalcrash': 1, 'bell': 1, 'hb': 1}, flash='white', **TOW(12, 'open', fx=['grate']))
V("Anton is swinging hard in the warm wind. Both eyes open. His free hand reaching for you.", 'chtower', CN, (1380, 700, 1.6, 1.85, 0, 0, 6), [Y(820, 1000, 1.05, 'scared', 0, 'fear')], au={'tension': 1, 'bell': 2, 'bellgap': 1.4, 'groan': 1, 'hb': 1}, **TOW(14, 'open'))
V("Oda puts her bread knife in your hand. Her hand doesn't shake. Yours does.", 'chtower', CN, fc_=fc(OD(660, 1000, 1.05, 'hold', 0, 'det'), 2.3, 2.5), au={'tension': .9, 'bell': 1, 'hb': 1}, **TOW(14, 'open'))
V("You saw at the rope above his wrist. The bell gives one last, long note.", 'chtower', CN, (1300, 700, 1.9, 2.2, 0, 0, 5), [Y(1150, 1000, 1.05, 'reach', 0, 'fear')], au={'tension': 1, 'strain': 1, 'bell': 1, 'hb': 1}, **TOW(10, 'open'))
V("Then the rope parts. And for the first time in twenty-nine days, the tower is quiet.", 'chtower', CN, (1100, 560, 1.3, 1.4, 0, 0), au={'silence': 1, 'tension': .5, 'snap': 1, 'drop_after': 1}, cut=1, gap=.9, **TOW(0, 'open'))
V("Luka takes the flat cap off his grandfather's head, and puts it on his own.", 'chtower', CN, (900, 700, 1.6, 1.75, 0, 0), [LU(900, 1000, .8, 'stand', 0, 'sad', v=1)], au={'tension': .2, 'sad': 1}, cut=1, gap=.7, **TOW(0, 'open', nocap=1))
V("Through the slats, you see the snowmobile lights. Turning away. Back over the ridge.", 'chextll', NIGHT, (500, 500, 1.6, 1.85, 0, 0), au={'tension': .8, 'enginefar': .6, 'hb': .7})
V("Then Oda puts both hands on the bell's iron tongue.", 'chtower', CN, (960, 600, 1.6, 1.75, 0, 0), [OD(860, 1000, 1.15, 'lift', 0, 'det'), LU(560, 1000, .8, 'stand', 0, 'fear', v=1)], au={'tension': .8, 'hb': .8}, cut=1, **TOW(0, 'open', nocap=1))
V("Let me.", 'chtower', CN, fc_=fc(OD(860, 1000, 1.15, 'lift', 0, 'det'), 2.3, 2.5), voice='oda', au={'tension': .6}, cut=1, gap=.5, **TOW(0, 'open', nocap=1))
V("She swings it into the bronze. Three short. One long.", 'chtower', CN, (960, 520, 1.2, 1.35, 0, 0, 4), [OD(860, 1000, 1.15, 'lift', 0, 'det')], au={'tension': .6, 'bellat': [.4, 1.05, 1.7, 2.9], 'bellg': 1.0}, cut=1, gap=1.2, **TOW(0, 'open', nocap=1))
V("Below, forty-one heads turn up toward the tower. They can't reach it. The door is still locked. From the inside.", 'chdoor', 'sred', (960, 600, 1.1, 1.25, 0, 0, 4), [Z(700, 1000, 1.0, 'reach', 0, 1), Z(1000, 1000, 1.05, 'reach', 0, 2), Z(1240, 1000, .98, 'reach', 1, 0)], au={'tension': 1, 'pound': 1, 'groan': 1, 'hb': 1})
V("On the ridge, the lights stop. And turn. And come toward you.", 'chextl', NIGHT, (500, 500, 1.6, 1.8, 0, 0), au={'tension': .3, 'enginefar': 1, 'warm': .6, 'riser': .5})
CARD(C(t='day', n=30), 1.2)

# ================= DAY 30 — RESCUE + HOOK =================
V("Day thirty. At dawn, you climb out through the slats and slide down the buried roof to a rescue sled.", 'chext', DUSK, (1100, 600, 1.1, 1.25, 0, 0), [Y(1240, 760, .5, 'walk', 0, 'soft'), LU(1120, 770, .42, 'walk', 0, 'soft', v=1), OD(1000, 770, .5, 'walk', 0, 'soft'), A('pax', 820, 780, .5, 'stand', 0, None, v=2)], fx=['sled'], au={'tension': .2, 'wind': .5, 'engine': .5}, day=30)
V("We nearly didn't turn around. We've been hearing bells all week.", 'chout', DUSK, fc_=fc(A('pax', 1100, 1000, 1.05, 'stand', 1, 'det', v=2), 2.3, 2.5), voice='medic', au={'tension': .5, 'mystery': .8})
V("All week? This bell was muffled for five days.", 'chout', DUSK, (900, 760, 1.2, 1.3, 0, 0), [Y(800, 1000, 1.05, 'stand', 0, 'fear'), A('pax', 1100, 1000, 1.05, 'stand', 1, 'det', v=2)], au={'tension': .8, 'mystery': 1, 'hb': .6})
V("The sled pulls away. And from the next valley, where nobody is left alive, a bell starts to ring.", 'chout', DUSK, (1400, 520, 1.5, 1.8, 0, 0), fx=['sled'], au={'tension': 1, 'mystery': 1, 'wind': .5, 'bellat': [1.8], 'bellg': .5, 'bellfar': 1, 'hb': .8})
V("Three short. One long.", 'card', card=C(t='ring', title='THE NEXT VALLEY', red=1), au={'tension': 1, 'bellat': [.3, .95, 1.6, 2.6], 'bellg': .6, 'bellfar': 1, 'hb': 1}, gap=.8)
V("Oda stares back at the tower where Anton still stands. Then at the next valley.", 'chout', DUSK, fc_=fc(OD(900, 1000, 1.05, 'turn', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'silence': .3, 'hb': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a ski patrol hut.", 'card', card=C(t='title', a='NEXT · THE PATROL HUT'), au={'tension': .5, 'mystery': 1})
V("Who rang the bell in the next valley? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WHO RANG', 'THE OTHER BELL?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
