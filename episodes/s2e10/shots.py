# S2E10 — "Zombie Outbreak: 30 Days Trapped In A Greenhouse"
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

# ---------- S2E10 helpers ----------
LI = lambda x, y=1000, s=1.05, p='stand', f=0, e='det', **k: A('lia', x, y, s, p, f, e, **k)
MA = lambda x, y=1000, s=1.1, p='stand', f=0, e='soft', **k: A('mat', x, y, s, p, f, e, **k)
NIGHT, DUSK, DAYL, GN, GD = 'snight', 'sdusk', 'sday', 'gnight', 'gday'
D = lambda **k: dict(fx=['gdoor'] + k.pop('fx', []), **k)   # door close-up params

# ================= COLD OPEN — DAY 30 =================
V("Outside, it's minus twenty-two. In here, it's twenty-four degrees. And that's the problem.", 'gxw', NIGHT, (1100, 640, 1.0, 1.12, 0, 0), [Y(330, 1060, 1.5, 'peek', 0, 'fear')], fx=['snow'], au={'tension': 1, 'wind': .6, 'sting': 1, 'hb': 1}, day=30, flash='white')
V("Thirty days trapped in a mountain greenhouse. The only warm place for fifty kilometers.", 'gxw', NIGHT, (1450, 680, 1.5, 1.8, 0, 0), fx=['snow'], au={'tension': 1, 'wind': .5, 'hb': .8})
V("The dead freeze solid below minus ten. Warm them up, and they wake.", 'gdoor', GN, (960, 540, 1.0, 1.1, 0, 0), **D(fr=.6, melt=1, tc='−9'), au={'tension': 1, 'drip': 1, 'mystery': .8, 'hb': 1})
V("On the cold-store glass, the frost is running down like tears.", 'gdoor', GN, (960, 700, 1.3, 1.55, 0, 0), **D(fr=.45, melt=1, kern=1, eye='shut', tc='−9'), au={'tension': 1, 'drip': 1, 'riser': .8, 'hb': 1})
V("And the face pressed behind it just opened its eyes.", 'gdoor', GN, (960, 680, 1.6, 1.95, 0, 0, 6), **D(fr=.4, melt=1, kern=1, eye='red', tc='−8'), au={'tension': 1, 'sting': 1, 'hit': 1, 'groan': .6, 'drop_after': 1}, flash='red', gap=.5)
CARD(C(t='title', a='29 DAYS EARLIER'), 1.3, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. The valley is gone. You're running up a forest road in the snow, and three of them are right behind you.", 'gx', DUSK, (960, 760, 1.0, 1.12, 0, 0, 4), [Y(900, 1040, 1.05, 'run', 0, 'fear', mv=120), Z(300, 1050, 1.1, 'run', 0, mv=150), Z(80, 1060, 1.15, 'run', 0, 2, mv=160), Z(520, 990, .9, 'run', 0, 1, mv=120)], fx=['snow'], au={'tension': 1, 'run': 1, 'groan': 1, 'hb': 1})
V("Then you see it. A glass house, glowing gold in the dark like a lantern.", 'gx', DUSK, (870, 600, 1.15, 1.35, 0, 0), fx=['snow'], au={'tension': .6, 'warm': .8, 'run': .6, 'riser': .5})
V("A woman in a lab coat yanks the door open, drags you through, and slams it.", 'gin', GN, (1100, 760, 1.2, 1.35, 0, 0, 6), [LI(1240, 1000, 1.1, 'pull', 1, 'det'), Y(900, 1000, 1.1, 'fallen', 0, 'fear')], au={'tension': 1, 'slam': 1, 'breath': 1, 'hb': 1})
V("The three outside hit the glass. Then the cold takes them, one by one, mid-step.", 'gx', DUSK, (870, 800, 1.3, 1.5, 0, 0), [Z(700, 1000, 1.1, 'shamble', 0, fz=1), Z(960, 1000, 1.15, 'reach', 1, 2, fz=1), Z(1180, 1000, 1.1, 'shamble', 1, 1, fz=1)], fx=['snow'], au={'tension': .8, 'bangglass': 1, 'groan': .5, 'silence': .4})
V("Don't touch the back door. Whatever you hear.", 'gin', GN, fc_=fc(LI(1240, 1000, 1.1, 'point', 1, 'det'), 2.4, 2.65), voice='lia', au={'tension': .7, 'hb': .6})
V("Her name is Lia. She grows food up here for the university. Hochmoos research station, eighteen hundred meters.", 'gin', GN, (900, 640, 1.0, 1.12, 0, 0), [LI(1000, 1000, 1.05, 'stand', 1, 'soft'), Y(760, 1000, 1.05, 'stand', 0, 'soft')], fx=['shimmer'], au={'tension': .2, 'warm': 1})
V("Inside, it's summer. Tomatoes. Beans. Potatoes in deep beds. Eighteen degrees.", 'gin', GN, (900, 560, 1.3, 1.5, 0, 0), fx=['shimmer'], au={'tension': .1, 'warm': 1})
V("A bearded man in an orange vest waves a wrench at you from behind a big humming box. Matteo. He keeps the heat alive.", 'gin', GN, (420, 760, 1.35, 1.5, 0, 0), [MA(420, 1000, 1.1, 'hold', 0, 'soft'), Y(760, 1000, 1.05, 'stand', 1, 'soft')], au={'tension': .1, 'warm': .8, 'motor': .4})
V("Welcome to the warmest room on the mountain. Shoes off. Kidding. Keep your shoes on.", 'gin', GN, fc_=fc(MA(420, 1000, 1.1, 'stand', 0, 'soft'), 2.4, 2.6), voice='mat', au={'tension': .1, 'warm': 1})
V("Then you look past him, at the back wall. A glass door. Frost on the inside. And behind the frost, people.", 'gin', GN, (1660, 620, 1.3, 1.6, 0, 0), au={'tension': 1, 'sting': .8, 'mystery': 1, 'hb': .8})
V("Fourteen of them. White coats. Green fleeces. The station staff, standing perfectly still.", 'gdoor', GN, (960, 500, 1.0, 1.12, 0, 0), **D(fr=.5), au={'tension': 1, 'mystery': 1, 'silence': .3, 'hb': .8})
V("They got bitten on the bus up. I locked them in the cold store. Minus eighteen.", 'gin', GN, fc_=fc(LI(1100, 1000, 1.1, 'stand', 1, 'sad'), 2.4, 2.65), voice='lia', au={'tension': .4, 'sad': 1})
V("Below minus ten, they sleep. Above it, they wake.", 'card', card=C(t='therm', title='THE COLD STORE', from_=2, temp=-18, note='ONE GLASS DOOR FROM A WARM ROOM'), au={'tension': .7, 'tick': 1, 'pops': .6})
CARD(C(t='day', n=2), 1.2)

# ================= DAY 2 =================
V("Day two. Lia writes the numbers on the glass in marker, like a lesson.", 'gin', GD, (900, 700, 1.15, 1.3, 0, 0), [LI(960, 1000, 1.05, 'point', 0, 'det'), Y(1240, 1000, 1.05, 'stand', 1, 'det'), MA(620, 1000, 1.1, 'stand', 0, 'soft')], au={'tension': .3, 'paper': .5})
V("Three hundred kilos of potatoes in the bins. Two hundred thirty thousand calories. Thirty days for three people.", 'card', card=SUP(2, [['POTATOES · 300 kg', 231000, ' cal', 'potato', 10], ['3 PEOPLE A DAY', 7500, ' cal', 'potato', 3]], 'KEEP THE BEDS GROWING · FOOD FOR A YEAR'), au={'tension': .5, 'pops': 1})
V("And the beds keep growing. Keep it warm in here, and this glass box feeds you for a year.", 'gin', GD, (800, 560, 1.2, 1.35, 0, 0), fx=['shimmer'], au={'tension': .1, 'warm': 1})
V("The heat comes from a warm spring under the floor. Fourteen degrees, all winter. The heat pump turns it into summer.", 'gin', GD, (300, 700, 1.4, 1.6, 0, 0), [MA(470, 1000, 1.1, 'point', 1, 'soft')], au={'tension': .2, 'motor': .7, 'warm': .6})
V("Rule one. The heat stays on.", 'card', card=C(t='rule', n=1, icon='gsun', a='THE HEAT STAYS ON', b='One frozen night kills every plant in here.'), au={'tension': .5, 'hit': .8})
V("Rule two. Nobody opens that door.", 'card', card=C(t='rule', n=2, icon='gdoor', a='NOBODY OPENS THE BACK DOOR', b='Not for food. Not for a voice. Not for anyone.'), au={'tension': .5, 'hit': .8})
V("That night, lying between the potato beds, you hear it. A soft, slow scraping. From the back door.", 'gin', NIGHT, (1500, 760, 1.2, 1.45, 0, 0), [Y(900, 1000, 1.05, 'sleep', 0, 'fear')], au={'tension': 1, 'scrape': 1, 'silence': .3, 'hb': .8})
V("Lia doesn't open her eyes. Ice settling, she whispers. It does that.", 'gin', NIGHT, fc_=fc(LI(600, 1000, 1.05, 'sleep', 0, 'sleep'), 2.4, 2.7), voice='lia', au={'tension': .6, 'scrape': .6, 'mystery': 1}, gap=.6)
CARD(C(t='day', n=4), 1.2)

# ================= DAY 4 — THE PANELS =================
V("Day four. The heat pump runs on solar panels, and a battery bank in the plant room.", 'groof0', DAYL, (1300, 700, 1.0, 1.12, 0, 0), au={'tension': .3, 'wind': .5})
V("Then it snows for twenty hours. The panels go white. Battery: eighty percent. Sixty. Forty.", 'groof', NIGHT, (1300, 760, 1.1, 1.25, 0, 0), fx=['blizz'], au={'tension': .8, 'wind': 1, 'beep': .6, 'hb': .6})
V("Matteo ties a rope around your waist. Up on the plant-room roof, the wind is minus twenty-five.", 'groof', NIGHT, (1350, 760, 1.25, 1.4, 0, 0, 4), [Y(1300, 900, 1.05, 'push', 0, 'det'), MA(1700, 900, 1.1, 'pull', 1, 'det')], fx=['blizz'], au={'tension': .8, 'wind': 1, 'strain': .6})
V("You sweep until you can't feel the broom. Panel by panel, the snow slides off.", 'groofc', NIGHT, (1300, 760, 1.3, 1.45, 0, 0), [Y(1240, 900, 1.05, 'push', 0, 'det')], fx=['snow'], au={'tension': .5, 'wind': .8, 'rustle': 1})
V("Then, from up here, you can see down through the cold-store roof. You count the frozen heads. Fourteen.", 'gdoor', NIGHT, (960, 480, 1.0, 1.1, 0, 0), **D(fr=.6), au={'tension': .8, 'mystery': .8, 'wind': .5})
V("One of them, the one nearest the warm door, is not facing where it faced yesterday.", 'gdoor', NIGHT, (600, 560, 1.6, 1.85, 0, 0), **D(fr=.6), au={'tension': 1, 'sting': .8, 'hb': 1}, flash='white')
CARD(C(t='day', n=6), 1.2)

# ================= DAY 6 — THE ROSTER =================
V("Day six. By the door, you find a clipboard. The station roster. Fifteen names.", 'card', card=C(t='roster'), au={'tension': .6, 'paper': 1, 'mystery': .8})
V("You count the faces behind the glass again. Fourteen.", 'gdoor', GN, (960, 500, 1.1, 1.2, 0, 0), **D(fr=.5), au={'tension': .8, 'mystery': 1, 'silence': .3})
V("Andrej. The night gardener. He ran into the snow on day one. Nobody lasts a night out there.", 'gin', GN, fc_=fc(LI(1000, 1000, 1.1, 'stand', 1, 'sad'), 2.4, 2.65), voice='lia', au={'tension': .4, 'sad': 1})
V("She says it fast. The way you say things you've decided not to think about.", 'gin', GN, (1000, 700, 1.5, 1.65, 0, 0), [LI(1000, 1000, 1.1, 'turn', 1, 'sad'), Y(760, 1000, 1.05, 'stand', 0, 'det')], au={'tension': .3, 'mystery': .8})
V("That evening, Matteo roasts potatoes on the hot pipe. Salt, and rosemary from bed nine. Best thing you've ever eaten.", 'gin', GN, (700, 760, 1.25, 1.4, 0, 0), [MA(500, 1000, 1.1, 'sit', 0, 'soft'), Y(780, 1000, 1.05, 'sit', 1, 'soft'), LI(1040, 1000, 1.05, 'sit', 1, 'soft')], fx=['shimmer', 'steam'], au={'tension': .05, 'warm': 1})
V("My daughter hates tomatoes. I'm saving her the seeds anyway. So she can hate them for the rest of her life.", 'gin', GN, fc_=fc(MA(500, 1000, 1.1, 'sit', 0, 'soft'), 2.3, 2.5), voice='mat', au={'tension': .05, 'warm': 1, 'sad': .5}, gap=.7)
CARD(C(t='day', n=9), 1.2)

# ================= DAY 9 — THE FROST LINE =================
V("Day nine. You notice it while you're watering. The frost on the cold-store door is lower.", 'gin', GD, (1500, 620, 1.25, 1.5, 0, 0), [Y(1240, 1000, 1.05, 'turn', 0, 'det')], au={'tension': .7, 'drip': .5, 'hb': .5})
V("Yesterday it covered every inch of glass. Today, the top of the door is clear.", 'gdoor', GD, (960, 420, 1.15, 1.3, 0, 0), **D(fr=.85, tc='−15'), au={'tension': .9, 'mystery': 1, 'hb': .7})
V("The thermometer inside says minus fifteen. It was minus eighteen when I locked it.", 'gin', GD, fc_=fc(LI(1300, 1000, 1.1, 'point', 1, 'fear'), 2.4, 2.6), voice='lia', au={'tension': .8, 'hb': .8})
V("You put a strip of red tape on the glass, right at the edge of the frost.", 'gdoor', GD, (960, 300, 1.4, 1.55, 0, 0), **D(fr=.85, tape=.85, tc='−15'), au={'tension': .6, 'rustle': .8})
V("Rule three. Check the frost line. Every morning.", 'card', card=C(t='rule', n=3, icon='gline', a='CHECK THE FROST LINE', b='Every morning. If it drops below the tape, we act.'), au={'tension': .5, 'hit': .8})
CARD(C(t='day', n=12), 1.2)

# ================= DAY 12 — PLAN ONE =================
V("Day twelve. The frost is a hand's width below the tape. Minus thirteen.", 'gdoor', GD, (960, 420, 1.2, 1.35, 0, 0), **D(fr=.72, tape=.85, tc='−13'), au={'tension': .9, 'hb': .8, 'drip': .4}, day=12)
V("Plan one. The cold store breathes the mountain through its own air vents. Open them wider, and the cold comes back.", 'gvent', DAYL, (700, 600, 1.0, 1.12, 0, 0), au={'tension': .5, 'wind': .7})
V("But the vents are buried. Warm air leaks out of the greenhouse, melts the roof snow, and it freezes again right over them.", 'gvent', DAYL, (700, 450, 1.4, 1.6, 0, 0), au={'tension': .7, 'drip': .6, 'wind': .5})
V("The greenhouse is choking its own freezer. Too warm, from the inside out.", 'gvent', DAYL, (700, 520, 1.15, 1.25, 0, 0), [Y(460, 1000, 1.05, 'lookup', 0, 'fear'), MA(980, 1000, 1.1, 'lookup', 1, 'det')], au={'tension': .8, 'mystery': .6, 'hb': .5})
V("You dig for two hours. Matteo chips the ice off the slats with his wrench.", 'gvent', DAYL, (700, 700, 1.15, 1.28, 0, 0, 2), [Y(420, 1000, 1.05, 'push', 0, 'det'), MA(980, 1000, 1.1, 'push', 1, 'det')], fx=['snow'], au={'tension': .5, 'scrapeslow': 1, 'scrape': .6, 'strain': .6})
V("The wrench slips. It drops through the slats, into the dark, and clangs on the floor inside.", 'gvent', DAYL, (700, 520, 1.6, 1.8, 0, 0, 6), [MA(860, 1000, 1.1, 'reach', 0, 'fear')], au={'tension': 1, 'metalcrash': 1, 'silence': .4, 'drop_after': 1}, flash='white', gap=.6)
V("And from inside, by the warm door, something answers. One dry knock.", 'gvento', DAYL, (700, 640, 1.25, 1.4, 0, 0), [MA(860, 1000, 1.1, 'still', 0, 'fear'), Y(480, 1000, 1.05, 'still', 0, 'fear')], au={'tension': 1, 'knock1': 1, 'hb': 1}, gap=.6)
V("But the vents are open. That night, the cold store drops to minus fourteen. One degree. Bought with blisters.", 'card', card=C(t='therm', title='COLD STORE · NIGHT 12', from_=-13, temp=-14, note='ONE DEGREE BACK'), au={'tension': .4, 'tick': 1})
CARD(C(t='day', n=15), 1.2)

# ================= DAY 15 — MIDPOINT =================
V("Day fifteen. Three in the morning. The scraping again. Louder. Closer to the floor.", 'gin', NIGHT, (1600, 760, 1.2, 1.45, 0, 0), [Y(1000, 1000, 1.05, 'sit', 0, 'fear')], au={'tension': 1, 'scrape': 1, 'hb': 1}, day=15)
V("This time, you take the torch.", 'gin', NIGHT, fc_=fc(Y(1280, 1000, 1.05, 'crouchwalk', 0, 'fear'), 2.4, 2.6), au={'tension': 1, 'stepssoft': 1, 'silence': .3, 'hb': 1})
V("The frost is gone from the bottom of the glass. And pressed right against it is a face.", 'gdoor', NIGHT, (960, 700, 1.2, 1.4, 0, 0, 4), **D(fr=.5, kern=1, eye='shut', tc='−11'), au={'tension': 1, 'sting': 1, 'hit': .8, 'hb': 1}, flash='white')
V("Doctor Kern. He ran this station for twenty-two years. He hired me.", 'gin', NIGHT, fc_=fc(LI(1200, 1000, 1.1, 'stand', 1, 'sad'), 2.4, 2.65), voice='lia', au={'tension': .5, 'sad': 1})
V("His fingers are inside the rubber seal of the door. Moving. A millimeter at a time.", 'gdoor', NIGHT, (500, 820, 2.0, 2.3, 0, 0), **D(fr=.5, kern=1, eye='shut', seal=1, tc='−11'), au={'tension': 1, 'scrape': 1, 'hb': 1})
V("The back of the cold store is minus eleven. But against this glass, beside your warm room, it's minus eight.", 'card', card=C(t='therm', title='AT THE DOOR', from_=-11, temp=-8, note='THE WARM SIDE OF A COLD ROOM'), au={'tension': .9, 'tick': 1, 'hb': .7})
V("He's been half awake for two weeks. Picking the seal apart. And every gap lets more of your heat in.", 'gdoor', NIGHT, (960, 760, 1.4, 1.6, 0, 0), **D(fr=.5, kern=1, eye='shut', seal=1, melt=1, tc='−11'), au={'tension': 1, 'drip': .8, 'scrape': .7, 'hb': 1})
V("The warmer it gets, the faster he digs. The faster he digs, the warmer it gets.", 'card', card=C(t='trend', pts=[[1, -18], [9, -15], [12, -13], [15, -11]], proj=[19, -10], note='AT THIS RATE: ALL FOURTEEN AWAKE BY DAY 19'), au={'tension': 1, 'riser': 1, 'pops': .6})
V("Then turn the heat down, Matteo says. Below two degrees, Lia says, every plant dies in one night. That's our food.", 'gin', NIGHT, (900, 720, 1.3, 1.45, 0, 0), [MA(700, 1000, 1.1, 'point', 0, 'det'), LI(1100, 1000, 1.1, 'stand', 1, 'fear'), Y(1360, 1000, 1.05, 'stand', 1, 'det')], au={'tension': .8, 'hb': .6})
V("So you choose. Five degrees. The potatoes might live. The tomatoes and beans won't.", 'card', card=C(t='tstat', a=18, b=5, mode='MANUAL', note='HALF THE FOOD, TRADED FOR TIME'), au={'tension': .7, 'beep': 1, 'hit': .6})
V("By morning, the tomato vines hang black. Lia doesn't say a word. She just picks the seeds out of the dead fruit.", 'gind', GD, (900, 620, 1.2, 1.35, 0, 0), [LI(1000, 1000, 1.05, 'crouch', 1, 'sad')], au={'tension': .2, 'sad': 1, 'wind': .4})
V("Then you build a wall of cold. Forty sacks of snow, stacked against the glass, right where his face is.", 'gins', GD, (1500, 760, 1.1, 1.25, 0, 0), [Y(1280, 1000, 1.05, 'lift', 0, 'det'), MA(1040, 1000, 1.1, 'lift', 0, 'det')], au={'tension': .5, 'rustle': 1, 'strain': .6})
CARD(C(t='day', n=20), 1.2)

# ================= DAY 20 — HOPE, THEN THE ALARM =================
V("Day twenty. The cold store holds at minus twelve. The scraping has stopped.", 'gins', GD, (1500, 620, 1.2, 1.35, 0, 0), au={'tension': .2, 'warm': .4}, day=20)
V("Lia digs up the first new potatoes from bed four. Small as eggs. Still warm from the soil.", 'gins', GD, (800, 760, 1.4, 1.55, 0, 0), [LI(760, 1000, 1.05, 'hold', 0, 'soft'), Y(1000, 1000, 1.05, 'stand', 1, 'soft')], au={'tension': .05, 'warm': 1})
V("We're going to walk out of here with something, she says. For one evening, you believe her.", 'gins', GN, (900, 760, 1.25, 1.4, 0, 0), [LI(760, 1000, 1.05, 'sit', 0, 'soft'), Y(1000, 1000, 1.05, 'sit', 1, 'soft'), MA(500, 1000, 1.1, 'sleep', 0, 'sleep')], au={'tension': .05, 'warm': 1, 'sad': .4}, gap=.8)
V("Four a.m. The heat pump alarm screams.", 'ginw', 'sred', (300, 700, 1.3, 1.5, 0, 0, 8), [MA(480, 1000, 1.1, 'scared', 1, 'fear')], au={'tension': 1, 'alarm': 1, 'hit': 1, 'hb': 1}, flash='red')
V("The thermostat isn't on five anymore. It's on twenty-four. Manual. Somebody turned it up.", 'card', card=C(t='tstat', a=5, b=24, mode='MANUAL', time='SET 03:12', note='NOBODY ADMITS IT'), au={'tension': 1, 'beep': 1, 'sting': 1})
V("The snow sacks are slumped and soaking. Water creeps across the floor from under the door.", 'ginw', 'sred', (1500, 860, 1.2, 1.4, 0, 0), au={'tension': 1, 'drip': 1, 'alarm': .5, 'hb': 1})
V("Lia looks at Matteo. Matteo looks at you. Nobody did it. Everybody says so.", 'ginw', 'sred', (960, 680, 1.2, 1.35, 0, 0), [LI(700, 1000, 1.05, 'stand', 0, 'fear'), MA(1000, 1000, 1.1, 'stand', 1, 'det'), Y(1300, 1000, 1.05, 'stand', 1, 'fear')], au={'tension': 1, 'hb': 1, 'alarm': .4})
V("You turn it back to five. But behind the glass there's a new sound. Not scraping. Knocking. Lots of hands.", 'gdoor', 'sred', (960, 600, 1.1, 1.3, 0, 0, 5), **D(fr=.35, melt=1, wall=1, tc='−6'), au={'tension': 1, 'knocks': 1, 'pound': .8, 'groan': .6, 'hb': 1}, flash='red')
V("That night, nobody sleeps. Every hour, one of you checks the dial, and the other two check each other.", 'gina', GN, (960, 720, 1.1, 1.25, 0, 0), [LI(500, 1000, 1.05, 'sit', 0, 'fear'), MA(820, 1000, 1.1, 'sit', 0, 'det'), Y(1160, 1000, 1.05, 'sit', 1, 'fear')], au={'tension': .8, 'clock': 1, 'knocks': .4, 'hb': .6})
V("Day twenty-two, the radio finally speaks. Rescue snowcat at the reservoir dam. Day thirty. Noon. Nine kilometers.", 'card', card=C(t='radio', a='SNOWCAT · RESERVOIR DAM', b='DAY THIRTY · NOON · 9 km'), voice='radio', au={'tension': .5, 'static': 1, 'beep': .6})
V("Eight more nights. And Kern's fingers have started again.", 'gdoor', GN, (500, 820, 2.0, 2.2, 0, 0), **D(fr=.35, kern=1, eye='shut', seal=1, melt=1, tc='−7'), au={'tension': 1, 'scrape': 1, 'hb': 1}, gap=.6)
CARD(C(t='day', n=30), 1.2)

# ================= DAY 30 — TOO WARM =================
V("Day thirty. Three in the morning. The alarm again. Twenty-four degrees. Manual. Again.", 'gina', 'sred', (300, 700, 1.25, 1.45, 0, 0, 6), [Y(600, 1000, 1.05, 'scared', 0, 'fear')], au={'tension': 1, 'alarm': 1, 'hit': 1, 'hb': 1}, day=30, flash='red')
V("The frost on the door is running like tears. And Kern is looking right at you.", 'gdoor', 'sred', (960, 680, 1.5, 1.8, 0, 0, 5), **D(fr=.3, melt=1, kern=1, eye='red', seal=1, tc='−4'), au={'tension': 1, 'sting': 1, 'groan': 1, 'hb': 1}, flash='red')
V("The seal tears. A grey hand comes through the gap, and the door starts to move.", 'gino', 'sred', (1450, 640, 1.3, 1.5, 0, 0, 10), [Y(1100, 1000, 1.05, 'scared', 1, 'fear')], fx=['hwhand'], hp=[1440, 640, 1.3, 180], au={'tension': 1, 'crash': 1, 'glass': .6, 'groan': 1, 'hb': 1}, flash='white')
V("There's only one choice left. Shut the heat off and lose the food. Or keep it warm and wake them all.", 'gino', 'sred', fc_=fc(LI(800, 1000, 1.1, 'stand', 0, 'fear'), 2.3, 2.6), au={'tension': 1, 'hb': 1, 'riser': .6})
V("Open the roof, Lia says. All of it.", 'gino', 'sred', fc_=fc(LI(800, 1000, 1.1, 'point', 0, 'det'), 2.5, 2.8), voice='lia', au={'tension': 1, 'hb': 1}, gap=.4)
V("Matteo kills the heat pump. You crank the roof vents. Every one. Forty windows to minus twenty-two.", 'ginc', NIGHT, (960, 600, 1.0, 1.15, 0, 0, 5), [MA(300, 1000, 1.1, 'push', 0, 'det'), Y(900, 1000, 1.05, 'lift', 0, 'det')], fx=['coldin'], au={'tension': 1, 'wind': 1, 'gendown': 1, 'metalcreak': 1, 'hb': 1})
V("The mountain pours in. Twenty-four degrees. Twelve. Zero.", 'card', card=C(t='therm', title='THE GREENHOUSE · 03:20', from_=10, temp=-12, note='EVERY PLANT IN HERE IS DYING'), au={'tension': 1, 'wind': 1, 'tick': 1})
V("But the door is open now. Kern steps out between the black tomato vines. Two more behind him.", 'ginc', NIGHT, (1300, 700, 1.15, 1.3, 0, 0, 4), [Z(1500, 1000, 1.15, 'shamble', 1, 0, mv=-120), Z(1700, 1000, 1.1, 'shamble', 1, 2, mv=-90), Z(1820, 1000, 1.05, 'shamble', 1, 1, mv=-60), Y(900, 1000, 1.05, 'scared', 0, 'fear')], fx=['coldin'], au={'tension': 1, 'groan': 1, 'stepsmany': .8, 'hb': 1})
V("You back into the potato beds. Your heel catches. You go down.", 'ginc', NIGHT, (900, 820, 1.5, 1.7, 0, 0, 8), [Y(900, 1000, 1.05, 'fallen', 0, 'fear'), Z(1260, 1000, 1.15, 'reach', 1, 0, mv=-90)], fx=['coldin'], au={'tension': 1, 'thud': 1, 'groan': 1, 'hb': 1}, flash='white')
V("Kern's hand closes on your red scarf.", 'ginc', NIGHT, (1000, 780, 2.0, 2.2, 0, 0, 6), [Y(900, 1000, 1.05, 'fallen', 0, 'fear'), Z(1060, 1000, 1.15, 'reach', 1, 0)], fx=['coldin'], au={'tension': 1, 'sting': 1, 'strain': 1, 'hb': 1}, flash='red')
V("And then it stops. White frost blooms across his knuckles. His arm locks. Minus eleven.", 'ginc', NIGHT, (1000, 760, 2.0, 2.15, 0, 0), [Y(900, 1000, 1.05, 'fallen', 0, 'fear'), Z(1060, 1000, 1.15, 'reach', 1, 0, fz=1)], fx=['coldin'], au={'silence': .7, 'tension': .9, 'hb': 1, 'drop_after': 1}, gap=.9)
V("You unwind the scarf from your own neck and leave it in his fist. Then you crawl away very slowly.", 'ginc', NIGHT, (960, 760, 1.4, 1.55, 0, 0), [Y(700, 1000, 1.05, 'crawl', 1, 'fear', mv=-60), Z(1060, 1000, 1.15, 'reach', 1, 0, fz=1), Z(1400, 1000, 1.1, 'shamble', 1, 2, fz=1)], fx=['coldin'], au={'tension': .8, 'scrape': .6, 'breath': 1, 'hb': .8})
V("Lia stands in the frozen dark with her arms around a shoebox. Inside are forty thousand seeds.", 'ginc', NIGHT, fc_=fc(LI(500, 1000, 1.1, 'hold', 0, 'sad'), 2.3, 2.5), au={'tension': .2, 'sad': 1, 'wind': .5})
V("A year of food, she says. Just not this year.", 'ginc', NIGHT, fc_=fc(LI(500, 1000, 1.1, 'hold', 0, 'soft'), 2.6, 2.8), voice='lia', au={'tension': .1, 'sad': 1}, gap=.7)
V("At dawn, you load a sled. Eighty kilos of frozen potatoes, the seed box, and Matteo's daughter's tomato seeds in his top pocket.", 'gtrails', DUSK, (700, 860, 1.15, 1.3, 0, 0), [MA(1000, 980, 1.05, 'pull', 0, 'det'), LI(300, 980, 1.0, 'walk', 0, 'soft'), Y(160, 980, 1.0, 'walk', 0, 'soft')], au={'tension': .2, 'stepssoft': 1, 'wind': .5})
V("Nine kilometers. At eleven fifty, you hear an engine on the dam. A real one.", 'gtrails', DAYL, (960, 700, 1.0, 1.15, 0, 0), [MA(1300, 980, 1.0, 'pull', 0, 'det'), LI(800, 980, 1.0, 'walk', 0, 'soft'), Y(600, 980, 1.0, 'walk', 0, 'soft')], fx=['snow'], au={'tension': .1, 'engine': .8, 'warm': .8})

# ================= HOOK =================
V("At the last bend, you look back at the dark greenhouse. Every pane is white with frost. Except three.", 'gtrail', DAYL, (1450, 720, 1.5, 2.1, 0, 0), [Y(1200, 980, 1.0, 'turn', 0, 'det')], au={'tension': .8, 'mystery': 1, 'wind': .6})
V("On the inside of the glass, someone has melted handprints. Warm hands. In a building at minus twenty.", 'ghands', NIGHT, (900, 560, 1.0, 1.2, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1}, flash='white')
V("Fourteen staff in the cold store. Fifteen names on the roster.", 'card', card=C(t='roster'), au={'tension': 1, 'paper': .6, 'mystery': 1, 'hb': .8})
V("And behind the handprints, the heat pump Matteo switched off is glowing green again.", 'ghands', NIGHT, (1400, 700, 1.6, 2.1, 0, 0), au={'tension': 1, 'motor': .6, 'mystery': 1, 'silence': .3, 'hb': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a snowed-in church.", 'card', card=C(t='title', a='NEXT · THE CHURCH'), au={'tension': .5, 'mystery': 1})
V("Who kept turning up the heat? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WHO TURNED', 'UP THE HEAT?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
