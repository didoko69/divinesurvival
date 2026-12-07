# S2E8 — "Zombie Outbreak: 30 Days Trapped In A Frozen Lake Cabin"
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


# ---------- S2E8 helpers ----------
GR = lambda x, y=1000, s=1.05, p='stand', f=0, e='det', **k: A('greta', x, y, s, p, f, e, **k)
PP = lambda x, y=1000, s=.78, p='stand', f=0, e='soft', **k: A('pip', x, y, s, p, f, e, **k)
MU = lambda x, y=1000, s=1.0, p='stand', f=0, e='soft', **k: A('mum', x, y, s, p, f, e, **k)
FR = lambda x, y=1000, s=1.0, p='shamble', v=0, **k: Z(x, y, s, p, 0, v, fz=1, **k)
NIGHT, DUSK, DAYL, WARM = 'snight', 'sdusk', 'sday', 'hwarm'
SX = dict(sx=1565, sy=720)

# ================= COLD OPEN — DAY 27 =================
V("The ice under your boots just cracked. And something below it pushed back.", 'lkic', DUSK, (960, 760, 1.15, 1.3, 0, 0, 5), [Y(960, 930, 1.25, 'scared', 0, 'fear')], fx=['lkgrow'], cr=[960, 930], au={'tension': 1, 'snap': 1, 'hb': 1, 'sting': .8, 'wind': .4}, flash='white')
V("A grey hand. Pressed flat against the ice, right under you.", 'lkdh', DUSK, (900, 620, 1.05, 1.2, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1})
V("Thirty days trapped in a frozen lake cabin. This is day twenty-seven, and you cannot wait three more.", 'lkxc', DUSK, (960, 640, 1.0, 1.15, 0, 0), [Y(520, 960, .9, 'run', 1, 'fear', mv=-50)], au={'tension': 1, 'riser': .5, 'wind': .6, 'snap': .5})
V("Nine hundred meters to shore. A child on a sled behind you. Ten centimeters of ice.", 'lkic', DUSK, (960, 780, 1.2, 1.3, 0, 0, 3), [Y(1120, 940, 1.05, 'pull', 1, 'fear'), PP(560, 925, .8, 'sit', 0, 'fear'), ], fx=['dsled', 'lrope'], dsx=560, dsy=950, rope=[640, 900, 1070, 800], au={'tension': 1, 'hb': 1, 'snap': .4})
V("Then the hand closes into a fist. And hits.", 'lkdk', DUSK, (900, 600, 1.1, 1.4, 0, 0, 10), au={'tension': 1, 'snap': 1, 'crash': .5, 'hb': 1, 'drop_after': 1}, flash='red', gap=.6)
CARD(C(t='title', a='26 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. The outbreak reaches the village on the south shore before breakfast.", 'lkvil', DAYL, (960, 560, 1.15, 1.3, 0, 0), [Z(420, 640, .45, 'run', 1), Z(780, 660, .5, 'run', 2), Z(1260, 650, .45, 'run', 3)], au={'tension': .9, 'crowdpanic': .8, 'wind': .3}, day=1)
V("There is only one way left to run. Out onto the new ice.", 'lkiv', DAYL, (960, 700, 1.05, 1.2, 0, 0, 4), [Y(1100, 960, 1.0, 'run', 0, 'fear', mv=90), GR(820, 960, 1.0, 'run', 0, 'fear', mv=90), PP(960, 980, .75, 'run', 0, 'fear', mv=90), Z(340, 800, .7, 'run', 0, mv=70), Z(140, 760, .6, 'run', 1, mv=60), Z(480, 720, .5, 'run', 2, mv=60)], au={'tension': 1, 'run': 1, 'crowdpanic': .7, 'hb': .8, 'groan': .4})
V("An old woman in a fur hat grabs your sleeve. Not that way! Follow my flags!", 'lki', DAYL, (960, 760, 1.4, 1.5, 0, 0, 3), [GR(820, 1000, 1.15, 'point', 0, 'det'), Y(1120, 1000, 1.15, 'run', 1, 'fear')], au={'tension': .9, 'hb': .7, 'crowdpanic': .4})
V("Behind you, a hundred of them cross the river mouth. Where the ice is five centimeters thin.", 'lkiv', DAYL, (900, 720, 1.2, 1.35, 0, 0), [Z(400, 820, .7, 'run', 0), Z(640, 790, .6, 'run', 1), Z(900, 830, .7, 'run', 2), Z(1180, 800, .65, 'run', 3), Z(1420, 830, .7, 'run', 0)], au={'tension': 1, 'stepsmany': 1, 'strain': .6, 'riser': .8, 'groan': .6})
V("The lake opens. All of them drop. Not one comes up.", 'lkbreak', DAYL, (900, 760, 1.2, 1.35, 0, 0, 8), au={'tension': 1, 'crash': 1, 'water': 1, 'silence': 0, 'drop_after': 1}, flash='white', gap=.8)
V("Her name is Greta. The boy is her grandson, Pip, eight years old. Her cabin sits in the middle of the lake.", 'lkx', DAYL, (1200, 640, 1.3, 1.55, 0, 0), [GR(860, 850, .62, 'walk', 0, 'det', mv=50), PP(760, 860, .5, 'walk', 0, 'soft', mv=50), Y(660, 860, .64, 'walk', 0, 'det', mv=50)], au={'tension': .4, 'wind': .5, 'stepssoft': .8})
V("Inside, her radio repeats one message. Helicopter. North Point. Day thirty, at noon.", 'card', card=C(t='radio', a='EVACUATION · NORTH POINT', b='DAY THIRTY · 12:00'), voice='radio', au={'tension': .5, 'static': 1})
V("North Point is nine hundred meters away. Bare rock. No roof. At minus twenty, you'd be dead long before day thirty.", 'lki', DUSK, (1300, 560, 1.7, 2.0, 0, 0), au={'tension': .6, 'wind': .8, 'mystery': .5})
V("So you wait here. Out on the ice, nothing can walk up on you. You think.", 'lkx', DUSK, (1250, 620, 1.35, 1.5, 0, 0), au={'tension': .7, 'mystery': .8, 'wind': .4})
CARD(C(t='day', n=2), 1.3)

# ================= DAY 2 — FIRST FACE =================
V("Day two. Minus twenty-four overnight. You sweep the snow off the ice to cut a water hole.", 'lki', DAYL, (900, 840, 1.45, 1.6, 0, 0), [Y(860, 990, 1.2, 'crouch', 0, 'det')], au={'tension': .3, 'scrape_glass': .6, 'wind': .4}, day=2)
V("Under your glove, the ice is clear as a window. And a face is looking up through it.", 'lkdf', DAYL, (960, 560, 1.0, 1.25, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1, 'silence': .5}, flash='white')
V("The ones who fell through floated up, and the lake froze around them.", 'lkid', DAYL, (960, 800, 1.15, 1.3, 0, 0), [Y(960, 800, .95, 'scared', 0, 'fear')], au={'tension': .9, 'mystery': .8, 'hb': .7})
V("Below minus ten, the infected freeze solid. Warm them up, and they wake.", 'card', card=C(t='therm', title='INSIDE THE ICE', from_=-6, temp=-16, note='LOCKED IN THE ICE · FOR NOW'), au={'tension': .6, 'pops': 1})
V("Don't stamp, Greta whispers. Don't run. They're asleep. Let them stay asleep.", 'lkid', DAYL, (900, 800, 1.5, 1.65, 0, 0), [GR(760, 1000, 1.15, 'shh', 0, 'det'), Y(1100, 1000, 1.15, 'stand', 1, 'fear')], au={'tension': .7, 'silence': .6, 'hb': .5})
V("Rule one. Slide your feet. Never stamp.", 'card', card=C(t='rule', n=1, icon='boot', a='SLIDE YOUR FEET', b='Never run. Never stamp.'), au={'tension': .5, 'hit': .7})
V("Then the lake sings. A long, deep boom, somewhere far under the floor.", 'lkin', NIGHT, (960, 800, 1.2, 1.35, 0, 0, 3), [PP(620, 1010, .8, 'sit', 0, 'fear'), GR(430, 1000, 1.05, 'sit', 0, 'soft')], au={'tension': .7, 'rumble': 1, 'ceilingcreak': .6})
V("That's only the ice, love. It always tells you first. Your grandpa taught me that.", 'lkin', WARM, (560, 840, 1.75, 1.9, 0, 0), [GR(430, 1000, 1.1, 'sit', 0, 'soft'), PP(660, 1010, .8, 'sit', 1, 'soft')], fx=['wstove'], **SX, voice='greta', au={'tension': .1, 'warm': 1})
V("She drills to check. Thirty-two centimeters. Enough to carry a car.", 'card', card=C(t='ice', title='UNDER THE CABIN · DAY 2', from_=0, cm=32, note='THIRTY-TWO CENTIMETERS'), au={'tension': .4, 'motor': .5, 'pops': 1})
V("Food is the problem. Her tins last twenty-one days. The rest has to come up through that hole in the floor.", 'lkin', DAYL, (1000, 780, 1.3, 1.5, 0, 0), [GR(1220, 1000, 1.05, 'point', 1, 'det'), Y(600, 1000, 1.1, 'crouch', 0, 'det')], au={'tension': .4, 'cans': .8})
V("Three fish a day. Every day. Or you starve before the helicopter.", 'card', card=SUP(2, [['TINS', 105000, ' cal', 'can', 7], ['FISH NEEDED', 3, ' a day', 'fish', 3]], '3 PEOPLE · 5,000 CAL A DAY · 30 DAYS = 150,000'), au={'tension': .6, 'pops': 1})
CARD(C(t='day', n=5), 1.3)

# ================= DAY 5 — THE HOLE =================
V("Day five. Your second fishing hole is forty meters out. Every morning, it has a fresh skin of ice.", 'lkhs', DAYL, (960, 560, 1.0, 1.12, 0, 0), au={'tension': .5, 'wind': .5, 'stepssoft': .6}, day=5)
V("This morning, it's smashed open.", 'lkhb', DAYL, (960, 560, 1.05, 1.2, 0, 0), au={'tension': 1, 'sting': 1, 'silence': .5, 'water': .6}, flash='white')
V("The broken pieces are lying on top of the snow. Something hit it from underneath.", 'lkhb', DAYL, (1150, 520, 1.4, 1.65, 0, 0), au={'tension': 1, 'mystery': 1, 'hb': .7, 'drip': .6})
V("An otter, says Greta. She doesn't look at you when she says it.", 'lkilead', DAYL, (960, 800, 1.5, 1.65, 0, 0), [GR(820, 1000, 1.15, 'stand', 0, 'sad'), Y(1120, 1000, 1.15, 'stand', 1, 'det')], au={'tension': .6, 'mystery': .8})
V("Then a crack snaps between your two pairs of boots. You both stop breathing.", 'lki', DAYL, (960, 850, 1.35, 1.45, 0, 0, 7), [GR(720, 960, 1.05, 'scared', 0, 'fear'), Y(1200, 960, 1.05, 'scared', 1, 'fear')], fx=['lkgrow'], cr=[960, 975], au={'tension': 1, 'snap': 1, 'hb': 1})
V("Rule two. Five meters apart. Never two people on one spot.", 'card', card=C(t='rule', n=2, icon='spread', a='FIVE METERS APART', b='Never two people on one spot.'), au={'tension': .5, 'hit': .7})
CARD(C(t='day', n=8), 1.3)

# ================= DAY 8 — THE GLOVE =================
V("Day eight. Pip is fishing the floor hole. Two perch already. He's proud of both.", 'lkin', WARM, (850, 880, 1.45, 1.6, 0, 0), [PP(760, 1000, .85, 'crouch', 0, 'soft'), Y(1180, 1000, 1.1, 'sit', 1, 'soft')], fx=['wstove'], **SX, au={'tension': .1, 'warm': 1, 'water': .4}, day=8)
V("Grandma! It's a big one!", 'lkin', WARM, (800, 880, 1.8, 2.0, 0, 0), [PP(760, 1000, .85, 'pull', 0, 'soft')], voice='pip', au={'tension': .5, 'strain': 1, 'water': .8})
V("The line goes tight. Then it pulls him toward the hole.", 'lkhl', DAYL, (1010, 540, 1.1, 1.35, 0, 0, 7), au={'tension': 1, 'strain': 1, 'riser': .8, 'water': 1, 'hb': .8})
V("You grab his jacket and haul. Something heavy lets go.", 'lkin', DAYL, (860, 880, 1.5, 1.6, 0, 0, 6), [PP(760, 1000, .85, 'scared', 0, 'fear'), Y(520, 1000, 1.15, 'pull', 0, 'fear')], au={'tension': 1, 'snap': .8, 'water': 1, 'hb': .9})
V("On the hook is a man's glove.", 'lkhg', DAYL, (980, 460, 1.05, 1.2, 0, 0), au={'tension': .9, 'sting': 1, 'silence': .6, 'drip': 1}, flash='white')
V("It's soft. Everything you own out here is stiff with frost. This glove has never frozen.", 'lkhg', DAYL, (980, 470, 1.35, 1.55, 0, 0), au={'tension': 1, 'mystery': 1, 'drip': 1, 'hb': .6})
V("So whoever wore it isn't frozen either.", 'lkin', DAYL, fc_=fc(PP(760, 1000, .9, 'stand', 0, 'fear'), 3.0, 3.2), voice='pip', au={'tension': .8, 'silence': .7, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=11), 1.3)

# ================= DAY 11 — HEART =================
V("Day eleven. Greta stops fishing at dusk. You eat by candle, three bowls, one pot.", 'lkin', WARM, (900, 860, 1.3, 1.45, 0, 0), [GR(520, 1000, 1.05, 'sit', 0, 'soft'), PP(720, 1010, .82, 'sit', 0, 'soft'), Y(1220, 1000, 1.1, 'sit', 1, 'soft')], fx=['wstove'], **SX, au={'tension': .1, 'warm': 1, 'campfire': .4}, day=11)
V("Pip shows you a red whistle on a black cord. His mum is a rescue medic, across the mountain.", 'lkin', WARM, (720, 900, 2.2, 2.4, 0, 0), [PP(720, 1010, .85, 'hold', 0, 'soft')], fx=['wstove'], **SX, au={'tension': .1, 'warm': 1, 'sad': .4})
V("Three blows means come and get me. She promised she always will.", 'lkin', WARM, (720, 880, 2.8, 3.0, 0, 0), [PP(720, 1010, .85, 'sit', 0, 'soft')], fx=['wstove'], **SX, voice='pip', au={'tension': .1, 'sad': 1, 'warm': .5})
V("Greta quietly tips half of her own bowl into his. Eat, she says. I had a big lunch. She didn't.", 'lkin', WARM, (620, 880, 1.9, 2.1, 0, 0), [GR(520, 1000, 1.1, 'hold', 0, 'soft'), PP(740, 1010, .82, 'sit', 1, 'soft')], fx=['wstove'], **SX, au={'tension': .1, 'sad': 1, 'warm': .6}, gap=.6)
CARD(C(t='day', n=14), 1.3)

# ================= DAY 14 — THE TWIST =================
V("Day fourteen. Greta lowers her fish finder through the floor. A little screen, and a probe on a cable.", 'lkin', DUSK, (880, 860, 1.4, 1.55, 0, 0), [GR(640, 1000, 1.1, 'crouch', 0, 'det'), Y(1180, 1000, 1.1, 'crouch', 1, 'det')], au={'tension': .5, 'water': .6, 'click': 1}, day=14)
V("The screen shows the bottom, nine meters down. Then something walks across it.", 'card', card=C(t='sonar', n=1, note='SOMETHING ON THE BOTTOM'), au={'tension': 1, 'beep': 1, 'mystery': 1, 'hb': .7})
V("Then another. Then five. Not floating. Walking.", 'card', card=C(t='sonar', n=5), au={'tension': 1, 'beep': 1, 'riser': .8, 'hb': 1})
V("Look at the temperature, Greta says. Three point nine degrees.", 'lkin', DUSK, fc_=fc(GR(640, 1000, 1.15, 'stand', 0, 'fear'), 2.4, 2.6), voice='greta', au={'tension': .9, 'mystery': .8, 'silence': .4})
V("Under the ice, lake water never drops below freezing. Down there, it's far warmer than minus ten.", 'lku', DUSK, (960, 600, 1.0, 1.12, 0, 0), [Z(520, 1000, 1.0, 'walk', 0, mv=40), Z(980, 1010, 1.1, 'walk', 1, mv=40), Z(1500, 1000, .95, 'walk', 2, mv=40)], fx=['uwater'], au={'tension': 1, 'water': .8, 'rumble': .8, 'hb': .7})
V("The ones in the ice are asleep. The ones below it never were.", 'lku', NIGHT, (900, 820, 1.35, 1.55, 0, 0), [Z(640, 1000, 1.2, 'walk', 3, mv=45), Z(1100, 1010, 1.3, 'walk', 0, mv=45)], fx=['uwater'], au={'tension': 1, 'sting': 1, 'groan': .5, 'hb': 1}, flash='red')
V("And every shape on that screen is moving the same way. North. Toward your shore.", 'lku', NIGHT, (1100, 760, 1.2, 1.35, 0, 0), [Z(760, 1000, 1.0, 'walk', 1, mv=60), Z(1180, 1000, 1.05, 'walk', 2, mv=60), Z(1560, 1010, 1.1, 'walk', 0, mv=60)], fx=['uwater'], au={'tension': 1, 'mystery': 1, 'water': .6})
V("Then the radio makes it worse. Warm wind from day eighteen. Rain. No frost for two weeks.", 'card', card=C(t='radio', a='WARM FRONT · FROM DAY 18', b='+3 °C · RAIN · NO NIGHT FROST'), voice='radio', au={'tension': .8, 'static': 1})
V("Greta writes in her notebook. Twenty-eight centimeters now. Minus two every day, once it turns.", 'card', card=C(t='math', title='GRETA\'S ICE', lines=['DAY 18: 28 cm', 'DAY 27: 10 cm · ONE WALKER', ['DAY 30: 4 cm · NOBODY', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1, 'tick': .6})
V("The helicopter comes on day thirty. Your floor will not.", 'lkin', DUSK, fc_=fc(Y(1180, 1000, 1.15, 'stand', 1, 'fear'), 2.4, 2.6), au={'tension': .9, 'hb': .8, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=19), 1.3)

# ================= DAY 19 — PLAN ONE FAILS =================
V("Day nineteen. Plan one: leave early. Haul the tent, the camp stove and food to North Point, and wait on the rocks.", 'lki', DAYL, (960, 820, 1.2, 1.3, 0, 0), [Y(880, 960, 1.05, 'pull', 0, 'det', mv=60), GR(210, 960, 1.0, 'walk', 0, 'det', mv=60)], fx=['dsled', 'lrope'], dsx=500, dsy=975, dsmv=60, rope=[640, 930, 830, 830, 60, 60], au={'tension': .5, 'stepssoft': .8, 'scrape': .4, 'wind': .3}, day=19)
V("At four hundred meters, the ice turns dark. Something walking below has stirred the warm water up.", 'lkilead', DAYL, (960, 760, 1.15, 1.3, 0, 0), [Y(960, 960, 1.0, 'stand', 0, 'fear')], au={'tension': .9, 'mystery': .8, 'water': .6})
V("The sled breaks through. The rope burns through your gloves.", 'lkilead', DAYL, (900, 780, 1.4, 1.55, 0, 0, 10), [Y(1080, 970, 1.15, 'pull', 1, 'fear')], fx=['dsled', 'lrope'], dsx=560, dsy=790, rope=[640, 760, 1020, 830], au={'tension': 1, 'crash': .6, 'water': 1, 'strain': 1, 'hb': 1}, flash='white')
V("A grey arm slides over the edge of it. You let go.", 'lkilead', DAYL, (700, 760, 1.7, 1.95, 0, 0), fx=['dsled', 'lkmove'], dsx=640, dsy=780, hp=[560, 790, 1.5], au={'tension': 1, 'sting': 1, 'water': .8, 'groan': .6, 'hb': 1})
V("Tent. Camp stove. Twenty thousand calories. All of it, straight to the bottom.", 'card', card=SUP(19, [['FOOD LEFT', 15000, ' cal', 'can', 2], ['LOST ON THE ICE', 20000, ' cal', 'can', 3]], 'TENT AND CAMP STOVE: GONE'), au={'tension': .8, 'hit': .8, 'pops': 1})
V("Without a tent, three nights on that rock might not kill you. Eleven will. You crawl back to the cabin.", 'lkx', DUSK, (1150, 700, 1.2, 1.35, 0, 0), [Y(640, 900, .7, 'crouchwalk', 0, 'sad', mv=45), GR(400, 900, .68, 'walk', 0, 'sad', mv=45)], au={'tension': .4, 'sad': 1, 'wind': .4, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=23), 1.3)

# ================= DAY 23 =================
V("Day twenty-three. Eighteen centimeters. The roof drips all night. Under the floor, something scrapes.", 'lkin', NIGHT, (960, 800, 1.2, 1.35, 0, 0), [Y(1240, 1000, 1.1, 'sit', 1, 'fear'), PP(480, 1010, .82, 'sleep', 0, 'soft')], fx=['thawdrip'], au={'tension': .9, 'drip': 1, 'scrapeslow': .8, 'hb': .5}, day=23)
V("The faces in the ice have changed. Yesterday their mouths were closed.", 'lkdf', NIGHT, (960, 560, 1.05, 1.15, 0, 0), au={'tension': 1, 'drip': .8, 'mystery': 1, 'silence': .4})
V("Now the eyes are open.", 'lkdw', NIGHT, (960, 520, 1.1, 1.45, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1}, flash='red', gap=.6)
V("Ice at zero degrees is much warmer than minus ten. When it softens, everyone in it wakes up.", 'card', card=C(t='therm', title='INSIDE THE ICE · DAY 23', from_=-16, temp=0, note='THE WHOLE LAKE IS WAKING'), au={'tension': .9, 'pops': 1, 'tick': .6})
V("Greta unscrews the cabin door. We lay the boy on this. Wide things don't go through.", 'lkin', DAYL, (520, 760, 1.35, 1.5, 0, 0), [GR(420, 1000, 1.15, 'push', 1, 'det'), PP(680, 1000, .8, 'stand', 1, 'soft')], voice='greta', au={'tension': .5, 'wood': .8, 'metalcreak': .4})
V("You pull on a ten meter rope. She follows five meters behind. And if it cracks, you lie flat.", 'lki', DAYL, (900, 840, 1.15, 1.25, 0, 0), [Y(1300, 960, 1.0, 'pull', 1, 'det'), PP(720, 940, .75, 'sit', 0, 'soft'), GR(280, 960, 1.0, 'stand', 0, 'det')], fx=['dsled', 'lrope'], dsx=720, dsy=965, rope=[880, 930, 1250, 830], au={'tension': .5, 'rope': .6})
V("Rule three. If it cracks, lie flat. Spread your weight. Never run.", 'card', card=C(t='rule', n=3, icon='spread', a='IF IT CRACKS, LIE FLAT', b='Spread your weight. Never run.'), au={'tension': .5, 'hit': .7})
V("Pip asks if he can blow the whistle on the way. Not on the ice, says Greta. Not one sound.", 'lkin', WARM, (760, 880, 1.7, 1.9, 0, 0), [GR(520, 1000, 1.1, 'shh', 0, 'soft'), PP(780, 1000, .85, 'hold', 1, 'soft')], fx=['wstove'], **SX, au={'tension': .4, 'warm': .5, 'silence': .3})
CARD(C(t='day', n=27), 1.3)

# ================= DAY 27 — CLIMAX =================
V("Day twenty-seven. Three in the morning. The lake has stopped singing.", 'lkin', NIGHT, (960, 800, 1.2, 1.3, 0, 0), [Y(1240, 1000, 1.1, 'sit', 1, 'fear'), GR(430, 1000, 1.05, 'sit', 0, 'fear')], au={'tension': .9, 'silence': 1, 'hb': .8}, day=27)
V("Then the floor drops. Black water jumps out of the hole.", 'lkinc', NIGHT, (960, 760, 1.15, 1.35, 0, 0, 14), [Y(1280, 990, 1.1, 'scared', 1, 'fear'), GR(430, 990, 1.05, 'scared', 0, 'fear'), PP(640, 1000, .8, 'scared', 0, 'fear')], au={'tension': 1, 'crash': 1, 'water': 1, 'snap': 1, 'hb': 1}, flash='white', tilt=7)
V("The stove has been warming this spot for twenty-six days. It's the thinnest ice on the lake.", 'lkxc', NIGHT, (1250, 660, 1.3, 1.45, 0, 0, 3), au={'tension': 1, 'metalcreak': 1, 'water': .8, 'riser': .5})
V("Greta wanted daylight. The ice won't give you that long. Out. Now.", 'lkics', NIGHT, (900, 780, 1.2, 1.3, 0, 0, 4), [GR(380, 960, 1.05, 'point', 0, 'det'), Y(1180, 960, 1.05, 'pull', 1, 'fear'), PP(720, 940, .78, 'sit', 0, 'fear')], fx=['dsled', 'lrope'], dsx=720, dsy=965, rope=[860, 930, 1130, 830], au={'tension': 1, 'hb': 1, 'snap': .6})
V("Ten centimeters. Enough for one walker. Slide. Don't lift your feet. Don't look down.", 'card', card=C(t='ice', title='THE CROSSING · DAY 27', from_=32, cm=10, note='900 METERS'), au={'tension': .9, 'tick': 1, 'hb': .8})
V("You look down.", 'lkdm', DUSK, (960, 560, 1.0, 1.2, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1, 'groan': .6}, flash='red')
V("A hundred of them, wide awake, scratching at the ceiling of their world.", 'lkdm', DUSK, (700, 640, 1.4, 1.65, 0, 0, 4), au={'tension': 1, 'scrape_glass': 1, 'groan': .8, 'hb': 1})
V("Three hundred meters. Four hundred. Their fists follow the sound of the sled.", 'lkic', DUSK, (960, 780, 1.2, 1.3, 0, 0, 3), [Y(1300, 940, 1.0, 'pull', 1, 'fear'), PP(720, 925, .8, 'sit', 0, 'fear')], fx=['dsled', 'lrope'], dsx=720, dsy=950, rope=[800, 900, 1250, 800], au={'tension': 1, 'scrape': .8, 'pound': .6, 'hb': 1})
V("The ice under your boots cracks. Under it, a grey hand presses up. This time, you know what's next.", 'lkic', DUSK, (960, 860, 1.5, 1.75, 0, 0, 4), [Y(960, 930, 1.25, 'scared', 0, 'fear')], fx=['lkgrow'], cr=[960, 930], au={'tension': 1, 'snap': 1, 'sting': 1, 'hb': 1}, flash='white')
V("The fist hits. The crack runs between your feet. Every part of you screams run.", 'lkdk', DUSK, (900, 600, 1.1, 1.35, 0, 0, 10), au={'tension': 1, 'snap': 1, 'crash': .5, 'hb': 1})
V("Rule three. You drop flat on your belly. The ice groans. And holds.", 'lkic', DUSK, (960, 840, 1.5, 1.6, 0, 0, 2), [Y(960, 940, 1.2, 'fallen', 0, 'fear')], au={'tension': 1, 'silence': .7, 'strain': .8, 'hb': 1}, gap=.5)
V("Behind you, Greta's leg goes through, up to the thigh.", 'lkic', DUSK, (900, 800, 1.35, 1.5, 0, 0, 6), [GR(820, 990, 1.15, 'crawl', 0, 'fear')], au={'tension': 1, 'water': 1, 'snap': .8, 'hb': 1})
V("Something has her boot. Take the boy and go! Don't you dare stop for me!", 'lkic', DUSK, (860, 860, 1.8, 2.0, 0, 0, 4), [GR(820, 990, 1.15, 'crawl', 0, 'det')], fx=['lkmove'], hp=[640, 1010, 1.4], voice='greta', au={'tension': 1, 'water': .8, 'strain': 1, 'hb': 1})
V("Grandma!", 'lkic', DUSK, fc_=fc(PP(720, 940, .85, 'scared', 0, 'fear'), 3.0, 3.2), voice='pip', au={'tension': 1, 'hb': 1}, gap=.4)
V("You don't leave her. You slide the sled rope back across the ice. Greta catches it.", 'lkic', DUSK, (900, 860, 1.3, 1.4, 0, 0), [Y(1380, 970, 1.1, 'crawl', 1, 'det'), GR(520, 990, 1.05, 'crawl', 0, 'fear')], fx=['lrope'], rope=[620, 950, 1300, 940], au={'tension': 1, 'rope': 1, 'scrape': .5, 'hb': 1})
V("Flat on your stomach, you pull. The boot comes off. She comes free.", 'lkic', DUSK, (960, 860, 1.3, 1.45, 0, 0, 3), [Y(1360, 970, 1.1, 'crawl', 1, 'det'), GR(560, 990, 1.05, 'crawl', 0, 'soft', mv=90)], fx=['lrope'], rope=[660, 950, 1280, 940, 90, 0], au={'tension': .9, 'strain': 1, 'water': .6, 'snap': .5, 'riser': .5})
V("Her pack stays on the ice, with the last of the tins. Too heavy. Nobody argues.", 'lkic', DUSK, (960, 800, 1.2, 1.3, 0, 0), [Y(1260, 940, .95, 'walk', 0, 'det', mv=60), GR(900, 950, .95, 'limp', 0, 'sad', mv=60)], au={'tension': .8, 'cans': .5, 'scrape': .4, 'hb': .7})
V("Fifty meters. The whole lake lets out one long boom. Then your boot touches rock.", 'lksh', DUSK, (1200, 800, 1.2, 1.4, 0, 0, 4), [Y(1380, 940, .95, 'pull', 1, 'det'), PP(1140, 930, .72, 'sit', 0, 'soft'), GR(920, 950, .95, 'limp', 0, 'soft', mv=30)], fx=['dsled', 'lrope'], dsx=1140, dsy=950, rope=[1220, 920, 1340, 830], au={'tension': .8, 'rumble': 1, 'crash': .5, 'hit': .8})
V("Behind you, the cabin leans over and slides under, the window still lit.", 'lksh', DUSK, (560, 620, 1.9, 2.3, 0, 0), au={'tension': .3, 'sad': 1, 'water': .8, 'drop_after': 1}, gap=.8)
V("That was Emil's, Greta says. Thirty winters. Then she looks at the boy. He'd call it a fair trade.", 'lksh', DUSK, (1450, 840, 1.8, 2.0, 0, 0), [GR(1360, 960, 1.05, 'sit', 0, 'soft'), PP(1580, 940, .8, 'sit', 1, 'soft')], au={'tension': .1, 'sad': 1, 'warm': .7}, gap=.6)
CARD(C(t='day', n=30), 1.3)

# ================= DAY 30 — RESCUE + HOOK =================
V("Day thirty. Three nights between two rocks, all of you in one sleeping bag. Nothing left to eat.", 'lkshc', DAYL, (1500, 850, 1.4, 1.55, 0, 0), [GR(1330, 960, 1.0, 'sit', 0, 'soft'), PP(1500, 950, .78, 'sit', 0, 'soft'), Y(1700, 950, 1.0, 'sit', 1, 'soft')], au={'tension': .3, 'wind': .6, 'sad': .4}, day=30)
V("Noon. Rotors behind the ridge. But the cloud is thick, and the sound starts to move away.", 'lkshc', DAYL, (1300, 700, 1.0, 1.15, 0, 0), [Y(1500, 900, .85, 'lookup', 1, 'fear'), GR(1320, 920, .82, 'lookup', 0, 'fear'), PP(1180, 920, .62, 'lookup', 0, 'fear')], au={'tension': .9, 'helicopterfar': 1, 'wind': .5, 'hb': .7})
V("Greta nods. Now, love. Now you can be loud.", 'lkshc', DAYL, (1250, 840, 1.8, 2.0, 0, 0), [GR(1150, 940, 1.05, 'crouch', 0, 'soft'), PP(1340, 930, .82, 'hold', 1, 'soft')], au={'tension': .5, 'warm': .6, 'helicopterfar': .5})
V("Three blasts. The rotors turn around.", 'lkshc', DAYL, (1300, 820, 1.3, 1.5, 0, 0), [PP(1300, 930, .9, 'hold', 0, 'det')], fx=['whistle', 'heli2'], wp=[1330, 760], au={'tension': .6, 'beep': 1, 'helicopterfar': 1, 'riser': .8})
V("The second person out of the helicopter is wearing orange. She's running before the skids touch.", 'lkshc', DAYL, (1200, 840, 1.35, 1.5, 0, 0), [MU(700, 940, .95, 'run', 0, 'soft', mv=120), PP(1380, 930, .7, 'run', 1, 'soft', mv=-90)], fx=['heli2'], au={'tension': .1, 'helicopterfar': .7, 'warm': 1})
V("Pip doesn't say a word. He just holds on to his mum.", 'lkshc', DAYL, (1120, 860, 2.0, 2.2, 0, 0), [MU(1080, 950, 1.05, 'crouch', 0, 'soft'), PP(1170, 945, .8, 'stand', 1, 'soft')], au={'tension': .1, 'warm': 1, 'sad': .8}, gap=.8)
V("Strapped in, climbing, you look down one last time. The ice is gone. The shore is soft, wet snow.", 'lkshc', DAYL, (900, 760, 1.0, 1.15, 0, 0), fx=['heli2'], au={'tension': .5, 'helicopterfar': .8, 'wind': .4})
V("With footprints in it. Bare feet. Coming out of the water.", 'lkshp', DAYL, (860, 850, 1.5, 1.85, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1, 'silence': .5}, flash='white')
V("Not one trail. Dozens. Every one of them heading north.", 'lkair', DAYL, (960, 600, 1.2, 1.0, 0, 0), au={'tension': 1, 'riser': .8, 'mystery': 1, 'hb': 1})
V("North, to the little town where this helicopter is about to land.", 'lkair', DAYL, (960, 220, 1.8, 2.4, 0, 0), au={'tension': 1, 'mystery': 1, 'silence': .3, 'hb': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped on a snowed-in highway.", 'card', card=C(t='title', a='NEXT · THE FROZEN HIGHWAY'), au={'tension': .5, 'mystery': 1})
V("Would you have crossed on day twenty-seven, or turned back for the cabin? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'CROSS?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
