# S2E3 — "Zombie Outbreak: 30 Days Trapped At A Frozen Radio Station"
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
wat = lambda L: ['WATER', L, ' L', 'bottle', min(10, max(1, int(L / 2)))]
SUP = lambda day, rows, note=None, instant=0: C(t='sup', day=day, rows=rows, note=note, instant=instant)
R = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('ruth', x, y, s, p, f, e, **k)
F = lambda x, y=1000, s=1.0, p='stand', f=0, e='soft', **k: A('finn', x, y, s, p, f, e, **k)
FZ = lambda x, y=1000, s=1.0, v=0, p='still', **k: Z(x, y, s, p, 1, v=v, fz=1, **k)
def fcz(a, z=2.6, z1=None):
    return dict(cam=(a['x'], a['y'] - 190 * a['s'], z, z1 or z * 1.08, 0, 0, 0), actors=[a])
SX, SW, SL, SK = 'sext', 'swin', 'slobby', 'skit'
D, N, FR, RD = 'sday', 'snight', 'sfire', 'sred'
FROZEN = [FZ(1250, 880, .65, 9), FZ(1600, 880, .7, 7), FZ(1400, 890, .7, 8), FZ(1060, 900, .75, 6), FZ(980, 1010, 1.0, 0), FZ(1150, 960, .9, 1),
          FZ(1320, 1020, 1.05, 2), FZ(1500, 950, .85, 3), FZ(1680, 1010, 1.0, 4), FZ(1820, 970, .9, 5)]
FROZEN_D = FROZEN
FAR = [Z(1300 + i * 90, 835 + (i % 2) * 14, .38, 'shamble', 1, v=i, mv=-20) for i in range(8)]
SIX = lambda x0, mv: [Z(x0 + i * 90, 1000 + (i % 2) * 20, 1.0, 'shamble', 1, v=i, mv=mv) for i in range(6)]
SNOW = ['snow']; BLIZ = ['blizz']
CB, CO, CR, CS, CT, CC, CK = 'ccab', 'cout', 'croof', 'cstn', 'ctop', 'cctrl', 'cout'
CAB = (1130, 560)
def inside(z0=1.0, z1=1.08, x=960, y=600, sh=0, dy=0):  # camera inside the cabin
    return (x, y, z0, z1, 0, dy, sh)
YR = lambda: [Y(560, 1000, 1.25, 'stand', 0, 'fear'), R(960, 1000, 1.25, 'stand', 0, 'det'), F(1360, 1000, 1.25, 'stand', 1, 'soft')]
def huddle(e='soft', pose='sleep'):
    return [Y(640, 1010, 1.2, pose, 0, e), R(960, 1010, 1.2, pose, 0, e), F(1280, 1010, 1.2, pose, 0, e)]
def foodrows(L, cal):
    return [['FOOD', cal, ' cal', 'can', max(1, min(10, int(cal / 13500)))], wat(L)]


RXC, RX, RX0, RXW, RT, RTW, RM, RS, RS1, RS2, RH, RD = 'rextc', 'rext', 'rext0', 'rextw', 'rtower', 'rtowerw', 'rroom', 'rshed', 'rshed1', 'rshed2', 'rhut', 'rduct'
CROWD_T = [FZ(300, 1010, 1.0, 1), FZ(560, 1030, 1.1, 2), FZ(1500, 1010, 1.0, 3), FZ(1750, 1030, 1.1, 4), FZ(120, 1040, 1.2, 5)]
YRF = lambda: [Y(560, 1000, 1.25, 'stand', 0, 'fear'), R(960, 1000, 1.25, 'stand', 0, 'det'), F(1360, 1000, 1.25, 'stand', 1, 'soft')]
def bunk(e='soft', pose='sleep'):
    return [Y(300, 1010, 1.15, pose, 0, e), F(560, 1010, 1.15, pose, 0, e)]

