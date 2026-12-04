# S2E5 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Train"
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

def foodrows(L, cal):
    return [['FOOD', cal, ' cal', 'can', max(1, min(10, int(cal / 9000)))], wat(L)]


# ---------- S2E5 helpers ----------
NA = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('ana', x, y, s, p, f, e, **k)
TM = lambda x, y=1000, s=1.0, p='stand', f=0, e='soft', **k: A('tomas', x, y, s, p, f, e, **k)
def LU(x, y=1000, s=1.0, p='sit', f=0, awake=0, **k):
    return A('inf', x, y, s, p, f, None, v=2, cond=1, blk=0 if awake else 1, **k)
TX, TXL, TXH, TXT = 'tx', 'txl', 'txh', 'txt'
TD, TDO, TDT, TB = 'tdin', 'tdino', 'tdint', 'tbag'
TC, TCW, TU, TP, TS = 'tcar', 'tcarw', 'tunder', 'tportal', 'tstn'
LMP = ['lamp', 'lampoff']
WIN = (265, 600, 2.4, 2.7, 0, 0)
def trio(e='det', p='stand', y=1000, s=1.15):
    return [Y(560, y, s, p, 0, e), NA(860, y, s, p, 0, e), TM(1160, y, s, p, 1, e)]
def huddle(e='soft'):
    return [Y(520, 1010, 1.1, 'sit', 0, e), NA(780, 1010, 1.1, 'sit', 0, e), TM(1040, 1010, 1.1, 'sit', 1, e)]
def food(cal, L=6):
    return [['FOOD', cal, ' cal', 'bar', max(1, min(10, int(cal / 14000)))], wat(L)]
GEN = {'gen': .7}

