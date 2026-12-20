# S2E17 — "Zombie Outbreak: 30 Days Trapped At A Frozen Dam"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
AR = lambda x, y=1000, s=1.45, p='stand', f=0, e='det', **k: A('arne', x, y, s, p, f, e, **k)
LN = lambda x, y=1000, s=1.15, p='stand', f=0, e='soft', **k: A('lina', x, y, s, p, f, e, **k)
DD = lambda x, y=1000, s=1.45, p='still', f=0, v=0, e='fear', **k: A('inf', x, y, s, p, f, e, v=v, **k)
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

# ================= COLD OPEN — DAY 28 =================
V("Ninety-four metres of concrete. Six hundred frozen people sealed inside it. And a crack just opened.", 'dface2', NIGHT, (950, 560, 1.0, 1.2, 0, 0), fx=['snow'], au=au(tension=1, hb=.8, sting=.7, wind=.5), day=28, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake.", 'dgal', NIGHT, (960, 620, 1.0, 1.35, 0, 0), au=au(tension=1, hb=1, mystery=.8, creak=.5))
V("Tonight, blue light is shining out of the crack. And a grey hand is pushing through it.", 'dface3', NIGHT, (950, 560, 1.3, 1.8, 0, 0), fx=['chands', 'cspray'], cx=950, cy=560, nh=4, au=au(tension=1, sting=1, hb=1, groan=.5, water=.6), flash='red')
V("You're standing on top of the dam, right above it, with nowhere to go.", 'dcrest3', NIGHT, (960, 600, 1.0, 1.15, 0, 0), [Y(520, 1040, 1.5, 'scared', 0, 'fear')], fx=['chands', 'snow'], cx=950, cy=560, nh=5, au=au(tension=1, hb=1, wind=.6))
V("Beside you, nine-year-old Lina grips the rail. Her mother is one of the six hundred.", 'dcrest3', NIGHT, (1080, 700, 1.3, 1.5, 0, 0), [Y(520, 1040, 1.5, 'scared', 0, 'fear'), LN(1380, 1040, 1.2, 'scared', 1, 'fear')], fx=['chands'], cx=950, cy=560, nh=5, au=au(tension=1, sting=.6, hb=1, sad=.4))
V("Mama's in there.", 'dcrest3', NIGHT, (1380, 780, 1.9, 2.1, 0, 0), [LN(1380, 1040, 1.2, 'scared', 1, 'fear')], voice='lina', au=au(sad=.9, tension=.8, silence=.4, wind=.4), gap=.6)
V("If this wall breaks, forty million tonnes of water go down the valley, with six hundred of the dead inside it. You have one night.", 'dface3', NIGHT, (950, 540, 1.0, 1.25, 0, 0, 6), fx=['chands', 'cspray'], cx=950, cy=560, nh=7, au=au(tension=1, hb=1, riser=1, water=.8, groan=.7), flash='red', gap=.6)
CARD(C(t='title', a='27 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You read the crack gauges at Tarn Dam, the highest wall in the valley. It's a quiet job. Until noon.", 'dcrest0', DAY, (960, 640, 1.0, 1.15, 0, 0), [Y(900, 1040, 1.5, 'walk', 0, 'soft', mv=60)], fx=['snow'], au=au(tension=.4, wind=.6, stepssoft=1), day=1)
V("Tarn Dam.", 'card', card=RCPT('TARN DAM', ['HEIGHT ........ 94 m', 'CREST ......... 310 m', 'LAKE ..... 40 M tonnes', 'GALLERY ....... 420 m'], note='A TUNNEL INSIDE THE WALL', hi=3), au=au(tension=.4, tick=1))
V("At noon, nine army trucks grind up the dam road, packed with people from the valley. Six hundred of them.", 'dface', DAY, (960, 700, 1.0, 1.2, 0, 0), fx=['snow'], au=au(engine=.9, wind=.5, tension=.7, riser=.4))
V("A third of them are bitten, and the soldiers know it. So they do the only thing left. They march everyone into the gallery, a tunnel running through the middle of the wall.", 'dgal', DAY, (960, 640, 1.0, 1.25, 0, 0), au=au(tension=.8, stepsmany=1, groan=.4, hb=.6))
V("Outside, it's minus twenty-four. Inside the concrete, it holds minus fourteen all winter. By midnight, every one of them has frozen where they stand.", 'dgal', NIGHT, (960, 600, 1.2, 1.5, 0, 0), au=au(tension=1, silence=.6, creak=1, mystery=.6, wind=.4))
V("The soldiers weld the steel doors shut. Then the trucks drive away, and they don't come back.", 'dface', NIGHT, (960, 700, 1.0, 1.15, 0, 0), fx=['snow'], au=au(engine=.7, tension=.8, sad=.4, wind=.6, drop_after=1))
V("Lina's mother, Marta, was the shift engineer here. She was bitten on the road.", 'dhouse', NIGHT, (900, 640, 1.0, 1.2, 0, 0), [LN(600, 1040, 1.2, 'stand', 0, 'sad')], au=au(sad=.8, tension=.5, wind=.4))
V("She doesn't let her daughter see. She straightens Lina's pink hat, and walks into the gallery alone.", 'dhouse', NIGHT, (700, 800, 1.5, 1.7, 0, 0), [LN(600, 1040, 1.2, 'stand', 0, 'sad')], au=au(sad=1, warm=.4, wind=.4))
V("Mama said she'd be back by Friday.", 'dhouse', NIGHT, (600, 820, 1.8, 2.0, 0, 0), [LN(600, 1040, 1.2, 'stand', 0, 'sad')], voice='lina', au=au(sad=1, silence=.3), gap=.6)
V("Arne, the dam keeper, sixty-six years old, steps in front of her. Right. Control house. All of you.", 'dhouse3', NIGHT, (1000, 700, 1.1, 1.3, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'det'), LN(600, 1040, 1.2, 'stand', 0, 'sad'), Y(300, 1040, 1.5, 'stand', 0, 'soft')], au=au(tension=.5, warm=.4, wind=.4), gap=.4)

# ================= DAY 1-2 — NUMBERS + RULES =================
V("First problem: warmth. Minus twenty-four on the crest. The control house has a diesel heater, and three hundred litres.", 'dhouse3', NIGHT, (1130, 740, 1.2, 1.4, 0, 0), [AR(900, 1040, 1.5, 'point', 1, 'det')], au=au(tension=.5, wind=.5, warm=.4), day=2)
V("Ten litres a day. Exactly thirty days. And heat only ever rises, away from them.", 'card', card=C(t='sup', day=2, rows=[['FUEL', 300, ' L', 'can', 10], ['HEATER', 10, ' L/day', 'frost', 10]], note='THIRTY DAYS EXACTLY'), au=au(tension=.5, pops=1))
V("Second problem: food. The dam canteen's freezer holds two hundred and ten thousand calories. Seven thousand a day, for three. Also exactly thirty days.", 'card', card=C(t='sup', day=2, rows=[['FOOD', 210000, ' cal', 'can', 10], ['DAYS', 30, '', 'can', 10]], note='3 PEOPLE · 7,000 EVERY DAY'), au=au(tension=.5, pops=1))
V("One.", 'card', card=C(t='rule', n=1, icon='frost', a='SHAFT DOOR STAYS SHUT', b='The only way down to them.'), au=au(tension=.6, hit=.8))
V("Two. The heater runs two hours a day. Not a minute more.", 'card', card=C(t='rule', n=2, icon='therm', a='HEATER: 2 HOURS', b='Ten litres a day, no more.'), au=au(tension=.6, hit=.8))
V("Three. Read gauge G-7 every morning, and write it down. A dam talks, Arne says. You only have to listen.", 'card', card=C(t='rule', n=3, icon='therm', a='READ G-7 AT SIX', b='A steel ruler across a hairline crack.'), au=au(tension=.6, hit=.8))
CARD(C(t='day', n=3), 1.0)

# ================= DAY 3 — HEART + THE GAUGE =================
V("Day three. Gauge G-7 is a steel ruler bolted across a crack as thin as a hair. Point two of a millimetre.", 'dg0', DAY, (960, 500, 1.0, 1.3, 0, 0), au=au(tension=.5, tick=.6, wind=.3), day=3)
V("Normal, Arne says. Concrete doesn't crack. It develops opinions.", 'dhouse3', NIGHT, (1000, 760, 1.4, 1.6, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'soft')], voice='arne', au=au(warm=.6, tension=.3, wind=.3), gap=.5)
V("Every evening at six, Lina takes a piece of chalk, and draws a heart on the shaft door. One for each day her mother has been gone.", 'dhouse9', NIGHT, (1500, 640, 1.3, 1.6, 0, 0), [LN(1300, 1040, 1.2, 'lift', 1, 'soft')], au=au(sad=.8, warm=.6, tapping=.5))
V("By day nine, there are nine.", 'dhouse9', NIGHT, (1560, 560, 1.7, 1.9, 0, 0), au=au(sad=.8, silence=.3), gap=.4)
CARD(C(t='day', n=9), 1.0)

# ================= DAY 9 — THE LEAK =================
V("Day nine. G-7 reads one millimetre. Five times wider. And there's a wet stain under it.", 'dg1', DAY, (960, 560, 1.0, 1.3, 0, 0), au=au(tension=.8, tick=1, drip=.8, hb=.6), day=9)
V("A drip. Then a trickle. Three litres a minute, running out of the crack, and freezing in long white streaks down the face.", 'dface1', DAY, (950, 560, 1.0, 1.3, 0, 0), fx=['snow'], au=au(tension=.8, drip=1, wind=.5, hb=.6))
V("At night you see it. A faint blue glow, deep inside the crack.", 'dface1', NIGHT, (950, 560, 1.5, 1.9, 0, 0), au=au(tension=1, mystery=1, hb=.8, silence=.3), flash='red')
V("The emergency lights, Arne says. A blue strip along the whole gallery, running off the battery. He doesn't sound sure.", 'dhouse9', NIGHT, (1000, 700, 1.1, 1.3, 0, 0), [AR(900, 1040, 1.5, 'stand', 0, 'fear'), Y(500, 1040, 1.5, 'stand', 0, 'fear')], au=au(tension=.8, mystery=.8, wind=.5))
V("You catch the water in a cup, and push a thermometer into it. Plus three degrees.", 'dface1', DAY, (950, 780, 1.4, 1.7, 0, 0), [Y(700, 1040, 1.5, 'hold', 0, 'fear')], au=au(tension=1, tick=1, drip=1, hb=.8))
V("Plus three. In a world where the dead freeze at minus ten, that isn't a leak. It's a hot bath.", 'card', card=THERM('THE LEAK WATER', -24, 3, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=.8))
CARD(C(t='day', n=12), 1.0)

# ================= DAY 12 — MIDPOINT TWIST =================
V("Day twelve. Arne flips the page of the crack logbook, and finds a page you never turned. A note, in red marker, in Marta's handwriting.", 'dhouse9', NIGHT, (1100, 520, 1.3, 1.6, 0, 0), [AR(1000, 1040, 1.5, 'hold', 0, 'fear')], au=au(tension=.9, mystery=.8, wind=.4, sting=.5), day=12)
V("The note.", 'card', card=RCPT("MARTA'S NOTE", ['G-7 GROWS WITH THE LAKE', 'LAKE UP = LEAK UP', 'OUTLET VALVE 2 DROPS IT', 'KEY ROUND MY NECK. — M'], note='VALVE CHAMBER, FOOT OF DAM', hi=3), au=au(tension=.8, tick=1, sad=.4))
V("The crack isn't frost. It's the lake. Every centimetre of water pushes harder, and the water that gets through is warm.", 'dlake', DUSK, (960, 700, 1.0, 1.2, 0, 0), fx=['snow'], au=au(tension=.7, wind=.7, mystery=.6))
V("Valve two sits in a chamber at the foot of the dam. And the only key hangs round the neck of a woman frozen inside it.", 'dtoe', DAY, (960, 640, 1.0, 1.2, 0, 0), fx=['snow'], au=au(tension=.8, wind=.5, mystery=.7, hb=.6))
V("That's Mama's key.", 'dhouse9', NIGHT, (600, 820, 1.7, 1.9, 0, 0), [LN(600, 1040, 1.2, 'stand', 0, 'sad')], voice='lina', au=au(sad=.9, silence=.4), gap=.6)
V("She knew. She walked into that wall knowing exactly what would happen, and left a note for someone to find in time.", 'dhouse9', NIGHT, (1000, 760, 1.2, 1.4, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'sad'), Y(500, 1040, 1.5, 'stand', 0, 'soft')], au=au(sad=.8, warm=.3, wind=.4))
V("Day thirteen. At the foot of the dam, the leak has frozen into a glacier. Four metres of ice, right over the chamber door.", 'dtoe', DAY, (960, 700, 1.0, 1.2, 0, 0), [Y(500, 1040, 1.4, 'stand', 0, 'fear')], fx=['snow'], au=au(tension=.8, wind=.6, creak=.6), day=13)
V("Arne swings the ice axe for four hours. Twenty centimetres. Four metres is twenty days. And the crack won't wait twenty days.", 'dtoe', DAY, (1000, 760, 1.4, 1.6, 0, 0), [AR(700, 1040, 1.5, 'lift', 0, 'fear')], au=au(tension=.8, tapping=1, hb=.7, wind=.4), gap=.5)
CARD(C(t='day', n=14), 1.0)

