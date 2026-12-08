# S2E9 — "Zombie Outbreak: 30 Days Trapped On A Snowed-In Highway"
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
F = lambda x, y=1000, s=1.0, p='stand', f=0, e='soft', **k: A('finn', x, y, s, p, f, e, **k)



# ---------- S2E9 helpers ----------
RO = lambda x, y=790, s=1.05, p='stand', f=0, e='det', **k: A('rosa', x, y, s, p, f, e, **k)
BN = lambda x, y=790, s=1.08, p='stand', f=0, e='sad', **k: A('benno', x, y, s, p, f, e, **k)
JU = lambda x, y=790, s=.74, p='stand', f=0, e='soft', **k: A('juno', x, y, s, p, f, e, **k)
MD = lambda x, y=1000, s=1.05, p='stand', f=0, e='soft', **k: A('medic', x, y, s, p, f, e, **k)
NIGHT, DUSK, DAYL, WARM = 'snight', 'sdusk', 'sday', 'hwarm'
HERO = Y(330, 885, 1.55, 'peek', 0, 'fear')
EX = dict(ex=[1105, 712], ek=.55)
BX = dict(ex=[345, 865], ek=1.0)

# ================= COLD OPEN — NIGHT 19 =================
V("Three thousand cars. Every driver still in their seat. And one engine just started.", 'hwxc', NIGHT, (960, 540, 1.0, 1.1, 0, 0), [HERO], fx=['hwexh', 'snow'], **EX, au={'tension': 1, 'motor': .9, 'sting': 1, 'hb': 1}, day=19, flash='white')
V("Thirty days trapped on a snowed-in highway. This is night nineteen.", 'hwxc', NIGHT, (1000, 700, 1.7, 2.05, 0, 0), fx=['hwexh', 'snow'], **EX, au={'tension': 1, 'motor': .6, 'wind': .5, 'hb': .8})
V("The drivers are infected. The cold keeps them frozen. Heat wakes them up.", 'hww', NIGHT, (900, 520, 1.05, 1.2, 0, 0), au={'tension': 1, 'mystery': .8, 'hb': 1})
V("And down the lane, on one white windshield, the frost is starting to slide.", 'hww', NIGHT, (800, 470, 1.3, 1.6, 0, 0), fx=['thawdrip'], au={'tension': 1, 'drip': 1, 'riser': .8, 'hb': 1})
V("Then the eyes behind it open.", 'hwww', NIGHT, (800, 470, 1.35, 1.65, 0, 0, 6), au={'tension': 1, 'sting': 1, 'hit': 1, 'groan': .6, 'drop_after': 1}, flash='red', gap=.5)
CARD(C(t='title', a='18 DAYS EARLIER'), 1.3, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. The whole valley races up the mountain for the tunnel. Three lanes, all uphill.", 'hwx', DUSK, (960, 600, 1.0, 1.15, 0, 0), au={'tension': .8, 'engine': 1, 'wind': .3}, day=1)
V("At the top, soldiers drop a steel gate across the tunnel. Nobody gets through.", 'hwg', DUSK, (960, 600, 1.0, 1.15, 0, 0, 4), [Y(760, 960, .8, 'point', 0, 'fear'), A('sol', 1160, 960, .85, 'guard', 1)], fx=['hwgate'], g=[.6, 0], au={'tension': 1, 'metalcrash': 1, 'crowdpanic': .8, 'engine': .5})
V("Then the screaming starts, far down the line. And it's coming up, car by car.", 'hwr', DUSK, (960, 700, 1.05, 1.2, 0, 0, 5), [Z(420, 1040, 1.15, 'run', 0, mv=110), Z(110, 1060, 1.25, 'run', 2, mv=130), Z(700, 790, .8, 'run', 1, mv=70)], au={'tension': 1, 'scream': .8, 'stepsmany': 1, 'groan': .8, 'hb': 1})
V("A man bangs on your window. His eyes are already wrong.", 'hwww', DUSK, (800, 480, 1.15, 1.35, 0, 0, 12), au={'tension': 1, 'bangglass': 1, 'sting': 1, 'groan': .6}, flash='red')
V("Up here! Move!", 'hwr', DUSK, (960, 640, 1.4, 1.55, 0, 0, 4), [RO(960, 790, 1.15, 'point', 1, 'det'), Y(640, 1000, 1.1, 'run', 0, 'fear', mv=60)], voice='rosa', au={'tension': 1, 'run': 1, 'crowdpanic': .5, 'hb': 1})
V("Her name is Rosa. She drives a truck. She hauls you into the sleeper cab, locks it, and kills her own engine.", 'hwcab', DUSK, (960, 720, 1.15, 1.3, 0, 0), [RO(640, 960, 1.15, 'push', 0, 'det'), Y(1300, 960, 1.15, 'sit', 1, 'fear')], au={'tension': .8, 'click': 1, 'gendown': 1, 'strain': .4})
V("Are you crazy? It's freezing out there. Why would you turn off the heat?", 'hwcab', DUSK, fc_=fc(Y(1300, 960, 1.15, 'sit', 1, 'fear'), 2.4, 2.6), au={'tension': .6, 'wind': .4})
V("Because the radio just said it. Cold stops them. Heat brings them back.", 'hwcab', DUSK, fc_=fc(RO(640, 960, 1.15, 'stand', 0, 'det'), 2.4, 2.6), voice='rosa', au={'tension': .7, 'mystery': .8})
V("Outside, the sun drops. Minus six. Minus ten. Minus nineteen.", 'card', card=C(t='therm', title='NIGHTFALL ON THE PASS', from_=-3, temp=-19, note='BELOW −10: THEY FREEZE SOLID'), au={'tension': .9, 'tick': 1, 'wind': .5})
V("And the screaming stops. All of it. At once.", 'hwx', NIGHT, (960, 640, 1.15, 1.3, 0, 0), au={'silence': 1, 'tension': .5, 'drop_after': 1}, gap=.9)
CARD(C(t='day', n=2), 1.2)

# ================= DAY 2 — THE ROAD =================
V("Day two. You climb down into the quietest traffic jam on earth.", 'hwr', DAYL, (960, 620, 1.0, 1.12, 0, 0), [Y(960, 790, 1.05, 'turn', 0, 'det'), RO(300, 790, 1.05, 'stand', 0, 'det')], au={'tension': .4, 'wind': .6}, day=2)
V("Six kilometers of cars. And in every one, someone is sitting, belt on.", 'card', card=C(t='hwmap', you=1), au={'tension': .6, 'pops': 1, 'mystery': .5})
V("The man behind this glass has frost on his eyelashes and both hands on the wheel.", 'hww', DAYL, (850, 520, 1.1, 1.35, 0, 0), au={'tension': .9, 'sting': .6, 'silence': .3, 'hb': .6})
V("He looks dead. He isn't. Warm him past minus ten, and he gets up.", 'hww', DAYL, (760, 460, 1.6, 1.85, 0, 0), au={'tension': 1, 'mystery': 1, 'hb': .8})
V("Your fingers won't bend. In the next car, the key is still in. Just two minutes of heat.", 'hwr', DAYL, (960, 700, 1.6, 1.8, 0, 0), [Y(960, 1000, 1.15, 'reach', 0, 'sad')], au={'tension': .5, 'keys': .8, 'breath': 1})
V("Rosa catches your wrist so hard it hurts. One warm engine wakes everything parked around it.", 'hwr', DAYL, (900, 760, 1.75, 1.9, 0, 0, 3), [Y(1000, 1000, 1.15, 'reach', 0, 'fear'), RO(780, 1000, 1.15, 'hold', 0, 'det')], au={'tension': .9, 'hit': .7, 'hb': .7})
V("Rule one. Never start an engine.", 'card', card=C(t='rule', n=1, icon='hwkey', a='NEVER START AN ENGINE', b='One warm car wakes the whole lane.'), au={'tension': .5, 'hit': .8})
V("You step down between two bumpers. Your boot sinks. Under the snow, something has fingers.", 'hwf', DAYL, (900, 760, 1.2, 1.45, 0, 0, 6), [Y(760, 1000, 1.15, 'scared', 0, 'fear')], fx=['hwhand'], hp=[900, 1010, 1.5, -80], au={'tension': 1, 'sting': 1, 'snap': .5, 'hb': 1}, flash='white')
V("The ones who were running froze where they fell. The road is full of them.", 'hwf', DAYL, (1180, 900, 1.8, 2.1, 0, 0), au={'tension': .9, 'mystery': 1, 'wind': .4})
V("Rule two. Stay on the roofs.", 'card', card=C(t='rule', n=2, icon='hwroof', a='STAY ON THE ROOFS', b='The road is not empty.'), au={'tension': .5, 'hit': .8})
V("That night, you give her truck radio one minute of battery.", 'hwcab', NIGHT, (960, 760, 1.35, 1.5, 0, 0), [RO(700, 960, 1.15, 'radio', 0, 'det'), Y(1240, 960, 1.15, 'sit', 1, 'soft')], au={'tension': .5, 'static': 1, 'click': 1})
V("North gate opens for survivors on foot. Day thirty. Six a.m. Do not approach before then.", 'card', card=C(t='radio', a='TUNNEL GATE · SURVIVORS ON FOOT', b='DAY THIRTY · 06:00'), voice='radio', au={'tension': .6, 'static': 1, 'beep': .6})
V("Twenty-eight more days, Rosa says. Worst traffic of my life.", 'hwcab', NIGHT, (800, 780, 1.7, 1.85, 0, 0), [RO(700, 960, 1.15, 'sit', 0, 'soft'), Y(1060, 960, 1.15, 'sit', 1, 'soft')], au={'tension': .1, 'warm': 1})
V("Her cab holds nine days of food. The other twenty-one are out there, locked in other people's trunks.", 'card', card=SUP(2, [["ROSA'S CAB", 54000, ' cal', 'can', 9], ['STILL NEEDED', 126000, ' cal', 'can', 14]], '2 PEOPLE · 6,000 CAL A DAY IN THIS COLD'), au={'tension': .7, 'pops': 1})
CARD(C(t='day', n=5), 1.2)

# ================= DAY 5 — TRUNKS AND A STAR =================
V("Day five. Rosa has a crowbar. She pops the trunk, and you pack the bag.", 'hwr', DAYL, (960, 720, 1.2, 1.35, 0, 0), [RO(720, 1000, 1.1, 'push', 0, 'det'), Y(1140, 1000, 1.1, 'crouch', 1, 'det')], au={'tension': .3, 'hatch': 1, 'metalcreak': .5}, day=5)
V("Ski boots. A wedding present. And then, someone's whole holiday: crackers, tuna, chocolate.", 'hwtf', DAYL, (960, 650, 1.0, 1.15, 0, 0), au={'tension': .1, 'warm': 1, 'cans': 1})
V("You don't open doors. Opening a door lets your warmth in with a driver.", 'hwr', DAYL, (960, 800, 1.7, 1.9, 0, 0), [Y(1060, 1010, 1.15, 'stand', 1, 'det')], au={'tension': .6, 'mystery': .5})
V("Rule three. Trunks only.", 'card', card=C(t='rule', n=3, icon='hwdoor', a='TRUNKS ONLY', b='Never open a door with a driver behind it.'), au={'tension': .5, 'hit': .8})
V("On the walk back, Rosa shows you a photo. Her son, Teo. He turns eight next month. She promised him she'd be there.", 'hwr', DUSK, (960, 660, 1.5, 1.7, 0, 0), [RO(830, 790, 1.1, 'hold', 0, 'soft'), Y(1070, 790, 1.1, 'stand', 1, 'soft')], au={'tension': .1, 'sad': 1, 'warm': .5})
V("Then you both stop.", 'hwr', DUSK, fc_=fc(Y(960, 790, 1.1, 'still', 0, 'fear'), 2.4, 2.8), au={'silence': 1, 'tension': .6, 'drop_after': 1}, gap=.6)
V("On a frosted window, someone has drawn a star.", 'hwstar', DUSK, (900, 530, 1.0, 1.25, 0, 0), au={'tension': .9, 'sting': 1, 'mystery': 1}, flash='white')
V("It's drawn on the outside. By a very small finger. And this morning, it wasn't there.", 'hwstar', DUSK, (1300, 650, 1.5, 1.8, 0, 0), au={'tension': 1, 'mystery': 1, 'hb': .7, 'wind': .3})
CARD(C(t='day', n=8), 1.2)

# ================= DAY 8 — THE THIEF =================
V("Day eight. You force a trunk. Empty. The next one. Empty.", 'hwte', DAYL, (960, 650, 1.0, 1.2, 0, 0), au={'tension': .8, 'hatch': 1, 'silence': .2}, day=8, cuts=[CUT('hwte', DAYL, (800, 750, 1.6, 1.8, 0, 0))])
V("Forty trunks in a row, already opened and cleaned out. Wrappers folded neatly inside.", 'hwte', DAYL, (960, 700, 1.3, 1.5, 0, 0), au={'tension': 1, 'mystery': 1, 'paper': 1})
V("Something on this road is eating your food. And it folds its wrappers.", 'hwr', DAYL, fc_=fc(RO(720, 790, 1.1, 'stand', 0, 'fear'), 2.4, 2.65), au={'tension': 1, 'hb': .8, 'wind': .4})
V("Rosa's shelf runs out tomorrow. From now on, you each eat half.", 'card', card=SUP(8, [["ROSA'S CAB", 6000, ' cal', 'can', 1], ['FROM THE TRUNKS', 30000, ' cal', 'can', 5]], '22 DAYS LEFT · HALF RATIONS'), au={'tension': .8, 'hit': .8, 'pops': 1})
CARD(C(t='day', n=12), 1.2)

# ================= DAY 12 — PLAN ONE =================
V("Day twelve. Plan one: stop waiting. Cross three hundred roofs and break in beside the gate.", 'hwr', DAYL, (960, 620, 1.0, 1.15, 0, 0), [Y(960, 790, 1.0, 'walk', 0, 'det', mv=90), RO(520, 790, 1.0, 'walk', 0, 'det', mv=90)], au={'tension': .6, 'stepssoft': 1, 'wind': .5}, day=12)
V("Halfway up, you slip, and land face to face with a driver. You don't move for a full minute.", 'hww2', DAYL, (900, 520, 1.15, 1.35, 0, 0, 4), au={'tension': 1, 'thud': 1, 'silence': .4, 'hb': 1})
V("At the top, you jam the crowbar into the service door and hang your whole weight on it.", 'hwg', DAYL, (960, 700, 1.4, 1.55, 0, 0, 3), [Y(760, 940, 1.1, 'push', 0, 'det'), RO(560, 940, 1.1, 'push', 0, 'det')], fx=['hwgate'], g=[0, 0], au={'tension': .9, 'strain': 1, 'metalcreak': 1, 'riser': .5})
V("The crowbar snaps. The door doesn't even bend.", 'hwg', DAYL, (900, 760, 1.6, 1.75, 0, 0, 10), [Y(760, 940, 1.1, 'fallen', 0, 'fear'), RO(560, 940, 1.1, 'scared', 0, 'fear')], fx=['hwgate'], g=[0, 0], au={'tension': 1, 'snap': 1, 'drop_after': 1}, flash='white', gap=.6)
V("You lean your bare hand on the gate to get up. At this temperature, steel should take your skin off.", 'hwg', DAYL, (900, 740, 1.9, 2.1, 0, 0), [Y(800, 940, 1.1, 'reach', 0, 'det')], fx=['hwgate'], g=[0, 0], au={'tension': .8, 'silence': .3, 'hb': .6})
V("It doesn't.", 'hwg', DAYL, fc_=fc(Y(800, 940, 1.1, 'reach', 0, 'fear'), 3.0, 3.3), fx=['hwgate'], g=[0, 0], au={'tension': .9, 'mystery': 1}, gap=.6)
V("The air is minus twenty-two. The steel is minus six. Something behind that gate is warm.", 'card', card=C(t='steel'), au={'tension': .9, 'mystery': 1, 'pops': 1})
CARD(C(t='day', n=16), 1.2)

# ================= DAY 16 / 18 — HEART AND HOPE =================
V("Day sixteen. Rosa can't stop shaking. You find the last chocolate bar and snap it in two.", 'hwcab', NIGHT, (960, 780, 1.35, 1.5, 0, 0), [RO(700, 960, 1.15, 'sit', 0, 'sad'), Y(1160, 960, 1.15, 'hold', 1, 'soft')], fx=['snow'], au={'tension': .1, 'sad': 1, 'rustle': .5}, day=16)
V("She pushes the bigger half back at you. Don't argue, kid. I'm somebody's mum.", 'hwcab', NIGHT, (820, 780, 1.8, 2.0, 0, 0), [RO(720, 960, 1.15, 'hold', 0, 'soft'), Y(1060, 960, 1.15, 'sit', 1, 'soft')], au={'tension': .1, 'warm': 1, 'sad': .6})
V("Tell me something warm, she says. So you describe your mother's kitchen until she falls asleep.", 'hwcab', NIGHT, (900, 800, 1.5, 1.65, 0, 0), [RO(700, 960, 1.15, 'slump', 0, 'sleep'), Y(1100, 960, 1.15, 'sit', 1, 'soft')], au={'tension': .1, 'warm': 1, 'sad': .7}, gap=.7)
V("Day eighteen. The radio repeats it. The gate will open. Day thirty. Twelve to go.", 'hwcab', DAYL, (900, 760, 1.35, 1.5, 0, 0), [RO(700, 960, 1.15, 'radio', 0, 'soft'), Y(1160, 960, 1.15, 'sit', 1, 'soft')], au={'tension': .2, 'warm': .8, 'static': .6}, day=18)
V("For the first time in a week, Rosa smiles. We're actually going to make it.", 'hwcab', DAYL, fc_=fc(RO(700, 960, 1.15, 'stand', 0, 'soft'), 2.4, 2.65), au={'tension': .1, 'warm': 1})
V("Tonight will be the coldest yet. Minus twenty-eight. Nothing on this road can move.", 'card', card=C(t='therm', title='NIGHT 19', from_=-19, temp=-28, note='NOTHING CAN MOVE'), au={'tension': .5, 'wind': .8, 'mystery': .5})
CARD(C(t='day', n=19), 1.2)

# ================= DAY 19 — THE ENGINE =================
V("Night nineteen. A sound wakes you that you haven't heard since day one. An engine.", 'hwcab', NIGHT, (960, 760, 1.2, 1.4, 0, 0), [Y(1240, 960, 1.15, 'sit', 1, 'fear'), RO(560, 960, 1.15, 'sit', 0, 'fear')], au={'tension': 1, 'motor': .7, 'hb': 1, 'silence': 0}, day=19, flash='white')
V("Six hundred meters down the road, something is glowing.", 'hwxl', NIGHT, (1000, 690, 1.5, 2.1, 0, 0), fx=['hwexh', 'snow'], **EX, au={'tension': 1, 'motor': .8, 'wind': .5})
V("It's a school coach, buried to the wheels, every window lit, pumping out heat.", 'hwrb', NIGHT, (1100, 690, 1.1, 1.25, 0, 0), [Y(400, 790, 1.0, 'crouchwalk', 0, 'fear', mv=30), RO(230, 790, 1.0, 'crouchwalk', 0, 'det', mv=30)], fx=['hwexh', 'snow'], ex=[900, 840], au={'tension': 1, 'motor': 1, 'stepssoft': .8, 'riser': .5})
V("Under your boots, the windshields are beginning to drip.", 'hwr', NIGHT, (960, 900, 1.8, 2.05, 0, 0), [Y(960, 790, 1.05, 'crouch', 0, 'fear')], fx=['thawdrip'], au={'tension': 1, 'drip': 1, 'hb': 1})
V("Rosa pulls a tire iron from her belt. Whoever that is, the engine goes off. Now.", 'hwrb', NIGHT, (720, 640, 1.7, 1.9, 0, 0), [RO(640, 790, 1.15, 'guard', 0, 'det'), Y(900, 790, 1.1, 'crouch', 1, 'fear')], au={'tension': 1, 'motor': .6, 'hb': 1})
V("She kicks the coach door open, raises the iron, and stops.", 'hwb', NIGHT, (1500, 760, 1.5, 1.75, 0, 0, 5), [RO(1500, 1010, 1.15, 'guard', 0, 'det')], fx=['hwexh'], **BX, au={'tension': 1, 'doorhit1': 1, 'riser': .8, 'drop_after': 1}, gap=.7)
V("An old man in a driver's cap is kneeling in the aisle. In his arms, wrapped in five coats, is a little girl.", 'hwbi', NIGHT, (900, 840, 1.6, 1.85, 0, 0), [BN(780, 990, 1.2, 'kneel', 0, 'sad'), JU(1010, 970, .82, 'sit', 1, 'sleep')], au={'tension': .2, 'sad': 1, 'motor': .3})
V("Please. My name is Benno. Twenty-six children rode this bus. Nobody came for Juno.", 'hwbi', NIGHT, fc_=fc(BN(780, 990, 1.2, 'stand', 0, 'sad'), 2.4, 2.65), voice='benno', au={'tension': .1, 'sad': 1, 'motor': .3})
V("For eighteen days he kept her warm without ever touching the key. He fed her out of your trunks.", 'hwte', NIGHT, (960, 700, 1.1, 1.35, 0, 0), au={'tension': .2, 'sad': .8, 'paper': .5})
V("On the window beside her seat, there are stars. Dozens of them.", 'hwstars', NIGHT, (900, 530, 1.0, 1.2, 0, 0), au={'tension': .2, 'warm': .6, 'sad': 1})
V("She draws them so her mum will know which way she went.", 'hwstars', NIGHT, (900, 530, 1.3, 1.55, 0, 0), au={'tension': .1, 'sad': 1}, gap=.6)
V("Tonight she stopped shivering. When a child stops shivering, she's dying. What would you have done?", 'hwbi', NIGHT, (880, 820, 1.7, 1.9, 0, 0), [BN(780, 990, 1.2, 'kneel', 0, 'sad'), JU(1010, 970, .82, 'sit', 1, 'sleep')], voice='benno', au={'tension': .5, 'sad': 1, 'hb': .6}, gap=.8)
V("You have no answer. Then something slaps the side of the bus.", 'hwbi', NIGHT, (960, 640, 1.15, 1.3, 0, 0, 14), [Y(1300, 990, 1.15, 'scared', 1, 'fear'), BN(700, 990, 1.2, 'kneel', 0, 'fear'), JU(900, 970, .82, 'sit', 1, 'sleep')], au={'tension': 1, 'doorhits': 1, 'groan': .6, 'hit': 1}, flash='red')
V("Every car around you is waking up.", 'hwbw', NIGHT, (960, 650, 1.0, 1.15, 0, 0, 5), fx=['hwexh', 'snow'], **BX, au={'tension': 1, 'groan': 1, 'bangglass': .8, 'motor': .5, 'hb': 1})
V("Turn it off, says Rosa. Ten more minutes, he begs. Then a windshield bursts.", 'hwww', NIGHT, (820, 500, 1.2, 1.45, 0, 0, 10), au={'tension': 1, 'crash': 1, 'glass': 1, 'groan': .8}, flash='white')
V("Benno turns the key. The engine dies. But hot metal stays hot for an hour.", 'hwbd', NIGHT, (800, 760, 1.15, 1.3, 0, 0, 4), fx=['snow'], au={'tension': 1, 'gendown': 1, 'groan': .8, 'pound': .6, 'hb': 1})
V("And Juno still needs warmth. So you give her the only kind that wakes nobody. Three bodies in one sleeping bag, back in the cab.", 'hwbic', NIGHT, (960, 800, 1.3, 1.45, 0, 0), [Y(1160, 990, 1.15, 'crouch', 1, 'det'), RO(560, 990, 1.1, 'point', 0, 'det'), JU(860, 970, .82, 'sit', 0, 'sleep')], au={'tension': .8, 'rustle': .8, 'groan': .4, 'hb': .8})
V("She goes inside your jacket, on your back. Her cheek against your neck is as cold as a coin.", 'hwbic', NIGHT, fc_=fc(Y(960, 990, 1.2, 'stand', 0, 'det'), 2.3, 2.55), au={'tension': .7, 'sad': .6, 'hb': 1, 'breath': .8})

# ================= NIGHT 19 — OVER THE ROOFS =================
V("Out the roof hatch. Six hundred meters. Do not look down.", 'hwrw', NIGHT, (960, 620, 1.0, 1.12, 0, 0, 3), [Y(960, 790, 1.05, 'crouchwalk', 0, 'fear', mv=80), RO(1380, 790, 1.05, 'crouchwalk', 0, 'det', mv=80), BN(460, 790, 1.05, 'limp', 0, 'fear', mv=60)], au={'tension': 1, 'hatch': 1, 'stepssoft': 1, 'groan': .8, 'hb': 1})
V("Behind you, doors start clicking open, one after another.", 'hwxw', NIGHT, (960, 700, 1.1, 1.4, 0, 0), fx=['snow'], au={'tension': 1, 'handle': 1, 'groan': 1, 'riser': .6, 'hb': 1})
V("Benno is sixty-six, and so are his knees. He slips between two bumpers.", 'hwf', NIGHT, (900, 780, 1.2, 1.35, 0, 0, 8), [BN(820, 940, 1.2, 'fallen', 0, 'fear')], au={'tension': 1, 'thud': 1, 'groan': .5, 'hb': 1})
V("A grey hand closes on his ankle.", 'hwf', NIGHT, (800, 850, 1.7, 2.0, 0, 0, 8), [BN(880, 940, 1.2, 'fallen', 0, 'fear')], fx=['hwhand'], hp=[640, 960, 1.5, -30], au={'tension': 1, 'sting': 1, 'groan': .8, 'hb': 1}, flash='red')
V("Leave me! Get her to the truck!", 'hwf', NIGHT, fc_=fc(BN(900, 1000, 1.2, 'stand', 0, 'fear'), 2.5, 2.8), voice='benno', au={'tension': 1, 'strain': 1, 'hb': 1})
V("Rosa has one hand on his collar and one on the food bag. She lets go of the bag.", 'hwf', NIGHT, (900, 800, 1.3, 1.5, 0, 0, 5), [RO(560, 950, 1.15, 'pull', 1, 'det'), BN(900, 950, 1.15, 'crawl', 1, 'fear')], au={'tension': 1, 'strain': 1, 'cans': 1, 'snap': .5, 'hb': 1})
V("He comes up with one boot. Your last twelve thousand calories go under the snow.", 'card', card=SUP(19, [['THE FOOD BAG', 12000, ' cal', 'can', 3], ['LEFT IN THE CAB', 3000, ' cal', 'can', 1]], '4 PEOPLE · 11 DAYS TO THE GATE'), au={'tension': .9, 'hit': .8, 'pops': 1})
V("Two hundred meters. Your lungs burn. They're climbing onto the roofs behind you, and one of them is fast.", 'hwrw', NIGHT, (900, 640, 1.15, 1.25, 0, 0, 4), [Y(1200, 790, 1.05, 'run', 0, 'fear', mv=80), RO(1620, 790, 1.0, 'run', 0, 'det', mv=60), BN(900, 790, 1.05, 'limp', 0, 'fear', mv=70), Z(300, 790, 1.15, 'run', 0, 2, mv=150)], au={'tension': 1, 'run': 1, 'groan': 1, 'hb': 1})
V("Then the wind comes over the ridge, straight off the ice, and strips the heat away.", 'hwxw', NIGHT, (960, 640, 1.1, 1.25, 0, 0, 7), fx=['blizz'], au={'tension': .9, 'wind': 1, 'rumble': 1, 'riser': .5})
V("The fast one reaches for your scarf. And stops, an inch short, white with frost.", 'hwr', NIGHT, (820, 640, 1.8, 2.05, 0, 0), [Y(960, 790, 1.15, 'scared', 1, 'fear'), Z(680, 790, 1.15, 'shamble', 0, 2, fz=1)], fx=['snow'], au={'silence': .6, 'tension': .9, 'hb': 1, 'drop_after': 1}, gap=.8)
V("In the cab, you wait. One hour. Two. Then Juno's teeth start to chatter.", 'hwcab', NIGHT, (960, 800, 1.3, 1.45, 0, 0), [Y(660, 960, 1.15, 'sit', 0, 'soft'), JU(900, 950, .85, 'sit', 0, 'soft'), RO(1120, 960, 1.15, 'sit', 1, 'soft'), BN(1520, 960, 1.15, 'sit', 1, 'sad')], au={'tension': .3, 'clock': .8, 'sad': .5})
V("She's shivering. It's the most beautiful sound you've ever heard.", 'hwcab', NIGHT, (900, 820, 1.9, 2.1, 0, 0), [JU(900, 950, .85, 'sit', 0, 'soft'), RO(1100, 960, 1.15, 'hold', 1, 'soft')], au={'tension': .1, 'warm': 1})
V("Rosa pulls off her orange cap and tugs it down over the girl's ears.", 'hwcab', NIGHT, (940, 820, 2.0, 2.25, 0, 0), [JU(900, 950, .85, 'sit', 0, 'soft'), RO(1090, 960, 1.15, 'reach', 1, 'soft')], au={'tension': .1, 'warm': 1, 'rustle': .4})
V("Is it morning? Did my star work?", 'hwcab', NIGHT, fc_=fc(JU(900, 950, .9, 'sit', 0, 'soft'), 3.0, 3.25), voice='juno', au={'tension': .1, 'warm': 1, 'sad': .5}, gap=.8)
CARD(C(t='day', n=20), 1.2)

# ================= DAY 20 =================
V("Day twenty. Four people, one cab. Benno goes back to the cold bus and returns with a tin box from under the back seat.", 'hwcab', DAYL, (960, 780, 1.2, 1.35, 0, 0), [BN(1500, 960, 1.15, 'hold', 1, 'soft'), RO(560, 960, 1.15, 'sit', 0, 'soft'), JU(820, 950, .85, 'sit', 0, 'soft'), Y(1080, 960, 1.15, 'sit', 1, 'soft')], au={'tension': .2, 'warm': .8, 'cans': .6}, day=20)
V("Emergency biscuits. Twenty thousand calories. Five hundred each, every day, until the gate.", 'card', card=SUP(20, [['TIN BOX', 20000, ' cal', 'can', 4], ['PER PERSON A DAY', 500, ' cal', 'can', 1]], 'HUNGRY. BUT ENOUGH TO REACH DAY 30'), au={'tension': .4, 'pops': 1})
V("Juno draws a star on your window. Then she draws three more, standing next to it.", 'hwstars', DAYL, (900, 540, 1.05, 1.25, 0, 0), au={'tension': .1, 'warm': 1, 'sad': .6}, gap=.7)
CARD(C(t='day', n=30), 1.2)

# ================= DAY 30 — THE GATE =================
V("Day thirty. Four thirty in the morning. Two kilometers of roofs, with Juno on your back and Benno on one good boot.", 'hwr', NIGHT, (960, 620, 1.0, 1.12, 0, 0), [Y(960, 790, 1.05, 'crouchwalk', 0, 'det', mv=60), RO(1380, 790, 1.05, 'walk', 0, 'det', mv=50), BN(520, 790, 1.05, 'limp', 0, 'det', mv=45)], fx=['snow'], au={'tension': .7, 'stepssoft': 1, 'wind': .6}, day=30)
V("Six o'clock. You're standing at the gate. Nothing happens.", 'hwg', DUSK, (960, 700, 1.1, 1.25, 0, 0), [Y(760, 940, 1.0, 'lookup', 0, 'fear'), JU(900, 940, .7, 'stand', 0, 'soft'), RO(1080, 940, 1.0, 'lookup', 1, 'fear'), BN(1240, 940, 1.0, 'lookup', 1, 'sad')], fx=['hwgate'], g=[0, 0], au={'silence': .7, 'tension': .6, 'clock': 1, 'hb': .7})
V("Six oh four. Then, deep inside the mountain, a motor starts.", 'hwg', DUSK, (960, 760, 1.3, 1.45, 0, 0, 5), [Y(760, 940, 1.0, 'turn', 0, 'det'), JU(900, 940, .7, 'stand', 0, 'soft'), RO(1080, 940, 1.0, 'turn', 1, 'det'), BN(1240, 940, 1.0, 'turn', 1, 'det')], fx=['hwgate'], g=[0, .04], au={'tension': .7, 'motor': 1, 'rumble': 1, 'metalcreak': 1})
V("The gate begins to rise. And the air that rolls out from under it is warm.", 'hwg', DUSK, (960, 760, 1.15, 1.3, 0, 0), [RO(480, 940, 1.0, 'scared', 0, 'fear'), Y(1460, 940, 1.0, 'scared', 1, 'fear')], fx=['hwgate', 'warmair'], g=[.04, .22], au={'tension': 1, 'motor': .8, 'sting': 1, 'metalcreak': .8, 'drop_after': 1}, flash='white', gap=.6)
V("Wet. Soft. Plus nine degrees. That's why the steel was never cold enough.", 'card', card=C(t='therm', title='AT THE GATE · 06:05', from_=-21, temp=9, note='WARM AIR FROM THE TUNNEL'), au={'tension': 1, 'tick': 1, 'pops': 1})
V("It pours past your legs and down the road, over the first hundred cars.", 'hwx', DUSK, (960, 700, 1.0, 1.25, 0, 0), fx=['warmair', 'thawdrip'], au={'tension': 1, 'drip': 1, 'riser': .8, 'wind': .4})
V("The frost slides. The eyes open. This time, there's no engine to switch off.", 'hwxw', DUSK, (960, 660, 1.15, 1.4, 0, 0, 5), au={'tension': 1, 'groan': 1, 'bangglass': .8, 'sting': 1, 'hb': 1}, flash='red')
V("The gap is only knee high. Juno goes under first. Then Rosa.", 'hwg', DUSK, (960, 820, 1.5, 1.65, 0, 0, 4), [JU(960, 945, .75, 'crawl', 0, 'det'), RO(700, 945, 1.0, 'crawl', 0, 'det'), Y(480, 945, 1.0, 'point', 0, 'det'), BN(300, 945, 1.0, 'limp', 0, 'fear', mv=40)], fx=['hwgate', 'warmair'], g=[.22, .26], au={'tension': 1, 'groan': .8, 'scrape': .8, 'hb': 1})
V("You drop flat to follow. Something catches your backpack and starts to drag you back.", 'hwg', DUSK, (820, 880, 1.8, 2.0, 0, 0, 10), [Y(820, 950, 1.1, 'crawl', 0, 'fear', mv=-50)], fx=['hwgate', 'hwhand', 'warmair'], g=[.26, .27], hp=[640, 920, 1.5, -10], au={'tension': 1, 'drag': 1, 'strain': 1, 'groan': 1, 'hb': 1}, flash='red')
V("Then a fist closes on your collar. Nobody gets left on my route.", 'hwg', DUSK, (880, 860, 1.7, 1.9, 0, 0, 8), [BN(1060, 945, 1.1, 'pull', 0, 'det'), Y(800, 950, 1.1, 'crawl', 0, 'det', mv=60)], fx=['hwgate', 'warmair'], g=[.27, .3], au={'tension': 1, 'strain': 1, 'hit': 1, 'riser': .5})
V("Benno hauls you both under the steel. On the other side, there's light.", 'hwtun', WARM, (960, 760, 1.1, 1.25, 0, 0, 3), [BN(700, 1000, 1.15, 'pull', 0, 'det'), Y(950, 1010, 1.15, 'fallen', 0, 'soft')], fx=['hwgin'], g=[.18, .14], au={'tension': .7, 'metalcreak': .6, 'breath': 1, 'warm': .5})
V("A medic is waiting with an electric cart. She wraps the girl in a foil blanket and counts her fingers.", 'hwtun', WARM, (900, 820, 1.35, 1.5, 0, 0), [MD(640, 1000, 1.15, 'kneel', 0, 'soft'), JU(860, 990, .85, 'sit', 1, 'soft'), BN(1260, 1000, 1.15, 'stand', 1, 'soft')], au={'tension': .1, 'warm': 1, 'monitor': .4})
V("Ten. She'll keep every one of them. You got her here just in time.", 'hwtun', WARM, (760, 840, 1.9, 2.1, 0, 0), [MD(660, 1000, 1.15, 'kneel', 0, 'soft'), JU(880, 990, .85, 'sit', 1, 'soft')], voice='medic', au={'tension': .1, 'warm': 1})
V("Rosa borrows the medic's radio. Teo? It's Mum. I'm coming. Save me some cake.", 'hwtun', WARM, fc_=fc(RO(1100, 1000, 1.15, 'radio', 0, 'soft'), 2.3, 2.55), au={'tension': .1, 'warm': 1, 'sad': .8, 'static': .3}, gap=.8)

# ================= HOOK =================
V("Then you ask why it's so warm in here. The medic stops smiling.", 'hwtun', WARM, (820, 800, 1.6, 1.8, 0, 0), [MD(640, 1000, 1.15, 'stand', 0, 'det'), Y(1080, 1000, 1.15, 'stand', 1, 'fear')], au={'tension': .7, 'mystery': 1, 'silence': .2})
V("It isn't our heating. The whole north side of the mountain has been thawing for three weeks.", 'hwtun', WARM, fc_=fc(MD(640, 1000, 1.15, 'stand', 0, 'fear'), 2.4, 2.7), voice='medic', au={'tension': .9, 'mystery': 1, 'hb': .8})
V("The north side. Where this cart is taking you.", 'hwtun', WARM, fc_=fc(Y(1080, 1000, 1.15, 'stand', 1, 'fear'), 2.5, 2.9), au={'tension': 1, 'hb': 1, 'drip': .8}, gap=.5)
V("Behind you, the gate that was coming down grinds to a stop.", 'hwtun', DUSK, (960, 700, 1.0, 1.2, 0, 0, 3), [Y(300, 1000, 1.0, 'turn', 0, 'fear')], fx=['hwgin'], g=[.75, .42], gview='wake', au={'tension': 1, 'metalcreak': 1, 'snap': .8, 'silence': .2, 'hb': 1})
V("You look back down the road. Every car door is open.", 'hwxo', DUSK, (960, 640, 1.1, 1.3, 0, 0), fx=['warmair'], au={'tension': 1, 'sting': 1, 'hb': 1, 'drip': .8}, flash='white')
V("And not one driver is still in their seat.", 'hwxo', DUSK, (960, 760, 1.5, 1.85, 0, 0), fx=['warmair'], au={'tension': 1, 'mystery': 1, 'silence': .4, 'hb': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a greenhouse.", 'card', card=C(t='title', a='NEXT · THE GREENHOUSE'), au={'tension': .5, 'mystery': 1})
V("Would you have turned off Benno's engine, with Juno still cold? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['ENGINE ON', 'OR OFF?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
