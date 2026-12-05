# S2E6 — "Zombie Outbreak: 30 Days Trapped In An Ice Cave"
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

# ---------- S2E6 helpers ----------
IX, IXB, IC, ICH, ICT = 'icx', 'icxb', 'icave', 'icaveh', 'icavet'
IW, IWT, IB, IR, IRR, IT = 'iwall', 'iwallt', 'iback', 'icrev', 'icrevr', 'itop'
B = 'iblue'
HL = ['hlamp']
def YH(x, y=1000, s=1.15, p='stand', f=0, e='fear', **k):
    return Y(x, y, s, p, f, e, hl=1, **k)
def trio(e='det', p='stand', y=1000, s=1.1):
    return [YH(560, y, s, p, 0, e), R(860, y, s, p, 0, e), F(1300, y, s, p, 1, e)]
def huddle(e='soft'):
    return [Y(640, 1010, 1.05, 'sit', 0, e), R(900, 1010, 1.05, 'sit', 0, e), F(1180, 1010, 1.05, 'sit', 1, e)]
def food(cal, L=4):
    return [['FOOD', cal, ' cal', 'bar', max(1, min(10, int(cal / 10000)))], wat(L)]
JON = (1110, 560)   # Jonas's face in the chamber
LOOK = dict(bx=1110, by=560, lr=420)