# ================= DAY 14 — PLAN ONE =================
V("Day fourteen. Plan one: plug the crack. Pack it with snow, soak it with lake water, and let minus twenty-four freeze it solid.", 'dface2', DAY, (950, 540, 1.0, 1.2, 0, 0), fx=['snow'], au=au(tension=.6, wind=.6), day=14)
V("You go over the edge on a rope. Forty metres of face, a bucket of slush in each hand. And behind the crack, you can hear them. Not moving. Just the ice, ticking.", 'dfacer', NIGHT, (950, 620, 1.2, 1.5, 0, 0), [Y(960, 700, .8, 'hold', 0, 'fear')], fx=['snow'], au=au(tension=1, hb=1, wind=.8, creak=.8, silence=.3))
V("It takes six hours and every bucket. Then the drip stops.", 'dfacep', DAY, (950, 560, 1.0, 1.3, 0, 0), au=au(tension=.6, silence=.5, wind=.5, warm=.3))
V("Concrete doesn't crack, young one. But it can be persuaded.", 'dhouse9', NIGHT, (1000, 760, 1.5, 1.7, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'soft')], voice='arne', au=au(warm=.8, wind=.3), gap=.6)
CARD(C(t='day', n=20), 1.0)

# ================= DAY 20 — THE WARM WIND =================
V("Day twenty. At midnight, the wind turns. Minus twenty-four becomes minus four.", 'card', card=THERM('OUTSIDE', -24, -4, 'A WARM WIND'), au=au(tension=1, tick=1, wind=.9), day=20)
V("The snow on the mountains starts to melt. And the lake starts to rise. Thirty-five centimetres a day.", 'dlake', DAY, (960, 760, 1.0, 1.25, 0, 0), fx=['snow'], au=au(tension=.8, wind=.8, drip=.8, riser=.4))
V("The plug drips. Then it pours. By day twenty-four, G-7 reads nine millimetres, and four hundred litres a minute are coming out.", 'dg3', DAY, (960, 560, 1.0, 1.3, 0, 0), au=au(tension=1, drip=1, hb=.8, riser=.5), day=24)
V("The leak.", 'card', card=RCPT('THE LEAK', ['DAY 9 ........ 3 L/min', 'DAY 20 ...... 60 L/min', 'DAY 24 ..... 400 L/min', 'THE PLUG ....... GONE'], note='PLUS THREE DEGREES', hi=3), au=au(tension=.8, tick=1, hb=.6))
V("And the gallery is warming up. Minus fourteen. Minus twelve. Minus ten.", 'card', card=THERM('THE GALLERY', -14, -10, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1))
V("The warm wind brings one gift. The glacier over the chamber door is melting. Twenty-two centimetres of ice left.", 'dtoe2', DAY, (960, 760, 1.0, 1.3, 0, 0), [Y(500, 1040, 1.4, 'stand', 0, 'soft'), AR(1400, 1040, 1.5, 'point', 1, 'det')], au=au(tension=.6, drip=1, warm=.4, wind=.4))
V("Day twenty-six. In the gallery, behind the crack, one finger moves. Just one.", 'dgalc', NIGHT, (1280, 560, 1.4, 1.8, 0, 0), au=au(tension=1, sting=1, hb=1, silence=.4, drip=.6), day=26, flash='red')
V("We go on day twenty-eight, Arne says, when the ice is gone. Lina is already wearing her boots.", 'dhouse27', NIGHT, (1000, 760, 1.1, 1.3, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'det'), LN(600, 1040, 1.2, 'stand', 0, 'det'), Y(300, 1040, 1.5, 'stand', 0, 'fear')], au=au(tension=.8, hb=.7, wind=.5), gap=.5)
CARD(C(t='day', n=28), 1.0)

