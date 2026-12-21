# S2E18 — "Zombie Outbreak: 30 Days Trapped In A Mountain Tunnel"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
GS = lambda x, y=1000, s=1.5, p='stand', f=0, e='det', **k: A('gus', x, y, s, p, f, e, **k)
TL = lambda x, y=1000, s=1.15, p='stand', f=0, e='soft', **k: A('tilda', x, y, s, p, f, e, **k)
S = []
def V(text, env, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, cuts=None, **kw):
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
au = lambda **k: k
RCPT = lambda title, lines, note=None, hi=None: C(t='receipt', title=title, lines=lines, note=note, hi=hi)
THERM = lambda title, a, b, note=None: C(t='therm', title=title, from_=a, temp=b, note=note, dark=1)
N = 'snight'

# ================= COLD OPEN — DAY 14 =================
V("Twelve lights are walking toward you, down a mile of black tunnel.", 'ktw', N, (960, 600, 1.0, 1.3, 0, 0), au=au(tension=1, hb=.8, sting=.7, wind=.4, stepsmany=.6), day=14, flash='white')
V("Every one is a headlamp, strapped to the head of a dead man.", 'ktn', N, (960, 620, 1.0, 1.25, 0, 0), au=au(tension=1, hb=1, mystery=.8, groan=.5), flash='red')
V("The dead freeze below minus ten. Warm them, and they wake. Tonight, this tunnel just crossed the line.", 'card', card=THERM('KALTWAND TUNNEL', -14, -10, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1))
V("Beside you, eight-year-old Tilda grips your sleeve. The first light in the line is her father's.", 'ktw', N, (1100, 760, 1.1, 1.4, 0, 0), [Y(640, 1060, 1.6, 'scared', 0, 'fear'), TL(1020, 1060, 1.3, 'scared', 1, 'fear')], au=au(tension=1, sting=.6, hb=1, sad=.4))
V("Papa's lamp is still on.", 'ktw', N, (1020, 800, 1.9, 2.1, 0, 0), [TL(1020, 1060, 1.3, 'scared', 1, 'fear')], voice='tilda', au=au(sad=.9, tension=.8, silence=.4), gap=.6)
V("A headlamp dies in thirty hours. These have burned for five days. Somebody has been changing their batteries.", 'ktw', N, (960, 600, 1.0, 1.5, 0, 0, 3), au=au(tension=1, hb=1, mystery=1, riser=.7), gap=.5)
V("And in six minutes, the first one reaches you.", 'ktn', N, (960, 640, 1.0, 1.3, 0, 0, 6), au=au(tension=1, hb=1, riser=1, groan=.7, stepsmany=.8), flash='red', gap=.6)
CARD(C(t='title', a='13 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You work nights in the control room of the Kaltwand Tunnel. Three point two kilometres of road, straight through a mountain.", 'kt0', N, (960, 600, 1.0, 1.2, 0, 0), [Y(900, 1060, 1.7, 'walk', 0, 'soft', mv=40)], au=au(tension=.4, wind=.5, stepssoft=1), day=1)
V("The tunnel.", 'card', card=RCPT('KALTWAND TUNNEL', ['LENGTH ....... 3,200 m', 'VEHICLES ........ 31', 'PEOPLE .......... 63', 'SHAFT 2 ...... KM 1.6'], note='ONE ROAD · TWO ENDS', hi=3), au=au(tension=.4, tick=1))
V("At ten to two in the morning, soldiers drop a steel gate across the south end, to keep the valley's dead out.", 'kgs', N, (960, 600, 1.0, 1.2, 0, 0), au=au(engine=.9, slam=1, tension=.8, riser=.4))
V("Fifteen minutes later, an avalanche buries the north end. Sixty-three people, trapped between a gate and a wall of snow.", 'kgn', N, (960, 580, 1.0, 1.25, 0, 0, 4), fx=['snow'], au=au(tension=1, hit=1, wind=.8, groan=.5, hb=.7), flash='white')
V("Twenty-one of them were bitten. Outside, it's minus twenty-two, and a ventilation shaft pulls that cold down into the tunnel. Minus fourteen, all winter. The bitten turn. And then they freeze, where they stand.", 'kt0', N, (960, 620, 1.0, 1.3, 0, 0), au=au(tension=1, silence=.6, creak=1, mystery=.6, wind=.4))
V("Eight-year-old Tilda slept through all of it, in a bunk in Refuge Four. Her father, Anders, runs the night maintenance crew. Twelve men. Twelve headlamps.", 'kref', N, (900, 700, 1.0, 1.25, 0, 0), [TL(1000, 1040, 1.25, 'sit', 0, 'sad')], au=au(sad=.7, tension=.5, warm=.3))
V("At one in the morning, he kissed her forehead. Ten minutes, kid. Then he went to fix a broken light, deep in the tunnel.", 'kref', N, (800, 760, 1.4, 1.65, 0, 0), [TL(1000, 1040, 1.25, 'sit', 0, 'sad')], au=au(sad=1, warm=.4, silence=.3))
V("He said ten minutes.", 'kref', N, (1000, 800, 1.9, 2.1, 0, 0), [TL(1000, 1040, 1.25, 'sit', 0, 'sad')], voice='tilda', au=au(sad=1, silence=.4), gap=.7)
V("Gus finds you at dawn. Sixty-one, a trucker, a red cap with ear flaps, and a truck full of rye bread and tinned beans. He calls the truck Brigitte.", 'kref', N, (1000, 700, 1.0, 1.2, 0, 0), [GS(800, 1040, 1.5, 'stand', 0, 'soft'), Y(1300, 1040, 1.5, 'stand', 1, 'det'), TL(1000, 1040, 1.25, 'sit', 0, 'sad')], au=au(warm=.5, tension=.4, wind=.3))
V("Brigitte has never once asked where I've been, kid. Best marriage I ever had.", 'kref', N, (800, 760, 1.5, 1.7, 0, 0), [GS(800, 1040, 1.5, 'stand', 0, 'soft')], voice='gus', au=au(warm=.8, tension=.2), gap=.5)

# ================= DAY 2 — NUMBERS + RULES =================
V("First problem: cold. Minus fourteen, day and night. Refuge Four has a fire door, a pile of foil blankets, and a heater you will never switch on.", 'kref', N, (1500, 740, 1.1, 1.3, 0, 0), au=au(tension=.5, wind=.5, warm=.3), day=2)
V("Second problem: food. Gus's truck, plus thirty-one trunks. One hundred and ninety-two thousand calories. Sixty-four hundred a day, for three. Thirty days, with nothing to spare.", 'card', card=C(t='sup', day=2, rows=[['FOOD', 192000, ' cal', 'can', 10], ['DAYS', 30, '', 'can', 10]], note='3 PEOPLE · 6,400 A DAY'), au=au(tension=.5, pops=1))
V("Third problem: them. Sixty-three frozen people, still in the road. And a frozen person only needs one thing to wake. Warmth.", 'kt0', N, (1300, 760, 1.0, 1.5, 0, 0), au=au(tension=.9, mystery=.8, creak=.8, hb=.6))
V("One. Nothing warm. No heater, no engine, no flame.", 'card', card=C(t='rule', n=1, icon='frost', a='NOTHING WARM', b='Not even a hot drink.'), au=au(tension=.6, hit=.8))
V("Two. Rope in your hand, always. The road is black ice, and the dead make no sound.", 'card', card=C(t='rule', n=2, icon='therm', a='ROPE IN HAND', b='Black ice. One slip, one echo.'), au=au(tension=.6, hit=.8))
V("Three. Count the batteries every morning. Forty-eight cells run the torch, the radio, and the only clock.", 'card', card=C(t='rule', n=3, icon='can', a='COUNT THE CELLS', b='48 of them. Every one matters.'), au=au(tension=.6, hit=.8))
CARD(C(t='day', n=3), 1.0)

# ================= DAY 3-5 — HEART + THE TEMPERATURE =================
V("Day three. Gus finds a chocolate bar in a glove box. The last one in the whole tunnel. Tilda cuts it in three, with his pocketknife, perfectly equal.", 'kref', N, (1000, 760, 1.2, 1.45, 0, 0), [GS(700, 1040, 1.5, 'stand', 0, 'soft'), TL(1100, 1040, 1.25, 'lift', 1, 'soft')], au=au(warm=1, tension=.2, tapping=.4), day=3)
V("Papa says nobody eats until everyone has a piece.", 'kref', N, (1100, 780, 1.9, 2.1, 0, 0), [TL(1100, 1040, 1.25, 'stand', 1, 'soft')], voice='tilda', au=au(warm=.8, sad=.4, silence=.3), gap=.6)
V("Every noon, Gus writes the tunnel's temperature on the wall in marker. Minus fourteen. Minus fourteen. Minus thirteen point seven.", 'card', card=THERM('THE TUNNEL · DAY 5', -14, -13.7, 'CREEPING UP'), au=au(tension=.6, tick=1), day=5)
V("The rock inside a mountain is eight degrees all year, he says. The shaft only just holds it back. Three-tenths of a degree a day.", 'kref', N, (800, 720, 1.2, 1.45, 0, 0), [GS(800, 1040, 1.5, 'point', 0, 'det')], au=au(tension=.6, tick=.6, wind=.3))
V("Minus ten, by day fourteen. After that, kid, this whole road wakes up.", 'kref', N, (800, 780, 1.6, 1.8, 0, 0), [GS(800, 1040, 1.5, 'stand', 0, 'fear')], voice='gus', au=au(tension=1, sting=.6, silence=.4, hb=.7), gap=.7)
CARD(C(t='day', n=6), 1.0)

# ================= DAY 6-8 — THE MISSING BATTERIES + PLAN ONE =================
V("Day six. Gus counts the batteries. Twenty-nine. It should be thirty-three.", 'card', card=RCPT('BATTERY COUNT', ['DAY 1 ............. 48', 'USED, 3 A DAY .... 15', 'SHOULD BE ........ 33', 'COUNTED ........... 29'], note='FOUR MISSING', hi=3), au=au(tension=.8, tick=1, hb=.6), day=6)
V("Four gone in one night. Gus looks at you. You look at Gus. Neither of you took them. Tilda keeps her eyes on her boots.", 'kref', N, (960, 720, 1.1, 1.3, 0, 0), [GS(600, 1040, 1.5, 'stand', 0, 'det'), Y(1300, 1040, 1.5, 'stand', 1, 'det'), TL(960, 1040, 1.25, 'sit', 0, 'sad')], au=au(tension=1, mystery=.8, silence=.4, hb=.7))
V("Day eight. Fifteen left. Twelve gone in three nights, and nobody has touched the food. Whoever it is, they only want batteries.", 'kref', N, (1500, 700, 1.1, 1.35, 0, 0), au=au(tension=.8, mystery=1, tick=.8), day=8)
V("Plan one: climb out. Shaft Two, at kilometre one point six, has a service ladder. Three hundred and ten metres straight up, to the top of the mountain.", 'ksh', N, (960, 540, 1.0, 1.2, 0, 0), au=au(tension=.6, wind=.9, riser=.4))
V("It's six hundred metres of black ice to get there. You leave at three in the morning, rope round your waist, with Tilda asleep on her bunk.", 'kt0', N, (960, 640, 1.0, 1.3, 0, 0), [Y(1150, 1060, 1.5, 'crouchwalk', 0, 'fear', mv=-50), GS(1500, 1060, 1.6, 'crouchwalk', 0, 'fear', mv=-50)], au=au(tension=1, stepssoft=1, hb=.8, wind=.5, silence=.3))
V("At the foot of the ladder, the wind from the shaft is minus twenty-two. Your fingers go white in ninety seconds. Gus climbs nine metres. Then the rungs are solid ice, and his glove is gone, falling three hundred metres, and you never hear it land.", 'ksh2', N, (960, 600, 1.0, 1.25, 0, 0, 3), [Y(560, 1040, 1.5, 'lookup', 0, 'fear'), GS(1340, 1040, 1.6, 'scared', 1, 'fear')], fx=['snow'], au=au(tension=1, wind=1, hb=.9, creak=.8, riser=.6))
V("Plan one is dead. And as you turn back, Gus grabs your arm.", 'ksh2', N, (1340, 760, 1.5, 1.8, 0, 0), [GS(1340, 1040, 1.6, 'point', 1, 'fear')], au=au(tension=1, sting=.8, hb=1, silence=.4), gap=.5)
V("Down the tunnel, four hundred metres south, there are lights. Twelve small yellow dots, in a row. All on heads.", 'kt1', N, (960, 580, 1.2, 1.9, 0, 0), au=au(tension=1, mystery=1, sting=1, hb=1, silence=.4), flash='red')

# ================= DAY 9 — THE TWIST =================
V("Anders's crew. Their headlamps are on. And between you and them, a small figure in a teal parka is kneeling in the road.", 'ktc', N, (960, 660, 1.0, 1.4, 0, 0), [TL(1180, 1050, 1.5, 'crouch', 1, 'sad')], au=au(tension=1, hb=1, mystery=.8, silence=.4, stepssoft=.6), day=9)
V("I couldn't leave him in the dark.", 'kface', N, (900, 560, 1.0, 1.1, 0, 0), [TL(1500, 1080, 2.3, 'stand', 1, 'sad')], voice='tilda', au=au(sad=1, silence=.5, mystery=.5), gap=.7)
V("Five nights in a row, she's walked here alone. Six hundred metres each way, on black ice, with a battery from the box. One fresh cell for every light.", 'ktc', N, (960, 680, 1.0, 1.35, 0, 0), [TL(1180, 1050, 1.5, 'crouch', 1, 'sad')], au=au(sad=.9, tension=.7, mystery=.6, warm=.2))
V("Papa says the lamp is how he finds his way home.", 'kface', N, (900, 560, 1.4, 1.6, 0, 0), [TL(1500, 1080, 2.3, 'stand', 1, 'sad')], voice='tilda', au=au(sad=1, silence=.5), gap=.6)
V("Gus bends over Anders's face. The frost around his lamp has melted into a clean, wet ring. And under it, one eyelid is twitching.", 'kface2', N, (900, 520, 1.2, 1.7, 0, 0, 3), au=au(tension=1, sting=1, hb=1, silence=.4, drip=.6), flash='red')
V("You don't take her batteries. She would only walk there again. But Gus does the sums on the wall, in marker. Minus eleven point three today. A battery pack on a head is a hot-water bottle. Anders wakes first. Everyone else, on day fourteen.", 'kref', N, (800, 740, 1.1, 1.35, 0, 0), [GS(800, 1040, 1.5, 'point', 0, 'det'), Y(1250, 1040, 1.5, 'stand', 1, 'soft')], au=au(tension=.8, warm=.4, tick=.6), day=10)

# ================= DAY 10-13 — PLAN TWO =================
V("Plan two. Fan Seven hangs from the roof above the shaft. When it blows, it drags the shaft's minus twenty-two down the whole tunnel, and refreezes everything, for weeks.", 'kfan', N, (960, 500, 1.0, 1.25, 0, 0), au=au(tension=.6, engine=.5, wind=.7, riser=.4))
V("One problem. It eats twenty-two kilowatts, and the power is dead. Ten car batteries, chained in a row, give twenty minutes of wind. Twenty minutes is enough.", 'card', card=C(t='sup', day=10, rows=[['BATTERIES', 0, ' / 10', 'can', 10], ['WIND', 20, ' min', 'frost', 20]], note='FAN SEVEN · 22 KW'), au=au(tension=.6, pops=1))
V("Every one of them sits under the bonnet of a frozen car, with a frozen driver at the wheel. For three nights, you and Gus take them one by one. Every latch screams.", 'kcar', N, (960, 600, 1.0, 1.3, 0, 0), [Y(1560, 1060, 1.6, 'lift', 1, 'fear')], au=au(tension=1, creak=1, strain=.7, hb=.8, silence=.3), day=11)
V("Day twelve. In the car beside the battery you need, the driver's finger lifts off the wheel. Gus checks the thermometer twice. Minus ten point four.", 'kcar2', N, (1000, 560, 1.2, 1.7, 0, 0), au=au(tension=1, sting=1, hb=1, silence=.5, tick=1), day=12, flash='red')
V("It's exactly what I said, kid. We just ran out of days.", 'kref', N, (800, 780, 1.6, 1.8, 0, 0), [GS(800, 1040, 1.5, 'stand', 0, 'fear')], voice='gus', au=au(tension=.8, silence=.5, sad=.3), gap=.6)
V("Day thirteen. Nine batteries. One left. And the last one is in a Volvo at kilometre one point nine, right beside the crew.", 'ktc', N, (960, 660, 1.0, 1.35, 0, 0), au=au(tension=1, mystery=.8, hb=.8, silence=.3), day=13)
CARD(C(t='day', n=14), 1.0)

# ================= DAY 14 — CLIMAX =================
V("Day fourteen. Two fifty-one in the morning. You're kneeling at the Volvo's bonnet, the last battery in your hands, when the thermometer on your wrist beeps.", 'kcar', N, (960, 620, 1.0, 1.3, 0, 0), [Y(1560, 1060, 1.6, 'lift', 1, 'fear')], au=au(tension=1, tick=1, hb=1, silence=.4), day=14)
V("Minus ten point oh. Then minus nine point nine.", 'card', card=THERM('YOUR WRIST', -10.2, -9.9, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1, sting=.6))
V("Behind you, twelve small lights lift off the wall. All at once.", 'ktc', N, (960, 640, 1.0, 1.5, 0, 0, 3), au=au(tension=1, sting=1, hb=1, riser=.8, groan=.6), flash='red')
V("Anders is first. Slow, stiff, his lamp sweeping the ceiling. And Tilda, who followed you out in the dark, is standing right in his path.", 'ktn', N, (1000, 700, 1.0, 1.3, 0, 0), [TL(700, 1060, 1.5, 'scared', 0, 'fear')], au=au(tension=1, groan=1, hb=1, stepsmany=.8, sad=.5))
V("Papa?", 'kface', N, (900, 560, 1.5, 1.7, 0, 0), [TL(1500, 1080, 2.3, 'scared', 1, 'fear')], voice='tilda', au=au(sad=1, tension=.8, silence=.5), gap=.6)
V("You grab her and run. Three hundred metres of black ice, a battery in one hand, a child in the other, and twelve lights gaining.", 'kt0', N, (960, 640, 1.0, 1.35, 0, 0, 6), [Y(800, 1060, 1.7, 'run', 0, 'fear', mv=120), TL(1000, 1060, 1.4, 'run', 0, 'fear', mv=120)], fx=['kbeams'], au=au(tension=1, run=1, hb=1, riser=1, groan=.6, stepsmany=.9), flash='red')
V("Gus is already at the panel. Nine batteries, chained, clamps on the terminals. He's holding the switch, and he's waiting for the tenth.", 'kfan', N, (960, 620, 1.0, 1.25, 0, 0), [GS(540, 1050, 1.6, 'push', 0, 'fear')], au=au(tension=1, hb=1, strain=.6, silence=.3))
V("Clamp. Switch. Nothing. Then, far overhead, the fan begins to turn.", 'kfan2', N, (960, 420, 1.0, 1.35, 0, 0, 5), [GS(540, 1050, 1.6, 'push', 0, 'fear')], au=au(tension=1, engine=1, riser=1, hb=1, wind=.6), flash='white', gap=.4)
V("Eleven seconds to full speed. The first light is thirty metres away. Twenty. Ten.", 'ktn', N, (960, 700, 1.0, 1.45, 0, 0, 7), [Y(300, 1060, 1.6, 'scared', 0, 'fear'), TL(560, 1060, 1.4, 'scared', 0, 'fear')], au=au(tension=1, groan=1, hb=1, riser=1, engine=.7, stepsmany=1))
V("The shaft's breath hits the tunnel like a wall. Minus twenty-two. The air itself turns white.", 'ktf', N, (960, 620, 1.0, 1.3, 0, 0, 8), fx=['kwind'], au=au(wind=1, hit=1, riser=1, hb=1, engine=.7), flash='white')
V("And every light stops. Mid-step. Frosted white. One arm still reaching, a hand's width from Tilda's hood.", 'kface3', N, (1000, 540, 1.0, 1.3, 0, 0), [TL(1500, 1080, 2.3, 'still', 1, 'fear')], fx=['kwind'], au=au(silence=.8, creak=1, sting=.6, wind=.4, drop_after=1), gap=.6)
V("It's okay, Papa. You found us.", 'kface3', N, (1500, 700, 1.6, 1.8, 0, 0), [TL(1500, 1080, 2.3, 'still', 1, 'soft')], voice='tilda', au=au(sad=1, silence=.5, warm=.3), gap=.7)
V("She lifts the lamp off his head, one frozen strand of hair at a time. She presses the switch. Click. And the light goes out.", 'kface4', N, (900, 540, 1.3, 1.6, 0, 0), au=au(sad=1, silence=.7, warm=.5, tick=.5), gap=.5)
V("Goodnight, Papa.", 'kface4', N, (900, 600, 1.8, 2.0, 0, 0), voice='tilda', au=au(sad=1, silence=.6), gap=.9)

# ================= DAY 15-30 — THE WAY OUT + CLIFFHANGER =================
V("One by one, she switches off the other eleven lamps, too. She says goodnight to every man.", 'ktf2', N, (960, 640, 1.0, 1.3, 0, 0), [TL(900, 1060, 1.5, 'stand', 0, 'sad')], au=au(sad=1, warm=.6, silence=.4, tick=.4), gap=.4)
V("Twenty minutes of wind. Minus nineteen, for weeks. The road holds.", 'card', card=THERM('AFTER THE FAN', -10, -19, 'WEEKS OF COLD'), au=au(tension=.5, tick=1, wind=.8), day=15)
V("Day twenty-two. Gus's radio crackles, through the static, a long way off.", 'kref', N, (800, 760, 1.2, 1.5, 0, 0), [GS(800, 1040, 1.5, 'radio', 0, 'det')], au=au(static=1, tension=.6, hb=.6, silence=.3), day=22)
V("Kaltwand, Kaltwand, this is Snowcat Two. We're cutting through the north end. Day thirty. Stay in your refuge.", 'kref', N, (800, 780, 1.6, 1.8, 0, 0), [GS(800, 1040, 1.5, 'radio', 0, 'soft')], voice='radio', au=au(static=1, mystery=.6, warm=.4, hb=.6))
CARD(C(t='day', n=30), 1.0)
V("Day thirty. At six in the morning, daylight cuts into the tunnel like a blade, and a rotary plow roars through the last of the snow.", 'kdawn', N, (960, 580, 1.0, 1.35, 0, 0), fx=['snow'], au=au(warm=1, engine=.9, riser=.8, wind=.6, hit=.7), day=30, flash='white')
V("You're walking out, Tilda's hand in yours, when she stops. She's counting the lamps, the way her father taught her.", 'ktf2', N, (960, 640, 1.0, 1.25, 0, 0), [Y(620, 1060, 1.6, 'walk', 0, 'soft'), TL(860, 1060, 1.35, 'stand', 0, 'det')], au=au(warm=.5, tension=.5, stepssoft=.8, silence=.3))
V("Twelve, she says. Why does the tunnel have thirteen?", 'ktf2', N, (860, 780, 1.8, 2.0, 0, 0), [TL(860, 1060, 1.35, 'stand', 0, 'fear')], voice='tilda', au=au(tension=1, sting=.8, silence=.5, hb=.8), gap=.6)
V("Far south, beyond the crew, behind the army's gate, one light is shining through the cracks. It's moving. And it's blinking. Three short. Three long. Three short.", 'kgs2', N, (960, 600, 1.0, 1.5, 0, 0), fx=['ksos'], au=au(tension=1, mystery=1, sting=1, hb=1, beep=.6, silence=.4), flash='red')
V("Someone is alive behind a gate that the soldiers sealed from the outside. Who were they locking in?", 'kgs2', N, (960, 600, 1.5, 1.9, 0, 0), au=au(tension=1, sting=1, silence=.6, drop_after=1), gap=.8)
CARD(C(t='title', a='TO BE CONTINUED'), 2.5, au(hit=.8, drop=1))
