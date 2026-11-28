# S1E5 — "Zombie Outbreak: The Hospital Where It Started | S1E5"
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

# ================= COLD OPEN — DAY 150 =================
V("This is day one hundred and fifty.", 'qcorr', 'hospflick', fc_=fc(Y(960, 1000, 1.0, 'scared', 0, 'fear'), 2.2, 2.5), au={'tension': .8, 'hum': .6, 'hit': .8}, day=150, flash='white')
V("You're standing in a hospital corridor. And every wall is made of glass.", 'qcorr', 'hospflick', (960, 560, 1.0, 1.15, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'fear'), W(1180, 1000, 1.0, 'stand', 1, 'fear')], au={'tension': .8, 'hum': .6})
V("Behind the glass, dozens of them. Pressed flat against it. Staring.", 'qwin', 'hospflick', (720, 600, 1.1, 1.3, 0, 0), WING + [Y(1500, 1000, 1.0, 'stand', 1, 'fear')], fx=['slap'], sl=3, au={'tension': .9, 'groan': .5, 'hb': .6})
V("At the far end of the corridor, a child. Holding a teddy bear.", 'qcorr', 'hospdim', (960, 520, 1.7, 2.1, 0, 0), fx=['kidend'], ky=690, ks=.7, au={'tension': 1, 'mystery': 1, 'riser': .8})
V("The lights begin to flicker.", 'qcorr', 'hospflick', (960, 500, 1.2, 1.35, 0, 0, 3), fx=['kidend'], ky=690, ks=.7, au={'tension': 1, 'hum': 1, 'hit': .6})
V("Kid. Don't tap the glass. Don't even blink.", 'qcorr', 'hospflick', fc_=fc(W(960, 1000, 1.1, 'stand', 0, 'fear'), 2.6, 2.9), au={'tension': 1}, voice='walt', gap=.5)
V("And the strangest part is this. Not one of them is looking at you. They're all looking at her.", 'qwin', 'hospflick', (700, 600, 1.4, 1.6, 0, 0), WING_B, fx=['slap'], sl=2, au={'tension': 1, 'groan': .4, 'hb': .8})
V("Walter swallows. Then he says the two words you were hoping he wouldn't.", 'qcorr', 'hospred', fc_=fc(W(960, 1000, 1.1, 'stand', 0, 'sad'), 2.6, 2.9), au={'tension': 1, 'riser': 1})
V("Patient zero.", 'qcorr', 'hospred', fc_=fc(W(960, 1000, 1.1, 'stand', 0, 'fear'), 2.8, 3.2, ), au={'tension': 1, 'hit': 1, 'drop_after': 1}, voice='walt', gap=1.0, flash='red')
CARD(C(t='title', a='29 DAYS EARLIER'), 2.0, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 121: THE LOBBY =================
V("Day one hundred and twenty-one. Six a.m. You climb the stairs out of the dark, and nothing follows you.", 'shosp', 'sub', (900, 640, 1.0, 1.12, 0, 0), [W(560, 1000, 1.0, 'limp', 0, 'sad'), Y(780, 1000, 1.0, 'walk', 0, 'fear', mv=40), N(980, 1000, 1.0, 'walk', 0, 'det', mv=40)], au={'tension': .7, 'drip': .6, 'stepssoft': .6}, day=121)
V("The stairs open into the lobby of Saint Mary's Hospital. Wheelchairs on their sides. Plastic sheeting hanging like curtains.", 'reception', H, (960, 620, 1.0, 1.12, 0, 0), [Y(700, 1000, 1.0, 'stand', 0, 'fear'), N(940, 1000, 1.0, 'stand', 0, 'det'), W(1180, 1000, 1.0, 'stand', 1, 'det')], au={'tension': .7, 'hum': .6})
V("And the lights are on. In a city with no power, somebody is keeping this building alive.", 'reception', H, (960, 220, 1.6, 1.8, 0, 0), au={'tension': .8, 'hum': 1, 'mystery': .6})
V("A hospital. Finally, somewhere with a decent waiting room.", 'reception', H, fc_=fc(N(940, 1000, 1.0, 'stand', 0, 'det'), 2.4, 2.6), au={'tension': .4}, voice='nora', gap=.4)
V("You're soaked, frozen, and awake for twenty-six hours. And there's one problem that can't wait.", 'reception', H, fc_=fc(Y(900, 1000, 1.0, 'stand', 0, 'sad'), 2.4, 2.6), au={'tension': .5, 'sad': .4})
V("First problem: food.", 'card', card=C(t='prob', n=1, icon='can', a='FOOD', b='Two days left'), au={'tension': .7, 'hit': .8})
V("The ration packs are almost gone. Seven thousand, two hundred calories. Three people. Thirty-six hundred a day.", 'card', card=SUP(121, [RATIONS(7200), DAYS(2)], '3 × 1,200 = 3,600 CAL A DAY', 1), au={'tension': .6, 'pops': 1})
V("Walter breaks his last ration bar in two. And hands you the bigger half.", 'reception', H, (960, 760, 1.6, 1.8, 0, 0), [W(1080, 1000, 1.0, 'reach', 1, 'soft'), Y(760, 1000, 1.0, 'stand', 0, 'sad')], au={'tension': .4, 'sad': .6})
V("Eat, kid. I already had mine.", 'reception', H, fc_=fc(W(1080, 1000, 1.0, 'stand', 1, 'soft'), 2.5, 2.7), au={'tension': .3}, voice='walt', gap=.6)
V("He hasn't eaten since the ferry. You both know it.", 'reception', H, fc_=fc(Y(760, 1000, 1.0, 'stand', 0, 'sad'), 2.4, 2.6), au={'tension': .4, 'sad': .6}, gap=.4)
V("Hospitals have kitchens. Walter finds the floor plan on the wall.", 'reception', H, (1200, 780, 1.5, 1.7, 0, 0), [W(1080, 1000, 1.0, 'point', 1, 'det')], au={'tension': .5})
V("Kitchen's on level one. West wing. Straight through the quarantine ward.", 'reception', H, fc_=fc(W(1080, 1000, 1.0, 'stand', 1, 'det'), 2.5, 2.7), au={'tension': .6}, voice='walt', gap=.4)
V("The quarantine wing is a corridor, a hundred and ten meters long. With glass walls on both sides.", 'qcorr', H, (960, 560, 1.0, 1.2, 0, 0), [Y(900, 760, .5, 'walk', 0, 'fear', mv=20), N(1000, 760, .5, 'walk', 0, 'det', mv=20)], au={'tension': .8, 'hum': .6, 'stepssoft': .6})
V("Two hundred and twelve rooms. Every room has someone in it.", 'card', card=C(t='math', title='THE QUARANTINE WING', lines=['212 rooms · 1 patient each', 'every patient: infected', ['212 DOORS · ALL LOCKED', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1})
V("They don't scream. They don't bang. They just turn their heads. Slowly. All together.", 'qwin', H, (720, 600, 1.2, 1.4, 0, 0), WING + [Y(1500, 1000, 1.0, 'stand', 1, 'fear')], au={'tension': .9, 'groan': .5, 'hb': .5})
V("Walter taps the door frame. Magnetic locks. Electric.", 'qwin', H, (1420, 800, 1.7, 1.9, 0, 0), [W(1420, 1000, 1.0, 'point', 0, 'det')], au={'tension': .7, 'hum': .6})
V("That's what the lights are, kid. Those aren't lights. Those are locks.", 'qwin', H, fc_=fc(W(1420, 1000, 1.0, 'stand', 0, 'fear'), 2.6, 2.9), au={'tension': .9}, voice='walt', gap=.5)
V("If the power dies, two hundred and twelve doors open at once.", 'qcorr', 'hospred', (960, 540, 1.3, 1.6, 0, 0), au={'tension': 1, 'hum': 1, 'riser': .6})
V("Second problem: power.", 'card', card=C(t='prob', n=2, icon='battery', a='POWER', b='The lights are the lock'), au={'tension': .8, 'hit': 1})
V("You follow the thick cables down to the basement. And you find the heart of the building.", 'generator', H, (960, 640, 1.0, 1.12, 0, 0), [Y(640, 1000, 1.0, 'walk', 0, 'fear', mv=40), W(900, 1000, 1.0, 'limp', 0, 'det', mv=30)], au={'tension': .7, 'engine': .6, 'stepssoft': .6})
V("A diesel generator the size of a bus. And the fuel gauge says nine hundred and forty liters.", 'generator', H, (900, 600, 1.2, 1.3, 0, 0), fx=['gauge'], lv=940, au={'tension': .7, 'engine': .8})
V("It burns five liters an hour. A hundred and twenty a day. Nine hundred and forty liters is less than eight days.", 'card', card=C(t='math', title='THE FUEL', lines=['940 L in the tank', '5 L an hour = 120 L a day', ['= 7.8 DAYS, THEN THE DOORS OPEN', '#c33a2f', 70]]), au={'tension': .8, 'pops': 1})
V("Rule nine. The lights stay on. Nobody touches a switch. Not even to sleep in the dark.", 'card', card=C(t='rule', n=9, icon='battery', a='LIGHTS STAY ON', b='Nobody touches a switch'), au={'tension': .8, 'hit': .6})
CARD(C(t='day', n=122), 1.6)

# ================= DAY 122: THE KITCHEN RUN =================
V("Day one twenty-two. The kitchen run. Eighty meters of glass, in your socks.", 'qcorr', H, (960, 560, 1.0, 1.2, 0, 0), [Y(930, 780, .55, 'crouchwalk', 0, 'fear', mv=20), N(1020, 780, .55, 'crouchwalk', 0, 'fear', mv=20), W(990, 760, .5, 'crouchwalk', 0, 'fear', mv=20)], au={'tension': .8, 'hum': .6, 'stepssoft': 1}, day=122)
V("Third problem: them.", 'card', card=C(t='prob', n=3, icon='ear', a='THEM', b='Behind the glass'), au={'tension': .8, 'hit': 1}, flash='white')
V("At meter sixty, the bleach bottle in your pack knocks the glass. A tiny sound. Tick.", 'qwin', H, (800, 780, 1.6, 1.8, 0, 0), WING[:4] + [Y(1180, 1000, 1.0, 'crouchwalk', 1, 'fear')], au={'tension': 1, 'hit': .5, 'hb': 1})
V("Every head turns. And then a hand slams the glass. Then ten.", 'qwin', 'hospred', (720, 600, 1.2, 1.5, 0, 0, 4), WING + [Y(1500, 1000, 1.0, 'stand', 1, 'fear')], fx=['slap'], sl=6, au={'tension': 1, 'hit': 1, 'growl': .8, 'glass': 1}, flash='red')
V("A crack. Thin as a hair. Creeping across the pane.", 'qwin', 'hospred', (620, 480, 1.6, 1.9, 0, 0), WING[:3], fx=['slap'], sl=3, cr=2, au={'tension': 1, 'glass': 1, 'hb': 1})
V("Rule eight. You freeze.", 'qwin', 'hospred', fc_=fc(Y(1450, 1000, 1.0, 'stand', 1, 'fear'), 2.6, 2.8), au={'tension': 1, 'hb': 1})
V("Sixty seconds. The cracks stop. The hands slide down the glass, one by one.", 'qwin', H, (720, 560, 1.4, 1.5, 0, 0), WING[:3], fx=['slap'], sl=1, cr=2, au={'tension': .8, 'hb': .7})
V("But that tick was Nora's bleach bottle, knocking against the glass in your pack. The last of it, from the water tower. You leave it lying on the floor. You don't go back for it.", 'qwin', H, fc_=fc(Y(1450, 1000, 1.0, 'stand', 1, 'sad'), 2.4, 2.7), au={'tension': .7, 'sad': .6, 'drop_after': 1}, gap=.7)
V("Rule ten. Never touch the glass. Not with a hand. Not with a bag. Not with your breath.", 'card', card=C(t='rule', n=10, icon='skull', a="DON'T TOUCH THE GLASS", b='Not a hand. Not a bag. Not a breath.'), au={'tension': .7, 'hit': .6})
V("The kitchen is untouched. Sixty kilos of rice. Forty of pasta. A hundred and twenty cans.", 'card', card=C(t='loot', title="ST. MARY'S · KITCHEN", items=[['rice', '60 kg rice'], ['bar', '40 kg pasta'], ['can', '120 cans'], ['bottle', 'oil + salt']]), au={'tension': .4, 'pops': 1})
V("Almost four hundred thousand calories. A hundred and eight days, for three people.", 'card', card=SUP(122, [food3(392000), DAYS(108)], '3 × 1,200 = 3,600 CAL A DAY', 1), au={'tension': .4, 'pops': 1})
V("For the first time in a hundred and twenty days, food is not a problem.", 'storage', H, fc_=fc(Y(900, 1000, 1.0, 'sit', 0, 'soft'), 2.4, 2.6), au={'tension': .3, 'warm': .5})
V("Walter laughs. A real one. A hundred and eight days, kid. I might learn to cook.", 'storage', H, fc_=fc(W(1100, 1000, 1.0, 'stand', 1, 'soft'), 2.5, 2.7), au={'tension': .2, 'warm': .6}, voice='walt', gap=.6)
V("But Walter isn't smiling. He's staring at the sink. In it, there's a small bowl. And a spoon. Still wet.", 'storage', H, (1400, 760, 2.0, 2.3, 0, 0), [W(1100, 1000, 1.0, 'stand', 1, 'det')], au={'tension': .9, 'drip': 1, 'mystery': 1})
V("Nobody has been in this kitchen in a hundred and twenty days. And somebody ate lunch here today.", 'storage', H, fc_=fc(N(1000, 1000, 1.0, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=.8)
CARD(C(t='day', n=124), 1.6)

# ================= DAY 124: THE GAUGE =================
V("Day one twenty-four. Walter checks the generator. Three days of burning. It should say five hundred and eighty liters.", 'generator', H, (900, 640, 1.1, 1.2, 0, 0), [W(560, 1000, 1.0, 'stand', 0, 'det')], au={'tension': .6, 'engine': .8}, day=124)
V("It says nine hundred and forty. Exactly full.", 'generator', H, (1400, 560, 1.4, 1.6, 0, 0), fx=['gauge'], lv=940, au={'tension': 1, 'mystery': 1, 'hit': .8})
V("Nobody refuels a generator by accident. Somebody tops it up. Every night. A hundred and twenty liters.", 'generator', H, fc_=fc(W(300, 1000, 1.0, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': .9}, voice='walt', gap=.4)
V("There's a huge fuel tank in the next room. Twenty thousand liters, with a valve wheel the size of a dinner plate.", 'generator', H, (1300, 500, 1.5, 1.7, 0, 0), au={'tension': .8, 'engine': .6})
V("Whoever's been turning it is taking care of this building. And of everyone in it.", 'generator', H, fc_=fc(N(300, 1000, 1.0, 'stand', 0, 'det'), 2.4, 2.7), au={'tension': .8}, voice='nora', gap=.5)
V("Day one twenty-seven. Two a.m. You hide behind the crates, and you wait.", 'generator', 'hospdim', (700, 700, 1.4, 1.6, 0, 0), [Y(560, 1000, 1.0, 'peek', 0, 'fear'), W(820, 1000, 1.0, 'peek', 0, 'det')], au={'tension': .8, 'engine': .6, 'hb': .5}, day=127)
V("Three o'clock. Footsteps. Small ones. Soft, and light, like someone who doesn't want to be heard.", 'generator', 'hospdim', (1300, 760, 1.4, 1.6, 0, 0), au={'tension': 1, 'stepssoft': 1, 'hb': .8})
V("A shape, no taller than your hip. A bear tucked under one arm. And two small hands on the valve wheel.", 'generator', 'hospdim', (1640, 780, 1.8, 2.0, 0, 0), fx=['kid', 'valve'], kx=1740, ky=900, ks=.75, au={'tension': 1, 'mystery': 1, 'riser': .8, 'hit': .6})
V("It's her. The silhouette from the stairs. The one who drew the arrows.", 'generator', 'hospdim', fc_=fc(Y(300, 1000, 1.0, 'peek', 0, 'fear'), 2.6, 2.9), au={'tension': 1, 'mystery': 1})
V("You take one step. A crate scrapes. The little shape turns, and runs.", 'generator', 'hospdim', (1100, 800, 1.2, 1.4, 0, 0, 4), [Y(1000, 1000, 1.0, 'run', 0, 'fear', mv=160)], fx=['kid'], kx=1500, ky=900, ks=.75, au={'tension': 1, 'run': 1, 'hit': .8}, flash='white')
V("You chase her up four flights of service stairs. Sixty seconds behind. And at the top, a door with a sticker on it. A cartoon giraffe.", 'wardDoor', H, (960, 640, 1.2, 1.4, 0, 0), [Y(760, 1000, 1.0, 'run', 0, 'fear', mv=100)], au={'tension': .9, 'run': .6, 'steps': 1})
V("Ward Four. Children.", 'ward', H, (960, 560, 1.0, 1.15, 0, 0), [Y(600, 1000, 1.0, 'walk', 0, 'fear', mv=40), W(300, 1000, 1.0, 'limp', 0, 'det', mv=40)], au={'tension': .8, 'hum': .6})
CARD(C(t='day', n=130), 1.6)

# ================= DAY 130: THE NEST =================
V("Day one thirty. You find where she lives.", 'ward', H, (960, 640, 1.0, 1.15, 0, 0), [Y(600, 1000, 1.0, 'walk', 0, 'soft', mv=40)], au={'tension': .6, 'hum': .4}, day=130)
V("A blanket fort between two beds. A night-light. Eleven crayon drawings, taped to the wall. All of them the same.", 'ward', H, (1300, 560, 1.5, 1.7, 0, 0), au={'tension': .7, 'mystery': .8})
V("A little girl, in a bed, behind a window. And a red cross on every door.", 'card', card=C(t='drawing', back=1, lines=['a girl in a bed', 'a window', 'doors with red X', 'everyone is asleep']), au={'tension': .7, 'mystery': 1})
V("Under the bed, a shoebox. Inside it, a diary. A child's handwriting. Thick crayon.", 'ward', H, (700, 900, 2.0, 2.3, 0, 0), [Y(960, 1000, 1.0, 'crouch', 1, 'soft')], au={'tension': .7, 'paper': 1})
V("Day two. The soldiers took Doctor Pham away. Day four. They put me on a boat. I was good.", 'card', card=C(t='log', title="MIA'S DIARY", lines=['DAY 2 - Soldiers took Dr. Pham away.', 'DAY 4 - They put me on a boat. I was good.', 'DAY 12 - I pulled the horn. Please come.', 'DAY 25 - The soldiers left. Alone.', 'DAY 90 - I let them out so you would run.', 'DAY 96 - I drew the arrows. Follow me.'], red=[4]), au={'tension': .8, 'paper': 1})
V("Day twelve. I pulled the horn so someone would come. Day ninety. I let the bad ones out, so the three nice people would run.", 'card', card=C(t='log', title="MIA'S DIARY", lines=['DAY 2 - Soldiers took Dr. Pham away.', 'DAY 4 - They put me on a boat. I was good.', 'DAY 12 - I pulled the horn. Please come.', 'DAY 25 - The soldiers left. Alone.', 'DAY 90 - I let them out so you would run.', 'DAY 96 - I drew the arrows. Follow me.'], red=[2, 4]), au={'tension': 1, 'paper': .6, 'mystery': 1})
V("The horn. The chain on the car deck. The arrows in the tunnel. It was her. All of it.", 'ward', H, fc_=fc(Y(960, 1000, 1.0, 'crouch', 1, 'fear'), 2.5, 2.8), au={'tension': .9, 'mystery': 1})
V("She didn't want you dead. She wanted you here.", 'ward', H, fc_=fc(N(1300, 1000, 1.0, 'stand', 1, 'fear'), 2.4, 2.7), au={'tension': .9}, voice='nora', gap=.8)
V("Behind you, a floorboard creaks.", 'ward', 'hospdim', (1000, 640, 1.2, 1.3, 0, 0, 3), [M(1500, 1000, 1.0, 'stand', 1, 'calm')], au={'tension': 1, 'hit': .7, 'hb': .8}, flash='white')
V("She's smaller than you thought. Eight years old. Dark hair. A yellow cardigan over a hospital gown.", 'ward', H, fc_=fcm(M(1500, 1000, 1.4, 'stand', 1, 'calm'), 2.2, 2.4), au={'tension': .8, 'mystery': .8})
V("Please don't turn off the lights.", 'ward', H, fc_=fcm(M(1500, 1000, 1.4, 'stand', 1, 'sad'), 2.4, 2.7), au={'tension': .8}, voice='mia', gap=.6)
V("They're sleeping. If it gets dark, they wake up.", 'ward', H, fc_=fcm(M(1500, 1000, 1.4, 'stand', 1, 'calm'), 2.4, 2.7), au={'tension': .9}, voice='mia', gap=.7)
V("Her name is Mia. And she's been alone in this hospital for a hundred and thirty days.", 'ward', H, (1100, 700, 1.3, 1.5, 0, 0), [Y(800, 1000, 1.0, 'crouch', 1, 'soft'), M(1250, 1000, 1.0, 'stand', 1, 'soft')], au={'tension': .5, 'sad': .6})
CARD(C(t='day', n=135), 1.6)

# ================= DAY 135: THE RECORDS =================
V("Day one thirty-five. Mia won't talk about the beginning. So you go and find it yourselves.", 'records', H, (900, 640, 1.0, 1.15, 0, 0), [N(700, 1000, 1.0, 'walk', 0, 'det', mv=30), W(1200, 1000, 1.0, 'limp', 1, 'det', mv=-30)], au={'tension': .6, 'hum': .4}, day=135)
V("The records room. Admissions, day zero. The first page is a child's chart.", 'records', H, (1500, 640, 1.6, 1.8, 0, 0), [W(1380, 1000, 1.0, 'point', 0, 'det')], au={'tension': .7, 'paper': 1})
V("Mia, age eight. Admitted at two fourteen in the morning. Fever of forty-one degrees. No bite. No wound.", 'card', card=C(t='log', title="ST. MARY'S · ADMISSIONS · DAY 0", lines=['MIA R. - AGE 8 - ADMITTED 02:14', 'Fever 41.2 C. No bite. No wound.', 'Ward 4 roommates: 11.', 'ALL 11 SYMPTOMATIC BY 08:40.', 'Patient herself: NO SYMPTOMS.'], red=[3, 4]), au={'tension': .8, 'paper': 1, 'mystery': 1})
V("Eleven children shared her room. By eight forty, every one of them was infected. Every one but her.", 'card', card=C(t='log', title="ST. MARY'S · ADMISSIONS · DAY 0", lines=['MIA R. - AGE 8 - ADMITTED 02:14', 'Fever 41.2 C. No bite. No wound.', 'Ward 4 roommates: 11.', 'ALL 11 SYMPTOMATIC BY 08:40.', 'Patient herself: NO SYMPTOMS.'], red=[3, 4]), au={'tension': 1, 'paper': .6, 'mystery': 1})
V("Then the doctor's handwriting. Shaky. Pressed so hard it tore the page.", 'card', card=C(t='log', title="DR. PHAM · NOTE · DAY 0", lines=['She is not sick.', 'She is the source.', 'And she is perfectly fine.', 'ARMY LIAISON NOTIFIED.', 'DO NOT DISCHARGE.'], red=[1, 4]), au={'tension': 1, 'paper': 1, 'hit': .6})
V("She is not sick. She is the source.", 'records', 'hospdim', fc_=fc(N(700, 1000, 1.0, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'hit': .8}, voice='nora', gap=.8)
V("That's why they blew up a river. That's why the soldiers sealed every bridge. They weren't stopping the outbreak from crossing.", 'records', 'hospdim', fc_=fc(W(1200, 1000, 1.0, 'stand', 1, 'fear'), 2.5, 2.8), au={'tension': 1, 'riser': .6}, voice='walt', gap=.3)
V("They were stopping her.", 'records', 'hospdim', fc_=fc(Y(900, 1000, 1.0, 'stand', 0, 'fear'), 2.7, 3.0), au={'tension': 1, 'hit': 1, 'drop_after': 1}, gap=1.0, flash='red')
V("Walter crouches in front of her, bad ankle and all. Nobody takes you anywhere you don't want to go. That's a promise from an old bus driver.", 'records', H, (1000, 760, 1.5, 1.7, 0, 0), [W(1200, 1000, 1.0, 'kneel', 1, 'soft'), M(900, 1000, 1.0, 'stand', 0, 'soft')], au={'tension': .3, 'sad': .8}, gap=.6)
CARD(C(t='day', n=145), 1.6)

# ================= DAY 145: THE WARD =================
V("Day one forty-five. Mia takes your hand. She wants to show you something. She says it's the only thing she's ever been good at.", 'ward', H, (1000, 640, 1.2, 1.35, 0, 0), [Y(800, 1000, 1.0, 'stand', 1, 'soft'), M(1010, 1000, 1.0, 'walk', 1, 'soft', mv=60)], au={'tension': .5, 'sad': .5}, day=145)
V("She walks you down the quarantine wing. Straight down the middle. Where the glass is thickest.", 'qcorr', H, (960, 560, 1.0, 1.2, 0, 0), [M(960, 820, .55, 'walk', 0, 'calm', mv=20), Y(860, 900, .7, 'walk', 0, 'fear', mv=20)], au={'tension': .9, 'stepssoft': 1, 'hum': .6})
V("And as she walks, the hands slide down the glass. One after another. Like a wave going out.", 'qwin', H, (720, 600, 1.2, 1.4, 0, 0), WING + [M(1450, 1000, 1.0, 'walk', 1, 'calm', mv=-120)], au={'tension': .9, 'groan': .3, 'hb': .5})
V("They don't slam. They don't snarl. They bow their heads. All of them, all at once. Facing her.", 'qwin', H, (700, 600, 1.4, 1.6, 0, 0), [Z(180 + i * 170, 905, .95, 'slump', 0, v=i) for i in range(6)], au={'tension': 1, 'silence': .4, 'hum': 1})
V("They're not guarding her. They're waiting for her.", 'qwin', H, fc_=fc(N(1500, 1000, 1.0, 'stand', 1, 'fear'), 2.4, 2.7), au={'tension': 1}, voice='nora', gap=.8)
CARD(C(t='day', n=150), 1.8, {'hit': 1, 'drop': 1}, flash='red')

# ================= DAY 150: BACK TO THE CORRIDOR =================
V("Which brings you back to day one hundred and fifty. The corridor. The flickering lights.", 'qcorr', 'hospflick', (960, 560, 1.0, 1.15, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'fear'), W(1180, 1000, 1.0, 'stand', 1, 'fear')], fx=['kidend'], ky=690, ks=.7, au={'tension': .9, 'hum': .8}, day=150)
V("At midnight, Nora's radio crackles. The same military voice. But this time, it isn't talking to the city.", 'card', card=C(t='dradio', mode='voice', ch='MILITARY'), au={'tension': 1, 'static': 1})
V("Asset located. Saint Mary's Hospital. Extraction at Pier Nine, day one eighty, midnight.", 'card', card=C(t='dradio', mode='voice', ch='MILITARY'), au={'tension': 1, 'static': .8}, voice='radio', gap=.4)
V("The last boat. One passenger. Repeat. The asset only.", 'card', card=C(t='dradio', mode='voice', ch='MILITARY'), au={'tension': 1, 'static': .8, 'hit': .6}, voice='radio', gap=.8)
V("One seat, kid. Thirty days. And one seat.", 'qcorr', 'hospred', fc_=fc(W(960, 1000, 1.1, 'stand', 0, 'sad'), 2.6, 2.9), au={'tension': 1}, voice='walt', gap=.6)
V("Mia walks up the corridor toward you. The glass goes quiet on both sides.", 'qcorr', 'hospflick', (960, 640, 1.0, 1.2, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'fear'), W(1180, 1000, 1.0, 'stand', 1, 'fear'), M(960, 780, .5, 'walk', 0, 'calm', mv=60)], au={'tension': .9, 'stepssoft': 1, 'hum': .8})
V("She looks up at you, and she doesn't ask for the boat. She doesn't ask for anything.", 'qcorr', H, fc_=fcm(M(960, 1000, 1.4, 'stand', 0, 'sad'), 2.3, 2.6), au={'tension': .7, 'sad': .6}, gap=.4)
V("She just holds out her hand. Because somewhere in the last thirty days, you became the people she chose.", 'qcorr', H, (1000, 700, 1.5, 1.7, 0, 0), [Y(800, 1000, 1.0, 'reach', 0, 'soft'), M(1120, 1000, 1.0, 'stand', 1, 'soft')], au={'tension': .5, 'sad': .8}, gap=.8)
V("Thirty days. One boat. One seat. And a little girl that two armies, and one whole river, couldn't stop.", 'qcorr', 'hospred', (960, 480, 1.3, 1.7, 0, 0), fx=['kidend'], ky=690, ks=.7, au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.2)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Day one hundred and eighty. The Last Boat Out.", 'card', card=C(t='title', a='S1E6 · THE LAST BOAT'), au={'tension': .5, 'mystery': 1})
V("Would you hand her over to the army? Tell me in the comments. And subscribe, so you're here for the season finale.", 'card', card=C(t='chalk', msg=['ONE SEAT.']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