# ================= DAY 28 — CLIMAX =================
V("Day twenty-eight. Ten at night. G-7 reads forty millimetres, and the blue light pours out of the wall.", 'dg4', NIGHT, (960, 560, 1.0, 1.3, 0, 0, 6), au=au(tension=1, hb=1, drip=1, creak=1, riser=.8), day=28, flash='white')
V("A hand comes through. Then another. Eleven guests, wet and grey, pushing out of the stone.", 'dface3', NIGHT, (950, 560, 1.2, 1.7, 0, 0, 5), fx=['chands', 'cspray'], cx=950, cy=560, nh=7, au=au(tension=1, groan=1, sting=1, hb=1, water=.8), flash='red')
V("You can't wait for dawn. You go down the service stairs, five hundred and twenty steps, zigzagging down the face. Right under the crack.", 'dface3', NIGHT, (1450, 620, 1.2, 1.4, 0, 0), [AR(1380, 930, .5, 'walk', 0, 'det', mv=-10), Y(1400, 930, .5, 'walk', 0, 'fear', mv=-10)], fx=['chands', 'cspray'], cx=950, cy=560, nh=7, au=au(tension=1, stepssoft=1, hb=.8, wind=.7))
V("Wrap your boots in felt, Arne whispers. They hear everything.", 'dface2', NIGHT, (1450, 700, 1.4, 1.6, 0, 0), [AR(1380, 960, .6, 'crouchwalk', 0, 'fear'), Y(1480, 960, .6, 'crouchwalk', 0, 'fear')], voice='arne', au=au(tension=1, stepssoft=.8, hb=.8, silence=.3), gap=.4)
V("Warm water rains down from the crack, steaming in the freezing air. And a grey hand slides out over your head.", 'dface3', NIGHT, (1000, 560, 1.5, 1.9, 0, 0, 4), [Y(1300, 800, .6, 'crouch', 0, 'fear')], fx=['chands', 'cspray'], cx=950, cy=560, nh=7, au=au(tension=1, water=1, hb=1, sting=1, groan=.6), flash='red')
V("You freeze, with your breath held. The fingers close on nothing. Then pull back.", 'dface3', NIGHT, (1200, 640, 1.6, 1.9, 0, 0), [Y(1300, 800, .6, 'crouch', 0, 'fear')], fx=['chands'], cx=950, cy=560, nh=4, au=au(tension=1, silence=.8, hb=1, drop_after=1), gap=.5)
V("At the foot, the ice is gone. The chamber door stands open a hand's width, and a blue glow leaks out.", 'dtoe3', NIGHT, (960, 700, 1.0, 1.3, 0, 0), [Y(500, 1040, 1.4, 'crouchwalk', 0, 'fear', mv=60), AR(300, 1040, 1.5, 'crouchwalk', 0, 'fear', mv=60), LN(700, 1040, 1.15, 'crouchwalk', 0, 'fear', mv=60)], au=au(tension=1, hb=.9, wind=.6, stepssoft=.8))
V("Marta stands beside the valve wheel. Orange vest. Frost in her hair. The key still hanging on its blue lanyard round her neck.", 'dvalve', NIGHT, (700, 700, 1.1, 1.5, 0, 0), au=au(tension=.9, sad=.6, hb=.8, mystery=.6, silence=.3))
V("Lina doesn't scream. She walks up to her mother, and lifts the lanyard over her head, one frozen strand of hair at a time.", 'dvalve', NIGHT, (700, 800, 1.5, 1.8, 0, 0), [LN(900, 1040, 1.2, 'lift', 1, 'sad')], au=au(sad=1, silence=.5, hb=.8, warm=.3))
V("You said Friday, Mama. It's been four Fridays.", 'dvalve', NIGHT, (700, 760, 1.9, 2.1, 0, 0), [LN(900, 1040, 1.2, 'stand', 1, 'sad')], voice='lina', au=au(sad=1, silence=.4), gap=.7)
V("Three hundred and eighty turns of the wheel. Six seconds a turn. Thirty-eight minutes, with the whole dam screaming over your head.", 'dvalvek', NIGHT, (1400, 600, 1.0, 1.3, 0, 0, 4), [Y(1300, 1040, 1.5, 'push', 0, 'fear'), AR(1600, 1040, 1.5, 'push', 1, 'fear')], au=au(tension=1, strain=1, hb=1, riser=.8, creak=.8))
V("Lina counts out loud. Sixty. A hundred and twenty. Her voice never shakes.", 'dvalvet', NIGHT, (1100, 700, 1.1, 1.3, 0, 0), [LN(900, 1040, 1.15, 'stand', 1, 'soft'), Y(1300, 1040, 1.5, 'push', 0, 'fear'), AR(1600, 1040, 1.5, 'push', 1, 'fear')], au=au(tension=.8, strain=.8, warm=.4, hb=.8, tick=.6), gap=.4)
V("Above you, the wall tears open another metre. Three of the guests tumble out onto the face, and slide down the ice towards the door.", 'dtoe3', NIGHT, (960, 560, 1.0, 1.3, 0, 0, 8), [DD(560, 960, 1.5, 'reach', 0, 1, red=1), DD(1380, 980, 1.5, 'reach', 1, 2, red=1)], fx=['snow'], au=au(tension=1, groan=1, hit=1, hb=1, riser=.8), flash='red')
V("The infected can't open doors. But the steel is old, and the hinges are rusted. And they don't need to be clever, only heavy.", 'dvalve', NIGHT, (1100, 620, 1.1, 1.3, 0, 0, 7), [Y(1300, 1040, 1.5, 'push', 0, 'fear'), AR(1600, 1040, 1.5, 'push', 1, 'fear'), LN(900, 1040, 1.15, 'scared', 1, 'fear')], au=au(tension=1, slam=1, hb=1, strain=.8, groan=.8))
V("Three hundred and seventy-nine. Three hundred and eighty. The wheel stops.", 'dvalvet', NIGHT, (1460, 300, 1.3, 1.6, 0, 0, 4), au=au(tension=1, strain=1, hb=1, silence=.5, drop_after=1), gap=.7)
V("The outlet roars. A white wall of water shoots out into the dark, steaming, sixty tonnes a second.", 'dtoeo', NIGHT, (1500, 760, 1.0, 1.4, 0, 0, 6), fx=['snow'], au=au(water=1, riser=1, hit=1, wind=.8, hb=.8), flash='white')
V("At two in the morning, the leak is down to forty litres a minute. At four, ten. And the hands in the crack stop, mid-reach, frosted white.", 'dface2', NIGHT, (950, 560, 1.2, 1.5, 0, 0), fx=['chands'], cx=950, cy=560, nh=5, hstill=1, au=au(silence=.7, creak=1, sting=.5, water=.4, wind=.4))
V("Lina doesn't leave her mother's side. She draws one more chalk heart on the wall, beside her mother's boots.", 'dvalvek', NIGHT, (700, 820, 1.4, 1.7, 0, 0), [LN(900, 1040, 1.2, 'sit', 1, 'sad')], au=au(sad=1, warm=.8, tapping=.5, wind=.3), gap=.5)
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — THE CLIFFHANGER =================
V("Day thirty. The lake has dropped two metres. The crack is silent. And for the first time in a month, the river below the dam is running.", 'dlake', DAY, (960, 760, 1.0, 1.25, 0, 0), [Y(500, 1040, 1.4, 'stand', 0, 'soft'), AR(800, 1040, 1.5, 'stand', 0, 'soft'), LN(1100, 1040, 1.15, 'stand', 0, 'soft')], fx=['snow'], au=au(warm=1, wind=.5, water=.5, riser=.4), day=30)
V("At seven, the radio on Arne's belt crackles. A voice you've never heard.", 'dhouse27', DAY, (1000, 760, 1.2, 1.4, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'fear')], au=au(tension=.8, static=1, hb=.6, silence=.3))
V("Tarn Dam, this is Convoy Nine. We saw the river run. Stay inside. Do not go near the gallery. We're coming to collect the six hundred.", 'dhouse27', DAY, (1000, 780, 1.6, 1.8, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'fear')], voice='radio', au=au(static=1, mystery=1, sting=.6, hb=.8))
V("On the dam road, nine pairs of headlights are climbing out of the dawn. And every truck has its heater running.", 'dface', DAY, (960, 760, 1.0, 1.4, 0, 0), fx=['snow'], au=au(tension=1, engine=.9, mystery=1, hb=1, wind=.5))
V("Why would anyone bring heaters, to collect the dead?", 'dhouse27', DAY, (1000, 780, 1.9, 2.1, 0, 0), [AR(1000, 1040, 1.5, 'stand', 0, 'fear')], voice='arne', au=au(tension=1, sting=1, silence=.5, drop_after=1), gap=.8)
CARD(C(t='title', a='TO BE CONTINUED'), 2.5, au(hit=.8, drop=1))
