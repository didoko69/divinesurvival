# S2E14 — "Zombie Outbreak: 30 Days Trapped In A Mountain Observatory"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
ED = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('edda', x, y, s, p, f, e, **k)
PR = lambda x, y=1000, s=1.55, p='still', f=0, **k: A('perz', x, y, s, p, f, **k)
PROP = lambda k, x=0, y=0, s=1, **kw: A(k, x, y, s, **kw)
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
DAY, DUSK, NIGHT = 'sday', 'sdusk', 'snight'

LENS = (960, 540, 1.0, 1.15, 0, 0)
LENSC = (960, 500, 1.35, 1.65, 0, 0)

# ================= COLD OPEN — DAY 17 =================
V("One telescope. One face in the glass. And it isn't yours.", 'qlens', NIGHT, (900, 540, 1.0, 1.22, 0, 0), au=au(tension=1, hb=.8, sting=.6), day=17, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake.", 'qlens', NIGHT, LENSC, au=au(tension=1, hb=1, mystery=.8))
V("Tonight, inside the dome, it's minus eight.", 'card', card=THERM('THE DOME', -20, -8, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1))
V("And the glass isn't a window. It's working like a mirror.", 'qlensm', NIGHT, (960, 540, 1.05, 1.2, 0, 0), au=au(tension=1, riser=.8, silence=.3))
V("He isn't inside the telescope. He's standing right behind you.", 'qdomeo', NIGHT, (760, 640, 1.1, 1.45, 0, 0, 4), [Y(620, 1040, 1.5, 'scared', 0, 'fear'), PR(300, 1040, 1.75, 'reach', 0, red=1)], au=au(tension=1, sting=1, growl=.8, hb=1, drop_after=1), flash='red', gap=.6)
CARD(C(t='title', a='16 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You drag a supply sled up a mountain, three thousand metres high.", 'qext', DUSK, (640, 700, 1.15, 1.3, 0, 0), [Y(520, 1000, 1.0, 'pull', 0, 'sad', mv=45), PROP('qsled', 370, 1000, 1, mv=45)], fx=['blizz'], au=au(tension=.5, wind=1, stepssoft=1, drag=.6), day=1)
V("On the peak sits a white dome. Home, for the next thirty days.", 'qext', DUSK, (960, 480, 1.1, 1.4, 0, 0), fx=['snow'], au=au(tension=.4, wind=.8, warm=.3))
V("A woman opens the door a crack. She checks your hands first, then your eyes.", 'qdoor', DUSK, (960, 600, 1.15, 1.3, 0, 0), [ED(1180, 1040, 1.5, 'stand', 1, 'det'), Y(620, 1040, 1.5, 'stand', 0, 'soft')], au=au(tension=.6, creak=1, wind=.5))
V("No bites? Good. Come in, and shut that door.", 'qdoor', DUSK, (1150, 620, 1.55, 1.7, 0, 0), [ED(1180, 1040, 1.5, 'point', 1, 'det'), Y(620, 1040, 1.5, 'stand', 0, 'soft')], voice='edda', au=au(tension=.4, slam=.6))
V("Doctor Edda Falk. Sixty-four. She has watched this sky for thirty years.", 'qroom', DAY, (900, 660, 1.2, 1.35, 0, 0), [ED(900, 1040, 1.55, 'hold', 0, 'soft'), PROP('qmug', 1040, 812)], au=au(warm=.7))
V("The great telescope fills the dome. Its front lens is wider than your shoulders.", 'qdome', NIGHT, (960, 520, 1.0, 1.18, 0, 0), [Y(380, 1040, 1.25, 'lookup', 0, 'soft')], au=au(mystery=.8, hum=.4, warm=.3))
V("We never heat this room. Warm air ruins the picture.", 'qdome', NIGHT, (760, 700, 1.3, 1.45, 0, 0), [Y(440, 1040, 1.35, 'stand', 0, 'soft'), ED(760, 1040, 1.4, 'point', 0, 'det')], voice='edda', au=au(wind=.4, mystery=.4))
V("Lucky for us. It would ruin them, too.", 'qdome', NIGHT, (760, 640, 1.7, 1.85, 0, 0), [Y(440, 1040, 1.35, 'stand', 0, 'soft'), ED(760, 1040, 1.4, 'stand', 0, 'sad')], voice='edda', au=au(tension=.6))
V("You ask if she lives up here alone.", 'qroom', DAY, (900, 700, 1.25, 1.35, 0, 0), [Y(640, 1040, 1.5, 'stand', 0, 'soft'), ED(1180, 1040, 1.5, 'still', 1, 'soft')], au=au(warm=.5))
V("My husband went down for help, the first night. Per. He hasn't come back.", 'qroom', DAY, (1180, 690, 1.7, 1.95, 0, 0), [Y(640, 1040, 1.5, 'stand', 0, 'soft'), ED(1180, 1040, 1.5, 'still', 1, 'sad')], voice='edda', au=au(sad=1), gap=.5)
V("At one in the morning, a motor starts to whine above your bed.", 'qroom', NIGHT, (700, 760, 1.25, 1.45, 0, 0), [Y(560, 940, 1.35, 'sit', 0, 'fear')], au=au(tension=1, hum=1, metalcreak=.6, hb=.6))
V("The great telescope is turning by itself. Not up at the stars. Down.", 'qdomed', NIGHT, (960, 560, 1.05, 1.3, 0, 0), [Y(380, 1040, 1.3, 'walk', 0, 'fear', mv=30)], au=au(tension=1, hum=1, clunks=.6, riser=.5))
V("You put your eye to it.", 'qdomed', NIGHT, (620, 700, 1.7, 2.0, 0, 0), [Y(440, 1040, 1.4, 'peek', 0, 'fear')], au=au(tension=1, silence=.6, hb=1))
V("A path. A snow pole with the number twenty-one. And beside it, a man.", 'qeye21', NIGHT, (960, 540, 1.0, 1.3, 0, 0), au=au(tension=1, sting=.9, hb=1, wind=.4), flash='white')
V("He is perfectly still. His face is turned up, straight into your eye.", 'qeye21', NIGHT, (990, 450, 1.7, 2.3, 0, 0), au=au(tension=1, hb=1, silence=.5))
V("Come away from there. The drive's faulty. It always swings to that spot.", 'qdomed', NIGHT, (800, 660, 1.4, 1.55, 0, 0), [Y(440, 1040, 1.4, 'turn', 0, 'fear'), ED(980, 1040, 1.4, 'stand', 1, 'det')], voice='edda', au=au(tension=.7))
V("The poles stand a hundred metres apart. So that man is two kilometres down the path.", 'card', card=C(t='poles', at=21), au=au(tension=.6, mystery=.8, tick=1))
CARD(C(t='day', n=3), 1.0)

# ================= DAY 3 — NUMBERS + THE PLAN =================
V("Day three. Edda lays every packet out on the floor, and counts.", 'qroom', DAY, (900, 820, 1.25, 1.4, 0, 0), [ED(700, 1040, 1.45, 'kneel', 0, 'det'), Y(1260, 1040, 1.45, 'kneel', 1, 'det'), PROP('qfood', 980, 1030)], au=au(tension=.3, cans=1), day=3)
V("A hundred and eight thousand calories. Two people. Thirty days exactly.", 'card', card=C(t='sup', day=3, rows=[['FOOD', 108000, ' cal', 'can', 10], ['DAYS', 30, '', 'can', 10]], note='1,800 EACH, EVERY DAY'), au=au(tension=.4, pops=1))
V("On the thirtieth night, an army helicopter flies the far valley. Forty kilometres off.", 'qroom', DAY, (980, 620, 1.3, 1.45, 0, 0), [ED(1180, 1040, 1.5, 'point', 1, 'det'), Y(620, 1040, 1.5, 'stand', 0, 'det')], voice='edda', au=au(tension=.5, static=.3, mystery=.5))
V("If they see a light, they come. If they don't, they never fly it again.", 'qroom', DAY, (1180, 660, 1.7, 1.85, 0, 0), [ED(1180, 1040, 1.5, 'still', 1, 'det'), Y(620, 1040, 1.5, 'stand', 0, 'det')], voice='edda', au=au(tension=.7))
V("You hold up your little torch. She almost smiles.", 'qroom', DAY, (700, 680, 1.55, 1.65, 0, 0), [ED(1180, 1040, 1.5, 'still', 1, 'soft'), Y(620, 1040, 1.5, 'lift', 0, 'soft')], au=au(warm=.7, click=1))
V("No. We use him. Put a lamp where your eye goes, and this lens throws a beam.", 'qdome', NIGHT, (900, 520, 1.1, 1.35, 0, 0), [ED(520, 1040, 1.4, 'point', 0, 'soft'), Y(320, 1040, 1.3, 'lookup', 0, 'soft')], voice='edda', au=au(mystery=.8, warm=.4, riser=.3))
V("Then she flicks the porch light. Once. Twice. Three times.", 'qext', NIGHT, (960, 560, 1.5, 1.65, 0, 0), [PROP('qporch', 1110, 640, flashes=3)], fx=['snow'], au=au(click=1, wind=.6, sad=.4))
V("Per always did that, coming home. So I'd know it was him.", 'qroom', NIGHT, (1180, 680, 1.7, 1.9, 0, 0), [ED(1180, 1040, 1.5, 'still', 1, 'sad')], voice='edda', au=au(sad=1, warm=.4), gap=.7)
CARD(C(t='day', n=5), 1.0)

# ================= DAY 5 — RULES =================
V("Day five. Edda gives you the rules, standing in a cloud of her own breath.", 'qdome', NIGHT, (700, 700, 1.35, 1.5, 0, 0), [ED(820, 1040, 1.5, 'stand', 1, 'det'), Y(480, 1040, 1.45, 'stand', 0, 'det')], fx=['breath'], au=au(wind=.5, tension=.3), day=5)
V("One. The dome stays cold.", 'card', card=C(t='rule', n=1, icon='frost', a='THE DOME STAYS COLD', b='No stove. No heater.'), au=au(tension=.6, hit=.8))
V("Two. Read the thermometer before you touch anything.", 'card', card=C(t='rule', n=2, icon='therm', a='CHECK THE NUMBER', b='Above −10, they move.'), au=au(tension=.6, hit=.8))
V("Three. The gallery door is latched at night. Every night. No exceptions.", 'qlatch', NIGHT, (960, 540, 1.0, 1.25, 0, 0), au=au(tension=.6, click=1, hit=.5))
V("And the man at pole twenty-one?", 'qdome', NIGHT, (500, 660, 1.8, 1.9, 0, 0), [ED(820, 1040, 1.5, 'stand', 1, 'det'), Y(480, 1040, 1.45, 'stand', 0, 'sad')], au=au(tension=.5))
V("Frozen things can't hurt you.", 'qdome', NIGHT, (840, 660, 1.9, 2.05, 0, 0), [ED(820, 1040, 1.5, 'still', 0, 'sad'), Y(480, 1040, 1.45, 'stand', 0, 'sad')], voice='edda', au=au(tension=.6, sad=.5))
V("She doesn't look at you when she says it.", 'qdome', NIGHT, (820, 660, 2.0, 2.2, 0, 0), [ED(820, 1040, 1.5, 'still', 0, 'sad')], au=au(mystery=.8), gap=.6)
CARD(C(t='day', n=8), 1.0)

# ================= DAY 8 — WHO MOVES IT =================
V("Day eight. One a.m. The motor whines again.", 'qdomed', NIGHT, (960, 560, 1.1, 1.3, 0, 0), au=au(tension=.9, hum=1, clunks=.5), day=8)
V("This time you don't look through the telescope. You look at its computer.", 'qroom', NIGHT, (1560, 640, 1.3, 1.9, 0, 0), [Y(1340, 1040, 1.45, 'crouch', 0, 'det')], au=au(tension=.9, tick=.8, mystery=.6))
V("Every night at one, it swings to a saved target. The target has a name.", 'card', card=RCPT('DRIVE LOG', ['SLEW ....... 01:00', 'REPEAT ..... NIGHTLY', 'TARGET ..... "PER"', 'SAVED ...... DAY 2', 'USER ....... E. FALK'], hi=2), au=au(tension=1, mystery=1, hit=.8, tick=1))
V("Edda is standing in the doorway, holding two mugs.", 'qroom', NIGHT, (900, 660, 1.2, 1.35, 0, 0), [ED(560, 1040, 1.5, 'hold', 0, 'sad'), PROP('qmug', 700, 812), Y(1340, 1040, 1.45, 'turn', 1, 'sad')], au=au(silence=.4, sad=.5))
V("Forty-one years. I can't get to sleep without seeing he's still there.", 'qroom', NIGHT, (560, 660, 1.75, 1.95, 0, 0), [ED(560, 1040, 1.5, 'still', 0, 'sad')], voice='edda', au=au(sad=1, warm=.3))
V("So you sit up with her. She tells you he snored, and cheated at cards.", 'qroom', NIGHT, (900, 800, 1.35, 1.5, 0, 0), [ED(720, 1020, 1.45, 'sit', 0, 'soft'), Y(1160, 1020, 1.45, 'sit', 1, 'soft'), PROP('qlantern', 940, 930)], au=au(warm=1))
V("You drink your tea too fast. He did that.", 'qroom', NIGHT, (900, 780, 1.6, 1.75, 0, 0), [ED(720, 1020, 1.45, 'sit', 0, 'soft'), Y(1160, 1020, 1.45, 'sit', 1, 'soft'), PROP('qlantern', 940, 930)], voice='edda', au=au(warm=.9, sad=.3), gap=.7)
CARD(C(t='day', n=11), 1.0)

# ================= DAY 11 — LOSS =================
V("Day eleven. A gale rips every solar panel off the south wall.", 'qext', DAY, (900, 640, 1.2, 1.4, 0, 0, 8), [PROP('qpanels', 640, 720)], fx=['blizz'], au=au(tension=1, wind=1, crash=1, metalcrash=.6, hit=1), flash='white', day=11)
V("Nine kilowatt hours left in the battery. And nothing coming in, ever again.", 'card', card=C(t='sup', day=11, rows=[['BATTERY', 9, ' kWh', 'qbatt', 9], ['PANELS', 0, '', 'frost', 0]], note='19 DAYS TO GO'), au=au(tension=.9, tick=1))
V("The signal lamp needs one. That leaves four hundred watt hours a day to stay alive.", 'card', card=RCPT('THE BATTERY', ['LEFT ........ 9.0 kWh', 'SIGNAL ...... 1.0 kWh', 'HEAT ........ 8.0 kWh', 'DAYS ........ 19 + 1', 'PER DAY ..... 0.4 kWh'], hi=4), au=au(tension=.8, tick=1))
V("Your warm room drops to two degrees. You sleep in your boots.", 'qroomc', NIGHT, (900, 820, 1.25, 1.4, 0, 0), [ED(760, 1010, 1.35, 'sleep', 0, 'sleep'), Y(1350, 1010, 1.35, 'sleep', 0, 'sleep')], fx=['breath'], au=au(wind=.8, sad=.4), gap=.5)
CARD(C(t='day', n=14), 1.0)

# ================= DAY 14 — THE WARM WIND =================
V("Day fourteen. The wind swings round from the south. It feels soft on your face.", 'qext', DAY, (500, 700, 1.4, 1.55, 0, 0), [Y(430, 1020, 1.1, 'lookup', 0, 'soft')], fx=['snow'], au=au(wind=.8, drip=.8, warm=.3), day=14)
V("Foehn. A warm wind. It pours over the ridge and thaws everything.", 'qext', DAY, (700, 700, 1.5, 1.65, 0, 0), [Y(430, 1020, 1.1, 'stand', 0, 'soft'), ED(640, 1020, 1.1, 'point', 0, 'fear')], voice='edda', au=au(tension=.8, wind=.9, drip=1))
V("By midnight, it's minus seven on the path.", 'card', card=THERM('ON THE PATH', -22, -7, 'WARM WIND'), au=au(tension=1, tick=1, drip=1, hb=.8))
V("At one, the telescope finds pole twenty-one. There's nobody there.", 'qeyex', NIGHT, (960, 540, 1.0, 1.35, 0, 0), au=au(tension=1, silence=.6, hb=1, sting=.5))
V("Edda winds the wheel by hand, pole after pole. Twenty. Seventeen. Fifteen.", 'card', card=C(t='poles', at=13, from_=21), au=au(tension=1, tick=1, riser=.6))
V("Pole thirteen. He's walking. Slowly. Uphill.", 'qeye13', NIGHT, (960, 540, 1.1, 1.5, 0, 0), au=au(tension=1, hb=1, stepssoft=.6, sting=.6))
V("Below him, a ski bus lies on its side. Its doors are open.", 'qeyeb', NIGHT, (960, 560, 1.0, 1.25, 0, 0), au=au(tension=1, mystery=.8, groan=.5))
V("You count heads on the path. Thirty-one.", 'qeyem', NIGHT, (960, 620, 1.1, 1.45, -80, 0), au=au(tension=1, groan=.8, hb=1))
V("It'll freeze again before morning. They'll stop.", 'qdomed', NIGHT, (800, 660, 1.45, 1.6, 0, 0), [ED(820, 1040, 1.5, 'still', 0, 'fear'), Y(440, 1040, 1.45, 'stand', 0, 'fear')], voice='edda', au=au(tension=.7))
V("They do. Her husband stops at pole six. Six hundred metres from your door.", 'qeye6', DUSK, (990, 500, 1.2, 1.7, 0, 0), au=au(tension=1, hit=.8, hb=1), gap=.5)
V("Day sixteen. The warm wind comes back just after dark. You check the gallery door. Latched.", 'qlatch', NIGHT, (960, 540, 1.15, 1.35, 0, 0), au=au(tension=.9, wind=.8, click=1, drip=.5), day=16)
V("Edda says goodnight, and doesn't meet your eye.", 'qroom', NIGHT, (1180, 660, 1.6, 1.8, 0, 0), [ED(1180, 1040, 1.5, 'turn', 1, 'sad')], au=au(mystery=.9, silence=.4), gap=.7)
CARD(C(t='day', n=17), 1.0)

# ================= DAY 17 — MIDPOINT =================
V("Day seventeen. Midnight. Frost has crept over the big lens, so you go to wipe it.", 'qdomew', NIGHT, (960, 560, 1.1, 1.35, 0, 0), [Y(440, 1040, 1.45, 'reach', 0, 'det')], au=au(tension=.8, stepssoft=1, drip=.6, hb=.5), day=17)
V("And there's the face. Snow on his beard. An orange wool hat.", 'qlens', NIGHT, (960, 520, 1.15, 1.55, 0, 0), au=au(tension=1, sting=1, hb=1), flash='white')
V("Behind you, the gallery door is swinging. Nothing is broken.", 'qdomeo', NIGHT, (500, 600, 1.35, 1.55, 0, 0), [PR(430, 1040, 1.6, 'shamble', 0, red=1)], fx=['snow'], au=au(tension=1, wind=.8, creak=1, hb=1))
V("Someone lifted the latch.", 'qlatchu', NIGHT, (960, 540, 1.3, 1.55, 0, 0), au=au(tension=1, silence=.6, click=1), gap=.5)
V("I did. Every night he walked. So he wouldn't have to stand outside.", 'qdomeo', NIGHT, (1120, 660, 1.6, 1.8, 0, 0), [ED(1150, 1040, 1.5, 'still', 1, 'sad')], voice='edda', au=au(sad=1, tension=.5, wind=.3))
V("She walks past you, straight up to him, and says his name.", 'qdomeo', NIGHT, (760, 660, 1.2, 1.4, 0, 0), [PR(520, 1040, 1.6, 'still'), ED(1000, 1040, 1.45, 'walk', 1, 'soft', mv=-60), Y(1560, 1040, 1.45, 'scared', 1, 'fear')], au=au(tension=1, hb=1, stepssoft=.8))
V("Per. You're home, love.", 'qdomeo', NIGHT, (660, 620, 1.7, 1.9, 0, 0), [PR(540, 1040, 1.6, 'still'), ED(790, 1040, 1.45, 'stand', 1, 'soft')], voice='edda', au=au(warm=.8, sad=.8, silence=.3), gap=.7)
V("And he stops. His head tilts. His hand comes up to her cheek, as gently as anything.", 'qdomeo', NIGHT, (660, 590, 2.0, 2.3, 0, 0), [PR(540, 1040, 1.6, 'reach'), ED(790, 1040, 1.45, 'stand', 1, 'soft')], au=au(warm=.9, sad=.6, hb=.6))
V("Then it drops to her wrist, and he bites.", 'qdomeo', NIGHT, (690, 660, 1.8, 2.2, 0, 0, 12), [PR(570, 1040, 1.6, 'lunge', red=1), ED(790, 1040, 1.45, 'scared', 1, 'fear')], au=au(tension=1, sting=1, growl=1, hit=1, scream=.4), flash='red')
V("Cold. You need cold, right now.", 'qdomeo', NIGHT, (1560, 620, 1.7, 2.0, 0, 0), [Y(1560, 1040, 1.45, 'scared', 1, 'fear')], au=au(tension=1, hb=1, riser=.8))
V("Under the telescope sits the camera's coolant tank. Thirty litres of liquid nitrogen.", 'qtank', NIGHT, (960, 620, 1.1, 1.4, 0, 0), au=au(tension=1, hum=.6, mystery=.6))
V("Minus one hundred and ninety-six degrees. You kick it over.", 'qdomeo', NIGHT, (900, 720, 1.2, 1.35, 0, 0, 10), [PR(600, 1040, 1.6, 'lunge', red=1), Y(1250, 1040, 1.45, 'push', 1, 'det'), PROP('qtankfall', 1000, 1030), PROP('qcloud', 1000, 1040, grow=1)], au=au(tension=1, metalcrash=1, water=1, hit=1, static=.5), flash='white')
V("White cloud swallows the floor. His legs stop. Then his arms.", 'qdomeo', NIGHT, (680, 740, 1.4, 1.6, 0, 0), [PR(600, 1040, 1.6, 'reach'), PROP('qcloud', 760, 1040)], au=au(silence=.4, static=.4, creak=1, tension=.8))
V("He freezes where he stands, one hand stretched toward the telescope.", 'qdomef', NIGHT, (760, 640, 1.25, 1.45, 0, 0), [PR(470, 1040, 1.6, 'reach'), PROP('qcloud', 700, 1060, thin=1)], au=au(sad=.8, wind=.5, silence=.3), gap=.8)
CARD(C(t='day', n=18), 1.0)

# ================= DAY 18–21 — THE LINE =================
V("Day eighteen. Edda's arm is grey up to the elbow.", 'qroom', DAY, (900, 760, 1.35, 1.55, 0, 0), [ED(720, 1020, 1.45, 'sit', 0, 'sad'), Y(1100, 1040, 1.45, 'kneel', 1, 'sad'), PROP('qgreyarm', 745, 852)], au=au(tension=.7, sad=.6), day=18)
V("In a warm bed, I've got a day. Out in the cold, longer. Cold slows everything.", 'qroom', DAY, (720, 720, 1.8, 2.0, 0, 0), [ED(720, 1020, 1.45, 'sit', 0, 'det'), PROP('qgreyarm', 745, 852)], voice='edda', au=au(tension=.6, mystery=.5))
V("So she moves into the dome. Two sleeping bags, minus twenty, beside her husband.", 'qdomef', NIGHT, (800, 700, 1.15, 1.35, 0, 0), [PR(470, 1040, 1.6, 'reach'), PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'sleep')], au=au(sad=.9, wind=.5))
V("Every degree warmer, she's closer to turning. Every degree colder, closer to never waking.", 'card', card=C(t='edda'), au=au(tension=.9, tick=1, hb=.8))
V("Each morning you hold the little mirror to her mouth. The dead don't breathe.", 'qmirror', DAY, (960, 540, 1.05, 1.25, 0, 0), [PROP('qfog', 1010, 520)], au=au(tension=.8, breath=1, silence=.4))
V("While the glass fogs, she's still Edda.", 'qmirror', DAY, (1010, 520, 1.6, 1.9, 0, 0), [PROP('qfog', 1010, 520)], au=au(warm=.6, breath=1, sad=.5), gap=.6)
V("Day twenty-one. Her fingers are too stiff for a spoon, so you feed her. She hates it.", 'qdomef', DAY, (900, 760, 1.55, 1.7, 0, 0), [PR(470, 1040, 1.6, 'reach'), PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'det'), Y(660, 1040, 1.45, 'reach', 0, 'soft')], au=au(warm=.6), day=21)
V("Nobody has spoon-fed me since I was two, and I didn't care for it then.", 'qdomef', DAY, (900, 720, 2.0, 2.15, 0, 0), [PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'det'), Y(660, 1040, 1.45, 'stand', 0, 'soft')], voice='edda', au=au(warm=.9))
CARD(C(t='day', n=23), 1.0)