# ================= COLD OPEN — DAY 90, 02:41 =================
V("Your boots are sinking into someone else's footprints. And they lead up the mountain.", RX, 'snight', (900, 860, 2.2, 2.6, 0, 0, 2), [Y(700, 1000, 1.15, 'stand', 0, 'fear')], fx=['redblink', 'snow'], au={'tension': .9, 'wind': .9, 'steps': .5, 'mystery': .5})
V("Six hundred and twelve steps, all the way to the tower and its red light. And not one set comes back down.", RX, 'snight', (1100, 700, 1.3, 1.9, 300, -380, 1), [], fx=['redblink', 'snow'], au={'tension': 1, 'wind': .9, 'mystery': .8, 'riser': .5})
V("Thirty days. One frozen radio station. And one rule, written in red on the door: don't go up.", RM, 'snight', (670, 390, 2.2, 2.6, 0, 0), [], au={'tension': 1, 'hb': .6, 'hit': .6, 'mystery': .6})
V("Around the foot of that tower, two hundred and eleven infected stand frozen, exactly where the first night caught them.", RT, 'snight', (960, 780, 1.3, 1.7, 0, 0), CROWD_T, fx=['redblink', 'snow'], au={'tension': 1, 'wind': .8, 'groan': .5, 'hb': .8})
V("You climb anyway. Then, a hundred meters from the top, the red light stops blinking.", RT, 'snight', (960, 300, 1.8, 2.2, 0, 0, 2), [], fx=['steady', 'snow'], au={'tension': 1, 'hb': 1, 'silence': .4, 'riser': .6}, gap=.4)
V("A window in the hut turns orange. Orange means heat. And heat wakes them.", RTW, 'sred', (960, 740, 1.7, 2.0, 0, 0, 2), CROWD_T[:3], fx=['steady', 'snow'], au={'tension': 1, 'hb': 1, 'groan': .8, 'riser': .8}, flash='red', gap=.5)
V("Who is up there? And how did you end up trapped in this place?", RX, 'sred', fc_=fc(Y(900, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), fx=['redblink', 'snow'], au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.7, flash='red')
CARD(C(t='title', a='30 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 60 — THE STATION =================
V("Day sixty. Minus twenty-one. You, Ruth from ski patrol, and Finn, a nineteen-year-old lift operator, climb the last meters of a buried service road.", RX0, 'sdusk', (700, 760, 1.2, 1.4, 0, 0), [Y(960, 1000, 1.0, 'crouchwalk', 0, 'fear', mv=-60), R(1100, 1000, 1.0, 'crouchwalk', 0, 'det', mv=-60), F(1240, 1000, 1.0, 'crouchwalk', 1, 'soft', mv=-60)], fx=['snow'], au={'tension': .5, 'wind': .8, 'stepssoft': .6}, day=60)
V("Silverpeak Summit Relay. A concrete box at 2,650 meters, a hundred and fifty meters below the tower. The only working radio on the mountain.", RX0, 'sdusk', (560, 700, 1.3, 1.5, 0, 0), [], fx=['snow', 'redblink'], au={'tension': .5, 'wind': .8, 'mystery': .4})
V("Inside, a desk, a dead stove, and a logbook, written in red marker by the last technician. His name was Hal.", RM, 'snight', (960, 640, 1.1, 1.25, 0, 0), YRF(), au={'tension': .6, 'hum': .4, 'wind': .5})
V("Day seven. The tower is on. I can't turn it off. Day nine. Don't go up. And after that, nothing.", 'card', card=C(t='bnote', lines=['DAY 7: THE TOWER IS ON.', 'I CAN\'T TURN IT OFF.', 'DAY 9: DON\'T GO UP.', '— no more entries —'], type=1, red=1), voice='radio', au={'tension': 1, 'mystery': 1, 'riser': .6})
V("Rule one. Nobody goes up. Not past the last pole. Not for any reason.", 'card', card=C(t='rule', n=1, icon='skull', a='DON\'T GO UP', b='Hal wrote it. Nobody asks why.'), au={'tension': .7, 'hit': .8})
V("First problem: food.", 'card', card=C(t='prob', n=1, icon='can', a='FOOD', b='252,000 calories. No more coming.'), au={'tension': .7, 'hit': .8})
V("The pantry holds two hundred fifty-two thousand calories. Thirty days, three people, twenty-eight hundred each a day. But in this cold you burn thirty-eight hundred. The gap comes out of you.", 'card', card=C(t='math', title='THE RATIONS', lines=['252,000 ÷ 30 = 8,400 A DAY', ['2,800 EACH · BURN 3,800', '#c33a2f', 100], 'GAP: 30,000 CAL ≈ 4 KG EACH']), au={'tension': .8, 'pops': 1})
V("Second problem: power. One diesel generator in the shed. A hundred and fifty liters.", 'card', card=C(t='prob', n=2, icon='flame', a='POWER', b='150 liters of diesel. Nothing else.'), au={'tension': .7, 'hit': .8})
V("It burns one and a half liters an hour. Two hours a day: one for the radio, one to melt snow on the hot exhaust. Three liters a day. Ninety for the month.", 'card', card=C(t='math', title='THE GENERATOR', lines=['150 L IN THE TANK', '1.5 L/H × 2 H = 3 L A DAY', ['30 DAYS = 90 L', '#c33a2f', 100], '60 L SPARE · 6 L OF WATER A DAY']), au={'tension': .7, 'pops': 1, 'engine': .3})
V("Rule two. The generator runs two hours a day. Noon to two. Not a minute more.", 'card', card=C(t='rule', n=2, icon='flame', a='NOON TO TWO', b='Radio on. Snow melts. Then silence.'), au={'tension': .6, 'hit': .8})
V("Rule three. At night, a chain across the door and a bell on the chain. One of you always sleeps beside it.", 'card', card=C(t='rule', n=3, icon='bed', a='THE CHAIN AND THE BELL', b='Ruth takes the spot by the door.'), au={'tension': .6, 'hit': .8})
CARD(C(t='day', n=62), 1.4)

# ================= DAY 62 — THE FOOTPRINTS =================
V("Day sixty-two. You open the door at dawn. And there are footprints in the snow.", RX, 'sdawn', (700, 900, 1.5, 1.8, 0, 0), [Y(380, 1010, 1.15, 'stand', 0, 'fear')], fx=['snow'], au={'tension': .8, 'wind': .7, 'mystery': .6}, day=62)
V("One set of boots. From the corner of the generator shed, straight up the slope toward the tower. Six hundred and twelve steps. None coming back.", RX, 'sday', (1000, 700, 1.4, 2.0, 220, -220, 1), [], fx=['redblink', 'snow'], au={'tension': .9, 'wind': .7, 'mystery': .9})
V("The tread is Silverpeak staff issue. The same boots all three of you wear. Nobody went out. Nobody says a word.", RX, 'sday', (860, 880, 3.0, 3.5, 0, 0), [], fx=['snow'], au={'tension': .8, 'mystery': .7, 'wind': .5}, gap=.5)
V("Ruth says she only shoveled the doorstep, like every morning. Finn jokes it's Hal's ghost. Nobody laughs.", RX, 'sday', (700, 800, 1.3, 1.45, 0, 0), [Y(380, 1010, 1.15, 'stand', 0, 'det'), R(620, 1010, 1.15, 'push', 0, 'det'), F(860, 1010, 1.15, 'stand', 1, 'soft')], fx=['snow'], au={'tension': .5, 'wind': .6, 'sad': .3})
V("That night, three a.m. The thermometer touches minus twenty. And the radio clicks on by itself.", 'card', card=C(t='therm', title='3 A.M.', from_=-14, temp=-20, note='THE RADIO WAKES'), au={'tension': 1, 'hb': .8, 'pops': 1, 'static': .6})
V("Is anyone there? It's so cold.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), voice='eli', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .7})
V("A child. At the top of the mountain, in minus twenty. Ruth sits up. Her hand is shaking. She has two kids of her own, down in the valley.", RM, 'snight', fc_=fc(R(1000, 1000, 1.25, 'sit', 0, 'sad'), 2.3, 2.5), au={'tension': .8, 'sad': .8, 'static': .4, 'hb': .6}, gap=.5)
V("Eleven seconds. Then static. And at dawn, there's a new line of footprints.", RX, 'sdawn', (1050, 700, 1.3, 1.6, 0, 0), [], fx=['redblink', 'snow'], au={'tension': .8, 'wind': .8, 'mystery': .8}, gap=.5)
CARD(C(t='day', n=66), 1.4)

# ================= DAY 66 — PLAN ONE =================
V("Day sixty-six. Finn's orange beanie is lying in the snow at the shed door. He swears he never left his bunk.", RX, 'sday', (760, 880, 2.1, 2.4, 0, 0), [F(560, 1010, 1.15, 'stand', 0, 'fear')], fx=['snow'], au={'tension': .7, 'wind': .7}, day=66)
V("At the lodge, he sleepwalked. Twice.", RM, 'snight', fc_=fc(R(1000, 1000, 1.25, 'stand', 0, 'det'), 2.3, 2.5), voice='ruth', au={'tension': .7, 'hum': .3}, gap=.5)
V("Day sixty-eight. Plan one. You tie Finn's ankle to his bunk with a ski strap. Three knots.", RM, 'snight', (500, 800, 1.5, 1.7, 0, 0), [F(300, 1010, 1.15, 'sleep', 0, 'soft'), Y(640, 1000, 1.15, 'kneel', 1, 'det')], au={'tension': .5, 'warm': .3, 'hum': .3}, day=68)
V("At dawn, the strap is still tight. Finn hasn't moved. And there are fresh footprints, climbing the slope.", RX, 'sdawn', (1000, 700, 1.3, 1.7, 0, 0), [], fx=['redblink', 'snow'], au={'tension': .9, 'wind': .8, 'mystery': .8})
V("It isn't Finn. So who is it? And what is up there?", RM, 'snight', fc_=fc(Y(560, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': .9, 'hb': .7, 'mystery': .6}, gap=.6)
CARD(C(t='day', n=75), 1.4)

# ================= DAY 75 — THE FUEL =================
V("Day seventy-five. You check the fuel gauge, the way you do every week. And your stomach drops.", RS, 'snight', (390, 760, 1.5, 1.7, 0, 0), [Y(520, 1000, 1.25, 'stand', 0, 'fear')], au={'tension': .8, 'engine': .4, 'hb': .6}, day=75)
V("It should read a hundred and five liters. It reads seventy-five. Thirty liters have vanished. Two, every single night.", 'card', card=C(t='math', title='THE GAUGE', lines=['SHOULD BE: 105 L', ['GAUGE: 75 L', '#c33a2f', 110], '30 L GONE · 2 L EVERY NIGHT']), au={'tension': .9, 'pops': 1, 'riser': .5})
V("Five liters a day now. Seventy-five liters. Fifteen days. The tank will be empty on day ninety.", 'card', card=C(t='math', title='THE COUNTDOWN', lines=['75 L ÷ 5 L A DAY', ['= 15 DAYS', '#c33a2f', 130], 'EMPTY ON DAY 90']), au={'tension': .9, 'pops': 1, 'tick': .8})
V("Under the generator, there's a square of bare steel where the frost has melted away. You tell yourself it's the exhaust.", RS1, 'snight', (940, 940, 2.0, 2.4, 0, 0), [], au={'tension': .8, 'mystery': .8, 'hum': .4}, gap=.5)
V("Hal wasn't warning you about the dead. He was warning you about the tower. It's on our power line. And it never sleeps.", RS, 'snight', fc_=fc(Y(1000, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), au={'tension': .9, 'hb': .8, 'mystery': .8}, gap=.5)
V("That night, at three, the radio wakes again. But this time, it isn't a child.", RM, 'snight', (1500, 760, 1.8, 2.1, 0, 0), [], au={'tension': .9, 'static': .8, 'hb': .8, 'riser': .5})
V("Ruth. Tonight. Please.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), voice='summit', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .8})
V("It's just static. Go back to sleep.", RM, 'snight', fc_=fc(R(1000, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.6), voice='ruth', au={'tension': 1, 'hb': 1, 'static': .3}, gap=.7)
V("It wasn't static. And you both know it.", RM, 'sred', fc_=fc(Y(560, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.7, flash='red')
CARD(C(t='day', n=82), 1.4)

# ================= DAY 82 — THE CROWD MOVES =================
V("Day eighty-two. Finn borrows Hal's binoculars and counts the frozen crowd around the tower. Two hundred and eleven.", RT, 'sday', (960, 760, 1.2, 1.35, 0, 0), CROWD_T, fx=['redblink', 'snow'], au={'tension': .6, 'wind': .8}, day=82)
V("But on day sixty, the nearest one stood beside the hut door. Now the front row has crept closer to the station.", RT, 'sday', (500, 900, 2.0, 2.3, 0, 0), [FZ(500, 1000, 1.0, 1), FZ(700, 1010, 1.05, 3), FZ(300, 1020, 1.0, 2)], fx=['snow'], au={'tension': .9, 'groan': .5, 'wind': .6, 'hb': .6})
V("Every night, the hut warms up for a few minutes. The nearest ones thaw, take one step toward the station, and freeze again. One meter a night.", RT, 'snight', (500, 900, 2.0, 2.3, 0, 0), [Z(500, 1000, 1.0, 'shamble', 1, v=1, mv=-60), FZ(700, 1010, 1.05, 3), FZ(300, 1020, 1.0, 2)], fx=['snow'], au={'tension': 1, 'groan': .8, 'wind': .8, 'hb': .8})
V("Day eighty-four. Ruth shows you a photo, creased soft with age. Two kids on skis, grinning. Mila is seven. Theo is five.", RM, 'snight', fc_=fc(R(1000, 1000, 1.25, 'sit', 0, 'sad'), 2.4, 2.6), au={'tension': .2, 'sad': .9, 'warm': .5}, day=84, gap=.6)
V("If I could just reach the valley. Even once.", RM, 'snight', fc_=fc(R(1000, 1000, 1.25, 'sit', 0, 'sad'), 2.7, 2.9), voice='ruth', au={'tension': .2, 'sad': .9, 'warm': .4}, gap=.8)
V("You notice her boots by the door. Always damp in the morning. You tell yourself it's the shoveling.", RM, 'snight', (640, 900, 2.0, 2.2, 0, 0), [Y(900, 1000, 1.15, 'stand', 0, 'det')], au={'tension': .6, 'hum': .3, 'mystery': .5}, gap=.5)
CARD(C(t='day', n=90), 1.4)

# ================= DAY 90 — THE CLIMB =================
V("Day ninety. Half past two. The tank is almost empty. And the blanket by the door is cold.", RM, 'snight', (500, 780, 1.4, 1.6, 0, 0), [Y(900, 1000, 1.2, 'stand', 0, 'fear')], au={'tension': .9, 'hb': .7, 'wind': .6}, day=90)
V("The bell on the chain is silent. Someone has stuffed a sock inside it.", RM, 'snight', (670, 640, 2.8, 3.1, 0, 0), [], au={'tension': 1, 'hb': .9, 'silence': .3}, gap=.5)
V("You wake Finn. He doesn't ask a single question. He just pulls on his boots.", RM, 'snight', (500, 800, 1.4, 1.6, 0, 0), [F(300, 1010, 1.2, 'stand', 0, 'fear'), Y(640, 1000, 1.2, 'stand', 1, 'det')], au={'tension': .8, 'steps': .4})
V("Outside, the prints are fresh, still crisp. You climb in her footsteps, without a light.", RX, 'snight', (1000, 780, 1.4, 1.8, 0, 0), [Y(900, 1000, .8, 'crouchwalk', 0, 'fear', mv=40), F(820, 1000, .8, 'crouchwalk', 0, 'fear', mv=40)], fx=['redblink', 'snow'], au={'tension': .9, 'stepssoft': .8, 'wind': .9})
V("Halfway up, the wind drops. And you hear a hum from the tower. Low, like a refrigerator.", RT, 'snight', (960, 400, 1.5, 1.8, 0, 0), [], fx=['steady', 'snow'], au={'tension': 1, 'hum': .9, 'silence': .3, 'hb': .8, 'mystery': .6}, gap=.5)
V("Two hundred and eleven frozen faces. You pass between them with your breath held. Because even breath is warm.", RT, 'snight', (960, 880, 1.6, 1.9, 0, 0), [Y(700, 1000, 1.2, 'crouchwalk', 0, 'fear', mv=50), F(560, 1000, 1.2, 'crouchwalk', 0, 'fear', mv=50), FZ(980, 1010, 1.1, 2), FZ(1250, 1020, 1.1, 5), FZ(300, 1030, 1.1, 1), FZ(1580, 1000, 1.1, 4)], fx=['snow', 'breath'], bx=700, by=800, au={'tension': 1, 'hb': 1, 'stepssoft': .8, 'wind': .5})
V("A hundred of them are closer than they were on day sixty. And their eyes are open.", RT, 'snight', fc_=fcz(FZ(900, 1000, 1.2, 3), 2.6, 2.9), fx=['snow'], au={'tension': 1, 'hb': 1, 'groan': .5, 'riser': .6}, gap=.5)
V("The hut door is unlocked. Inside, a heater glows orange. And a red patrol jacket sits at the desk.", RH, 'sfire', (960, 640, 1.1, 1.25, 0, 0), [R(1100, 1000, 1.25, 'radio', 0, 'det')], fx=['rack'], au={'tension': .9, 'hum': .8, 'hb': .8, 'static': .4})
V("Ruth doesn't turn around. I wondered how long it would take you, she says.", RH, 'sfire', fc_=fc(R(1100, 1000, 1.25, 'radio', 0, 'sad'), 2.3, 2.5), voice='ruth', fx=['rack'], au={'tension': .9, 'hum': .6, 'hb': .8}, gap=.5)
V("You ask the only question that matters. Your footprints only go up. How do you get back down?", RH, 'sfire', (800, 800, 1.3, 1.5, 0, 0), [Y(600, 1000, 1.2, 'stand', 0, 'fear'), F(380, 1000, 1.2, 'stand', 0, 'fear'), R(1100, 1000, 1.2, 'radio', 0, 'sad')], fx=['rack'], au={'tension': .8, 'hum': .5})
V("There's a pipe, she says. A cable duct, a meter wide, a hundred and sixty meters long. It comes out right under the generator.", RH, 'sfire', (400, 980, 2.0, 2.3, 0, 0), [R(500, 1000, 1.2, 'point', 0, 'sad')], au={'tension': .7, 'hum': .5, 'mystery': .6}, voice='ruth')
V("The child called every night. The first night, I climbed up to find her. There was no child. Only a tape, in a metal box. Play at minus twenty.", RH, 'sfire', (1250, 600, 1.8, 2.1, 0, 0), [], au={'tension': .8, 'hum': .6, 'mystery': .9}, voice='ruth')
V("And a woman on this microphone. She said: keep the three of you alive until day ninety, and your children come up the mountain.", RH, 'sfire', fc_=fc(R(1100, 1000, 1.25, 'radio', 0, 'sad'), 2.4, 2.7), voice='ruth', au={'tension': .8, 'sad': .6, 'static': .3, 'hb': .7}, gap=.5)
V("So I came every night, to ask if they were safe. She always said tomorrow. I put a sock in the bell. I'm sorry.", RH, 'sfire', fc_=fc(R(1100, 1000, 1.25, 'radio', 0, 'sad'), 2.7, 3.0), voice='ruth', au={'tension': .5, 'sad': .9, 'hum': .4}, gap=.6)
V("Ruth. We could have helped you.", RH, 'sfire', fc_=fc(F(380, 1000, 1.25, 'stand', 0, 'soft'), 2.4, 2.6), voice='finn', au={'tension': .4, 'sad': .8, 'warm': .4}, gap=.7)
V("Day ninety. Count.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), voice='summit', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .8, 'hit': .6})
V("Three. All three of them are alive.", RH, 'sfire', fc_=fc(R(1100, 1000, 1.25, 'radio', 0, 'sad'), 2.4, 2.6), voice='ruth', au={'tension': 1, 'hb': 1, 'static': .4}, gap=.4)
V("Thank you, Ruth. Now keep the heater on. They need to be warm.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), voice='summit', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': 1, 'hit': .8}, gap=.5)
V("Who needs to be warm?", RH, 'sred', fc_=fc(R(1100, 1000, 1.25, 'radio', 0, 'fear'), 2.4, 2.8), voice='ruth', au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.6, flash='red')

# ---- the thaw ----
V("Through the window, the crowd has started to move.", RTW, 'sred', (960, 820, 1.4, 1.6, 0, 0), [Z(700, 1010, 1.1, 'shamble', 1, v=1, mv=60), Z(1000, 1020, 1.2, 'shamble', 1, v=3, mv=-40), FZ(300, 1030, 1.1, 2), FZ(1600, 1010, 1.1, 4), Z(1300, 1000, 1.1, 'shamble', 0, v=5, mv=-60)], fx=['steady', 'snow'], au={'tension': 1, 'groan': 1, 'hb': 1, 'riser': .8}, flash='red', gap=.3)
V("Twelve degrees in the hut. Minus twenty-seven outside. Four minutes, and the nearest ones are awake.", 'card', card=C(t='math', title='FOUR MINUTES', lines=['HUT +12 °C · OUTSIDE −27 °C', ['THAW: 4 MINUTES', '#c33a2f', 100], '11 ARE ALREADY MOVING']), au={'tension': 1, 'pops': 1, 'tick': 1, 'riser': .8})
V("Turn it off! Ruth rips out the plug. But the walls hold the heat. There's only one way to make a warm room cold.", RH, 'sred', (800, 760, 1.2, 1.4, 0, 3), [R(1100, 1000, 1.25, 'pull', 0, 'fear'), Y(600, 1000, 1.2, 'push', 0, 'fear'), F(380, 1000, 1.2, 'stand', 0, 'fear')], au={'tension': 1, 'hit': .8, 'hb': 1, 'groan': .5}, voice='ruth')
V("Open it. Finn throws the door wide. And minus twenty-seven rushes in like a wall.", RH, 'snight', (960, 700, 1.1, 1.3, 0, 6), [F(900, 1000, 1.25, 'push', 0, 'fear'), Y(600, 1000, 1.2, 'stand', 0, 'fear'), R(1300, 1000, 1.2, 'stand', 1, 'fear')], fx=['snow', 'gust'], au={'tension': 1, 'wind': 1, 'hit': 1, 'riser': .7}, flash='white', voice='finn')
V("The first one is already at the doorway. His hand stops an arm's length from Ruth's face. Frost races across his eyes. And he stops, mid-step.", RH, 'snight', (1000, 800, 2.6, 3.0, 0, 0), [Z(1040, 1010, 1.4, 'shamble', 0, v=3), R(560, 1000, 1.3, 'stand', 0, 'fear')], au={'tension': 1, 'hb': 1, 'groan': .8, 'silence': .5, 'drop_after': 1}, gap=.7)
V("But four of them are frozen in the doorway, hands out. The only way out is the pipe.", RH, 'snight', (900, 760, 1.3, 1.5, 0, 0), [FZ(1500, 1000, 1.2, 1), FZ(1650, 1010, 1.2, 2), FZ(1800, 1000, 1.2, 4), Y(600, 1000, 1.2, 'stand', 0, 'fear'), F(380, 1000, 1.2, 'stand', 0, 'fear'), R(220, 1000, 1.2, 'stand', 0, 'fear')], au={'tension': 1, 'wind': .6, 'hb': 1})

# ---- the duct ----
V("Down the hatch. The duct is a meter wide and pitch black. You crawl, with Finn's boots in your face.", RD, 'snight', (960, 560, 1.1, 1.3, 0, 0, 2), [Y(700, 960, 1.0, 'crouchwalk', 0, 'fear', mv=60)], fx=['breath'], bx=800, by=700, au={'tension': 1, 'drag': .8, 'hb': 1, 'hum': .4})
V("Eighty meters in, something falls through the hatch behind you. Scraping. In a pipe this narrow, it can only come straight at you.", RD, 'sred', (960, 560, 1.2, 1.5, 0, 0, 4), [Z(1100, 900, .6, 'shamble', 0, v=2, mv=-40)], au={'tension': 1, 'groan': 1, 'drag': .8, 'hb': 1, 'riser': .8}, flash='red')
V("Sixty meters. Forty. Ruth's headlamp shakes. Then a steel plate, right above your head. The shed.", RD, 'snight', (960, 520, 1.3, 1.7, 0, 0, 5), [Y(760, 930, .85, 'crouchwalk', 0, 'fear', mv=80)], au={'tension': 1, 'drag': .9, 'hb': 1, 'run': .4})
V("You shove. Finn drags the generator across the hatch. Three hard knocks from below. Then nothing, only the sound of frost, growing.", RS2, 'snight', (960, 780, 1.1, 1.3, 0, 4), [Y(560, 1000, 1.25, 'push', 0, 'fear'), F(1400, 1000, 1.25, 'push', 1, 'fear')], au={'tension': 1, 'hit': 1, 'strain': .8, 'silence': .5, 'drop_after': 1}, gap=.9)

# ---- ending ----
V("In the shed, nobody speaks. Ruth pulls the sock from her pocket and puts it in your hand. She was never going to bring them, was she, she whispers.", RS, 'snight', (900, 760, 1.3, 1.5, 0, 0), [Y(700, 1000, 1.2, 'stand', 0, 'soft'), R(1100, 1000, 1.2, 'stand', 1, 'sad'), F(1380, 1000, 1.2, 'stand', 1, 'soft')], au={'tension': .3, 'sad': .9, 'warm': .5}, gap=.6)
V("You take her hand. The generator coughs once, and the tank runs dry. For the first time in thirty days, the tower goes dark.", RS, 'snight', (900, 760, 1.5, 1.7, 0, 0), [R(1100, 1000, 1.25, 'stand', 1, 'sad'), Y(780, 1000, 1.25, 'stand', 0, 'soft')], au={'tension': .5, 'engine': .5, 'silence': .6, 'drop': 1, 'sad': .6}, gap=.8)
V("At dawn, you open the door. The slope is white. Six hundred and twelve footprints go up the mountain. And for the first time in thirty days, there's a second set. Coming down.", RXC, 'sdawn', (1000, 780, 1.3, 1.9, 0, 0), [], fx=['snow'], au={'tension': .8, 'wind': .8, 'mystery': .9, 'riser': .5}, gap=.4)
V("Small ones. Bare. A child's. They stop at the shed door. And the door is open.", RXC, 'sdawn', (780, 900, 2.6, 3.0, 0, 0), [], fx=['snow'], au={'tension': 1, 'wind': .5, 'hb': .9, 'mystery': 1, 'drop_after': 1}, gap=.8)
V("Who walked down the mountain barefoot? And why did the voice need the dead to be warm?", RXC, 'sred', fc_=fc(Y(900, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), fx=['snow'], au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days buried under an avalanche.", 'card', card=C(t='title', a='NEXT · BURIED'), au={'tension': .5, 'mystery': 1})
V("Would you have followed the footprints, or stayed behind the chain? Tell me below. And subscribe, so you're here for the next story.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'HAVE GONE UP?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
