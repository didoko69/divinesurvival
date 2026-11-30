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

# ================= COLD OPEN — DAY 30, 02:07 =================
V("Your breath is freezing on the glass. It's minus eighteen outside, and you can't feel your fingers.", SW, N, (1000, 540, 1.0, 1.1, 0, 0), [Y(430, 1070, 1.5, 'stand', 0, 'fear')], fx=SNOW, au={'tension': .8, 'wind': .9, 'mystery': .5})
V("Out in the snow, forty of them stand perfectly still. Frozen solid. Waiting for one degree of warmth.", SW, N, (1250, 480, 1.4, 1.7, 0, 0), fx=SNOW, au={'tension': .9, 'wind': .9, 'hb': .5})
V("Thirty days. One ski lodge. And one rule: don't let them thaw.", SX, N, (1000, 560, 1.0, 1.12, 0, 0), FROZEN, fx=BLIZ, au={'tension': .9, 'wind': 1, 'riser': .5})
V("Because the cold is the only thing keeping you alive. And right now, you smell smoke.", SW, N, fc_=fc(Y(560, 1000, 1.0, 'stand', 0, 'fear'), 2.3, 2.6), fx=SNOW, au={'tension': 1, 'hb': .8, 'wind': .6})
V("Upstairs, somebody has lit the fireplace.", SL, FR, (1500, 620, 1.3, 1.5, 0, 0), fx=['hearth'], au={'tension': 1, 'riser': .8, 'silence': .3, 'hit': .6}, gap=.5)
V("And outside, the nearest one's finger twitches.", SX, N, (1000, 760, 2.4, 2.8, 0, 0), [FZ(1000, 1010, 1.2, 0)], fx=BLIZ, au={'tension': 1, 'hb': 1, 'wind': .8}, gap=.4,
  cuts=[CUT(SX, N, (1000, 760, 2.8, 3.0, 0, 0), [Z(1000, 1010, 1.2, 'turn', 1, v=0, fz=1)], fx=BLIZ)])