# ================= DAY 23 — AIM IT =================
V("Day twenty-three. She teaches you the telescope from her chair, with her eyes shut.", 'qdomef', DAY, (800, 660, 1.15, 1.3, 0, 0), [PR(470, 1040, 1.6, 'reach'), PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'sleep'), Y(1400, 1040, 1.45, 'reach', 1, 'det')], au=au(tension=.3, hum=.6), day=23)
V("The airfield is down there. Bearing two one four. Three degrees below level.", 'card', card=RCPT('AIM THE BEAM', ['BEARING ....... 214', 'HEIGHT ........ -3', 'DISTANCE ...... 40 km', 'WHEN ..... DAY 30, 22:00'], hi=1), au=au(mystery=.7, tick=1))
V("But this telescope was built to look up. A steel stop won't let it go any lower.", 'qstop', DAY, (960, 560, 1.0, 1.2, 0, 0), au=au(tension=.8, metalcreak=1))
V("You take a spanner to it. Two hours. Three frozen knuckles. The bolt gives!", 'qstop', DAY, (1000, 560, 1.3, 1.55, 0, 0, 4), [PROP('qspanner', 960, 560)], au=au(tension=.7, hammer=1, snap=.8, strain=1))
CARD(C(t='day', n=27), 1.0)

# ================= DAY 27 — THE PROMISE =================
V("Day twenty-seven. Edda asks you for one thing.", 'qdomef', NIGHT, (900, 700, 1.5, 1.65, 0, 0), [PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'sad'), Y(660, 1040, 1.45, 'kneel', 0, 'sad')], au=au(sad=.8), day=27)
V("When the glass stops fogging, you leave me here with him, and you go.", 'qdomef', NIGHT, (900, 690, 2.0, 2.2, 0, 0), [PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'sad')], voice='edda', au=au(sad=1))
V("That night she calls you Per. Twice.", 'qdomef', NIGHT, (760, 660, 1.3, 1.5, 0, 0), [PR(470, 1040, 1.6, 'reach'), PROP('qchair', 900, 1040), ED(900, 1040, 1.4, 'sit', 1, 'sleep'), Y(660, 1040, 1.45, 'still', 0, 'sad')], au=au(sad=1, wind=.4), gap=.8)
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — THE SIGNAL =================
V("Day thirty. Nine p.m. The warm wind arrives, right on time to ruin you.", 'card', card=THERM('THE MOUNTAIN', -17, -6, 'WARM WIND · DAY 30'), au=au(tension=1, wind=1, drip=1, tick=1, hb=1), day=30)
V("Down the path, thirty-one heads lift.", 'qeyem', NIGHT, (960, 620, 1.3, 1.6, 100, 0), au=au(tension=1, groan=1, hb=1))
V("You bolt the lamp in behind the eyepiece, and throw the switch.", 'qdomes', NIGHT, (620, 680, 1.35, 1.55, 0, 0), [PR(290, 1040, 1.6, 'still'), Y(570, 1040, 1.45, 'reach', 0, 'det'), PROP('qlamp', 740, 830, on=.8)], au=au(tension=.9, click=1, hum=1, riser=.8))
V("A white bar of light leaps off the mountain and lands on the valley floor!", 'qext', NIGHT, (960, 540, 1.0, 1.12, 0, 0), [PROP('qbeam', 960, 290, flashes=0)], au=au(warm=.6, hit=1, hum=1, riser=.5), flash='white')
V("Thirty-one faces turn toward it. Then they start to climb.", 'qeyem', NIGHT, (900, 600, 1.0, 1.4, -100, 0), [PROP('qglare', 0, 0)], au=au(tension=1, groan=1, stepsmany=1, hb=1))
V("Behind you, something drips.", 'qdomes', NIGHT, (360, 540, 1.7, 2.0, 0, 0), [PR(330, 1040, 1.6, 'still', drip=1), PROP('qlamp', 740, 830)], au=au(tension=1, drip=1, silence=.6, hb=.8))
V("The lamp is a heater. And Per is standing one metre from it.", 'qdomes', NIGHT, (600, 640, 1.3, 1.5, 0, 0), [PR(330, 1040, 1.6, 'still', drip=1), PROP('qlamp', 740, 830), ED(1120, 1040, 1.4, 'sit', 1, 'sleep'), PROP('qchair', 1120, 1040)], au=au(tension=1, hum=1, drip=1, tick=1))
V("Four minutes. His fingers start to move.", 'qdomes', NIGHT, (620, 640, 1.9, 2.2, 0, 0, 3), [PR(430, 1040, 1.6, 'reach', drip=1), PROP('qlamp', 740, 830)], au=au(tension=1, creak=1, hb=1, clock=.6))
V("Six minutes. Fists hit the gallery door. The latch holds. Just.", 'qlatchx', NIGHT, (960, 540, 1.1, 1.3, 0, 0, 14), [PROP('qfists', 0, 0)], au=au(tension=1, knocks=1, thud=1, groan=.8, hb=1), flash='red')
V("Observatory, we see you! Two minutes. Get as high as you can.", 'qradio', NIGHT, (960, 560, 1.0, 1.15, 0, 0), voice='pilot', au=au(static=.7, tension=.7, beep=1))
V("The only way up is the ladder in the dome's slit, out onto the roof.", 'qdomes', NIGHT, (1450, 640, 1.25, 1.45, 0, -40), [Y(1500, 1030, 1.5, 'lift', 0, 'det'), PROP('qlamp', 740, 830)], au=au(tension=.9, wind=.8, riser=.5))
V("Per turns his head. He looks at your throat.", 'qdomes', NIGHT, (600, 460, 1.8, 2.2, 0, 0), [PR(520, 1040, 1.6, 'turn', red=1), PROP('qlamp', 740, 830)], au=au(tension=1, growl=1, hb=1, sting=.7))
V("And a grey hand closes around his. Edda is out of her chair.", 'qdomes', NIGHT, (760, 660, 1.35, 1.55, 0, 0), [PR(520, 1040, 1.6, 'reach', red=1), ED(780, 1040, 1.45, 'reach', 1, 'det'), PROP('qlamp', 740, 830)], au=au(tension=1, hit=.8, hb=1))
V("Not that one, love. Look at me.", 'qdomes', NIGHT, (660, 610, 1.9, 2.1, 0, 0), [PR(520, 1040, 1.6, 'still'), ED(780, 1040, 1.45, 'reach', 1, 'soft')], voice='edda', au=au(sad=.8, silence=.4, hb=.6), gap=.6)
V("He looks. He lets her walk him back to the switch, slow as a dance.", 'qdomes', NIGHT, (700, 700, 1.3, 1.5, 0, 0), [PR(470, 1040, 1.6, 'still'), ED(800, 1040, 1.45, 'walk', 1, 'soft'), PROP('qlamp', 740, 830)], au=au(sad=1, warm=.6))
V("She tries to say your name. She can't find it.", 'qdomes', NIGHT, (800, 640, 2.0, 2.2, 0, 0), [ED(800, 1040, 1.45, 'still', 0, 'sad')], au=au(sad=1, silence=.4))
V("Red scarf. Off you go.", 'qdomes', NIGHT, (800, 640, 2.2, 2.35, 0, 0), [ED(800, 1040, 1.45, 'point', 0, 'soft')], voice='edda', au=au(sad=1, warm=.5), gap=.9)
V("You climb. On the roof, the wind nearly throws you off.", 'qroof', NIGHT, (900, 600, 1.05, 1.25, 0, 0, 7), [Y(800, 800, 1.3, 'crouch', 0, 'fear')], fx=['blizz'], au=au(tension=1, wind=1, strain=.6, motor=.6))
V("The winch line swings. You miss it. It swings back, and you clip on!", 'qroof', NIGHT, (900, 500, 1.2, 1.4, 0, 0, 6), [Y(800, 800, 1.3, 'lift', 0, 'det'), PROP('qline', 920, 520)], fx=['blizz'], au=au(tension=1, wind=1, motor=1, metalcreak=.6, hit=.7))
V("Below you, the gallery is packed with them. The door is still shut.", 'qcrowd', NIGHT, (960, 640, 1.05, 1.3, 0, 0), fx=['snow'], au=au(tension=.9, groan=1, motor=.7, wind=.5))
V("As you lift away, the beam goes dark.", 'qext', NIGHT, (960, 480, 1.1, 1.3, 0, 0), fx=['snow'], au=au(silence=.6, motor=.6, wind=.4))
V("Then it comes back. Once. Twice. Three times.", 'qext', NIGHT, (960, 420, 1.3, 1.45, 0, 0), [PROP('qbeam', 960, 290, flashes=3)], fx=['snow'], au=au(click=1, warm=.6, sad=.7, motor=.4), gap=.6)
V("Somebody's still down there. Do we go back?", 'qheli', NIGHT, (900, 600, 1.15, 1.3, 0, 0), [Y(640, 1120, 2.1, 'still', 0, 'sad')], voice='pilot', au=au(motor=.8, static=.3, tension=.4))
V("Through his binoculars, you see Edda in her chair. Eyes closed.", 'qbino', NIGHT, (960, 540, 1.0, 1.1, 0, 0), au=au(sad=1, motor=.4))
V("The hand on the switch is his.", 'qbino', NIGHT, (760, 600, 1.45, 1.75, 0, 0), au=au(sad=1, warm=.6, silence=.3))
V("Coming home. So she'd know.", 'qbino', NIGHT, (900, 560, 1.2, 1.3, 0, 0), au=au(sad=1, warm=.8, motor=.3), gap=1.4)
CARD(C(t='blackend'), .9, au(silence=1))

