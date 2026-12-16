# S2E22 — "Zombie Outbreak: 30 Days Trapped In A Frozen Supermarket"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
DT = lambda x, y=1000, s=1.3, p='stand', f=0, e='det', **k: A('dot', x, y, s, p, f, e, **k)
LE = lambda x, y=1000, s=1.45, p='stand', f=0, e='soft', **k: A('leo', x, y, s, p, f, e, **k)
TORCH = lambda x, y, ang=0, n=620, **k: A('mtorch', x, y, 1, ang=ang, n=n, **k)
LAMB = lambda x, y, rot=0, **k: A('mlamb', x, y, 1, rot=rot, **k)
TROLLEY = lambda x, y, s=1, mv=0, n=1, **k: A('mtrolley', x, y, s, mv=mv, n=n, **k)
LID = lambda a, b, delay=0.0, **k: A('mlid', 960, 662, 1, a=a, b=b, delay=delay, **k)
HAND = lambda delay=0.0, **k: A('mhand', 1070, 660, 1, delay=delay, **k)
S = []
def V(text, env, light='sday', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
au = lambda **k: k
RCPT = lambda title, lines, note=None, hi=None: C(t='receipt', title=title, lines=lines, note=note, hi=hi)
LIDS = lambda day, a, b, note=None: C(t='lids', day=day, from_=a, temp=b, note=note)
THERM = lambda title, a, b, note=None: C(t='therm', title=title, from_=a, temp=b, note=note, dark=1)
DAY, DUSK, NIGHT = 'sday', 'sdusk', 'snight'

W7 = (960, 560, 1.15, 1.3, 0, 0)          # freezer seven close-up
F7 = (500, 780, 1.55, 1.75, 0, 0)         # seven inside the aisle
TOP = (960, 560, 1.0, 1.14, 0, 0)

# ================= COLD OPEN — DAY 660 =================
V("Twelve chest freezers in a frozen supermarket. And the lid of number seven is lifting.", 'mfroz7', NIGHT, (760, 720, 1.15, 1.75, -380, 80), [A('mlid7', 180, 905, 1)], au=au(tension=1, hb=.8, creak=1, sting=.5), day=660, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake.", 'mf7', NIGHT, (930, 460, 1.4, 1.65, 0, 0), actors=[LID(.05, .2)], au=au(tension=1, hb=1, drip=1, mystery=.8))
V("There's a man in number seven. And you're the one warming him.", 'mf7d', NIGHT, (880, 580, 1.15, 1.35, 0, 0), actors=[LID(.2, .55), Y(330, 1080, 1.9, 'reach', 0, 'fear'), TORCH(512, 800, -42, 520)], au=au(tension=1, hb=1, breath=1, riser=.5))
V("Then a grey hand slides over the edge.", 'mf7d', NIGHT, (1090, 500, 1.55, 1.95, 0, 0, 4), actors=[LID(.6, 1.0), HAND(.3)], au=au(tension=1, sting=1, growl=.8, hb=1, drop_after=1), flash='red', gap=.6)
CARD(C(t='title', a='29 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 — ARRIVAL =================
V("Day one. Six hundred and thirty-one days since the outbreak, and you haven't eaten in three.", 'mext', DUSK, (700, 650, 1.0, 1.15, 0, 0), [Y(380, 1030, 1.15, 'walk', 0, 'sad', mv=45)], fx=['blizz'], au=au(tension=.5, wind=1, stepssoft=1), day=631)
V("Then, through the snow, you see it. A supermarket. Home, for the next thirty days.", 'mext', DUSK, (960, 500, 1.15, 1.35, 0, 0), fx=['snow'], au=au(tension=.4, wind=.8, warm=.3))
V("A refrigerated truck is still parked at the back, chains on its wheels.", 'mext', DUSK, (1580, 700, 1.6, 1.8, 0, 0), fx=['snow'], au=au(tension=.5, wind=.7, mystery=.5))
V("The front doors are jammed half open. You squeeze in sideways, and click on your torch.", 'mstore', NIGHT, (600, 640, 1.2, 1.4, 0, 0), [Y(520, 1030, 1.4, 'reach', 0, 'det'), TORCH(654, 823, 0, 800)], au=au(tension=.7, creak=1, click=1, stepssoft=.6))
V("Empty shelves. Frozen puddles. And a row of white chest freezers.", 'mfroz', NIGHT, (960, 600, 1.0, 1.15, 0, 0, 0), au=au(tension=.7, silence=.3, hum=1))
V("Under the glass of the nearest one, something is looking at you.", 'mf7', NIGHT, (940, 450, 1.5, 2.0, 0, 0), actors=[LID(0, 0), TORCH(330, 500, -4, 640)], au=au(tension=1, sting=.9, hb=1, hum=.6))
V("A man's face. Grey skin, frost on the lashes. Eyes open.", 'mf7', NIGHT, (900, 420, 2.2, 2.6, 0, 0), actors=[LID(0, 0)], au=au(tension=1, hb=1, silence=.4))
V("Touch that lid, love, and I'll break your fingers.", 'mstore', NIGHT, (1180, 660, 1.5, 1.6, 0, 0), [DT(1180, 1030, 1.45, 'lift', 1, 'det'), LAMB(1150, 712, -30)], voice='dot', au=au(tension=.8, hit=1), flash='white')
V("A tiny old woman in a red shop tabard, waving a frozen leg of lamb.", 'mstore', NIGHT, (1100, 720, 1.25, 1.4, 0, 0), [Y(760, 1030, 1.4, 'scared', 0, 'fear'), DT(1220, 1030, 1.35, 'lift', 1, 'det'), LAMB(1192, 735, -30)], au=au(tension=.5, warm=.2))
V("Her badge says Dot. Night cashier. Thirty-one years.", 'card', card=C(t='badge'), au=au(tension=.3, warm=.5, hit=.6))
V("They're my customers. Staff. Everyone who got bitten in my shop.", 'mfroz', NIGHT, (960, 640, 1.15, 1.25, 0, 0), [DT(1700, 1060, 1.3, 'point', 1, 'sad')], voice='dot', au=au(tension=.6, sad=.6, hum=.6))
V("Cold puts them to sleep. So my manager laid them down, one by one. Then he climbed into number twelve.", 'mfroz', NIGHT, (1500, 800, 1.55, 1.75, 0, 0), voice='dot', au=au(tension=.7, sad=.7))
V("Every lid has a name taped to it. And the same three words.", 'mf7t', NIGHT, (960, 620, 1.3, 1.5, 0, 0), actors=[LID(0, 0)], au=au(tension=.7, mystery=.6))
V("Don't open it.", 'card', card=C(t='rule', n=1, icon='mshut', a="DON'T OPEN IT", b='Closed lids stay cold.'), au=au(tension=.8, hit=1, drop_after=1))
V("Number seven is Leo. The delivery driver.", 'mf7t', NIGHT, (960, 620, 1.6, 1.8, 0, 0), actors=[LID(0, 0)], au=au(tension=.5, mystery=.7))
V("He got bitten unloading. He climbed in himself, with the truck keys on his belt.", 'mstore', DUSK, (960, 640, 1.2, 1.35, 0, 0), [LE(1060, 1030, 1.45, 'hold', 1, 'sad'), DT(700, 1030, 1.3, 'stand', 0, 'sad')], voice='dot', au=au(sad=.7, tension=.4), vign=1)
V("He said, take the keys when you need them. But don't you ever open my trailer.", 'mstore', DUSK, (1060, 660, 1.7, 1.9, 0, 0), [LE(1060, 1030, 1.45, 'stand', 1, 'sad')], voice='dot', au=au(mystery=1, tension=.6))
V("At three in the morning, something clunks, deep under the floor.", 'mnook', NIGHT, (900, 720, 1.2, 1.35, 0, 0), [Y(700, 1020, 1.45, 'sit', 0, 'fear'), DT(1200, 1010, 1.25, 'sleep', 1, 'sleep')], au=au(tension=1, thud=1, silence=.4, hum=1))
V("Then the till on register four starts printing, all by itself.", 'mtill', NIGHT, (960, 560, 1.2, 1.6, 0, 0), [A('mpaper', 1000, 620, 1)], au=au(tension=1, tick=1, mystery=1, hb=.6))
V("Storm's knocked the power about. Go to sleep.", 'mnook', NIGHT, (1100, 800, 1.5, 1.6, 0, 0), [Y(700, 1020, 1.45, 'sit', 0, 'fear'), DT(1200, 1010, 1.25, 'sit', 1, 'sleep')], voice='dot', au=au(tension=.5, warm=.2))
V("You don't read it. You should have read it.", 'mtill', NIGHT, (1040, 640, 1.8, 2.1, 0, 0), [A('mpaper', 1000, 620, 1, full=1)], au=au(tension=.9, mystery=1, sting=.5), gap=.5)
CARD(C(t='day', n=2), 1.0)

# ================= DAY 2 — THE NUMBERS =================
V("Day two. Dot does a stock take, on a long roll of till paper.", 'mstore', DAY, (900, 660, 1.1, 1.25, 0, 0), [DT(760, 1030, 1.4, 'hold', 0, 'det'), Y(1250, 1030, 1.4, 'reach', 1, 'det')], au=au(tension=.3, cans=1))
V("Soup, oats, tinned peaches. Ninety-six thousand calories.", 'card', card=C(t='sup', day=2, rows=[['FOOD', 96000, ' cal', 'can', 10], ['CANDLES', 12, '', 'mcandle', 12]], note='TWO PEOPLE · 30 DAYS'), au=au(tension=.3, pops=1))
V("Sixteen hundred a day each. On day thirty-one, there's nothing.", 'mstore', DAY, (400, 640, 1.4, 1.55, 0, 0), [Y(420, 1030, 1.4, 'still', 0, 'sad')], au=au(tension=.6, mystery=.4))
V("Behind you, glass creaks.", 'mfroz', DAY, F7, au=au(tension=.9, creak=1, silence=.5, hb=.8))
V("The nearest people are forty-two kilometres away. Outside, it's minus twenty-four.", 'mext', DAY, (500, 420, 1.3, 1.5, 0, 0), fx=['blizz'], au=au(tension=.5, wind=1))
V("So it's the truck, love. And the keys are under Leo.", 'mfroz', DAY, (560, 760, 1.4, 1.55, 0, 0), [DT(900, 1070, 1.35, 'point', 1, 'det')], voice='dot', au=au(tension=.6, mystery=.6))
V("Every morning, before breakfast, Dot reads all twelve lids. All minus twenty-two.", 'card', card=LIDS(2, -22, -22, 'ALL ASLEEP'), au=au(tension=.4, tick=1))
CARD(C(t='day', n=4), 1.0)

# ================= DAY 4 — FORTY PENCE =================
V("Day four. Dot rings up everything you eat.", 'mtill', DAY, (900, 620, 1.1, 1.3, 0, 0), [DT(520, 1060, 1.6, 'reach', 0, 'det')], au=au(tension=.2, beep=1, warm=.4))
V("One tin of peaches. Somebody's going to want paying.", 'mtill', DAY, (620, 700, 1.6, 1.75, 0, 0), [DT(520, 1060, 1.6, 'hold', 0, 'soft')], voice='dot', au=au(warm=.8, beep=.6))
V("Nobody is ever going to want paying. She writes it down anyway.", 'mnook', DUSK, (900, 780, 1.4, 1.55, 0, 0), [Y(640, 1020, 1.45, 'sit', 0, 'soft'), DT(1150, 1020, 1.3, 'sit', 1, 'soft')], au=au(warm=.9))
V("Leo's on her list too. One caramel bar, forty pence short.", 'card', card=RCPT('TILL 4 · IOU', ['1 x CARAMEL BAR', 'PAID ......... 0.50', 'OWING ........ 0.40', 'NAME: LEO', '"Next week, Dot!"'], hi=2), au=au(warm=.7, sad=.4, paper=1))
V("He always said, next week.", 'mfroz', DUSK, F7, [DT(820, 1070, 1.35, 'still', 1, 'sad')], voice='dot', au=au(sad=1), gap=.7)
CARD(C(t='day', n=6), 1.0)

# ================= DAY 6 — LOSS =================
V("Day six. You wake to a crack like a gunshot.", 'mstore', NIGHT, (500, 640, 1.3, 1.5, 0, 0, 6), [Y(520, 1030, 1.4, 'scared', 0, 'fear')], au=au(tension=1, hit=1, snap=1, crash=.5), flash='white')
V("Nine tins of soup have frozen and split. Three and a half thousand calories, gone.", 'card', card=C(t='sup', day=6, rows=[['FOOD', 76400, ' cal', 'can', 8], ['SPLIT TINS', 9, '', 'can', 9]], note='THE COLD GETS IN EVERYTHING'), au=au(tension=.7, hit=.7))
V("We eat the split ones first. Nothing gets wasted in my shop.", 'mnook', NIGHT, (900, 780, 1.4, 1.5, 0, 0), [Y(640, 1020, 1.45, 'sit', 0, 'sad'), DT(1150, 1020, 1.3, 'sit', 1, 'det')], voice='dot', au=au(warm=.5))
CARD(C(t='day', n=8), 1.0)

# ================= DAY 8 — THE NUMBERS MOVE =================
V("Day eight. The lids say minus twenty-one.", 'card', card=LIDS(8, -22, -21, 'ONE DEGREE'), au=au(tension=.6, tick=1))
V("That's the battery getting tired. Panels are buried.", 'mfroz', DAY, (900, 720, 1.25, 1.35, 0, 0), [DT(1650, 1060, 1.35, 'still', 1, 'det')], voice='dot', au=au(tension=.4, hum=1))
V("So you climb onto the roof, and clear them with a kitchen broom.", 'mroof', DAY, (900, 640, 1.0, 1.18, 0, 0), [Y(640, 960, 1.35, 'push', 0, 'det'), A('mbroom', 790, 800, 1)], fx=['blizz'], au=au(tension=.6, wind=1, scrape=1))
V("The wind takes your glove. Two fingers turn white. You finish anyway.", 'mroof', DAY, (640, 720, 1.6, 1.85, 0, 0), [Y(640, 960, 1.35, 'push', 0, 'fear'), A('mbroom', 790, 800, 1), A('mglove', 700, 780, 1)], fx=['blizz'], au=au(tension=.7, wind=1, breath=1))
V("Day ten. Minus nineteen. Sweeping didn't help.", 'card', card=LIDS(10, -21, -19, 'PANELS CLEAR · STILL RISING'), au=au(tension=.8, tick=1))
V("At three a.m., the till prints again.", 'mtill', NIGHT, (960, 560, 1.3, 1.6, 0, 0), [A('mpaper', 1000, 620, 1)], au=au(tension=.9, tick=1, thud=.5))
CARD(C(t='day', n=12), 1.0)

# ================= DAY 12 — A TAP =================
V("Day twelve. Something taps.", 'mf7t', NIGHT, (960, 500, 1.3, 1.55, 0, 0), actors=[LID(0, 0)], au=au(tension=1, silence=.6, knock1=1, hb=.8))
V("One fingernail, on the inside of the glass. Then nothing.", 'mf7', NIGHT, (1110, 440, 2.0, 2.4, 0, 0), actors=[HAND(0, inside=1), LID(0, 0)], au=au(tension=1, hb=1, silence=.4))
V("Ice settling.", 'mnook', NIGHT, (1200, 800, 1.7, 1.8, 0, 0), [DT(1200, 1010, 1.3, 'still', 1, 'fear')], voice='dot', au=au(tension=.7))
V("Then she drags her sleeping bag to the other end of the shop.", 'mstore', NIGHT, (960, 700, 1.15, 1.3, 0, 0), [DT(700, 1030, 1.3, 'pull', 0, 'fear', mv=90), A('mbag', 560, 1035, 1, mv=90)], au=au(tension=.8, drag=1))
CARD(C(t='day', n=15), 1.0)

# ================= DAY 15 — MIDPOINT =================
V("Day fifteen. Minus sixteen. Six degrees left.", 'card', card=LIDS(15, -19, -16, 'THEY WAKE AT −10'), au=au(tension=1, tick=1, hb=.8))
V("This time, at three a.m., you walk toward the noise.", 'mstore', NIGHT, (900, 660, 1.15, 1.4, 0, 0), [Y(500, 1030, 1.4, 'walk', 0, 'fear', mv=80), TORCH(650, 830, 4, 700, mv=80)], au=au(tension=1, stepssoft=1, hb=1))
V("You pull the paper into the torchlight, and finally read it.", 'mtill', NIGHT, (980, 620, 1.5, 1.8, 0, 0), [A('mpaper', 1000, 620, 1, full=1), TORCH(470, 900, -22, 620)], au=au(tension=1, riser=.8, silence=.3))
V("Defrost cycle. Three a.m. All twelve units. Heaters on.", 'card', card=RCPT('SYSTEM REPORT', ['DEFROST CYCLE START', 'TIME ........ 03:00', 'UNITS ....... 1-12', 'HEATERS ..... ON', 'DURATION .... 20 MIN'], hi=3), au=au(tension=1, sting=1, hit=1, hb=1))
V("Shop freezers melt their own frost. With a heater, on a timer.", 'mfrozd', NIGHT, (960, 700, 1.0, 1.2, 0, 0), au=au(tension=1, hum=1, drip=1, mystery=.8))
V("The manager had switched it off. The storm cut the power, and the machine forgot.", 'mfuse', NIGHT, (960, 540, 1.0, 1.2, 0, 0), au=au(tension=.9, click=1, static=.3, mystery=.8))
V("Every night since you arrived, the freezers have been warming them up.", 'mfrozd', NIGHT, F7, au=au(tension=1, hb=1, drip=1))
V("At this rate, they reach minus ten on day thirty. The day your food runs out.", 'card', card=THERM('INSIDE THE FREEZERS', -22, -16, 'MINUS 10 ON DAY 30'), au=au(tension=1, tick=1, hb=1))
V("Then pull the fuse! Pull it now!", 'mfuse', NIGHT, (700, 660, 1.4, 1.55, 0, 0, 3), [DT(520, 1060, 1.6, 'point', 0, 'fear')], voice='dot', au=au(tension=1, hit=.8))
V("Your hand is already on it. Then you think about the keys.", 'mfuse', NIGHT, (1150, 620, 1.45, 1.7, 0, 0), [Y(900, 1070, 1.7, 'reach', 0, 'fear')], au=au(tension=1, silence=.6, hb=1))
V("Leo's coat is frozen to the floor of that freezer. No heat, no keys.", 'mtop', NIGHT, TOP, au=au(tension=.9, mystery=.8, hum=.6))
V("So we let it cook them. Till we've got what we need.", 'mfuse', NIGHT, (600, 620, 1.9, 2.05, 0, 0), [DT(520, 1060, 1.6, 'still', 0, 'sad')], voice='dot', au=au(tension=.8, sad=.5))
V("You take your hand off the fuse.", 'mfuse', NIGHT, (1100, 640, 1.5, 1.6, 0, 0), [Y(900, 1070, 1.7, 'still', 0, 'det')], au=au(tension=.9, hb=.8, drop_after=1), gap=.7)
CARD(C(t='day', n=17), 1.0)

# ================= DAY 17 — PLAN ONE =================
V("Day seventeen. Plan one. Chip him out. You break rule one.", 'mf7d', DAY, W7, actors=[LID(0, 1.0), DT(330, 1080, 1.7, 'lift', 0, 'fear')], au=au(tension=.9, creak=1, wind=.3))
V("He's curled on his side. The key chain is sealed in ice under his hip.", 'mtop', DAY, (900, 620, 1.2, 1.45, 0, 0), au=au(tension=.9, hb=.8, silence=.3))
V("You chip with a screwdriver for an hour. Three centimetres.", 'mtopc', DAY, (1060, 700, 1.4, 1.65, 0, 0), [A('mdriver', 1140, 720, 1)], au=au(tension=.8, hammer=1, breath=1))
V("Then the screwdriver snaps, and your hands won't close any more.", 'mtopc', DAY, (1060, 700, 1.7, 1.8, 0, 0, 5), [A('mdriver', 1140, 720, 1, broke=1)], au=au(tension=.9, snap=1, hit=.6))
CARD(C(t='day', n=19), 1.0)

# ================= DAY 19 — PLAN TWO =================
V("Day nineteen. Plan two. Dot boils a kettle, out on the loading dock.", 'mbayo', DAY, (700, 700, 1.3, 1.45, 0, 0), [DT(520, 1050, 1.4, 'hold', 0, 'det'), A('mkettle', 800, 1040, 1)], fx=['snow'], au=au(tension=.5, wind=.6, water=1))
V("One hot water bottle, tucked against the ice under his hip.", 'mtopb', DAY, (980, 660, 1.3, 1.5, 0, 0), au=au(tension=.8, silence=.4, hb=.8))
V("And it works! Water beads on the floor. The chain shifts.", 'mtopb', DAY, (1080, 720, 1.8, 2.0, 0, 0), au=au(tension=.6, warm=.6, drip=1))
V("Then his fingers close around the bottle.", 'mtopg', DAY, (900, 640, 1.5, 1.85, 0, 0, 3), au=au(tension=1, sting=1, groan=.6, hb=1), flash='red')
V("He drags it under his coat, and holds on to it like something precious.", 'mf7d', DAY, (1080, 440, 1.7, 1.9, 0, 0), actors=[LID(.35, .02), HAND(0, inside=1, bottle=1)], au=au(tension=.9, sad=.5, creak=1))
V("Your only hot water bottle. Gone.", 'mfroz', DAY, F7, [Y(820, 1070, 1.45, 'still', 1, 'sad'), DT(1150, 1070, 1.35, 'still', 1, 'sad')], au=au(tension=.6, sad=.6), gap=.5)
V("That night you read the sticker on the back. The defrost heater runs under the floor.", 'card', card=C(t='cross', note='THE HEATER IS UNDER HIM'), au=au(tension=.7, mystery=.8, paper=1))
V("So the floor warms first, and the man warms last. For a couple of minutes, the ice lets go before he does.", 'card', card=C(t='cross', note='A FEW MINUTES: ICE FREE · MAN STILL STIFF', warm=1), au=au(tension=.8, tick=1, riser=.5))
V("A couple of minutes? I've counted change faster than that.", 'mnook', NIGHT, (1150, 800, 1.55, 1.65, 0, 0), [Y(700, 1020, 1.45, 'sit', 0, 'soft'), DT(1200, 1020, 1.3, 'sit', 1, 'det')], voice='dot', au=au(warm=.7, tension=.4))
V("But the floor won't get warm enough yet. You have to wait until he's nearly awake.", 'mf7t', NIGHT, (960, 560, 1.5, 1.8, 0, 0), actors=[LID(0, 0)], au=au(tension=.9, hb=.8, mystery=.6), gap=.5)
CARD(C(t='day', n=23), 1.0)

# ================= DAY 23 — THE WAIT =================
V("Day twenty-three. You chip the ice off the truck's wheels. Dot packs.", 'mbayo', DAY, (1100, 640, 1.15, 1.3, 0, 0), [Y(1180, 1020, 1.35, 'push', 0, 'det'), DT(620, 1050, 1.35, 'hold', 0, 'det')], fx=['snow'], au=au(tension=.3, scrape=1, wind=.7))
V("I've a sister on the coast. Never freezes there. I was meant to go when I retired.", 'mnook', NIGHT, (1150, 790, 1.5, 1.7, 0, 0), [Y(700, 1020, 1.45, 'sit', 0, 'soft'), DT(1200, 1020, 1.3, 'sit', 1, 'sad')], voice='dot', au=au(warm=1, sad=.5))
V("When was that?", 'mnook', NIGHT, (760, 780, 1.7, 1.8, 0, 0), [Y(700, 1020, 1.45, 'sit', 0, 'soft'), DT(1200, 1020, 1.3, 'sit', 1, 'sad')], au=au(warm=.8))
V("The week it all started.", 'mnook', NIGHT, (1200, 780, 2.0, 2.2, 0, 0), [DT(1200, 1020, 1.3, 'sit', 1, 'sad')], voice='dot', au=au(sad=1, warm=.3), gap=.8)
V("Day twenty-six. Minus twelve.", 'card', card=LIDS(26, -16, -12, 'TWO DEGREES LEFT'), au=au(tension=1, tick=1, hb=1))
V("Number two has turned its head. Number nine's mouth is open.", 'mfrozw', DAY, (900, 640, 1.1, 1.45, 0, 0), au=au(tension=1, groan=.6, drip=1, hb=.8))
V("You gather every trolley in the shop into one long steel train, at the end of the aisle.", 'mstore', DAY, (900, 700, 1.15, 1.3, 0, 0), [TROLLEY(700, 1030, 1.15, n=5), Y(380, 1030, 1.4, 'push', 0, 'det')], au=au(tension=.6, metaldrag=1, clunks=.5))
V("Day twenty-nine. A warm wind comes down the valley, and the shop climbs to minus three.", 'card', card=THERM('THE SHOP FLOOR', -16, -3, 'WARM WIND · DAY 29'), au=au(tension=1, wind=1, drip=1, tick=1))
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — THREE A.M. =================
V("Day thirty. Ten to three. The wind has turned, and outside it's minus twenty-one again. In here, it's still warm.", 'mstore', NIGHT, (960, 600, 1.0, 1.18, 0, 0), au=au(tension=.9, wind=.6, clock=1, drip=.6), day=660)
V("Dot is at till four. She counts the drawer, and prints the end of day.", 'mtill', NIGHT, (800, 620, 1.2, 1.4, 0, 0), [DT(520, 1060, 1.6, 'reach', 0, 'soft'), A('mpaper', 1000, 620, 1)], au=au(tension=.5, silence=.3, beep=.6, sad=.5))
V("Thirty-one years, never short. Nothing short tonight, but forty pence.", 'mtill', NIGHT, (620, 700, 1.7, 1.9, 0, 0), [DT(520, 1060, 1.6, 'still', 0, 'soft')], voice='dot', au=au(warm=.7, sad=.4), gap=.7)
V("Three o'clock. Clunk.", 'card', card=C(t='title', a='03:00'), au=au(tension=1, thud=1, hit=1, silence=.5))
V("Twelve heaters hum. Frost turns to water on twelve glass lids.", 'mfrozd', NIGHT, (960, 700, 1.05, 1.25, 0, 0), au=au(tension=1, hum=1, drip=1, hb=1))
V("You wait. Five minutes. Eight. Dot counts out loud, very softly.", 'mfrozd', NIGHT, F7, [Y(900, 1070, 1.45, 'still', 1, 'fear'), DT(1220, 1070, 1.35, 'still', 1, 'det')], au=au(tension=1, clock=1, hb=1, whisper=1))
V("At eleven minutes, you lift the lid of number seven.", 'mf7d', NIGHT, W7, actors=[LID(0, .7, .4), Y(330, 1080, 1.9, 'reach', 0, 'det'), TORCH(512, 800, -42, 520)], au=au(tension=1, creak=1, hb=1))
V("Your torch. His face. Water running off it.", 'mf7d', NIGHT, (900, 420, 2.0, 2.4, 0, 0), actors=[LID(.7, .75), TORCH(330, 500, -4, 640)], au=au(tension=1, drip=1, breath=1, silence=.3))
V("You reach under his hip. The ice lets go. The chain slides, and catches.", 'mtopr', NIGHT, (1000, 660, 1.3, 1.6, 0, 0), au=au(tension=1, hb=1, strain=1, chainclink=1))
V("His eyes turn, and find you.", 'mtope', NIGHT, (600, 480, 1.8, 2.3, 0, 0), au=au(tension=1, riser=1, silence=.5, hb=1))
V("A grey hand slides over the edge.", 'mf7d', NIGHT, (1090, 500, 1.55, 1.95, 0, 0, 5), actors=[LID(.75, 1.0), HAND(.2)], au=au(tension=1, sting=1, growl=1, hb=1), flash='red')
V("It locks on your scarf, and drags you down into the freezer.", 'mf7d', NIGHT, (800, 640, 1.3, 1.55, 0, 0, 10), actors=[LID(1, 1), HAND(0, grab=1), Y(500, 1010, 1.7, 'push', 0, 'fear')], au=au(tension=1, growl=1, strain=1, hb=1))
V("Then a frozen leg of lamb comes down on his wrist. Twice.", 'mf7d', NIGHT, (900, 580, 1.25, 1.45, 0, 0, 14), actors=[LID(1, 1), HAND(0), DT(1500, 1080, 1.75, 'lift', 1, 'det'), LAMB(1180, 600, 35, swing=1)], au=au(tension=1, hit=1, thud=1, snap=1), flash='white')
V("I did say I'd break fingers.", 'mfroz', NIGHT, F7, [DT(820, 1070, 1.4, 'lift', 1, 'det'), LAMB(790, 745, -30)], voice='dot', au=au(tension=.7, hit=.5))
V("The chain comes free. You have the keys!", 'mkeys', NIGHT, (960, 540, 1.0, 1.25, 0, 0), au=au(tension=.6, keys=1, hit=.8, warm=.5))
V("Behind you, the other lids are lifting, one after another.", 'mfrozw', NIGHT, (960, 680, 1.0, 1.25, 0, 0, 4), au=au(tension=1, groan=1, creak=1, hb=1), flash='red')
V("Dot kicks the brake off the trolley train.", 'mstore', NIGHT, (500, 800, 1.5, 1.65, 0, 0), [TROLLEY(800, 1040, 1.2, n=5), DT(330, 1050, 1.4, 'push', 0, 'det')], au=au(tension=1, clunks=1, metaldrag=1))
V("A wall of steel roars down the aisle, and slams the lids shut. All but one.", 'mfrozx', NIGHT, (960, 700, 1.0, 1.2, 0, 0, 12), [TROLLEY(2150, 1085, 1.5, mv=-600, n=5)], au=au(tension=1, crash=1, metalcrash=1, hit=1), flash='white')
V("Number seven is already climbing out.", 'mf7e', NIGHT, (960, 500, 1.15, 1.35, 0, 0, 4), actors=[LID(1, 1), A('leoz', 940, 760, 2.3, 'press', 0, clip=544)], au=au(tension=1, growl=1, hb=1, sting=.6))
V("The loading door is frozen to the ground. You both lift. It screams, and gives.", 'mbay', NIGHT, (900, 700, 1.2, 1.35, 0, 0, 7), [Y(760, 1040, 1.4, 'lift', 0, 'fear'), DT(1140, 1040, 1.35, 'lift', 1, 'fear')], au=au(tension=1, strain=1, slam=1, metalcreak=1))
V("The key turns. The engine coughs. Coughs again.", 'mcab', NIGHT, (960, 640, 1.1, 1.3, 0, 0, 6), au=au(tension=1, keys=1, engine=.6, hb=1))
V("In your mirror, a man in a delivery coat is walking through the shop.", 'mcabm', NIGHT, (500, 420, 1.5, 1.9, 0, 0), au=au(tension=1, hb=1, silence=.3, riser=.6))
V("Third time, it catches!", 'mcab', NIGHT, (960, 560, 1.0, 1.12, 0, 0, 10), au=au(tension=.9, motor=1, engine=1, hit=1), flash='white')
V("Minus twenty-one rolls in through the open door. Leo walks right into it.", 'mbayo', NIGHT, (760, 700, 1.2, 1.35, 0, 0), [A('leoz', 560, 1050, 1.55, 'walk', 0, mv=40)], fx=['blizz'], au=au(tension=.9, wind=1, groan=.6, engine=.5))
V("He slows. He stops in the doorway, with one hand up.", 'mbayo', NIGHT, (760, 640, 1.5, 1.75, 0, 0), [A('leoz', 700, 1050, 1.55, 'scared', 0)], fx=['snow'], au=au(tension=.5, wind=.8, silence=.3))
V("Like a man waving off a delivery.", 'mbayo', NIGHT, (700, 560, 1.9, 2.1, 0, 0), [A('leoz', 700, 1050, 1.55, 'scared', 0)], fx=['snow'], au=au(sad=1, wind=.5))
V("Dot waves back.", 'mcab', NIGHT, (600, 720, 1.4, 1.55, 0, 0), [DT(470, 1240, 2.3, 'lift', 0, 'sad')], au=au(sad=1, warm=.5, engine=.5), gap=1.0)
CARD(C(t='blackend'), .8, au(silence=1))

# ================= THE ROAD + HOOK =================
V("Four in the morning. The truck grinds down the valley road.", 'mext2', NIGHT, (900, 640, 1.0, 1.18, 0, 0), [A('mtruck', 420, 900, 1.0, mv=110)], fx=['snow'], au=au(warm=.8, engine=.9, wind=.5))
V("Dot unrolls her till paper. Next to Leo's name, she writes one word.", 'card', card=RCPT('TILL 4 · IOU', ['1 x CARAMEL BAR', 'OWING ........ 0.40', 'NAME: LEO'], note='PAID', hi=2), au=au(warm=1, sad=.4, scrape=.4))
V("You're nearly asleep, when a light comes on across the dashboard.", 'mcab', NIGHT, (1350, 760, 1.35, 1.7, 0, 0), [A('mlamp', 1360, 780, 1)], au=au(engine=.7, beep=1, tension=.7, silence=.3))
V("Trailer unit. Defrost cycle started.", 'card', card=C(t='trailer'), au=au(tension=1, tick=1, hb=1, hit=.8))
V("Leo never did unload that trailer.", 'mcab', NIGHT, (600, 760, 1.5, 1.75, 0, 0), [DT(470, 1240, 2.3, 'still', 0, 'fear'), A('mlamp', 1360, 780, 1)], voice='dot', au=au(tension=1, engine=.5, hb=.8))
V("Then, right behind your seat, something knocks.", 'mcab', NIGHT, (960, 420, 1.1, 1.45, 0, 0, 3), [A('mlamp', 1360, 780, 1)], au=au(tension=1, knocks=1, hb=1, drop_after=1), gap=1.2)
CARD(C(t='blackend'), 1.4, au(silence=1))
V("To be continued. Next: thirty days trapped in a snowed-in gas station.", 'card', card=C(t='title', a='NEXT · THE GAS STATION'), au=au(tension=.5, mystery=1))
V("Would you have let the freezers warm up, to get those keys? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'RISK IT?']), au=au(tension=.4, mystery=.8, endtail5=1), gap=1.4)
CARD(C(t='blackend'), 2.5, au(silence=1, tension=.2))