V("Who lit it? And how long until they wake?", SW, 'sred', fc_=fc(Y(560, 1000, 1.0, 'stand', 0, 'fear'), 2.5, 2.8), au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.7, flash='red')
CARD(C(t='title', a='30 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. You work the ski rental desk at Silverpeak, the biggest resort in the valley. It's a normal Monday.", SX, D, (700, 600, 1.0, 1.12, 0, 0), [Y(1000, 1000, 1.0, 'stand', 1, 'det')], fx=SNOW, au={'wind': .5, 'tension': .3}, day=1)
V("At nine-forty, the resort radio says the outbreak has reached the valley. The only road down is full of them.", SX, D, (1250, 760, 1.2, 1.4, 0, 0), FAR, fx=SNOW, au={'tension': .8, 'wind': .5, 'groan': .5})
V("By noon, no buses have come. And the temperature starts to fall.", SX, 'sdusk', (900, 600, 1.0, 1.1, 0, 0), [Y(1000, 1000, 1.0, 'stand', 1, 'fear')], fx=BLIZ, au={'tension': .7, 'wind': 1})
V("Minus eight. Minus ten. Minus twelve. And on the road, the infected slow down.", 'card', card=C(t='therm', title='THE LINE', from_=-6, temp=-12, note='THEY SLOW DOWN'), au={'tension': .7, 'pops': 1})
V("One by one, they stop. Mid-step. Frost creeps over their faces, like someone pressed pause on the valley.", SX, D, (1250, 720, 1.3, 1.5, 0, 0), FROZEN[:6], fx=SNOW, au={'tension': .8, 'wind': .6, 'mystery': .6})
V("They aren't dead. Their eyes still move. They're only switched off, until the cold lets go.", SX, D, fc_=fcz(FZ(1100, 1000, 1.0, 2), 2.8, 3.1), fx=SNOW, au={'tension': .8, 'wind': .5})
V("Someone grabs your sleeve. A woman in a red jacket. Ruth. Ski patrol. Twenty winters on this mountain.", SL, D, (1000, 640, 1.2, 1.35, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'fear'), R(1000, 1000, 1.0, 'stand', 1, 'det')], au={'tension': .5, 'wind': .3, 'hum': .3})
V("Below minus ten, they freeze. Above it, they wake. Remember that number.", SL, D, fc_=fc(R(1000, 1000, 1.0, 'stand', 1, 'det'), 2.5, 2.7), voice='ruth', au={'tension': .5}, gap=.6)
V("There's also a nineteen-year-old lift operator named Finn, who is complaining that he can't feel his toes.", SL, D, (1100, 640, 1.2, 1.3, 0, 0), [Y(760, 1000, 1.0, 'stand', 0, 'det'), R(1000, 1000, 1.0, 'stand', 1, 'det'), F(1300, 1000, 1.0, 'stand', 1, 'soft')], au={'tension': .3, 'warm': .3})
V("Look on the bright side. If the world ends, at least we get a snow day.", SL, D, fc_=fc(F(1300, 1000, 1.0, 'stand', 1, 'soft'), 2.5, 2.7), voice='finn', au={'tension': .2, 'warm': .5}, gap=.5)
V("First problem: the cold.", 'card', card=C(t='prob', n=1, icon='therm', a='THE COLD', b='Minus ten is the line'), au={'tension': .7, 'hit': .8})
V("The lodge is warm inside. But warm walls leak heat. And any infected within three meters of one starts to thaw.", SL, D, (1000, 420, 1.7, 1.9, 0, 0), [R(1250, 1000, 1.0, 'point', 1, 'det')], au={'tension': .6, 'mystery': .5})
V("Rule one. No fire. No stove. No heater. Ever.", 'card', card=C(t='rule', n=1, icon='flame', a='NO FIRE', b='Warm walls wake them'), au={'tension': .7, 'hit': .8})
V("Rule two. Never scrape the frost off the windows. It's your insulation. And if it starts to melt, you run.", 'card', card=C(t='rule', n=2, icon='frost', a='LEAVE THE FROST', b='If it melts, they are waking'), au={'tension': .7, 'hit': .6})
V("Rule three. All three of you sleep in one inner room. Three bodies, three hundred watts, far from the outside walls.", 'card', card=C(t='rule', n=3, icon='bed', a='ONE INNER ROOM', b='Heat stays away from the walls'), au={'tension': .6, 'hit': .6})
V("Second problem: water.", 'card', card=C(t='prob', n=2, icon='drop', a='WATER', b='Every pipe is frozen solid'), au={'tension': .7, 'hit': .8})
V("Every tap is solid ice. The only water on the mountain is snow. And snow is mostly air.", SX, D, (800, 640, 1.2, 1.35, 0, 0), [Y(900, 1000, 1.0, 'crouch', 1, 'det')], fx=SNOW, au={'tension': .5, 'wind': .7})
V("Melting one liter takes four hundred and forty kilojoules. A hundred and five calories. From your own body.", 'card', card=C(t='math', title='SNOW MATH', lines=['1 LITER OF SNOW = 440 kJ', ['= 105 CAL OF YOU', '#c33a2f', 100], '3 people · 9 liters a day']), au={'tension': .6, 'pops': 1})
V("So you melt it inside your jacket, against your stomach. It is the most miserable job on the mountain.", SL, D, fc_=fc(Y(900, 1000, 1.0, 'stand', 0, 'sad'), 2.4, 2.6), au={'tension': .4, 'sad': .4})
V("Third problem: food.", 'card', card=C(t='prob', n=3, icon='can', a='FOOD', b='Three people. No supply line.'), au={'tension': .7, 'hit': .8})
V("The lodge kitchen has a walk-in freezer. Frozen food, in a frozen world. For once, the cold is on your side.", SK, D, (1000, 600, 1.0, 1.1, 0, 0), [Y(500, 1000, 1.0, 'stand', 0, 'det'), R(780, 1000, 1.0, 'stand', 0, 'soft'), F(1000, 1000, 1.0, 'stand', 0, 'soft')], au={'tension': .3, 'hum': .4})
V("Three hundred and forty-two thousand calories. And no way to get any more.", 'card', card=SUP(1, [['FOOD', 342000, ' cal', 'can', 10], wat(0)], 'LODGE FREEZER · DAY 1'), au={'tension': .6, 'pops': 1})
V("Cold burns thirty-eight hundred calories each. Eleven thousand four hundred a day. Three hundred forty-two thousand divided by that is exactly thirty days. Not one day more.", 'card', card=C(t='math', title='THE COUNTDOWN', lines=['342,000 ÷ 11,400', ['= 30 DAYS', '#c33a2f', 130], 'not one day more']), au={'tension': .8, 'pops': 1, 'riser': .4})
CARD(C(t='day', n=8), 1.4)

# ================= DAY 8 =================
V("Day eight. The nights are the worst. Minus twenty-two outside. The three of you sleep in a pile, in sleeping bags zipped together.", SL, N, (960, 780, 1.1, 1.25, 0, 0), [Y(640, 1000, 1.0, 'sleep', 0, 'soft'), R(960, 1000, 1.0, 'sleep', 0, 'soft'), F(1280, 1000, 1.0, 'sleep', 0, 'soft')], au={'tension': .3, 'wind': .6, 'sad': .4}, day=8)
V("Ruth keeps one photo inside her glove. Her husband, Marc, also ski patrol. He went down to the valley on day one, to get their kids.", SL, N, fc_=fc(R(960, 1000, 1.0, 'sit', 0, 'sad'), 2.4, 2.6), au={'tension': .3, 'sad': .8}, gap=.6)
V("Finn slides half a chocolate bar across the floor. Cold weather ration, he whispers. Don't tell Ruth. She already knows.", SL, N, (1000, 760, 1.4, 1.55, 0, 0), [F(1180, 1000, 1.0, 'reach', 0, 'soft'), Y(860, 1000, 1.0, 'sit', 1, 'soft')], au={'tension': .2, 'warm': .6, 'sad': .4}, gap=.6)
CARD(C(t='day', n=11), 1.4)

# ================= DAY 11 — THE WARM WIND =================
V("Day eleven. The wind changes. A warm wind, from the south. Ruth calls it a chinook, and her face goes white.", SX, D, (800, 600, 1.1, 1.25, 0, 0), [R(1000, 1000, 1.0, 'lookup', 1, 'fear')], fx=['snow'], au={'tension': .8, 'wind': 1}, day=11)
V("Minus fourteen. Minus eleven. Minus nine.", 'card', card=C(t='therm', title='THE LINE', from_=-14, temp=-9, note='THEY ARE WAKING'), au={'tension': 1, 'hb': .8, 'riser': .8})
V("Outside, the nearest one lifts his head. Frost cracks off his neck like broken glass.", SX, N, (1000, 760, 2.4, 2.8, 0, 0), [Z(1000, 1010, 1.2, 'turn', 1, v=0, fz=1)], fx=BLIZ, au={'tension': 1, 'hit': .6, 'hb': 1, 'wind': .6})
V("Open everything! Doors, windows, vents! Make this place as cold as the sky!", SL, D, fc_=fc(R(1000, 1000, 1.0, 'stand', 1, 'fear'), 2.7, 3.0), voice='ruth', au={'tension': 1, 'hit': .6}, gap=.2)
V("You tear the shutters off. Snow pours into the great room. The temperature inside drops six degrees in nine minutes.", SL, D, (960, 640, 1.0, 1.2, 0, 3), [Y(700, 1000, 1.0, 'push', 0, 'fear'), F(1100, 1000, 1.0, 'push', 0, 'fear'), R(1350, 1000, 1.0, 'run', 1, 'fear', mv=-60)], fx=BLIZ, au={'tension': 1, 'wind': 1, 'run': .6})
V("It's the longest night of your life. Minus nine inside your sleeping bag. Your teeth ache. And all you can do is shiver.", SL, N, (960, 780, 1.2, 1.35, 0, 0), [Y(640, 1000, 1.0, 'sleep', 0, 'fear'), R(960, 1000, 1.0, 'sleep', 0, 'fear'), F(1280, 1000, 1.0, 'sleep', 0, 'fear')], fx=SNOW, au={'tension': .6, 'wind': .9, 'sad': .5})
V("Shivering burns calories. That night costs you half a day of food. Two hundred twenty-two thousand left.", 'card', card=SUP(12, [['FOOD', 222000, ' cal', 'can', 7], wat(0)], 'SHIVERING COST HALF A DAY'), au={'tension': .7, 'pops': 1})
V("By dawn the wind dies. And in the snow, they go still again. One of them is a little closer to the door than before.", SX, D, (1000, 700, 1.2, 1.4, 0, 0), FROZEN[:4] + [FZ(820, 1010, 1.1, 3)], fx=SNOW, au={'tension': .8, 'wind': .4, 'mystery': .6})
CARD(C(t='day', n=15), 1.4)

# ================= DAY 15 — MARC =================
V("Day fifteen. Your turn at the thermometer. You scratch a tiny peephole in the frost. Just one. Just to see.", SW, D, fc_=fc(Y(560, 1000, 1.0, 'peek', 0, 'det'), 2.2, 2.4), fx=SNOW, au={'tension': .5, 'wind': .5}, day=15)
V("And twelve meters from the door, between two frozen infected, you see a red jacket.", SW, D, (1500, 640, 1.5, 1.8, 0, 0), [Z(1500, 800, .6, 'still', 1, v=3, fz=1, marc=1)], fx=SNOW, au={'tension': .8, 'mystery': .7})
V("A patrol jacket. And a name tape you can read from here. M. A. R. C.", SW, D, (1500, 680, 3.0, 3.3, 0, 0), [Z(1500, 800, .6, 'still', 1, v=3, fz=1, marc=1)], au={'tension': .9, 'hit': .6, 'riser': .6})
V("Ruth is right behind you. She doesn't scream. She just lays her glove flat against the frost.", SW, D, (900, 600, 1.2, 1.3, 0, 0), [Y(480, 1000, 1.0, 'stand', 0, 'sad'), R(700, 1000, 1.0, 'reach', 0, 'sad')], au={'tension': .5, 'sad': .8}, gap=.5)
V("He came back for us. Eleven steps from the door. And he didn't make it.", SW, D, fc_=fc(R(700, 1000, 1.0, 'stand', 0, 'sad'), 2.5, 2.7), voice='ruth', au={'tension': .3, 'sad': .8}, gap=.7)
V("Then she says the thing that changes everything. He's not dead. And there is one room in this lodge as cold as the mountain.", SL, D, (1000, 640, 1.3, 1.45, 0, 0), [R(900, 1000, 1.0, 'point', 0, 'det'), Y(1250, 1000, 1.0, 'stand', 1, 'fear')], au={'tension': .7, 'mystery': .8})
V("The walk-in freezer. Minus twenty-five, with no power at all. The one place where Marc could stay paused.", SK, D, (1340, 560, 1.3, 1.5, 0, 0), au={'tension': .7, 'hum': .5, 'mystery': .8})
V("Rule four. Nobody goes outside alone. And nobody goes outside warm.", 'card', card=C(t='rule', n=4, icon='skull', a='NEVER ALONE', b='Never warm. Never fast.'), au={'tension': .7, 'hit': .8})
CARD(C(t='day', n=20), 1.4)

# ================= DAY 20 — THE RESCUE =================
V("Day twenty. Minus twenty-one. The coldest night yet, which is exactly why Ruth picked it.", SX, N, (850, 640, 1.1, 1.25, 0, 0), [Y(700, 1000, 1.0, 'stand', 1, 'det'), R(560, 1000, 1.0, 'stand', 1, 'det'), F(420, 1000, 1.0, 'stand', 1, 'fear')] + FROZEN[3:6], fx=BLIZ, au={'tension': .7, 'wind': 1}, day=20)
V("A sled. Three people. Eleven steps through forty statues that would wake if you were any warmer.", SX, N, (1200, 700, 1.1, 1.3, 0, 0), [Y(1000, 1000, 1.0, 'crouchwalk', 0, 'fear', mv=20), R(880, 1000, 1.0, 'crouchwalk', 0, 'det', mv=20)] + FROZEN, fx=BLIZ, au={'tension': .9, 'stepssoft': .8, 'wind': .8})
V("Your body is thirty-seven degrees. Every step, you're a tiny fire walking past forty sleeping wolves.", SX, N, fc_=fc(Y(1000, 1000, 1.0, 'crouchwalk', 0, 'fear'), 2.4, 2.7), fx=BLIZ, actors=[FZ(1180, 1000, 1.0, 1)], au={'tension': 1, 'hb': .9, 'wind': .6})
V("You stop breathing as you pass the first one. His eyes are open. They follow you. But nothing else moves.", SX, N, fc_=fcz(Z(1100, 1000, 1.0, 'turn', 1, v=2, fz=1), 2.8, 3.1), fx=BLIZ, au={'tension': 1, 'hb': 1, 'silence': .3}, gap=.6)
V("Ruth reaches Marc. Frost on his eyebrows. Ice in his hair. She doesn't cry. She just says his name, once.", SX, N, (1300, 760, 1.5, 1.7, 0, 0), [R(1180, 1000, 1.0, 'kneel', 0, 'sad'), Z(1330, 1000, 1.0, 'still', 1, v=3, fz=1, marc=1)], fx=BLIZ, au={'tension': .5, 'sad': .8, 'wind': .5}, gap=.6)
V("Eleven steps back. The longest of your life. Door closed. Frost untouched. Rule two, intact.", SX, N, (700, 700, 1.1, 1.2, 0, 0), [Y(760, 1000, 1.0, 'run', 1, 'fear', mv=-60), F(900, 1000, 1.0, 'pull', 1, 'fear', mv=-60)], fx=BLIZ, au={'tension': 1, 'run': .5, 'wind': 1})
V("By midnight, Marc lies in the freezer, white with frost, perfectly still. Ruth sits beside him until dawn. You let her.", SK, N, (1000, 760, 1.4, 1.55, 0, 0), [R(1180, 1000, 1.0, 'sit', 0, 'sad'), Z(1480, 1000, 1.0, 'sleep', 0, v=3)], au={'tension': .2, 'sad': .9, 'hum': .3}, gap=.8)
V("Whatever happens now, he's not standing in the snow anymore.", SK, N, fc_=fc(F(900, 1000, 1.0, 'stand', 0, 'soft'), 2.5, 2.7), voice='finn', au={'tension': .2, 'sad': .8}, gap=.8)
CARD(C(t='day', n=21), 1.4)

# ================= DAY 21 — THE RADIO =================
V("Day twenty-one. Ruth's old patrol radio hasn't made a sound in three weeks. Tonight, it's minus twenty.", SL, N, (1000, 700, 1.3, 1.45, 0, 0), [Y(700, 1000, 1.0, 'radio', 0, 'det'), R(1000, 1000, 1.0, 'stand', 1, 'det')], au={'tension': .6, 'wind': .5, 'static': .2}, day=21)
V("It crackles. A voice. A child, very faint. Is anyone there? It's so cold.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .6}, voice='eli', gap=.5)
V("Then the thermometer climbs to minus nineteen. And the voice is gone.", 'card', card=C(t='therm', dark=1, title='THE VOICE', from_=-20, temp=-19, note='ONLY AT MINUS TWENTY'), au={'tension': .8, 'static': .5, 'drop_after': 1}, gap=.6)
V("It only speaks at minus twenty. Ruth writes it on the wall in grease pencil. Whoever it is, they're high on the mountain.", SL, N, (1000, 640, 1.2, 1.35, 0, 0), [R(1100, 1000, 1.0, 'point', 1, 'det'), Y(800, 1000, 1.0, 'stand', 0, 'fear')], au={'tension': .7, 'mystery': .9})
CARD(C(t='day', n=28), 1.4)

# ================= DAY 28 — FINN =================
V("Day twenty-eight. Finn goes out for snow. And doesn't come back.", SX, D, (800, 620, 1.1, 1.2, 0, 0), [Y(900, 1000, 1.0, 'lookup', 1, 'fear'), R(700, 1000, 1.0, 'stand', 1, 'fear')], fx=BLIZ, au={'tension': .8, 'wind': 1}, day=28)
V("You find him in a drift, two hundred meters out. He's stopped shivering. That is the worst sign there is.", SX, D, (1000, 760, 1.3, 1.5, 0, 0), [F(1180, 1000, 1.0, 'fallen', 0, 'sad'), Y(900, 1000, 1.0, 'kneel', 0, 'fear')], fx=BLIZ, au={'tension': 1, 'wind': 1, 'hb': .7})
V("Thirty-two degrees, core temperature. Below thirty, his heart can stop.", 'card', card=C(t='math', title='CORE TEMPERATURE', lines=[['32 °C', '#2a6ab0', 190], 'below 30 °C: the heart can stop']), au={'tension': .9, 'pops': 1, 'hb': .6})
V("You drag him back, past forty statues. Ruth wraps him in every blanket in the building. It isn't enough. He needs real heat.", SL, N, (960, 800, 1.2, 1.35, 0, 0), [F(900, 1000, 1.0, 'sleep', 0, 'sad'), R(1160, 1000, 1.0, 'kneel', 1, 'fear'), Y(640, 1000, 1.0, 'stand', 0, 'fear')], au={'tension': .8, 'sad': .6})
V("Rule one. No fire. Ever. You look at Ruth. Ruth looks at the fireplace.", SL, N, (1300, 640, 1.2, 1.4, 0, 0), [R(1250, 1000, 1.0, 'stand', 1, 'sad')], au={'tension': .9, 'riser': .6}, gap=.6)
CARD(C(t='day', n=30), 1.4)

# ================= DAY 30 — THE FIRE =================
V("Day thirty. Two-oh-seven in the morning. Which brings you back to the window. And the smoke.", SW, N, fc_=fc(Y(560, 1000, 1.0, 'stand', 0, 'fear'), 2.3, 2.6), fx=SNOW, au={'tension': .8, 'hb': .8, 'wind': .5}, day=30)
V("You run upstairs. Ruth is on her knees at the hearth. The fire is already roaring. Finn lies beside it, color coming back to his face.", SL, FR, (1200, 720, 1.1, 1.25, 0, 0), [R(1420, 1000, 1.0, 'kneel', 1, 'sad'), F(1200, 1000, 1.0, 'sleep', 0, 'soft'), Y(700, 1000, 1.0, 'stand', 0, 'fear')], fx=['hearth'], au={'tension': .8, 'fire': .8, 'warm': .5})
V("I'm sorry. I couldn't. He's nineteen.", SL, FR, fc_=fc(R(1420, 1000, 1.0, 'kneel', 1, 'sad'), 2.5, 2.7), fx=['hearth'], voice='ruth', au={'tension': .5, 'sad': .8, 'fire': .5}, gap=.7)
V("She's right. Thirty-three degrees. Thirty-four. Finn opens his eyes. And outside, the stone chimney has started to warm the wall.", SL, FR, (1500, 600, 1.3, 1.5, 0, 0), fx=['hearth'], au={'tension': .8, 'fire': .8, 'hb': .6})
V("Stone holds heat. Four minutes, Ruth says, before the nearest ones wake.", 'card', card=C(t='math', title='THE WALL', lines=['NEAREST: 3 m FROM THE WALL', ['WAKE-UP: 4 MINUTES', '#c33a2f', 100], 'and the chimney is warming']), au={'tension': 1, 'pops': 1, 'riser': .8, 'tick': .8})
V("There's no water to put it out. But there is a mountain of snow, and a tarp.", SL, FR, (900, 640, 1.2, 1.35, 0, 0), [Y(800, 1000, 1.0, 'point', 1, 'fear'), R(1350, 1000, 1.0, 'stand', 1, 'fear')], fx=['hearth'], au={'tension': 1, 'fire': .8, 'hb': .8})
V("You drag it across the floor. Finn, half-dead, holds the door. Ruth shovels. Snow hits the flames with a scream of steam.", SL, FR, (1300, 700, 1.2, 1.4, 0, 2), [Y(900, 1000, 1.0, 'pull', 1, 'fear'), R(1380, 1000, 1.0, 'push', 1, 'fear'), F(600, 1000, 1.0, 'stand', 0, 'fear')], fx=['hearth', 'steam'], au={'tension': 1, 'fire': 1, 'hit': .8, 'strain': .6})
V("Hiss. Smoke. And then, darkness. The fire is out. It burned for two minutes and forty seconds.", SL, N, (1500, 700, 1.1, 1.2, 0, 0), fx=['steam'], au={'tension': .8, 'silence': .6, 'drop': 1}, gap=.7)
V("But the wall is still warm. And at the back of the crowd, six of them have started to move.", SX, 'sred', (1300, 760, 1.2, 1.4, 0, 0), FROZEN[:5] + SIX(1300, -60), fx=BLIZ, au={'tension': 1, 'groan': .8, 'hb': 1, 'wind': .7}, flash='red')
V("They don't run. They shuffle, stiff as old men with no coats. They reach the wall, and stand there. Listening.", SX, 'sred', (800, 760, 1.4, 1.6, 0, 0), [Z(700 + i * 110, 1000, 1.0, 'sniff', 1, v=i, mv=-10) for i in range(5)], fx=BLIZ, au={'tension': 1, 'groan': .6, 'hb': 1, 'silence': .3})
V("Nobody breathes. Ruth presses her palm to the frost on the window. It's already starting to melt.", SW, 'sred', (900, 600, 1.2, 1.3, 0, 0), [Y(470, 1000, 1.0, 'stand', 0, 'fear'), R(680, 1000, 1.0, 'reach', 0, 'fear')], fx=['drip'], au={'tension': 1, 'hb': 1, 'drip': .8})
V("Minus eighteen. Minus twenty. The mountain takes its heat back, one degree at a time.", 'card', card=C(t='therm', dark=1, title='THE LINE', from_=-12, temp=-21, note='THEY FREEZE AGAIN'), au={'tension': .8, 'wind': .8})
V("The six at the wall slow down. Their heads drop. And they freeze again, a meter from the glass.", SX, N, (850, 760, 1.4, 1.5, 0, 0), [FZ(700, 1000, 1.0, 0), FZ(820, 1010, 1.0, 1), FZ(940, 1000, 1.0, 2), FZ(1060, 1010, 1.0, 3)], fx=BLIZ, au={'tension': .8, 'silence': .4, 'wind': .8}, gap=.7)
V("But the fire cost you. Five thousand seven hundred calories left. Half a day of food.", 'card', card=C(t='math', title='DAY 30', lines=['FOOD LEFT: 5,700 CAL', ['= HALF A DAY', '#c33a2f', 120], 'six of them, a meter from the glass']), au={'tension': .8, 'pops': 1})
V("Then, at exactly minus twenty-two, the radio on the table crackles.", SL, N, (700, 760, 1.5, 1.7, 0, 0), [Y(640, 1000, 1.0, 'stand', 0, 'fear'), R(900, 1000, 1.0, 'stand', 1, 'fear')], au={'tension': 1, 'static': .7, 'hb': .8, 'riser': .6}, gap=.5)
V("It isn't the child this time. A woman's voice. Calm. Almost kind. Ruth. Finn. And you. Don't light another fire.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), au={'tension': 1, 'static': 1, 'mystery': 1, 'hit': .6}, voice='summit', gap=.5)
V("The valley thaws on day forty-five. All of it, at once. Come up the mountain before then. The cable car is still running.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), au={'tension': 1, 'static': .8, 'mystery': 1, 'riser': .6}, voice='summit', gap=.6)
V("Fifteen days. Twenty-eight hundred meters up. And one cable car between you and the summit tower.", 'card', card=C(t='smap', title='SILVERPEAK · THE MOUNTAIN'), au={'tension': .8, 'pops': 1, 'wind': .6})
V("Ruth stares at the radio. Finn stares at you. Because nobody in this lodge ever said their names on the air.", SL, N, (960, 640, 1.2, 1.35, 0, 0), [Y(700, 1000, 1.0, 'stand', 0, 'fear'), R(940, 1000, 1.0, 'stand', 0, 'fear'), F(1180, 1000, 1.0, 'stand', 1, 'fear')], au={'tension': .9, 'hb': .8, 'mystery': .8})
V("So how does the voice on the mountain know them? And how does it know the day the whole valley wakes up?", SL, 'sred', fc_=fc(Y(700, 1000, 1.0, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days in a cable car.", 'card', card=C(t='title', a='NEXT · THE CABLE CAR'), au={'tension': .5, 'mystery': 1})
V("Would you have lit the fire to save Finn? Tell me in the comments. And subscribe, so you're here when the cable car starts to move.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'HAVE LIT IT?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
