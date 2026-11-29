# S1E6 — "Zombie Outbreak: 30 Days To Catch The Last Boat Out | S1E6 (Season Finale)"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('you', x, y, s, p, f, e, **k)
W = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('walt', x, y, s, p, f, e, **k)
Z = lambda x, y=1000, s=1, p='shamble', f=1, v=0, **k: A('inf', x, y, s, p, f, None, v=v, **k)
def fc(a, z=2.4, z1=None, shake=0, dx=0):
    return dict(cam=(a['x'] + dx, a['y'] - 210 * a['s'] + 40, z, z1 or z * 1.08, 0, 0, shake), actors=[a])
S = []
def V(text, env, light='brnight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='brnight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, fc_=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
TW = lambda **k: dict(t='tower', **k)
ROOF = (900, 640, .7)          # standing on top of the bus in brdeck
HORDE_E = [Z(300 + i * 230, 1000 + (i % 2) * 30, .95 - (i % 3) * .05, v=i, f=i % 2) for i in range(7)]
DECK_INF = [Z(1500 + i * 120, 1000, .85, 'run', 1, v=i, mv=-260) for i in range(4)]
SUP = lambda day, rows, note=None, instant=0: C(t='sup', day=day, rows=rows, note=note, instant=instant)
wat = lambda L: ['WATER', L, ' L', 'bottle', min(10, max(1, int(L / 2)))]
food = lambda cal: ['FOOD', cal, ' cal', 'can', min(10, max(1, int(cal / 2200)))]


# ===== S1E2 additions =====
N = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('nora', x, y, s, p, f, e, **k)
food2 = lambda cal: ['FOOD', cal, ' cal', 'can', min(10, max(1, int(cal / 4500)))]
DAYS = lambda d: ['DAYS LEFT', d, '', 'can', min(10, max(1, d))]
CLIMBER = lambda y, **k: Z(960, y, 1.0, 'climbl', 0, v=1, **k)
CROWD_ST = [Z(250 + i * 70, 1000 + (i % 2) * 20, 1.0, 'shamble', i % 2, v=i) for i in range(6)]
TOWERL = dict(fx=['nlamp'])

# ===== S1E3 additions =====
food3 = lambda cal: ['FOOD', cal, ' cal', 'can', min(10, max(1, int(cal / 14000)))]
wat3 = lambda L: ['WATER', L, ' L', 'bottle', min(10, max(1, int(L / 80)))]
ROPE = lambda a, y, s=1.0, e='fear', **k: A(a, 960, y, s, 'climbl', 0, e, **k)
PIER = dict(fx=['pier'])

# ===== S1E4 additions =====
TY = lambda x, y=1000, s=1.0, p='hold', f=0, e='fear', **k: Y(x, y, s, p, f, e, torch=1, **k)
TW_ = lambda x, y=1000, s=1.0, p='walk', f=0, e='fear', **k: W(x, y, s, p, f, e, **k)
FAR_HEADS = [[1160, 600, .45], [1260, 640, .55], [1380, 690, .7], [1520, 740, .8], [1100, 570, .35], [1450, 650, .5]]
NEAR_HEADS = [[1120, 640, .6], [1300, 700, .8], [1500, 760, 1.0], [1700, 820, 1.15], [1240, 600, .5], [1620, 690, .75], [1420, 620, .55]]
HANDS = [[1180, 880, .9, .2], [1420, 860, .8, .6], [1650, 900, 1.0, 1.0], [520, 890, .9, 1.3], [300, 900, 1.0, 1.7], [1840, 880, .8, 2.0]]
RATIONS = lambda cal: ['FOOD', cal, ' cal', 'bar', min(10, max(1, int(cal / 9000)))]

# ===== S1E5 additions =====
M = lambda x, y=1000, s=1.0, p='stand', f=0, e='calm', **k: A('mia', x, y, s, p, f, e, **k)
def fcm(a, z=2.4, z1=None):
    return dict(cam=(a['x'], a['y'] - 150 * a['s'] + 20, z, z1 or z * 1.08, 0, 0, 0), actors=[a])
WING = [Z(180 + i * 170, 905, .95, ['still', 'lunge', 'shamble'][i % 3], 0, v=i) for i in range(6)]
WING_B = [Z(150 + i * 130, 905 + (i % 2) * 10, .92, 'still', 0, v=i + 2) for i in range(8)]
YW3 = lambda p='stand', e='fear': [Y(1330, 1000, 1.0, p, 1, e), N(1530, 1000, 1.0, p, 1, e), W(1730, 1000, 1.0, p, 1, e)]
H = 'hosp'
SO = lambda x, y=1000, s=1.0, p='stand', f=1, e='fear', **k: A('sol', x, y, s, p, f, e, **k)
N_ = 'brnight'
BOW = lambda xs, y=1000, s=1.0: [Z(x, y, s, 'slump', 0 if x < 960 else 1, v=i) for i, x in enumerate(xs)]
HOSPG = lambda: [Y(700, 1000, 1.0, 'stand', 0, 'det'), N(940, 1000, 1.0, 'stand', 0, 'det'), W(1180, 1000, 1.0, 'stand', 1, 'det'), M(1400, 1000, 1.0, 'stand', 1, 'calm')]
FIRE = dict(fx0=1180, fx1=1900, fy=930)

# ================= COLD OPEN — DAY 180, 23:41 =================
V("The boards are shaking under your feet. Three hundred of them are running right behind you.", 'p9', N_, (960, 560, 1.0, 1.08, 0, 0), [Y(950, 1000, 1.0, 'run', 0, 'fear', mv=40), M(790, 1000, 1.0, 'run', 0, 'fear', mv=40)] + [Z(150 + i * 140, 1000, 1.0, 'run', 0, v=i, mv=90) for i in range(4)], fx=['navy', 'horde9'], bx=1560, bdx=140, by=890, bs=.55, hx0=-380, hx1=560, hdx=60, hn=75, au={'tension': .9, 'run': .9, 'hb': .8, 'riser': .6}, day=180)
V("Ahead, a gray warship is pulling away from the pier. Searchlights sweeping the water.", 'p9', N_, (1300, 640, 1.2, 1.35, 0, 0), fx=['navy'], bx=1480, bdx=160, by=890, bs=.6, foam=1, au={'tension': .9, 'engine': .8, 'hb': .7})
V("It's day one hundred and eighty. Thirty days to reach one boat. And you have forty seconds.", 'p9', N_, fc_=fc(Y(960, 1000, 1.0, 'run', 0, 'fear'), 2.2, 2.5), actors=[Z(560, 1000, 1.0, 'run', 0, v=1, mv=60)], fx=['horde9'], hx0=-700, hx1=300, hn=70, au={'tension': 1, 'hb': 1, 'run': .8})
V("In your hand, a little girl's hand. But Walter and Nora aren't beside you anymore.", 'p9', N_, (900, 700, 1.5, 1.7, 0, 0), [Y(1010, 1000, 1.0, 'run', 0, 'fear', mv=30), M(860, 1000, 1.0, 'run', 0, 'fear', mv=30)], au={'tension': .9, 'sad': .6, 'run': .6})
V("On the deck, a soldier raises his rifle. You can't tell who he's aiming at.", 'ndeck', N_, (1100, 760, 1.3, 1.5, 0, 0), [SO(1250, 1000, 1.0, 'aim', 1, 'fear')], au={'tension': 1, 'riser': .8, 'hit': .6})
V("The girl he came to take? Or the person holding her hand?", 'ndeck', N_, fc_=fc(SO(1250, 1000, 1.0, 'aim', 1, 'fear'), 2.6, 3.0), au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.7, flash='red')
CARD(C(t='title', a='30 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 151: THE ROAD =================
V("Day one fifty-one. Nora's radio hasn't changed. One passenger. The asset only.", 'reception', H, (960, 640, 1.0, 1.12, 0, 0), HOSPG(), au={'tension': .7, 'hum': .6, 'static': .3}, day=151)
V("Pier Nine is on the east bank. Three point four kilometers from the front doors. And between you and the water, an entire city of them.", 'card', card=C(t='rmap', title='EAST BANK · THE ROUTE'), au={'tension': .7, 'pops': 1})
V("First problem: the road.", 'card', card=C(t='prob', n=1, icon='skull', a='THE ROAD', b='3.4 km to Pier Nine'), au={'tension': .7, 'hit': .8})
V("Walter counts them from the roof, through binoculars. Sixty-eight for every hundred meters. All the way to the harbor.", 'estreet', 'brdusk', (960, 560, 1.0, 1.12, 0, 0), [W(560, 1000, 1.0, 'point', 0, 'det')], fx=['horde9'], hx0=900, hx1=1900, hn=90, hs=.7, hy=800, au={'tension': .8, 'wind': .5})
V("Two thousand, three hundred and twelve. Between you and one boat. And one little girl who can't run.", 'card', card=C(t='math', title='THE ROAD', lines=['3,400 m · 68 per 100 m', ['= 2,312 INFECTED', '#c33a2f', 110], 'and one 8-year-old']), au={'tension': .8, 'pops': 1})
V("I've driven a bus through worse, kid. Not much worse. But worse.", 'reception', H, fc_=fc(W(1180, 1000, 1.0, 'stand', 1, 'soft'), 2.5, 2.7), au={'tension': .3, 'warm': .4}, voice='walt', gap=.5)
V("Second problem: Mia.", 'card', card=C(t='prob', n=2, icon='ear', a='THE BOW', b='Does it work outside?'), au={'tension': .8, 'hit': 1})
V("Day one fifty-five. The test. Mia walks out through the front doors. Alone. With her bear.", 'estreet', N_, (900, 640, 1.2, 1.35, 0, 0), [M(700, 1000, 1.0, 'walk', 0, 'calm', mv=60)] + [Z(1300 + i * 120, 1000, 1.0, 'shamble', 1, v=i, mv=-30) for i in range(5)], au={'tension': .9, 'stepssoft': .8, 'groan': .4}, day=155)
V("They turn. They run. And fifteen meters from her, every single one of them stops.", 'estreet', N_, (1100, 640, 1.2, 1.4, 0, 0), [M(700, 1000, 1.0, 'stand', 0, 'calm')] + [Z(1000 + i * 110, 1000, 1.0, 'run', 1, v=i, mv=-120) for i in range(5)], au={'tension': 1, 'run': .8, 'hb': .8, 'drop_after': 1}, gap=.6)
V("And bow their heads. Row after row. As if she were a queen.", 'estreet', N_, (1000, 620, 1.2, 1.4, 0, 0), [M(700, 1000, 1.0, 'stand', 0, 'calm')] + BOW([1000, 1100, 1200, 1300, 1400, 1500, 1600]), au={'tension': 1, 'silence': .4, 'hum': 1})
V("They only listen when it's quiet.", 'estreet', N_, fc_=fcm(M(900, 1000, 1.4, 'stand', 0, 'calm'), 2.3, 2.6), au={'tension': .7}, voice='mia', gap=.7)
V("You measure it with a rope. Fifteen meters. A circle of silence, walking at the speed of an eight-year-old.", 'estreet', N_, (960, 700, 1.2, 1.3, 0, 0), [M(960, 1000, 1.0, 'stand', 0, 'calm'), Y(700, 1000, 1.0, 'walk', 0, 'det', mv=20)] + BOW([300, 420, 1500, 1620, 1740]), au={'tension': .7, 'pops': .5})
V("Rule eleven. Stay inside the circle. Nothing louder than a whisper.", 'card', card=C(t='rule', n=11, icon='ear', a='STAY IN THE CIRCLE', b='Nothing louder than a whisper'), au={'tension': .7, 'hit': .6})
CARD(C(t='day', n=160), 1.6)

# ================= DAY 160: THE TEST — AND THE HELICOPTER =================
V("Day one sixty. The real test. Four hundred meters down Mercy Street, inside Mia's circle.", 'estreet', N_, (960, 640, 1.0, 1.12, 0, 0), [M(900, 1000, 1.0, 'walk', 0, 'calm', mv=40), Y(700, 1000, 1.0, 'walk', 0, 'fear', mv=40), N(540, 1000, 1.0, 'walk', 0, 'fear', mv=40), W(380, 1000, 1.0, 'limp', 0, 'det', mv=40)] + BOW([1300, 1450, 1600, 1750]), au={'tension': .8, 'stepssoft': 1, 'hum': .5}, day=160)
V("It works. Forty of them on each side. Heads down, like a church.", 'estreet', N_, (960, 640, 1.2, 1.3, 0, 0), [M(960, 1000, 1.0, 'walk', 0, 'calm', mv=30)] + BOW([200, 340, 480, 1400, 1540, 1680]), au={'tension': .8, 'silence': .3, 'hum': .8})
V("Then you hear it. Rotors. Coming in low from the river.", 'estreet', N_, (1100, 520, 1.1, 1.3, 0, 0), fx=['chop'], cx0=200, cdx=900, cy=170, gx=1000, au={'tension': 1, 'riser': 1, 'hb': .8, 'engine': .6})
V("A searchlight sweeps the street. And a loudspeaker booms. Asset detected. Remain where you are.", 'estreet', 'bred', (960, 540, 1.0, 1.15, 0, 3), [M(900, 1000, 1.0, 'stand', 0, 'fear'), Y(700, 1000, 1.0, 'stand', 0, 'fear')], fx=['chop'], cx0=900, cdx=200, cy=150, gx=900, au={'tension': 1, 'static': .8, 'hit': .8}, voice='radio', flash='white')
V("The noise tears the silence apart. Forty heads come up. All at once.", 'estreet', 'bred', (900, 640, 1.2, 1.4, 0, 4), [Z(300 + i * 130, 1000, 1.0, 'lunge', 0, v=i) for i in range(4)] + [Z(1400 + i * 120, 1000, 1.0, 'lunge', 1, v=i + 4) for i in range(3)], au={'tension': 1, 'growl': 1, 'hit': 1, 'scream': .5}, flash='red')
V("You run. Nine minutes, back to the hospital doors. With the whole street behind you.", 'estreet', 'bred', (900, 640, 1.2, 1.2, 0, 0, 4), [Y(900, 1000, 1.0, 'run', 0, 'fear', mv=200), N(700, 1000, 1.0, 'run', 0, 'fear', mv=200)] + [Z(300 + i * 110, 1000, 1.0, 'run', 0, v=i, mv=220) for i in range(5)], au={'tension': 1, 'run': 1, 'growl': .6})
V("Walter's ankle gives out at the gate. You drag him the last ten meters. Nora bolts the door.", 'reception', 'hospred', (960, 700, 1.2, 1.4, 0, 3), [W(1000, 1000, 1.0, 'fallen', 1, 'fear'), Y(760, 1000, 1.0, 'pull', 0, 'fear')], au={'tension': 1, 'hit': .8, 'slam': 1}, gap=.5)
V("That's the plan that failed. The army doesn't just watch the road. It listens to it.", 'reception', H, fc_=fc(N(940, 1000, 1.0, 'stand', 0, 'sad'), 2.4, 2.6), au={'tension': .6, 'sad': .5}, voice='nora', gap=.5)
V("A helicopter passes every four hours. Twenty-ten. Midnight-ten. Four-ten.", 'card', card=C(t='math', title='THE WINDOW', lines=['HELICOPTER: 20:10 · 00:10 · 04:10', 'BOAT LEAVES: 00:00', ['LEAVE 21:30 · ARRIVE 22:52', '#2f7a3a', 72]]), au={'tension': .7, 'pops': 1})
V("Three point four kilometers at two and a half an hour. Eighty-two minutes. If nothing goes wrong.", 'card', card=C(t='math', title='THE WALK', lines=['3.4 km ÷ 2.5 km/h', ['= 82 MINUTES', '#222', 110], 'if nothing goes wrong']), au={'tension': .6, 'pops': 1})
CARD(C(t='day', n=165), 1.6)

# ================= DAY 165: THE LAB =================
V("Day one sixty-five. Mia leads you down three floors. To a steel door with no handle.", 'reception', 'hospdim', (960, 640, 1.2, 1.35, 0, 0), [M(900, 1000, 1.0, 'walk', 0, 'calm', mv=40), Y(700, 1000, 1.0, 'walk', 0, 'fear', mv=40), W(1180, 1000, 1.0, 'limp', 1, 'det', mv=-30)], au={'tension': .8, 'hum': .6, 'steps': .6}, day=165)
V("Sub-level three. Doctor Pham's lab. Mia has known where it was for a hundred and sixty days. And she never opened it.", 'lab', H, (960, 600, 1.0, 1.12, 0, 0), [M(500, 1000, 1.0, 'stand', 0, 'sad'), Y(760, 1000, 1.0, 'stand', 0, 'fear'), N(1100, 1000, 1.0, 'stand', 1, 'det')], au={'tension': .8, 'hum': .8, 'mystery': .8})
V("On the desk, a camcorder. A red light, still blinking. Walter presses play.", 'lab', H, (925, 560, 1.8, 2.0, 0, 0), au={'tension': .9, 'beep': .6, 'mystery': .8})
V("Day zero. Eleven-forty p.m. If you are watching this, then Mia is still alive. Thank God.", 'lab', 'hospdim', (925, 540, 1.6, 1.8, 0, 0), au={'tension': .9, 'static': .4}, voice='pham', gap=.4)
V("Her blood is not a disease. It is a signal. Every infected person who senses it goes quiet. They bow to her.", 'lab', 'hospdim', (1670, 400, 1.6, 1.8, 0, 0), au={'tension': .9, 'hum': .8}, voice='pham', gap=.4)
V("The army doesn't want a cure. A cure needs a hundred children like her. There is only one.", 'lab', 'hospdim', (340, 440, 1.6, 1.7, 0, 0), au={'tension': .9, 'mystery': .8}, voice='pham', gap=.4)
V("They want a leash. An army of the dead, that obeys one little girl.", 'lab', 'hospred', (925, 540, 1.7, 1.9, 0, 0), au={'tension': 1, 'riser': .8, 'hit': .6}, voice='pham', gap=.6)
V("If she reaches the north, she will never be a child again. Please. Don't let them take her.", 'lab', 'hospred', (925, 540, 1.9, 2.1, 0, 0), au={'tension': 1, 'sad': .6, 'drop_after': 1}, voice='pham', gap=.9)
V("The army isn't coming to save her. It's coming to collect her.", 'lab', 'hospdim', fc_=fc(W(1180, 1000, 1.0, 'stand', 1, 'fear'), 2.5, 2.8), au={'tension': 1, 'hit': .8}, voice='walt', gap=.7, flash='red')
V("And then Nora's radio crackles. The same flat voice. East bank sanitization. Day one eighty-one. Oh six hundred.", 'card', card=C(t='dradio', mode='voice', ch='MILITARY'), au={'tension': 1, 'static': 1, 'hit': .6}, voice='radio', gap=.4)
V("Sanitization. Fire, from the air, on every street. Six a.m., the day after the boat leaves.", 'card', card=C(t='math', title='THE DEADLINE', lines=['BOAT: DAY 180 · 00:00', ['EAST BANK BURNS: DAY 181 · 06:00', '#c33a2f', 66], 'nobody stays']), au={'tension': 1, 'pops': 1, 'riser': .6})
V("So that's the choice. Hand her over, and die on a burning street. Or walk her up that pier yourself.", 'lab', H, (960, 640, 1.0, 1.1, 0, 0), [M(500, 1000, 1.0, 'stand', 0, 'sad'), Y(760, 1000, 1.0, 'stand', 0, 'sad'), N(1100, 1000, 1.0, 'stand', 1, 'sad'), W(1300, 1000, 1.0, 'stand', 1, 'det')], au={'tension': .7, 'sad': .6})
V("No. We don't hand her over. She walks up that pier, and she decides.", 'lab', H, fc_=fc(W(1300, 1000, 1.0, 'stand', 1, 'det'), 2.5, 2.7), au={'tension': .6}, voice='walt', gap=.6)
CARD(C(t='day', n=170), 1.6)

# ================= DAY 170: THE FIRE LINE =================
V("Day one seventy. Walter's plan. Pier Nine hangs off a wooden trestle. Sixty meters. Tarred timber, a hundred years dry.", 'p9gate', N_, (1500, 660, 1.2, 1.35, 0, 0), [W(1000, 1000, 1.0, 'point', 0, 'det')], au={'tension': .7, 'wind': .5}, day=170)
V("Fire doesn't care how many there are, kid. It only cares what's under them.", 'p9gate', N_, fc_=fc(W(1000, 1000, 1.0, 'stand', 0, 'det'), 2.5, 2.7), au={'tension': .7}, voice='walt', gap=.5)
V("Ninety liters of gasoline from the hospital garage. Six cans. Fifteen liters each.", 'card', card=C(t='loot', title='THE GARAGE', items=[['bottle', '6 cans × 15 L'], ['bar', '90 L petrol'], ['can', '1 box of matches']]), au={'tension': .5, 'pops': 1})
V("One and a half liters a meter. One match. And no way back across it.", 'card', card=C(t='math', title='THE FIRE LINE', lines=['60 m trestle · 90 L', '= 1.5 L PER METER', ['ONE MATCH. NO WAY BACK.', '#c33a2f', 80]]), au={'tension': .8, 'pops': 1})
V("Rule twelve. Never let go of Mia's hand.", 'card', card=C(t='rule', n=12, icon='skull', a="DON'T LET GO", b="Of Mia's hand. Not for anything."), au={'tension': .7, 'hit': .6})
CARD(C(t='day', n=178), 1.6)

# ================= DAY 178: GOODBYES =================
V("Day one seventy-eight. Last night in the hospital. Walter takes off his bus-driver's cap, and sets it on your head. Right over the beanie.", 'reception', H, (960, 740, 1.5, 1.7, 0, 0), [W(1080, 1000, 1.0, 'reach', 1, 'soft'), Y(760, 1000, 1.0, 'stand', 0, 'sad')], au={'tension': .3, 'sad': .8}, day=178)
V("Bus drivers always check the doors, kid. Somebody has to stay and close this one.", 'reception', H, fc_=fc(W(1080, 1000, 1.0, 'stand', 1, 'soft'), 2.5, 2.7), au={'tension': .3, 'sad': .7}, voice='walt', gap=.8)
V("Nora hands you her headset. Her last radio.", 'reception', H, fc_=fc(N(940, 1000, 1.0, 'reach', 0, 'soft'), 2.4, 2.6), au={'tension': .3, 'sad': .6})
V("Channel sixteen. If you ever hear static, it's me.", 'reception', H, fc_=fc(N(940, 1000, 1.0, 'stand', 0, 'soft'), 2.5, 2.7), au={'tension': .3, 'sad': .7}, voice='nora', gap=.8)
V("Mia climbs into Walter's lap. And falls asleep before he finishes the story about the night his bus ran out of road.", 'reception', H, (1100, 780, 1.6, 1.8, 0, 0), [W(1100, 1000, 1.0, 'sit', 1, 'soft'), M(1010, 1000, .9, 'sit', 1, 'soft')], au={'tension': .2, 'sad': .8, 'warm': .6}, gap=.7)
CARD(C(t='day', n=180), 1.6)

# ================= DAY 180: THE WALK =================
V("Day one eighty. Nine-thirty p.m. The front doors of Saint Mary's open for the last time.", 'estreet', N_, (960, 640, 1.0, 1.12, 0, 0), [M(960, 1000, 1.0, 'walk', 0, 'calm', mv=40), Y(780, 1000, 1.0, 'walk', 0, 'fear', mv=40, ), N(620, 1000, 1.0, 'walk', 0, 'fear', mv=40), W(460, 1000, 1.0, 'limp', 0, 'det', mv=40)] + BOW([1300, 1440, 1580, 1720]), au={'tension': .8, 'stepssoft': 1, 'hum': .6}, day=180)
V("Four of you. One circle of silence. Two thousand of them, all around.", 'estreet', N_, (960, 600, 1.4, 1.5, 0, 0), [M(960, 1000, 1.0, 'walk', 0, 'calm', mv=30)] + BOW([240, 380, 520, 1400, 1540, 1680], 1000, 1.0), au={'tension': .9, 'silence': .3, 'hum': 1})
V("They bow. Row after row. Like a street full of mourners.", 'estreet', N_, (960, 620, 1.2, 1.35, 0, 0), BOW([160, 280, 400, 520, 1400, 1520, 1640, 1760]), au={'tension': .9, 'hum': 1})
V("Kilometer one. Kilometer two. Mia hums. Very softly. A lullaby. And the infected sway in time.", 'estreet', N_, fc_=fcm(M(960, 1000, 1.4, 'walk', 0, 'soft'), 2.3, 2.6), au={'tension': .7, 'hum': 1, 'warm': .5})
V("At two point six, a wall of fire across the road. The army's burn line. The detour costs you forty minutes.", 'estreet', 'bred', (960, 640, 1.0, 1.15, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'fear'), M(900, 1000, 1.0, 'stand', 0, 'calm')], fx=['flames'], fx0=1100, fx1=1900, fy=930, fh=230, au={'tension': .9, 'fire': .8, 'hit': .6})
V("Twenty-three twenty. Three minutes from the pier gate. And you hear it. Rotors. Ten minutes early.", 'p9gate', N_, (960, 400, 1.1, 1.3, 0, 0), fx=['chop'], cx0=200, cdx=500, cy=160, gx=700, au={'tension': 1, 'riser': 1, 'engine': .8, 'hb': .8})
V("The searchlight finds the four of you at the gate. Asset in sight. All others, step away.", 'p9gate', 'bred', (900, 640, 1.2, 1.3, 0, 3), [Y(740, 1000, 1.0, 'stand', 0, 'fear'), M(860, 1000, 1.0, 'stand', 0, 'fear'), N(560, 1000, 1.0, 'stand', 0, 'fear'), W(420, 1000, 1.0, 'stand', 0, 'fear')], fx=['chop'], cx0=900, cdx=100, cy=150, gx=800, au={'tension': 1, 'static': .8, 'hit': 1}, voice='radio', flash='white')
V("The circle breaks. Every head on the street comes up. Two thousand of them, at once.", 'estreet', 'bred', (900, 640, 1.2, 1.4, 0, 4), [Z(160 + i * 120, 1000, 1.0, 'lunge', 0, v=i) for i in range(6)] + [Z(1400 + i * 110, 1000, 1.0, 'lunge', 1, v=i + 6) for i in range(4)], au={'tension': 1, 'growl': 1, 'scream': .8, 'hit': 1}, flash='red')
V("Walter doesn't say a word. He just pushes you through the gate.", 'p9gate', 'bred', (700, 700, 1.4, 1.6, 0, 0), [W(560, 1000, 1.0, 'push', 0, 'fear'), Y(760, 1000, 1.0, 'run', 0, 'fear', mv=80), M(880, 1000, 1.0, 'run', 0, 'fear', mv=80)], au={'tension': 1, 'run': .8, 'slam': .8})
V("Go! I've got the door!", 'p9gate', 'bred', fc_=fc(W(560, 1000, 1.1, 'stand', 0, 'fear'), 2.7, 3.0), au={'tension': 1, 'hit': .8}, voice='walt', gap=.2)
V("He and Nora split the cans along the trestle. Nora strikes the match. Her hands are perfectly steady.", 'p9gate', 'bred', (1500, 760, 1.4, 1.6, 0, 0), [N(1400, 1000, 1.0, 'crouch', 0, 'det'), W(1280, 1000, 1.0, 'crouch', 0, 'det')], au={'tension': .9, 'hb': .8, 'drip': .5})
V("Sixty meters of fire, in four seconds. A wall of orange between the street and the water. And Walter and Nora on the wrong side of it.", 'p9gate', 'bred', (1400, 700, 1.1, 1.2, 0, 0), [W(1120, 1000, 1.0, 'stand', 0, 'fear'), N(1020, 1000, 1.0, 'stand', 0, 'fear')], fx=['flames', 'horde9'], fx0=1180, fx1=1900, fy=930, fh=260, hx0=100, hx1=900, hn=60, hs=.9, hy=880, au={'tension': 1, 'fire': 1, 'growl': .8, 'hit': 1}, flash='red')
V("Most of them stop at the flames. But three hundred got through before they closed.", 'p9gate', 'bred', (1100, 700, 1.3, 1.5, 0, 0), [Z(900 + i * 120, 1000, 1.0, 'run', 0, v=i, mv=180) for i in range(4)], fx=['flames'], fx0=1180, fx1=1900, fy=930, fh=220, au={'tension': 1, 'run': 1, 'fire': .8, 'growl': .6})
V("Behind you, on the burning trestle, two small shapes are waving. Walter. Nora. Getting smaller, with every step.", 'p9', 'bred', (700, 700, 1.1, 1.2, 0, 0), [Y(1010, 1000, 1.0, 'run', 0, 'sad', mv=30), M(860, 1000, 1.0, 'run', 0, 'sad', mv=30), W(110, 1000, .5, 'stand', 0, 'soft'), N(190, 1000, .5, 'stand', 0, 'soft')], fx=['flames'], fx0=0, fx1=380, fy=960, fh=200, au={'tension': .8, 'sad': .8, 'fire': .6, 'run': .6}, gap=.5)

# ================= DAY 180 — THE END OF THE PIER =================
V("Which is how you end up running down a pier at twenty-three forty-one. A child's hand in yours.", 'p9', N_, (960, 560, 1.0, 1.1, 0, 0), [Y(950, 1000, 1.0, 'run', 0, 'fear', mv=40), M(790, 1000, 1.0, 'run', 0, 'fear', mv=40)] + [Z(150 + i * 140, 1000, 1.0, 'run', 0, v=i, mv=90) for i in range(4)], fx=['navy', 'horde9'], bx=1560, bdx=140, by=890, bs=.55, hx0=-380, hx1=560, hdx=60, hn=75, au={'tension': 1, 'run': 1, 'hb': 1})
V("The pier ends. The boat is six meters out. And the gap keeps growing.", 'p9', N_, (1500, 680, 1.3, 1.4, 0, 0), [Y(1500, 1000, 1.0, 'stand', 0, 'fear'), M(1380, 1000, 1.0, 'stand', 0, 'fear')], fx=['navy'], bx=1850, bdx=200, by=890, bs=.8, foam=1, au={'tension': 1, 'engine': 1, 'hb': 1})
V("Step away from the child. The asset only.", 'ndeck', 'bred', (1100, 700, 1.4, 1.6, 0, 0), [SO(1250, 1000, 1.0, 'aim', 1, 'fear'), SO(1450, 1000, 1.0, 'aim', 1, 'fear')], au={'tension': 1, 'static': .6, 'hit': .8}, voice='radio', gap=.3)
V("Three hundred of them hit the end of the pier. And you have nowhere left to run.", 'p9', 'bred', (800, 660, 1.2, 1.35, 0, 0), [Y(1500, 1000, 1.0, 'stand', 0, 'fear'), M(1380, 1000, 1.0, 'stand', 0, 'fear')], fx=['horde9'], hx0=-300, hx1=1100, hdx=200, hn=90, au={'tension': 1, 'growl': 1, 'run': 1, 'hb': 1})
V("Mia lets go of your hand. And steps in front of you. Between the rifles and your chest.", 'p9', 'bred', (1380, 700, 1.5, 1.7, 0, 0), [Y(1500, 1000, 1.0, 'stand', 0, 'fear'), M(1380, 1000, 1.0, 'stand', 1, 'calm', mv=60)], au={'tension': 1, 'hb': 1, 'hit': .6})
V("Then she turns around, to face them. And says one word.", 'p9', 'bred', (1000, 640, 1.2, 1.5, 0, 0), [M(1380, 1000, 1.0, 'stand', 1, 'calm')] + [Z(500 + i * 120, 1000, 1.0, 'run', 0, v=i, mv=110) for i in range(5)], au={'tension': 1, 'growl': .8, 'riser': 1}, gap=.3)
V("Quiet.", 'p9', 'bred', fc_=fcm(M(1380, 1000, 1.4, 'stand', 1, 'calm'), 2.5, 2.9), au={'tension': 1, 'hit': 1, 'drop_after': 1}, voice='mia', gap=1.0, flash='white')
V("On the boat, the captain cuts the engines. The helicopter backs away. And the whole harbor goes silent.", 'p9', 'brnight', (1500, 640, 1.2, 1.3, 0, 0), fx=['navy'], bx=1700, bdx=0, by=890, bs=.8, au={'silence': 1, 'tension': .5, 'drop': 1}, gap=.9)
V("Three hundred infected, on the end of a pier. They stop. And one by one, every one of them bows.", 'p9', 'brnight', (900, 640, 1.2, 1.4, 0, 0), [M(1380, 1000, 1.0, 'stand', 1, 'calm'), Y(1500, 1000, 1.0, 'stand', 0, 'fear')] + BOW([300, 440, 580, 720, 860, 1000, 1140], 1000, 1.0), au={'silence': .6, 'hum': 1, 'tension': .7})
V("The captain stares. He understands. If she stays on this pier, she doesn't need an army at all.", 'nbridge', 'hospdim', (960, 600, 1.0, 1.15, 0, 0), [SO(960, 1000, 1.0, 'stand', 0, 'fear')], au={'tension': .8, 'hum': .6, 'mystery': .6}, gap=.5)
V("The engines roar back to life. The boat turns toward the pier. And a voice says, both. Bring both.", 'p9', 'brnight', (1500, 640, 1.2, 1.4, 0, 0), [Y(1500, 1000, 1.0, 'stand', 0, 'soft'), M(1380, 1000, 1.0, 'stand', 1, 'soft')], fx=['navy'], bx=1800, bdx=-160, by=890, bs=.85, foam=1, au={'engine': 1, 'tension': .6, 'warm': .6}, voice='radio')

# ================= THE BOAT =================
V("You step onto the deck. Mia's hand in yours. And you don't look back until the pier is a line of fire.", 'ndeck', 'brnight', (700, 700, 1.1, 1.2, 0, 0), [Y(900, 1000, 1.0, 'stand', 1, 'sad'), M(780, 1000, 1.0, 'stand', 1, 'sad'), W(160, 650, .25, 'stand', 0, 'soft'), N(230, 650, .25, 'stand', 0, 'soft')], au={'tension': .4, 'sad': .8, 'engine': .5, 'wind': .5})
V("Walter's cap smells of diesel and coffee. You keep it on.", 'ndeck', 'brnight', fc_=fc(Y(900, 1000, 1.0, 'stand', 1, 'sad'), 2.5, 2.8), au={'tension': .3, 'sad': .8}, gap=.7)
V("The captain doesn't speak. He just slides a chart across the table. A red line, running north.", 'nbridge', 'hospdim', (940, 580, 1.5, 1.7, 0, 0), au={'tension': .7, 'hum': .6, 'mystery': .8})
V("Summit Station. Twenty-eight hundred meters up. Where it's minus twenty, and they can't move.", 'nbridge', 'hospdim', (940, 560, 1.9, 2.1, 0, 0), au={'tension': .8, 'wind': .8, 'mystery': 1})
V("Then the radio on the console crackles. A voice. A child's voice, very faint. Is anyone there? It's so cold.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .6}, voice='eli', gap=.3)
V("Mia, is that you?", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), au={'tension': 1, 'static': .8, 'hit': .6}, voice='eli', gap=.8)
V("That's Eli. That's my brother. Doctor Pham said I was the only one.", 'nbridge', 'hospdim', fc_=fcm(M(900, 1000, 1.4, 'stand', 0, 'sad'), 2.3, 2.6), au={'tension': .9, 'sad': .6}, voice='mia', gap=.8)
V("But the voice isn't on this boat. It's coming from the mountain. And it only broadcasts when the temperature drops to minus twenty.", 'nbridge', 'hospred', (940, 580, 1.2, 1.5, 0, 0), au={'tension': 1, 'static': .6, 'riser': 1, 'drop_after': 1}, gap=1.2)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Season two. Winter.", 'card', card=C(t='title', a='SEASON 2 · WINTER'), au={'tension': .5, 'mystery': 1})
V("Would you have let Mia choose? Tell me in the comments. And subscribe, so you're here when winter comes.", 'card', card=C(t='chalk', msg=['MINUS 20.']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