# ================= ONE A.M. — THE HOOK =================
V("One in the morning. You're nearly asleep, when the pilot taps your shoulder.", 'qheli', NIGHT, (800, 640, 1.2, 1.35, 0, 0), [Y(640, 1120, 2.1, 'still', 0, 'sleep')], au=au(motor=.9, warm=.4))
V("Your telescope's moving.", 'qheli', NIGHT, (1000, 600, 1.15, 1.35, 0, 0), [Y(640, 1120, 2.1, 'turn', 0, 'fear')], voice='pilot', au=au(motor=.6, tension=.8, silence=.4), gap=.5)
V("It is. The great lens swings round, far behind you, until it points straight at you.", 'qfar', NIGHT, (960, 500, 1.2, 1.9, 0, 0), au=au(tension=1, hum=1, riser=.8, motor=.4))
V("It looks back.", 'qlenee', NIGHT, (960, 540, 1.05, 1.3, 0, 0), au=au(tension=1, hb=1, silence=.5, sting=.6), gap=.7)
V("It's Edda. Grey to the cheekbones. Watching you go.", 'qlenee', NIGHT, (960, 480, 1.4, 1.65, 0, 0), au=au(sad=1, tension=.7, hb=.8))
V("Then the glass in front of her mouth fogs. And clears. And fogs again.", 'qlenee', NIGHT, (960, 640, 1.5, 1.9, 0, 0), [PROP('qfog', 965, 690)], au=au(breath=1, tension=.9, hb=1, riser=.6))
V("Thirteen days after the bite, Edda Falk is still breathing.", 'qlenee', NIGHT, (960, 560, 1.2, 1.3, 0, 0), [PROP('qfog', 965, 690)], au=au(mystery=1, breath=1, drop_after=1), gap=1.2)
CARD(C(t='blackend'), 1.2, au(silence=1))
V("To be continued. Next: thirty days trapped in a ski resort hotel.", 'card', card=C(t='title', a='NEXT · ROOM 12 IS WARM'), au=au(tension=.5, mystery=1))
V("Do you think Per remembered her? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['DID PER', 'REMEMBER?']), au=au(tension=.4, mystery=.8, endtail5=1), gap=1.4)
CARD(C(t='blackend'), 2.5, au(silence=1, tension=.2))