# ================= COLD OPEN — DAY 21, 03:00 =================
V("Three a.m. Under the floor, the train's heater just clicked on. And nobody touched it.", TD, 'snight', (900, 760, 1.2, 1.45, 0, 0), [Y(700, 1010, 1.2, 'sit', 0, 'fear')], fx=['heat'] + LMP, lx=1000, ly=560, au={'tension': 1, 'switch': 1, 'gen': .6, 'hb': .7})
V("Thirty days trapped in a snowed-in train. And every carriage but yours is full of the dead.", TXL, 'snight', (960, 600, 1.0, 1.15, 0, 0), [], fx=['snow', 'winyou'], au={'tension': 1, 'wind': .6, 'mystery': .6})
V("Up here, they freeze solid below minus ten. The thermometer on the wall is climbing.", 'card', card=C(t='therm', title='THE DINING CAR', from_=-13, temp=-9, note='THE HEATER IS ON'), au={'tension': 1, 'hb': .8, 'pops': 1, 'riser': .5})
V("You press your face to the glass. Along the curve of the train, every window is dark. Except yours.", TXL, 'snight', WIN, [], fx=['snow', 'winyou'], wy={'e': 'fear'}, au={'tension': 1, 'wind': .5, 'hb': .8, 'silence': .3})
V("Then pale hands press against the frost. Car six. Car five. All the way to the front.", TXH, 'sred', (1100, 640, 1.3, 1.6, 250, 0, 2), [], fx=['snow', 'winyou'], au={'tension': 1, 'bangglass': .8, 'groan': .7, 'hb': 1, 'riser': .7}, flash='red')
V("Who switched on the heat? And why is Tomás's bed empty?", TD, 'sred', fc_=fc(Y(800, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), fx=['heat'] + LMP, au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.6, flash='red')
CARD(C(t='title', a='21 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. Train seven-fourteen. The last train up the mountain.", TX, 'sdusk', (960, 600, 1.05, 1.2, 0, 0), [], fx=['snow'], au={'tension': .4, 'wind': .6, 'wheel': .8, 'engine': .4}, day=1)
V("Down in the valley, the outbreak has won. Up here, the cold freezes them. So everyone ran uphill.", 'card', card=C(t='grade', title='TRAIN 714 · UP TO SILVERPEAK', prog=0, note='THE COLD IS THE ONLY SAFE PLACE LEFT'), au={'tension': .6, 'pops': 1, 'engine': .3})
V("Nine p.m. Two kilometers below the resort, a wall of snow pours into the cutting and buries the locomotive.", TX, 'snight', (1300, 560, 1.3, 1.1, -200, 60, 6), [], fx=['snow', 'ava'], avaT=4, au={'tension': 1, 'thunder': 1, 'riser': 1, 'hb': .8})
V("The emergency brakes slam on. The lights die. And the heating dies with them.", TD, 'snight', (960, 540, 1.0, 1.05, 0, 0, 8), [], fx=['dark'], dk=.85, au={'tension': 1, 'brake': 1, 'powerdown': 1, 'hit': .8}, flash='white')
V("You're in the dining car, the last carriage, with a cup of tea going cold.", TD, 'snight', (700, 720, 1.4, 1.55, 0, 0), [Y(700, 1010, 1.2, 'sit', 0, 'fear')], fx=LMP, lx=1000, ly=560, au={'tension': .6, 'wind': .4})
V("Up front, screaming. Some of the passengers were bitten before they got on.", TX, 'snight', (1500, 620, 2.0, 2.3, 0, 0), [], fx=['snow'], au={'tension': 1, 'scream': .8, 'crowdpanic': .7, 'hb': .7})
V("Then the cold creeps in. Minus five. Minus eight. Minus eleven. The screaming slows. And stops.", 'card', card=C(t='therm', title='THE CARRIAGES · NIGHT ONE', from_=-2, temp=-14, note='THEY FREEZE BELOW −10'), au={'tension': .9, 'pops': 1, 'wind': .5, 'silence': .4, 'drop_after': 1}, gap=.6)
V("By morning, two hundred people stand frozen in five carriages. Some are still in their seats.", TC, 'sday', (960, 600, 1.1, 1.3, -120, 0), [], au={'tension': .8, 'wind': .4, 'mystery': .7})
V("In the dining car, there are three of you.", TD, 'sday', (960, 700, 1.05, 1.15, 0, 0), trio('fear'), au={'tension': .5, 'wind': .3})
V("Ana, a night-shift nurse from the valley hospital, still in her scrubs under her coat.", TD, 'sday', fc_=fc(NA(860, 1000, 1.25, 'stand', 0, 'det'), 2.3, 2.5), au={'tension': .3, 'warm': .4})
V("And Tomás, sixteen. The conductor's son. His dad went forward to help in car three. He never came back.", TD, 'sday', fc_=fc(TM(1100, 1000, 1.25, 'stand', 1, 'sad'), 2.3, 2.5), au={'tension': .3, 'sad': .8})
V("Tomás keeps one hand in his coat pocket. Always the same pocket.", TD, 'sday', (1100, 820, 2.4, 2.7, 0, 0), [TM(1100, 1000, 1.25, 'stand', 1, 'sad')], au={'tension': .5, 'mystery': .8}, gap=.5)
V("First problem: the cold.", 'card', card=C(t='prob', n=1, icon='therm', a='THE COLD', b='Cold keeps them frozen. Cold also kills you.'), au={'tension': .7, 'hit': .8})
V("Minus eighteen outside. Minus twelve in here. Cold enough to keep them frozen.", 'card', card=C(t='math', title='THE CUTTING · NIGHT', lines=['OUTSIDE: −18 °C', 'DINING CAR: −12 °C', ['THEY WAKE ABOVE −10 °C', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1, 'tick': .5})
V("In the baggage car next door, there's a diesel generator. It could heat the whole train.", 'card', card=C(t='tmap', gen=1, you=1, note='ONE HEATING LINE · EVERY CARRIAGE'), au={'tension': .7, 'pops': 1, 'gen': .2})
V("Which is exactly why it stays off.", 'card', card=C(t='tmap', you=1, t0=[-14, -14, -14, -14, -14, -14, -14, -12], t1=[-14, 2, 2, 2, 2, 2, 2, 2], note='ONE NIGHT OF HEAT = 200 AWAKE'), au={'tension': 1, 'hb': .8, 'riser': .5})
V("Rule one. No heat. Not the generator. Not a candle. Not a match.", 'card', card=C(t='rule', n=1, icon='flame', a='NO HEAT', b='Not the generator. Not even a match.'), au={'tension': .6, 'hit': .8})
V("You sleep in a pile under tablecloths and coats. Three bodies. About three hundred watts.", TD, 'snight', (900, 780, 1.3, 1.45, 0, 0), [Y(560, 1010, 1.1, 'sleep', 0, 'soft'), NA(860, 1010, 1.1, 'sleep', 0, 'soft'), TM(1160, 1010, 1.1, 'sleep', 0, 'soft')], fx=LMP, lx=1000, ly=560, au={'tension': .3, 'wind': .6, 'warm': .3})
V("Second problem: food.", 'card', card=C(t='prob', n=2, icon='bar', a='FOOD', b='One buffet. Three people. Thirty days.'), au={'tension': .7, 'hit': .8})
V("The buffet store: chocolate, crisps, sandwiches, eighty noodle cups to eat dry. A hundred and forty-two thousand calories.", 'card', card=SUP(1, food(142000), 'NOODLES: EAT THEM DRY'), au={'tension': .5, 'pops': 1})
V("At fifteen hundred each a day, that's thirty-one days. In this cold, your body burns three thousand.", 'card', card=C(t='math', title='THE BUFFET', lines=['142,000 CAL ÷ 4,500 A DAY', ['= 31 DAYS', '#c33a2f', 110], 'YOU BURN 3,000 · LOSE ~6 KG']), au={'tension': .7, 'pops': 1})
V("Third problem: them.", 'card', card=C(t='prob', n=3, icon='skull', a='THEM', b='Two hundred frozen passengers.'), au={'tension': .8, 'hit': .8})
V("Forty frozen passengers in car six, the nearest. Their windows are white with frost.", TX, 'snight', (1480, 640, 2.4, 2.7, 0, 0), [], fx=['snow'], au={'tension': .9, 'wind': .6, 'hb': .5})
V("Rule two. Watch the frost. If the frost on their windows starts to melt, run.", 'card', card=C(t='rule', n=2, icon='frost', a='WATCH THE FROST', b='If their windows clear, they are warming.'), au={'tension': .6, 'hit': .8})
V("Rule three. Nobody sleeps alone. Two sleep. One watches.", 'card', card=C(t='rule', n=3, icon='eye', a='ONE ALWAYS WATCHES', b='Two sleep. One keeps watch.'), au={'tension': .6, 'hit': .8})
V("Tomás asks for the first watch. He always asks for the first watch.", TD, 'snight', fc_=fc(TM(1100, 1000, 1.25, 'sit', 1, 'soft'), 2.4, 2.6), fx=LMP, lx=1300, ly=600, au={'tension': .5, 'mystery': .8, 'drop_after': 1}, gap=.6)

# ================= DAY 4 =================
V("Day four. Ana teaches Tomás to play poker for sugar packets.", TD, 'sday', (900, 760, 1.25, 1.4, 0, 0), huddle('soft'), au={'tension': .1, 'warm': .9}, day=4)
V("You're a terrible liar, Tomás.", TD, 'sday', fc_=fc(NA(780, 1010, 1.1, 'sit', 0, 'soft'), 2.5, 2.7), voice='ana', au={'tension': .1, 'warm': .9}, gap=.3)
V("Only at cards.", TD, 'sday', fc_=fc(TM(1040, 1010, 1.1, 'sit', 1, 'soft'), 2.5, 2.7), voice='tomas', au={'tension': .1, 'warm': .9}, gap=.5)
CARD(C(t='day', n=6), 1.3)

# ================= DAY 6 =================
V("Day six. Two a.m. You wake up because you're warm.", TD, 'snight', (700, 800, 1.6, 1.8, 0, 0), [Y(620, 1010, 1.2, 'sleep', 0, 'fear')], fx=['dark'], dk=.7, au={'tension': .7, 'silence': .5, 'hb': .4}, day=6)
V("The vent under the windows is breathing warm air. And through the wall, a deep hum. The generator.", TD, 'snight', (960, 760, 1.05, 1.2, 0, 0), [Y(620, 1010, 1.2, 'sit', 0, 'fear')], fx=['heat'] + LMP, lx=900, ly=560, au={'tension': 1, 'gen': 1, 'hb': .8})
V("You run to the baggage car door. Locked. Through the glass, only darkness. And a faint orange glow.", TD, 'snight', (1700, 520, 2.0, 2.3, 0, 0), [Y(1560, 1000, 1.2, 'push', 0, 'fear')], fx=['heat'] + LMP, au={'tension': 1, 'gen': 1, 'handle': .8, 'hb': 1})
V("Twenty minutes later, the hum stops.", TD, 'snight', (960, 560, 1.0, 1.08, 0, 0), trio('fear'), fx=LMP, lx=960, ly=420, au={'tension': .6, 'gendown': 1, 'silence': .8}, gap=.6)
V("Car six has a clear patch at the bottom of every window. Melted. Then, slowly, the frost grows back.", TX, 'snight', (1480, 650, 2.6, 2.9, 0, 0), [], fx=['snow'], au={'tension': .9, 'wind': .5, 'mystery': .8})
V("Frost protection, Tomás says. Old generators start themselves when it gets too cold. His dad told him.", TD, 'snight', fc_=fc(TM(1100, 1000, 1.25, 'stand', 1, 'soft'), 2.3, 2.5), fx=LMP, lx=1300, ly=600, au={'tension': .5, 'mystery': .6})
V("It sounds right. You want it to sound right.", TD, 'snight', fc_=fc(Y(700, 1000, 1.25, 'stand', 0, 'det'), 2.3, 2.5), fx=LMP, lx=900, ly=600, au={'tension': .6, 'mystery': .8, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=9), 1.3)

# ================= DAY 9 — PLAN ONE =================
V("Day nine. Plan one: walk out. The valley station is six kilometers down the line. Downhill all the way.", 'card', card=C(t='grade', title='PLAN ONE · WALK', note='TWO DAYS ON FOOT IN DEEP SNOW'), au={'tension': .6, 'pops': 1}, day=9)
V("But at kilometer two, the line goes through the Kessel tunnel. Twelve hundred meters of rock.", 'card', card=C(t='grade', title='PLAN ONE · WALK', tun=1, prog=.33), au={'tension': .9, 'pops': 1, 'hb': .5})
V("You pack a sled with six thousand calories and leave at first light.", TP, 'sday', (960, 700, 1.0, 1.15, 0, 0), [Y(300, 1000, .8, 'walk', 0, 'det', mv=60), NA(160, 1000, .8, 'walk', 0, 'det', mv=60), TM(440, 1000, .8, 'walk', 0, 'soft', mv=60)], fx=['snow'], au={'tension': .4, 'wind': .7, 'stepssoft': .7})
V("Inside a tunnel, the rock holds the temperature. Minus two. Warm enough.", 'card', card=C(t='therm', title='KESSEL TUNNEL', from_=-18, temp=-2, note='IN THERE, THEY ARE AWAKE'), au={'tension': 1, 'pops': 1, 'hb': .8})
V("At the tunnel mouth, you stop. And listen.", TP, 'sday', (960, 680, 1.4, 1.6, 0, 0), [Y(820, 1000, .9, 'stand', 0, 'fear'), NA(660, 1000, .9, 'stand', 0, 'fear'), TM(1000, 1000, .9, 'stand', 1, 'fear')], au={'tension': .8, 'silence': 1, 'wind': .3}, gap=.6)
V("Footsteps. Hundreds of them, shuffling in the dark. Then one of them stops. And turns toward the light.", TP, 'sday', (960, 680, 2.0, 2.6, 0, 0), [], fx=['peyes'], ne=4, e0=2.0, au={'tension': 1, 'stepsmany': 1, 'groan': .7, 'hb': 1, 'riser': .7})
V("You run. The sled tips over in a drift. Ana grabs Tomás instead of the rope.", TP, 'sday', (700, 760, 1.3, 1.4, -100, 0, 4), [Y(700, 1000, .9, 'run', 1, 'fear', mv=-260), NA(860, 1000, .9, 'run', 1, 'fear', mv=-260), TM(1000, 1000, .9, 'run', 1, 'fear', mv=-260)], fx=['snow'], au={'tension': 1, 'run': 1, 'hb': 1, 'groan': .6})
V("Plan one is gone. So are six thousand calories.", 'card', card=SUP(9, food(95500), 'LOST: THE SLED · 6,000 CAL'), au={'tension': .8, 'pops': 1, 'sad': .5})
CARD(C(t='day', n=12), 1.3)

# ================= DAY 12 =================
V("Day twelve. Three a.m. The hum again.", TD, 'snight', (960, 700, 1.05, 1.15, 0, 0), huddle('fear'), fx=['heat'] + LMP, lx=960, ly=500, au={'tension': 1, 'gen': 1, 'hb': .7}, day=12)
V("This time it runs for forty minutes.", 'card', card=C(t='therm', title='CAR SIX · 3:40 A.M.', from_=-14, temp=-10.5, note='HALF A DEGREE FROM AWAKE'), au={'tension': 1, 'gen': .6, 'tick': 1, 'hb': .8})
V("In car six, a frozen woman's fingers twitch against the glass. Once. Twice.", TC, 'snight', (900, 560, 2.2, 2.5, 0, 0), [], au={'tension': 1, 'hb': 1, 'scrape_glass': .7, 'silence': .3})
V("Frost protection doesn't run for forty minutes.", TD, 'snight', fc_=fc(NA(860, 1000, 1.25, 'stand', 0, 'det'), 2.4, 2.6), fx=LMP, lx=1100, ly=600, voice='ana', au={'tension': .8, 'mystery': .8, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=14), 1.3)

# ================= DAY 14 — THE TWIST =================
V("Day fourteen. Tonight you take the watch. And you keep your eyes shut.", TD, 'snight', (700, 800, 1.6, 1.8, 0, 0), [Y(640, 1010, 1.2, 'sleep', 0, 'det')], fx=['dark'], dk=.72, au={'tension': .8, 'silence': .6, 'tick': .5}, day=14)
V("At two fifty, Tomás gets up. He takes a key out of his pocket. That pocket.", TD, 'snight', fc_=fc(TM(1300, 1000, 1.25, 'stand', 0, 'det'), 2.3, 2.5), fx=['dark'], dk=.55, au={'tension': 1, 'keys': 1, 'hb': .6})
V("He unlocks the baggage car and slips inside. The hum starts.", TDO, 'snight', (1500, 600, 1.4, 1.6, 0, 0), [TM(1740, 1000, 1.15, 'walk', 0, 'det', mv=60)], fx=['dark'], dk=.5, au={'tension': 1, 'unlock': 1, 'gen': .8, 'hb': .7})
V("You follow him.", TDO, 'snight', (1500, 600, 1.4, 1.5, 0, 0), [Y(1400, 1000, 1.15, 'crouchwalk', 0, 'fear', mv=80)], fx=['dark'], dk=.45, au={'tension': 1, 'gen': .9, 'stepssoft': .6}, gap=.4)
V("Behind the mailbags, the generator is running. A little fan heater glows orange.", TB, 'sfire', (1300, 700, 1.15, 1.3, 0, 0), [], fx=['heat', 'gen'], au={'tension': .9, 'gen': 1, 'fan': .6})
V("And in front of it, wrapped in a blanket, sits a man in a conductor's uniform. Frozen. His father.", TB, 'sfire', (860, 700, 1.6, 1.9, 0, 0), [LU(820, 900, 1.15, 'sit', 0)], fx=['heat', 'gen'], au={'tension': .9, 'gen': .8, 'riser': .6, 'sad': .5})
V("Tomás is holding his hand.", TB, 'sfire', (900, 720, 1.5, 1.6, 0, 0), [LU(820, 900, 1.15, 'sit', 0), TM(1000, 1000, 1.15, 'crouch', 1, 'sad')], fx=['heat', 'gen'], au={'tension': .4, 'gen': .7, 'sad': 1}, gap=.5)
V("He came back on the first night. Bitten. I hid him in here before he turned.", TB, 'sfire', fc_=fc(TM(1000, 1000, 1.15, 'crouch', 1, 'sad'), 2.3, 2.5), fx=['heat', 'gen'], voice='tomas', au={'tension': .4, 'gen': .5, 'sad': 1})
V("A man on the radio said if you warm them slowly, some of them come back.", TB, 'sfire', fc_=fc(TM(1000, 1000, 1.15, 'crouch', 1, 'sad'), 2.5, 2.7), fx=['heat', 'gen'], voice='tomas', au={'tension': .4, 'gen': .5, 'sad': 1})
V("Yesterday, he squeezed my hand.", TB, 'sfire', (860, 760, 2.2, 2.4, 0, 0), [LU(820, 900, 1.15, 'sit', 0), TM(1000, 1000, 1.15, 'crouch', 1, 'sad')], fx=['heat', 'gen'], voice='tomas', au={'tension': .5, 'gen': .5, 'sad': 1, 'hb': .4}, gap=.6)
V("Nobody comes back, Tomás. I've seen hundreds. Nobody.", TB, 'sfire', fc_=fc(NA(1200, 1000, 1.15, 'crouch', 1, 'sad'), 2.3, 2.5), fx=['heat', 'gen'], voice='ana', au={'tension': .3, 'gen': .4, 'sad': 1}, gap=.6)
V("Every warm night was him. And every one woke car six a little more.", 'card', card=C(t='tmap', gen=1, you=1, t0=[-14, -14, -14, -14, -14, -14, -14, -12], t1=[-14, -14, -14, -13, -12, -10.5, -4, -12], note='EVERY NIGHT, CLOSER TO −10'), au={'tension': 1, 'hb': .8, 'riser': .6})
V("Ana takes the key. You pull the generator's fuse and put it in your boot.", TB, 'snight', (1300, 700, 1.3, 1.45, 0, 0), [Y(1400, 1000, 1.15, 'pull', 0, 'det'), NA(1100, 1000, 1.15, 'stand', 0, 'det')], fx=['gen'], au={'tension': .6, 'gendown': 1, 'click': .8})
V("The goal changes. The cold can't protect you from grief.", TD, 'snight', (960, 640, 1.2, 1.35, 0, 0), trio('sad'), fx=LMP, lx=960, ly=420, au={'tension': .8, 'sad': .6})
V("You can't walk out. You can't stay. Then Tomás says something quiet.", TD, 'snight', fc_=fc(TM(1160, 1000, 1.25, 'stand', 1, 'sad'), 2.3, 2.5), fx=LMP, lx=1300, ly=560, au={'tension': .5, 'sad': .5}, gap=.4)
V("We don't walk. We roll.", TD, 'snight', fc_=fc(TM(1160, 1000, 1.25, 'stand', 1, 'det'), 2.6, 2.8), fx=LMP, lx=1300, ly=560, voice='tomas', au={'tension': .6, 'hit': .5, 'riser': .4}, gap=.6)
V("The dining car is the last car. And the line runs downhill at four percent, all the way to the valley.", 'card', card=C(t='tmap', you=1, cut=1, note='UNCOUPLE THE DINING CAR'), au={'tension': .6, 'pops': 1})
V("Uncouple it, release the brakes, and gravity does the rest. Through the tunnel in ninety seconds.", 'card', card=C(t='grade', title='PLAN TWO · ROLL', tun=1, prog=1, speed='45 km/h', note='6 km IN 9 MINUTES'), au={'tension': .7, 'whoosh': .6, 'riser': .5})
V("But the brakes have been locked on since the avalanche. And the wheels are frozen into a drift.", TU, 'sday', (960, 540, 1.0, 1.1, 0, 0), [], au={'tension': .6, 'wind': .5, 'metalcreak': .6})
V("Bleed the brakes. Dig out eight wheels. Clear forty meters of track. Eight days.", 'card', card=C(t='math', title='PLAN TWO', lines=['BRAKES: BLEED THE AIR', 'WHEELS: 8 · DRIFT: 1.5 m DEEP', ['TRACK: 40 m TO CLEAR · ~8 DAYS', '#c33a2f', 90]]), au={'tension': .7, 'pops': 1, 'tick': .6})
CARD(C(t='day', n=18), 1.3)

# ================= DAY 18 =================
V("Day eighteen. You dig in shifts with a fire shovel from the emergency cabinet.", TXT, 'sday', (500, 820, 1.7, 1.9, 0, 0), [Y(360, 1000, .9, 'push', 0, 'det'), NA(560, 1000, .9, 'lift', 0, 'det')], fx=['snow', 'breath'], bx=420, by=760, au={'tension': .5, 'strain': .8, 'scrape': .7, 'wind': .5}, day=18)
V("Digging burns five hundred calories an hour. The food counter falls faster than the snow.", 'card', card=SUP(18, food(55000, 5), 'TRACK CLEARED: 31 m OF 40'), au={'tension': .7, 'pops': 1})
V("Tomás crawls under the car and pulls the release cords. The brakes hiss empty.", TU, 'sday', (900, 560, 1.2, 1.35, 0, 0), [TM(900, 1000, 1.0, 'lookup', 0, 'det')], au={'tension': .6, 'whoosh': 1, 'metalcreak': .5})
V("He doesn't go near the baggage car anymore. But at night, you catch him staring at its door.", TD, 'snight', (1500, 640, 1.5, 1.7, 0, 0), [TM(1350, 1010, 1.15, 'sit', 0, 'sad')], fx=LMP, lx=1100, ly=560, au={'tension': .7, 'sad': .7, 'mystery': .5, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=21), 1.3)

# ================= DAY 21 — THE CLIMAX =================
V("Day twenty-one. Three a.m. The heater clicks on.", TD, 'snight', (900, 760, 1.2, 1.4, 0, 0), [Y(700, 1010, 1.2, 'sit', 0, 'fear')], fx=['heat'] + LMP, lx=1000, ly=560, au={'tension': 1, 'switch': 1, 'gen': .9, 'hb': .8}, day=21)
V("Tomás's bed is empty. And the baggage car door stands open.", TDO, 'snight', (1500, 600, 1.4, 1.6, 0, 0), [Y(1300, 1000, 1.15, 'stand', 0, 'fear')], fx=['heat'] + LMP, lx=1000, ly=560, au={'tension': 1, 'gen': 1, 'hb': 1})
V("He had a spare fuse. Of course he did. He's the conductor's son.", 'card', card=C(t='tmap', gen=1, you=1, t0=[-14, -14, -14, -14, -13, -11, -4, -12], t1=[-14, -3, -1, 1, 2, 4, 9, -8], note='THE WHOLE TRAIN IS WARMING'), au={'tension': 1, 'gen': .8, 'hb': 1, 'riser': .8})
V("Inside, the fan heater roars. Tomás is kneeling in front of his father.", TB, 'sfire', (900, 720, 1.4, 1.55, 0, 0), [LU(820, 900, 1.15, 'sit', 0), TM(1000, 1000, 1.15, 'crouch', 1, 'soft')], fx=['heat', 'gen'], au={'tension': 1, 'gen': 1, 'fan': 1, 'hb': .8})
V("His eyes are open! He's coming back!", TB, 'sfire', fc_=fc(TM(1000, 1000, 1.15, 'crouch', 1, 'soft'), 2.4, 2.6), fx=['heat', 'gen'], voice='tomas', au={'tension': 1, 'gen': .8, 'hb': 1})
V("His father's head turns. The eyes are grey. And they don't know his son.", TB, 'sred', (820, 640, 2.4, 2.8, 0, 0), [LU(820, 900, 1.15, 'sit', 0, awake=1)], fx=['heat', 'gen'], au={'tension': 1, 'groan': 1, 'hb': 1, 'silence': .3}, flash='red')
V("He lunges. You grab Tomás by the hood and drag him back. Grey fingers rake the air where his face was.", TB, 'sred', (960, 680, 1.3, 1.45, 0, 0, 6), [LU(760, 1000, 1.15, 'shamble', 0, awake=1, mv=140), TM(1050, 1000, 1.15, 'scared', 1, 'fear', mv=180), Y(1250, 1000, 1.15, 'pull', 1, 'fear', mv=160)], fx=['heat', 'gen'], au={'tension': 1, 'growl': 1, 'hit': 1, 'hb': 1, 'run': .6})
V("You slam the door. Behind it, the glass of car six's gangway door shatters.", TD, 'sred', (1600, 600, 1.4, 1.6, 0, 0, 5), [Y(1560, 1000, 1.15, 'push', 0, 'fear'), TM(1300, 1000, 1.15, 'scared', 0, 'fear')], fx=['heat'] + LMP, lx=1100, ly=560, au={'tension': 1, 'slam': 1, 'glass': 1, 'crowdpanic': .7, 'hb': 1}, flash='white')
V("Ana looks out of the window.", TD, 'sred', fc_=fc(NA(860, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), fx=['heat'] + LMP, lx=1100, ly=560, au={'tension': 1, 'gen': .8, 'hb': 1})
V("Pale hands on every window. Car six. Car five. All the way to the front.", TXH, 'sred', (1000, 600, 1.1, 1.4, 300, 0, 2), [], fx=['snow', 'winyou'], au={'tension': 1, 'bangglass': 1, 'groan': 1, 'riser': .8})
V("Only one window on the whole train is lit. Yours.", TXH, 'sred', WIN, [], fx=['snow', 'winyou'], wy={'e': 'fear'}, au={'tension': 1, 'hb': 1, 'bangglass': .6}, gap=.5)
V("Fuel valve. Under the baggage car. Red handle. Dad showed me.", TD, 'sred', fc_=fc(TM(1300, 1000, 1.25, 'scared', 0, 'fear'), 2.3, 2.5), fx=['heat'] + LMP, lx=1100, ly=560, voice='tomas', au={'tension': 1, 'hb': 1})
V("You climb out of the window into minus nineteen.", TX, 'snight', (600, 760, 1.4, 1.6, 0, 0), [Y(640, 1000, .85, 'crouch', 0, 'fear', mv=80)], fx=['snow'], au={'tension': 1, 'wind': 1, 'hb': .8})
V("Under the baggage car, it's pitch black. Above your head, feet shuffle across the floorboards.", TU, 'snight', (1200, 560, 1.2, 1.35, 0, 0), [Y(1100, 1000, 1.0, 'crouch', 0, 'fear')], fx=LMP, lx=1230, ly=820, au={'tension': 1, 'thudsabove': 1, 'stepsmany': .7, 'hb': 1})
V("Red handle. Your fingers are numb. You turn it with both hands.", TU, 'snight', (1500, 560, 2.2, 2.5, 0, 0), [Y(1380, 1000, 1.0, 'pull', 0, 'fear')], fx=LMP, lx=1250, ly=860, au={'tension': 1, 'strain': 1, 'metalcreak': .8, 'hb': 1})
V("The generator coughs. Chokes. And dies.", TU, 'snight', (1500, 520, 1.6, 1.6, 0, 0, 3), [], fx=LMP, lx=1250, ly=860, au={'tension': .8, 'gendown': 1, 'silence': .7, 'drop_after': 1}, gap=.7)
V("Back inside, Ana throws every door and window of the dining car wide open. Minus nineteen floods in.", TD, 'acold', (960, 600, 1.05, 1.2, 0, 0), trio('fear'), fx=['snow'], au={'tension': 1, 'wind': 1, 'riser': .5})
V("Now it's a race. The train is cooling. They're awake. And one glass door holds them back.", 'card', card=C(t='therm', title='THE BAGGAGE CAR', from_=9, temp=-10, note='COOLING · 9 °C AN HOUR'), au={'tension': 1, 'wind': .6, 'tick': 1, 'hb': 1})
V("His father's face is at the glass. Then the glass cracks.", TD, 'sred', (1770, 420, 2.4, 2.8, 0, 0, 3), [], fx=['doorface'], crack=1, au={'tension': 1, 'bangglass': 1, 'glass': .6, 'hb': 1}, flash='red')
V("Five ten a.m. Frost begins to creep across the glass from the corners.", TD, 'acold', (1770, 420, 2.4, 2.6, 0, 0), [], fx=['doorface'], crack=1, dfrost=0, dfrost1=.45, au={'tension': 1, 'wind': .8, 'hb': .8, 'tick': .6})
V("Five forty. The hands slow. They stop. Frozen, mid-grab.", TD, 'acold', (1770, 420, 2.6, 2.6, 0, 0), [], fx=['doorface'], crack=1, dfrost=.45, dfrost1=.95, au={'tension': .7, 'wind': .7, 'silence': .7, 'drop_after': 1}, gap=.7)
V("You made it. But the lantern stayed under the baggage car. The nights are black now.", 'card', card=SUP(21, food(41500, 4), 'LOST: THE LANTERN · TOMÁS\'S FATHER'), au={'tension': .6, 'sad': .9, 'pops': 1})
CARD(C(t='day', n=30), 1.3)

# ================= DAY 30 — THE ROLL =================
V("Day thirty. The last chocolate bar, split three ways. Four a.m. Minus twenty-one. The coldest hour.", TXT, 'snight', (700, 700, 1.1, 1.25, 0, 0), [], fx=['snow'], au={'tension': .7, 'wind': .8}, day=30)
V("Tomás uncouples the car himself. He unscrews the link and lifts it off the hook.", TXT, 'snight', (830, 780, 2.0, 2.2, 0, 0), [TM(828, 1000, .85, 'lift', 0, 'det')], fx=['snow', 'breath'], bx=860, by=780, au={'tension': .8, 'metalcreak': 1, 'whoosh': .6, 'wind': .6})
V("Through the baggage car window, his father stands frozen, one hand on the glass.", 'txhd', 'snight', (1040, 640, 2.8, 3.0, 0, 0), [], fx=['snow'], au={'tension': .5, 'sad': 1, 'wind': .4})
V("Bye, Papá.", TXT, 'snight', fc_=fc(TM(828, 1000, .85, 'stand', 0, 'sad'), 3.2, 3.4), fx=['snow'], voice='tomas', au={'tension': .2, 'sad': 1}, gap=1.0)
V("You spin the handbrake wheel open. Nothing. Then a creak. And the dining car begins to roll.", TD, 'snight', (960, 600, 1.05, 1.15, 0, 0, 3), [Y(1500, 1000, 1.15, 'pull', 0, 'det'), NA(900, 1010, 1.1, 'sit', 0, 'fear'), TM(650, 1010, 1.1, 'sit', 0, 'sad')], au={'tension': 1, 'metalcreak': 1, 'wheel': 1, 'engine': .5, 'riser': .7})
V("Ten kilometers an hour. Twenty. Forty. You hold the brake at forty-five.", 'card', card=C(t='grade', title='4:05 A.M. · ROLLING', prog=.32, speed='45 km/h'), au={'tension': 1, 'engine': 1, 'wheel': .8, 'riser': .6})
V("The tunnel swallows you. Black. Then hands slap the windows on both sides.", TDT, 'sred', (960, 560, 1.05, 1.15, 0, 0, 6), [Y(1500, 1000, 1.15, 'pull', 0, 'fear'), NA(900, 1010, 1.1, 'sit', 0, 'fear'), TM(650, 1010, 1.1, 'sit', 0, 'fear')], fx=['slap'], au={'tension': 1, 'engine': 1, 'bangglass': 1, 'groan': 1, 'hb': 1}, flash='red')
V("Ninety seconds of black. Ana screams. Tomás is laughing and crying at once.", TDT, 'sred', (960, 640, 1.2, 1.3, 0, 0, 8), [Y(1500, 1000, 1.15, 'pull', 0, 'fear'), NA(900, 1010, 1.1, 'sit', 0, 'fear'), TM(650, 1010, 1.1, 'sit', 0, 'soft')], fx=['slap'], au={'tension': 1, 'engine': 1, 'hit': 1, 'bangglass': .8, 'scream': .4})
V("Then moonlight. Snowy fields. The valley.", TD, 'snight', (960, 560, 1.1, 1.0, 0, 0), [Y(1500, 1000, 1.15, 'stand', 0, 'soft'), NA(900, 1010, 1.1, 'sit', 0, 'soft'), TM(650, 1010, 1.1, 'sit', 0, 'soft')], au={'tension': .2, 'engine': .6, 'warm': 1, 'silence': .3}, gap=.6)
V("Four thirteen a.m. You stop at platform one. Exactly where your train should have stopped thirty days ago.", TS, 'snight', (960, 600, 1.0, 1.1, 0, 0), [Y(500, 1000, .9, 'stand', 0, 'det'), NA(650, 1000, .9, 'stand', 0, 'det'), TM(800, 1000, .9, 'stand', 0, 'soft')], fx=['snow'], au={'tension': .5, 'brake': .8, 'wind': .5})
V("The station is silent. Frozen. But the departure board is on.", TS, 'snight', (1470, 340, 2.0, 2.4, 0, 0), [], fx=['snow'], au={'tension': .9, 'mystery': 1, 'hum': .4})
V("Train seven-fourteen. Silverpeak. On time.", 'card', card=C(t='board', lines=['04:13  714  SILVERPEAK', ['ON TIME', '#7aff7a']]), au={'tension': .9, 'beep': .6, 'mystery': 1})
V("And under it, one more line.", 'card', card=C(t='board', lines=['04:13  714  SILVERPEAK', ['ON TIME', '#7aff7a'], ['ARRIVING · 3 PASSENGERS', '#ff5a4a', 1]], small='SERVICE CONTROL · SUMMIT STATION'), au={'tension': 1, 'beep': .8, 'riser': .9, 'hb': .8})
V("Somebody knew exactly how many of you would make it. Who's been counting? And what are they waiting for?", TS, 'sred', fc_=fc(Y(500, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), fx=['snow'], au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in an ice cave.", 'card', card=C(t='title', a='NEXT · THE ICE CAVE'), au={'tension': .5, 'mystery': 1})
V("Would you have let Tomás warm his father? Tell me below. And subscribe, so you're here for the next story.", 'card', card=C(t='chalk', msg=['WARM HIM', 'OR NOT?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