# ================= COLD OPEN — DAY 30 =================
V("Your headlamp hits the cave wall. And a face looks back at you. From inside the ice.", IC, B, (900, 640, 1.25, 1.5, 0, 0), [YH(560, 1000, 1.25, 'stand', 0, 'fear')], fx=HL, **LOOK, au={'tension': 1, 'hb': .8, 'sting': .8, 'wind': .3})
V("Thirty days trapped in an ice cave. And the walls are full of the infected.", IC, B, (960, 560, 1.0, 1.12, 0, 0), [YH(420, 1000, 1.15, 'stand', 0, 'fear')], fx=HL, bx=1300, by=600, lr=760, dk=.6, au={'tension': 1, 'mystery': .8, 'riser': .4})
V("Up here, they freeze solid below minus ten. The ice has kept them asleep.", IC, B, (1400, 600, 1.4, 1.6, 200, 0), [], fx=HL, lx=900, ly=500, bx=1500, by=600, lr=700, dk=.55, au={'tension': .9, 'pops': .6, 'hb': .6})
V("But the ice over this man's hand is two centimeters thin.", 'card', card=C(t='icecut', mm0=80, mm=20, note='YOU HAVE BEEN BREATHING ON IT FOR 30 DAYS'), au={'tension': 1, 'tick': 1, 'hb': .8})
V("Then, under your light, one finger moves.", IWT, B, (1360, 560, 1.6, 2.0, 0, 0), [], fx=['twitch'], tw0=1.4, au={'tension': 1, 'silence': .5, 'hb': 1, 'sting': 1}, flash='white')
V("Who are they? Why did they go into the ice? And why is one place in the wall empty?", IC, B, (790, 620, 2.0, 2.3, 0, 0), [], fx=HL, lx=600, ly=400, bx=790, by=640, lr=360, au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.6)
CARD(C(t='title', a='30 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. This morning, the outbreak reached the valley.", 'sext', 'sday', (960, 600, 1.05, 1.2, 0, 0), [], fx=['snow'], au={'tension': .5, 'wind': .6, 'crowdpanic': .3}, day=1)
V("Up here, the cold is the only thing that stops them. Below minus ten, they freeze where they stand.", 'card', card=C(t='therm', title='THE MOUNTAIN', from_=-2, temp=-14, note='THEY FREEZE BELOW −10 · THEY WAKE WHEN WARM'), au={'tension': .7, 'pops': 1})
V("You work the rental desk at the Silverpeak ski resort. You're not a mountaineer. But Ruth is.", 'sext', 'sday', (900, 700, 1.3, 1.45, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'det'), R(1000, 1000, 1.0, 'stand', 1, 'det')], fx=['snow'], au={'tension': .3, 'wind': .5})
V("Ruth, ski patrol, twenty years on this mountain. Her two kids are down in the valley.", 'sext', 'sday', fc_=fc(R(1000, 1000, 1.0, 'stand', 1, 'det'), 2.3, 2.5), fx=['snow'], au={'tension': .3, 'sad': .5})
V("And Finn, nineteen. He runs the chairlift and makes jokes when he's scared. Today he's making a lot of jokes.", 'sext', 'sday', fc_=fc(F(1200, 1000, 1.0, 'stand', 1, 'soft'), 2.3, 2.5), fx=['snow'], au={'tension': .2, 'warm': .5})
V("The radio says helicopters are still landing at the pass hut. Six hours across the Grauhorn glacier.", 'card', card=C(t='math', title='THE PLAN', lines=['PASS HUT: 9 km OVER THE GLACIER', 'ON FOOT, ROPED: ~6 HOURS', ['HELICOPTERS: STILL LANDING', '#c33a2f', 100]]), au={'tension': .5, 'pops': 1, 'static': .4})
V("At hour four, the blizzard hits. Minus twenty-five. Wind at ninety kilometers an hour. You can't see your own boots.", IX, 'sdusk', (960, 700, 1.1, 1.25, 0, 0, 4), [Y(420, 1000, .7, 'walk', 0, 'fear', mv=40), R(560, 1000, .7, 'walk', 0, 'det', mv=40), F(300, 1000, .7, 'walk', 0, 'fear', mv=40)], fx=['blizz', 'whiteout'], au={'tension': .9, 'wind': 1, 'storm': .8, 'hb': .5})
V("Ruth pulls you both along the rope, toward a dark arch in the ice. A cave. She's known it for twenty years.", IX, 'sdusk', (960, 760, 1.4, 1.6, 0, 0, 3), [R(860, 1000, .7, 'walk', 0, 'det', mv=60), Y(700, 1000, .7, 'walk', 0, 'fear', mv=60), F(560, 1000, .7, 'walk', 0, 'fear', mv=60)], fx=['blizz', 'whiteout'], au={'tension': .7, 'wind': 1, 'stepssoft': .7})
V("Inside, the wind just stops. Silence. Minus twelve. Cold, but survivable.", IC, B, (960, 600, 1.0, 1.05, 0, 0), trio('fear'), fx=['dark'], dk=.62, au={'tension': .6, 'silence': 1, 'wind': .1}, gap=.5)
V("You switch on your headlamp.", IC, B, fc_=fc(YH(560, 1000, 1.15, 'stand', 0, 'det'), 2.4, 2.5), fx=HL, bx=900, by=700, lr=260, au={'tension': .6, 'click': 1})
V("Blue ice in every direction. Smooth, glassy walls, like standing inside a frozen wave.", IC, B, (960, 560, 1.0, 1.1, 0, 0), trio('soft'), fx=HL, bx=400, by=350, lr=520, dk=.7, au={'tension': .3, 'mystery': .6, 'drips': .3})
V("Then the light lands on a face.", IC, B, (1110, 600, 2.2, 2.6, 0, 0), [], fx=HL, lx=700, ly=520, **LOOK, au={'tension': 1, 'silence': .6, 'sting': 1, 'hb': .8}, gap=.5)
V("A man in an orange climbing jacket, standing inside the wall, eight centimeters deep. Eyes open. Skin grey.", IW, B, (960, 520, 1.1, 1.3, 0, 0), [], au={'tension': .9, 'hb': .8, 'mystery': .8})
V("Next to him, another. And another. Five climbers, frozen into the ice, all facing into the cave.", IC, B, (960, 580, 1.0, 1.08, 0, 0), trio('fear'), fx=HL, bx=1400, by=600, lr=800, dk=.5, au={'tension': 1, 'hb': .9, 'riser': .6})
V("Ruth. Were they here last winter?", IC, B, fc_=fc(F(1300, 1000, 1.1, 'stand', 1, 'fear'), 2.4, 2.6), fx=HL, lx=600, ly=760, bx=1200, by=700, lr=600, dk=.5, voice='finn', au={'tension': .8, 'hb': .6})
V("No. Last winter, these walls were empty.", IC, B, fc_=fc(R(860, 1000, 1.1, 'stand', 0, 'fear'), 2.4, 2.6), fx=HL, lx=600, ly=760, bx=900, by=700, lr=600, dk=.5, voice='ruth', au={'tension': .9, 'mystery': 1}, gap=.5)
V("And in the middle of the wall, a sixth hollow in the ice. Person-shaped. Empty.", IC, B, (790, 620, 1.9, 2.2, 0, 0), [], fx=HL, lx=600, ly=400, bx=790, by=640, lr=360, au={'tension': 1, 'mystery': 1, 'hb': .7})
V("First problem: the cold.", 'card', card=C(t='prob', n=1, icon='therm', a='THE COLD', b='Outside kills you. Inside keeps them asleep.'), au={'tension': .7, 'hit': .8})
V("Outside, minus twenty-five would kill you in a few hours. In here, minus twelve keeps them frozen. And keeps you alive. Barely.", 'card', card=C(t='math', title='THE ICE CAVE', lines=['OUTSIDE: −25 °C · WIND 90 km/h', 'CAVE: −12 °C · NO WIND', ['THEY WAKE ABOVE −10 °C', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1, 'wind': .4})
V("Three bodies give off about three hundred watts. You sleep pressed together on the climbers' foam mats.", IC, B, (900, 820, 1.3, 1.45, 0, 0), [Y(640, 1010, 1.05, 'sleep', 0, 'soft'), R(900, 1010, 1.05, 'sleep', 0, 'soft'), F(1160, 1010, 1.05, 'sleep', 0, 'soft')], fx=['dark'], dk=.6, au={'tension': .3, 'wind': .3, 'warm': .3})
V("Second problem: food and water. The climbers left a blue barrel.", 'card', card=C(t='prob', n=2, icon='bar', a='FOOD + WATER', b='One barrel. Eight gas canisters.'), au={'tension': .7, 'hit': .8})
V("Freeze-dried meals, nuts, chocolate. Ninety-six thousand calories. Eleven hundred each a day: twenty-nine days.", 'card', card=SUP(1, food(96000, 6), 'THE CLIMBERS\' BARREL'), au={'tension': .5, 'pops': 1})
V("Everything here is ice, and ice costs fuel. One canister melts about fourteen liters. You have eight.", 'card', card=C(t='math', title='WATER', lines=['8 CANISTERS × ~14 L = 112 L', '3 PEOPLE × 1.5 L A DAY', ['= ABOUT 25 DAYS', '#c33a2f', 100]]), au={'tension': .6, 'pops': 1})
V("Third problem: them.", 'card', card=C(t='prob', n=3, icon='skull', a='THEM', b='Five frozen climbers in the walls.'), au={'tension': .8, 'hit': .8})
V("The ice keeps them below minus ten. But every bit of heat you make eats into that ice.", 'card', card=C(t='icecut', mm=80, title='THE ICE OVER HIS HAND', note='EVERY MILLIMETER THAT MELTS BRINGS THE WARMTH CLOSER'), au={'tension': .9, 'hb': .6, 'tick': .5})
V("Rule one. The stove stays by the entrance. Twenty minutes a day. Never near the wall.", 'card', card=C(t='rule', n=1, icon='flame', a='STOVE BY THE ENTRANCE', b='Twenty minutes a day. Never near the wall.'), au={'tension': .6, 'hit': .8})
V("Rule two. Nobody touches the wall. Not a glove. Not a breath.", 'card', card=C(t='rule', n=2, icon='hand', a='NOBODY TOUCHES THE WALL', b='Not a glove. Not a breath.'), au={'tension': .6, 'hit': .8})
V("Rule three. Sleep in the middle. Never against the ice.", 'card', card=C(t='rule', n=3, icon='mat', a='SLEEP IN THE MIDDLE', b='Never against the ice.'), au={'tension': .6, 'hit': .8})
V("That night, you lie awake staring at the empty hollow in the wall. It's exactly your height.", IC, B, (790, 640, 1.7, 1.9, 0, 0), [], fx=HL, lx=600, ly=900, bx=790, by=640, lr=340, dk=.85, au={'tension': .8, 'mystery': 1, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=3), 1.3)

# ================= DAY 3 =================
V("Day three. The blizzard hasn't stopped. Finn gives the climbers names.", IC, B, (900, 760, 1.2, 1.35, 0, 0), huddle('soft'), fx=['stove'], au={'tension': .1, 'warm': .9, 'wind': .3}, day=3)
V("That one's Gary. Gary's had a long week.", IC, B, fc_=fc(F(1180, 1010, 1.05, 'sit', 1, 'soft'), 2.5, 2.7), fx=['stove'], voice='finn', au={'tension': .1, 'warm': .9})
V("Ruth laughs for the first time since the valley. Then she stops, and looks at the barrel.", IC, B, fc_=fc(R(900, 1010, 1.05, 'sit', 0, 'soft'), 2.4, 2.6), fx=['stove'], au={'tension': .2, 'warm': .6, 'mystery': .4})
V("At the bottom of it, under the food, there's a notebook. Frozen solid inside a block of ice.", IC, B, (1795, 930, 2.6, 2.9, 0, 0), [], fx=['stove'], au={'tension': .5, 'mystery': 1})
V("Thawing it means the stove. Half a canister. Ruth says not yet.", IC, B, fc_=fc(R(900, 1010, 1.05, 'sit', 0, 'det'), 2.4, 2.6), fx=['stove'], au={'tension': .5, 'mystery': .8, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=6), 1.3)

# ================= DAY 6 =================
V("Day six. You wake up to a sound. Drip. Drip.", IC, B, (700, 820, 1.6, 1.8, 0, 0), [Y(640, 1010, 1.05, 'sleep', 0, 'fear')], fx=['dark', 'drips'], dk=.7, nd=3, au={'tension': .7, 'drip': 1, 'silence': .4}, day=6)
V("The wall in front of the first climber is shiny. Wet.", IC, B, (1110, 600, 2.0, 2.3, 0, 0), [], fx=HL + ['drips'], lx=700, ly=500, **LOOK, nd=4, au={'tension': .9, 'drip': .8, 'hb': .7})
V("Ruth marks the wet line on her ski pass. The next night, she marks it again.", IC, B, (1110, 640, 1.7, 1.9, 0, 0), [R(900, 1000, 1.15, 'point', 0, 'det')], fx=HL, lx=700, ly=500, **LOOK, au={'tension': .6, 'scrape': .3})
V("Three hundred watts of bodies, and a stove, in a space this small. About two millimeters of ice a day.", 'card', card=C(t='icecut', mm0=80, mm=70, title='DAY 6 · THE ICE OVER HIS HAND', note='−2 mm A DAY'), au={'tension': .9, 'tick': 1, 'hb': .6})
V("Seven centimeters left. Thirty-five days. The storm had better end soon.", IC, B, fc_=fc(R(900, 1000, 1.15, 'stand', 0, 'det'), 2.4, 2.6), fx=HL, lx=600, ly=500, bx=1100, by=600, lr=600, dk=.6, au={'tension': .8, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=9), 1.3)

# ================= DAY 9 — PLAN ONE =================
V("Day nine. The wind drops. Blue sky through the entrance.", IX, 'sday', (960, 640, 1.0, 1.1, 0, 0), [], au={'tension': .2, 'warm': .8, 'birds': .2}, day=9)
V("Plan one: walk to the pass hut while the weather holds. Finn carries two days of food and two gas canisters.", IX, 'sday', (960, 800, 1.3, 1.45, 0, 0), [F(900, 1000, .7, 'walk', 0, 'soft', mv=40), R(1080, 1000, .7, 'stand', 1, 'det'), Y(780, 1000, .7, 'stand', 0, 'soft')], au={'tension': .4, 'wind': .4, 'stepssoft': .5})
V("You're tying into the rope when the glacier groans. Deep. Like a ship.", IX, 'sday', (960, 400, 1.6, 1.8, 0, 0), [], au={'tension': 1, 'rumble': 1, 'creak': .8, 'hb': .8})
V("Above the entrance, a tower of ice the size of a house leans out. And falls.", IX, 'sday', (960, 600, 1.1, 1.0, 0, 60, 10), [F(900, 1000, .7, 'run', 1, 'fear', mv=-80)], fx=['chunks'], cx0=700, cw=500, cy0=300, au={'tension': 1, 'crash': 1, 'thunder': 1, 'hb': 1}, flash='white')
V("Ruth yanks the rope. Finn flies backward into the cave. His pack doesn't.", IC, B, (700, 760, 1.2, 1.35, 0, 0, 8), [F(500, 1000, 1.1, 'scared', 0, 'fear', mv=-100), R(860, 1000, 1.1, 'pull', 1, 'fear')], fx=['dark', 'chunks'], dk=.5, cx0=200, cw=600, cy0=200, au={'tension': 1, 'hit': 1, 'crash': .7})
V("When the dust settles, the entrance is gone. Tons of ice. Your ice axe wouldn't get through in a month.", IXB, 'sday', (960, 760, 1.2, 1.35, 0, 0), [], au={'tension': .8, 'silence': .6, 'drop_after': 1}, gap=.5)
V("Plan one is gone. So are twelve thousand calories, the shovel, and two canisters.", 'card', card=SUP(9, food(57600, 3), 'LOST: FINN\'S PACK · 12,000 CAL · 2 CANISTERS'), au={'tension': .8, 'pops': 1, 'sad': .5})
V("You cut to nine hundred calories each a day.", 'card', card=C(t='math', title='NEW RATIONS', lines=['57,600 CAL ÷ 2,700 A DAY', ['= 21 DAYS · TO DAY 30', '#c33a2f', 100], 'YOU BURN ~2,800 EACH']), au={'tension': .6, 'pops': 1})
V("There's only one other way out. At the back of the cave, a meltwater tunnel. Sixty meters.", IB, B, (960, 600, 1.0, 1.2, 0, 0), [], au={'tension': .7, 'mystery': .8, 'drip': .5})
V("It ends in a crevasse, open to the sky. Twenty-five meters of sheer ice.", IR, 'sday', (960, 540, 1.0, 1.12, 0, -60), [], au={'tension': .7, 'wind': .4})
V("You have one rope. Fifty meters. Ruth can climb it. If she had ice screws.", IR, 'sday', fc_=fc(R(960, 1040, .9, 'lookup', 0, 'det'), 2.0, 2.2), au={'tension': .7, 'hb': .4})
V("The climbers had a full rack of ice screws.", IC, B, fc_=fc(F(1300, 1000, 1.1, 'stand', 1, 'det'), 2.4, 2.6), fx=HL, lx=600, ly=700, bx=1200, by=700, lr=600, dk=.5, au={'tension': .6})
V("On their harnesses. Inside the wall.", IC, B, (1110, 700, 2.4, 2.8, 0, 0), [], fx=HL, lx=700, ly=500, bx=1110, by=700, lr=300, au={'tension': 1, 'hb': 1, 'sting': .8, 'drop_after': 1}, gap=.8)
CARD(C(t='day', n=14), 1.3)

# ================= DAY 14 — THE TWIST =================
V("Day fourteen. Before she digs anyone out, Ruth wants to know who they were.", IC, B, fc_=fc(R(900, 1000, 1.15, 'stand', 0, 'det'), 2.4, 2.6), fx=HL, lx=600, ly=500, bx=1100, by=600, lr=600, dk=.6, au={'tension': .5, 'mystery': .6}, day=14)
V("Half a canister later, the notebook comes free. Wet pages. Blue ink.", IC, B, (1520, 860, 2.0, 2.2, 0, 0), [R(1380, 1010, 1.05, 'sit', 0, 'det')], fx=['stove'], au={'tension': .5, 'paper': 1, 'drip': .4})
V("Team Silber. Six climbers. The first page is a packing list. The last pages are not.", 'card', card=C(t='log', title='TEAM SILBER · GRAUHORN', lines=['6 climbers: Marta, Jonas, Lena,', 'Paul, Ida, and S.', 'Ropes 2 · Ice screws 30 · Food 30 days'], lh=110), au={'tension': .5, 'paper': .8, 'mystery': .8})
V("Day two. Jonas bitten at the lift station. Then Lena. Day four. Five of us now. Fever. We know what comes next.", 'card', card=C(t='log', lines=['Day 2 — Jonas bitten at the lift.', 'Then Lena.', 'Day 4 — Five of us now. Fever.', ['We know what comes next.']], lh=120), au={'tension': .9, 'paper': .6, 'hb': .7})
V("Day five. We won't walk down to our families like this.", 'card', card=C(t='log', lines=['Day 5 — We won\'t walk down', 'to our families like this.'], lh=130, fs=58), au={'tension': .7, 'sad': 1})
V("Day six. Marta's plan. The glacier keeps what it takes. We pour meltwater over each other, layer by layer, against the cold wall.", 'card', card=C(t='log', lines=['Day 6 — Marta\'s plan.', 'The glacier keeps what it takes.', 'We pour meltwater over each other,', 'layer by layer, against the cold wall.'], lh=120), au={'tension': .9, 'sad': .8, 'riser': .5})
V("They didn't get trapped in the ice. They put themselves there. So they'd never wake up.", IC, B, (960, 580, 1.0, 1.1, 0, 0), [], fx=HL, lx=300, ly=700, bx=1100, by=600, lr=900, dk=.45, au={'tension': .6, 'sad': 1, 'hit': .4})
V("The last entry is in different handwriting.", 'card', card=C(t='log', lines=['Day 7 — Five done.', 'I am the last. I can\'t pour it', 'over myself. I\'m not sick.', 'I never was.', ['If you read this: keep it cold.'], ['Don\'t wake them.']], sign='— S.', lh=110), au={'tension': 1, 'paper': .6, 'mystery': 1, 'hb': .7})
V("The empty hollow. Whoever S is, she stood there. And then she walked out.", IC, B, (790, 620, 1.9, 2.2, 0, 0), [], fx=HL, lx=600, ly=400, bx=790, by=640, lr=360, au={'tension': .9, 'mystery': 1, 'hb': .6})
V("They did this so nobody else would get hurt.", IC, B, fc_=fc(R(900, 1000, 1.15, 'stand', 0, 'sad'), 2.4, 2.6), fx=HL, lx=600, ly=500, bx=1100, by=600, lr=600, dk=.6, voice='ruth', au={'tension': .3, 'sad': 1})
V("Ruth touches the pocket where she keeps the photo of her kids. She doesn't say anything else.", IC, B, (900, 760, 2.2, 2.4, 0, 0), [R(900, 1000, 1.15, 'hold', 0, 'sad')], fx=HL, lx=600, ly=500, bx=900, by=700, lr=500, dk=.6, au={'tension': .2, 'sad': 1}, gap=.6)
V("Finn stops calling him Gary. His name was Jonas.", IC, B, fc_=fc(F(1300, 1000, 1.1, 'stand', 1, 'sad'), 2.4, 2.6), fx=HL, lx=600, ly=700, bx=1200, by=700, lr=600, dk=.5, au={'tension': .3, 'sad': 1}, gap=.6)
V("Now every warm breath undoes what they did. And the ice is still melting toward them.", 'card', card=C(t='icecut', mm0=70, mm=55, title='DAY 14 · THE ICE OVER JONAS\'S HAND', note='THE NOTEBOOK COST 15 mm'), au={'tension': 1, 'tick': 1, 'hb': .8})
V("New plan. The stove goes off for good. Water comes from ice in bottles, inside your jackets.", 'card', card=C(t='rule', n=4, icon='drop', a='NO MORE STOVE', b='Melt ice with body heat. 1 L costs ~100 cal.'), au={'tension': .7, 'hit': .8})
V("And Ruth will chip out Jonas's ice screws. Cold steel. Cold hands. No breath on the ice.", IC, B, fc_=fc(R(900, 1000, 1.15, 'stand', 0, 'det'), 2.4, 2.6), fx=HL, lx=600, ly=500, bx=1100, by=600, lr=600, dk=.6, au={'tension': .7, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=18), 1.3)

# ================= DAY 18 =================
V("Day eighteen. Ruth chips with the pick of her ice axe. Tap. Tap. A scarf over her mouth. Ten minutes on, ten off.", ICH, B, (1110, 700, 1.4, 1.55, 0, 0), [R(900, 1000, 1.15, 'push', 0, 'det')], fx=HL + ['chunks'], lx=700, ly=500, bx=1110, by=640, lr=480, dk=.6, cx0=1020, cw=120, cy0=600, au={'tension': .6, 'hammer': .6, 'scrape': .4}, day=18)
V("Body heat melts your water. Every liter costs a hundred calories you don't have.", 'card', card=SUP(18, food(33300, 3), 'WATER: ICE IN BOTTLES, INSIDE YOUR JACKET'), au={'tension': .7, 'pops': 1})
V("At night, Ruth talks about her daughter. Mila's seven. She thinks her mom can fix anything.", IC, B, (900, 780, 1.4, 1.55, 0, 0), huddle('sad'), fx=['dark'], dk=.55, au={'tension': .1, 'sad': .8, 'warm': .5})
V("I'm going to fix this one too, Mila.", IC, B, fc_=fc(R(900, 1010, 1.05, 'sit', 0, 'soft'), 2.5, 2.7), fx=['dark'], dk=.4, voice='ruth', au={'tension': .1, 'warm': .8, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=22), 1.3)

# ================= DAY 22 — HOPE =================
V("Day twenty-two. A sound from the crevasse. A thudding, far above.", IB, B, (960, 400, 1.2, 1.5, 0, 0), [], au={'tension': .6, 'helicopterfar': 1, 'hb': .5}, day=22)
V("A helicopter.", IR, 'sday', (960, 300, 1.2, 1.4, 0, -100), [Y(820, 1040, .9, 'lookup', 0, 'soft'), F(1100, 1040, .9, 'lookup', 1, 'soft')], au={'tension': .5, 'helicopterfar': 1, 'riser': .5})
V("You scream. Finn waves the headlamp. Ruth blows her whistle until she can't breathe.", IR, 'sday', (960, 700, 1.3, 1.45, 0, 0, 4), [Y(820, 1040, .9, 'lookup', 0, 'fear'), F(1100, 1040, .9, 'point', 1, 'fear'), R(960, 1040, .9, 'lookup', 0, 'fear')], au={'tension': .8, 'helicopterfar': .8, 'scream': .4, 'hb': .7})
V("The sound fades. From up there, a crevasse is just a dark line in the snow.", IR, 'sday', (960, 200, 1.4, 1.2, 0, 0), [], au={'tension': .4, 'silence': .8, 'sad': .8, 'drop_after': 1}, gap=.8)
CARD(C(t='day', n=25), 1.3)

# ================= DAY 25 =================
V("Day twenty-five. Ruth reaches Jonas's harness. Five ice screws hang on his hip.", ICH, B, (1110, 700, 2.0, 2.3, 0, 0), [], fx=HL, lx=700, ly=500, bx=1110, by=640, lr=420, au={'tension': .7, 'hb': .6}, day=25)
V("She works the first one free through the hole. Then the second. The third. The fourth.", ICH, B, (1050, 700, 1.6, 1.8, 0, 0), [R(900, 1000, 1.15, 'pull', 0, 'det')], fx=HL, lx=700, ly=500, bx=1110, by=640, lr=480, dk=.6, au={'tension': .8, 'metaldrag': .6, 'hb': .7})
V("The fifth is under his hand. And the ice over his hand is two centimeters thin.", 'card', card=C(t='icecut', mm0=55, mm=20, title='DAY 25 · THE ICE OVER JONAS\'S HAND', note='THE FIFTH SCREW IS UNDER IT'), au={'tension': 1, 'tick': 1, 'hb': 1})
V("Four is enough. I'll make four work.", ICH, B, fc_=fc(R(900, 1000, 1.15, 'stand', 0, 'det'), 2.4, 2.6), fx=HL, lx=600, ly=500, bx=1100, by=600, lr=600, dk=.6, voice='ruth', au={'tension': .6}, gap=.5)
V("But something else is wrong. Since the entrance closed, no cold air comes in. The cave is warming.", 'card', card=C(t='therm', title='THE CAVE · DAY 9 → DAY 25', from_=-12, temp=-10.6, note='+0.1 °C A DAY · NO DRAFT SINCE THE ICEFALL'), au={'tension': 1, 'tick': 1, 'hb': .8, 'riser': .6})
V("That night you hear it for the first time. A creak, deep inside the wall. Like someone shifting in their sleep.", IC, B, (960, 600, 1.1, 1.25, 0, 0), [], fx=['dark'], dk=.85, au={'tension': 1, 'creak': 1, 'silence': .4, 'hb': .8, 'drop_after': 1}, gap=.8)
CARD(C(t='day', n=30), 1.3)

# ================= DAY 30 — THE CLIMAX =================
V("Day thirty. Minus ten point two. The last chocolate bar, split three ways.", 'card', card=C(t='therm', title='THE CAVE · DAY 30', from_=-10.6, temp=-10.2, note='0.2 °C FROM AWAKE'), au={'tension': 1, 'tick': 1, 'hb': .8}, day=30)
V("Your headlamp hits the wall. Jonas looks back at you.", IC, B, (900, 640, 1.25, 1.5, 0, 0), [YH(560, 1000, 1.25, 'stand', 0, 'fear')], fx=HL, **LOOK, au={'tension': 1, 'hb': .9})
V("Under your light, one finger moves.", IWT, B, (1360, 560, 1.7, 2.1, 0, 0), [], fx=['twitch'], tw0=1.0, au={'tension': 1, 'hb': 1, 'sting': 1}, flash='white')
V("Go. Now. Into the tunnel.", ICT, 'sred', fc_=fc(R(900, 1000, 1.15, 'point', 1, 'fear'), 2.3, 2.5), fx=HL, lx=600, ly=500, bx=1100, by=600, lr=600, dk=.5, voice='ruth', au={'tension': 1, 'hb': 1})
V("Sixty meters of tunnel on your hands and knees. Behind you, a crack like a gunshot.", IB, B, (960, 700, 1.1, 1.3, 0, 0, 5), [Y(760, 1040, 1.0, 'crouchwalk', 1, 'fear', mv=-60), F(1160, 1040, 1.0, 'crouchwalk', 1, 'fear', mv=-60)], au={'tension': 1, 'crash': .8, 'hb': 1, 'run': .5}, flash='white')
V("Ruth goes up first. One screw at five meters. One at ten. Fifteen. Twenty.", IRR, 'sday', (960, 540, 1.0, 1.0, 0, -180), [R(960, 360, .7, 'lookup', 0, 'det', mv=-40)], au={'tension': .9, 'metaldrag': .8, 'strain': .8, 'hb': .7})
V("The last five meters, she climbs on her axe and her fingertips. Then she's over the lip, and the rope goes tight.", IRR, 'sday', (960, 200, 1.4, 1.5, 0, -40), [], au={'tension': 1, 'strain': 1, 'rope': 1, 'hb': .9})
V("Finn goes next. You're last on the rope. Below you, ice cracks again. And again.", IRR, 'sday', (960, 800, 1.3, 1.4, 0, 0), [Y(960, 1040, .9, 'lookup', 0, 'fear')], au={'tension': 1, 'crash': .7, 'hb': 1, 'rope': .6})
V("In the cave behind you, a grey hand breaks free of the wall.", ICT, 'sred', (1150, 640, 1.6, 1.9, 0, 0, 3), [], fx=['breakout'], b0=.5, au={'tension': 1, 'glass': 1, 'groan': 1, 'hb': 1, 'sting': 1}, flash='red')
V("You climb. Hands numb. Ten meters. Fifteen. Something scrapes into the tunnel below.", IRR, 'sday', (960, 600, 1.3, 1.4, 0, -100, 3), [Y(960, 760, .8, 'lookup', 0, 'fear', mv=0)], au={'tension': 1, 'strain': 1, 'scrape': .8, 'groan': .7, 'hb': 1})
V("Jonas staggers out into the crevasse. Into the draft from the sky. Minus twenty-four.", IR, 'sday', (960, 900, 1.3, 1.5, 0, 0), [Z(960, 1050, 1.0, 'shamble', 0, v=0, fz=1)], au={'tension': 1, 'groan': .8, 'wind': .8, 'hb': 1})
V("He slows. He reaches up toward your boots. And he stops. Frozen again, one hand raised.", IR, 'sday', (960, 820, 1.6, 1.8, 0, 0), [Z(960, 1050, 1.0, 'lift', 0, v=0, fz=1)], au={'tension': .8, 'wind': .8, 'silence': .7, 'drop_after': 1}, gap=.7)
V("Ruth hauls you over the lip. Dawn. Minus twenty-four. The whole glacier is pink and silent.", IT, 'sdusk', (960, 700, 1.0, 1.1, 0, 0), [Y(700, 900, .8, 'sit', 0, 'soft'), R(860, 900, .8, 'stand', 1, 'soft'), F(1020, 900, .8, 'sit', 1, 'soft')], au={'tension': .2, 'wind': .5, 'warm': 1})
V("Thirty days. You're out. Down there, five people are still keeping their promise.", IT, 'sdusk', (900, 860, 1.5, 1.6, 0, 0), [Y(700, 900, .8, 'sit', 0, 'sad'), R(860, 900, .8, 'stand', 1, 'sad'), F(1020, 900, .8, 'sit', 1, 'sad')], au={'tension': .1, 'sad': 1, 'warm': .6}, gap=.6)

# ================= THE LAST PAGE =================
V("Inside Finn's jacket, body heat has peeled the notebook's last page free.", IT, 'sdusk', fc_=fc(F(1020, 900, .8, 'sit', 1, 'det'), 2.6, 2.8), au={'tension': .7, 'paper': 1, 'mystery': .8})
V("It's in S's handwriting. A list.", 'card', card=C(t='log', title='NEXT', lines=['Ruth', 'Finn', ['The one in the red scarf.']], sign='— S.', lh=150, fs=64, step=.25), au={'tension': 1, 'paper': .6, 'riser': .9, 'hb': .8})
V("She wrote it before you ever walked into this cave. How did she know you'd come? And next, for what?", IT, 'sred', fc_=fc(Y(700, 900, .8, 'stand', 0, 'fear'), 2.5, 2.8), au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a mountain hut.", 'card', card=C(t='title', a='NEXT · THE MOUNTAIN HUT'), au={'tension': .5, 'mystery': 1})
V("Would you have dug into the wall for the screws? And who do you think S is? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WHO IS', 'S?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
