# S2E16 — "Zombie Outbreak: 30 Days Trapped In An Ice Hotel"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
IL = lambda x, y=1000, s=1.45, p='stand', f=0, e='det', **k: A('ilse', x, y, s, p, f, e, **k)
TR = lambda x, y=1000, s=1.45, p='stand', f=0, e='soft', **k: A('tor', x, y, s, p, f, e, **k)
DD = lambda x, y=1000, s=1.45, p='still', f=0, v=0, e='fear', **k: A('inf', x, y, s, p, f, e, v=v, **k)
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

# ================= COLD OPEN — DAY 9 =================
V("Sixteen guests, asleep in beds carved from ice. Every one of them frozen solid inside a sleeping bag.", 'icore', NIGHT, (960, 640, 1.0, 1.2, 0, 0), au=au(tension=1, hb=.8, sting=.6, wind=.3), day=9, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake.", 'icore', NIGHT, (960, 660, 1.4, 1.7, 0, 0), au=au(tension=1, hb=1, mystery=.8))
V("Tonight it's minus twelve. And the man in bed seven just breathed out a cloud.", 'iroomc', NIGHT, (500, 560, 1.2, 1.5, 0, 0), au=au(tension=1, sting=1, hb=1, groan=.4), flash='red')
V("You clamp a hand over your mouth. Your breath is warmer than he is.", 'iroomc', NIGHT, (900, 640, 1.0, 1.15, 0, 0), [Y(960, 1040, 1.6, 'scared', 0, 'fear')], fx=['breath'], au=au(tension=1, hb=1, silence=.5), bx=1010, by=800)
V("In the bed beside him, your friend Tor is asleep. Snoring. Every snore is a warm, wet cloud.", 'iroomc', NIGHT, (1300, 660, 1.1, 1.3, 0, 0), [TR(1500, 800, 1.5, 'sleep', 0, 'sleep'), Y(960, 1040, 1.6, 'scared', 0, 'fear')], au=au(tension=1, breath=1, hb=1, mystery=.6))
V("The frost on the dead man's eyelashes starts to melt. His left eye opens.", 'iroome', NIGHT, (330, 640, 1.7, 2.2, 0, 0), au=au(tension=1, sting=1, hb=1, drip=.8), flash='red')
V("You are trapped in a hotel made of ice. And one of the sleepers is waking up.", 'iroome', NIGHT, (900, 620, 1.0, 1.15, 0, 0), [Y(960, 1040, 1.6, 'scared', 0, 'fear')], au=au(tension=1, hb=1, drop_after=1), gap=.6)
CARD(C(t='title', a='8 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You carve ice for a living at the Isborg Ice Hotel, two hundred kilometres inside the Arctic Circle.", 'iext', DUSK, (960, 700, 1.0, 1.2, 0, 0), [Y(500, 1010, 1.0, 'walk', 0, 'soft', mv=60)], fx=['snow'], au=au(tension=.3, wind=.7, stepssoft=1, warm=.3), day=1)
V("Two thousand tons of river ice. Nineteen rooms, nineteen beds, and a bar with glasses made of ice.", 'card', card=RCPT('ISBORG ICE HOTEL', ['ICE ........... 2,000 t', 'ROOMS .......... 19', 'INSIDE ........ −5 °C', 'OUTSIDE ....... −31 °C'], hi=2), au=au(tension=.4, tick=1))
V("Tonight, nineteen guests sleep on reindeer skins, in sleeping bags rated to minus thirty.", 'icor', DUSK, (960, 640, 1.0, 1.2, 0, 0), au=au(warm=.5, wind=.3))
V("At ten to two in the morning, the radio on the reception desk crackles.", 'ilock', NIGHT, (960, 640, 1.0, 1.25, 0, 0), au=au(tension=.8, static=1, hb=.6, silence=.3))
V("Open every roof vent. Right now. Before they wake.", 'ilock', NIGHT, (960, 700, 1.4, 1.6, 0, 0), voice='summit', au=au(static=1, mystery=1, sting=.6, hb=.8))
V("Then the first cough rolls down the corridor. Nineteen guests sit up in their beds, grey-faced, with their mouths open.", 'iroomx', NIGHT, (960, 620, 1.0, 1.25, 0, 0, 4), [DD(500, 800, 1.5, 'reach', 0, 1), DD(1250, 800, 1.5, 'reach', 0, 2), Y(960, 1040, 1.5, 'crouch', 0, 'fear')], au=au(tension=1, groan=1, hb=1, sting=.8), flash='red')
V("Ilse doesn't ask who is calling. She is the master carver, sixty-three years old, and she built every one of those beds.", 'ilock', NIGHT, (900, 700, 1.3, 1.5, 0, 0), [IL(900, 1040, 1.5, 'stand', 0, 'det')], au=au(tension=.8, hb=.8, wind=.4))
V("She throws the iron lever. Twelve roof hatches slam open at once, and minus thirty-one pours in.", 'ihatcho', NIGHT, (800, 600, 1.0, 1.25, 0, 0, 8), [IL(640, 1040, 1.5, 'pull', 0, 'det')], fx=['blizz'], au=au(tension=1, hatch=1, wind=1, riser=.8, hit=1), flash='white')
V("Minus eight. Minus ten. Minus fourteen.", 'card', card=THERM('THE HOTEL', -5, -14, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, wind=.6))
V("At minus ten, the first guest stops mid-reach. Then the next. Then the whole corridor.", 'icorw', NIGHT, (960, 640, 1.0, 1.3, 0, 0), au=au(tension=1, silence=.7, creak=1, sting=.6), flash='white')
V("Nineteen guests, frozen in their beds. Not gone. Only asleep.", 'icor', NIGHT, (960, 700, 1.2, 1.4, 0, 0), [Y(400, 1040, 1.5, 'stand', 0, 'fear'), IL(1500, 1040, 1.5, 'stand', 1, 'det')], au=au(mystery=.8, wind=.4, silence=.3))
V("Keep the hotel cold, and they stay asleep.", 'icor', NIGHT, (1500, 760, 1.7, 1.9, 0, 0), [IL(1500, 1040, 1.5, 'stand', 1, 'sad')], voice='ilse', au=au(sad=.6, tension=.5, wind=.4))
V("At the ice bar, a man is hiding with a bottle in each hand. Tor, twenty-seven, the bartender, still wearing his apron.", 'ibar', NIGHT, (960, 640, 1.0, 1.25, 0, 0), [TR(960, 1040, 1.5, 'crouch', 0, 'fear')], au=au(tension=.5, glassclink=.6, hb=.5))
V("Well. That's the quietest crowd I've ever served.", 'ibar', NIGHT, (960, 760, 1.6, 1.8, 0, 0), [TR(960, 1040, 1.5, 'stand', 0, 'soft')], voice='tor', au=au(warm=.5, glassclink=.4), gap=.5)
CARD(C(t='day', n=2), 1.0)

# ================= DAY 2 — NUMBERS + RULES =================
V("Day two. First problem: warmth. Inside, it's minus fourteen, and all you have are coats.", 'icor', NIGHT, (960, 700, 1.1, 1.3, 0, 0), [Y(600, 1040, 1.5, 'stand', 0, 'fear'), IL(900, 1040, 1.5, 'stand', 0, 'det'), TR(1200, 1040, 1.5, 'stand', 1, 'fear')], fx=['breath'], au=au(tension=.5, wind=.5), day=2, bx=640, by=800)
V("A coat lasts six hours. A sleeping bag rated to minus thirty lasts all night, every night.", 'icor', NIGHT, (960, 760, 1.4, 1.6, 0, 0), [IL(900, 1040, 1.5, 'point', 0, 'det')], au=au(tension=.5, wind=.4))
V("There are nineteen bags in this hotel. And every one of them has a guest inside it.", 'ibed', NIGHT, (900, 640, 1.0, 1.2, 0, 0), [Y(400, 1040, 1.5, 'stand', 0, 'fear')], au=au(tension=.8, mystery=.6, silence=.3))
V("Right. Who's going to ask the lady nicely?", 'ibed', NIGHT, (1500, 760, 1.5, 1.7, 0, 0), [TR(1500, 1040, 1.5, 'stand', 1, 'fear')], voice='tor', au=au(tension=.5, warm=.3), gap=.5)
V("One.", 'card', card=C(t='rule', n=1, icon='therm', a='NEVER BREATHE ON THEM', b='One warm breath melts their frost.'), au=au(tension=.6, hit=.8))
V("The zip is forty centimetres long. Ilse says it takes forty seconds, if you hold your breath.", 'ibedz', NIGHT, (900, 640, 1.2, 1.5, 0, 0), au=au(tension=1, zip=1, hb=.8, silence=.4))
V("You peel the bag off a woman in bed eleven, her sunglasses still pushed up in her hair.", 'ibed', NIGHT, (800, 680, 1.4, 1.7, 0, 0), [Y(1500, 1040, 1.5, 'crouch', 1, 'fear')], au=au(tension=1, zip=1, hb=1, silence=.5))
V("Sorry, madam. Early checkout.", 'ibed', NIGHT, (1500, 780, 1.7, 1.9, 0, 0), [TR(1500, 1040, 1.5, 'stand', 1, 'soft')], voice='tor', au=au(warm=.5, silence=.3), gap=.5)
V("Three bags. You carry the three guests out to the snow, as gently as you can. And for the first time since the cold, you stop shaking.", 'ilockb', NIGHT, (960, 760, 1.1, 1.3, 0, 0), [Y(700, 1040, 1.5, 'stand', 0, 'soft')], au=au(sad=.6, warm=.6, wind=.4))
V("Second problem: water. A fire would wake the dead, so you melt snow inside your jackets.", 'card', card=C(t='sup', day=2, rows=[['WATER NEEDED', 9, ' L/day', 'frost', 9], ['MELT COST', 945, ' cal', 'can', 6]], note='EVERY LITRE COSTS 105 CALORIES'), au=au(tension=.5, pops=1))
V("Third problem: food. The hotel freezer holds two hundred and seventy thousand calories. Salmon. Reindeer. Lingonberry ice cream.", 'card', card=C(t='sup', day=2, rows=[['FOOD', 270000, ' cal', 'can', 10], ['DAYS', 30, '', 'can', 10]], note='3 PEOPLE · 3,000 EACH, EVERY DAY'), au=au(tension=.5, pops=1))
V("Frozen reindeer. Bon appétit.", 'ikit', NIGHT, (900, 700, 1.1, 1.3, 0, 0), [TR(1100, 1040, 1.5, 'hold', 0, 'soft')], voice='tor', au=au(warm=.5, cans=.6), gap=.5)
V("Two. No flame.", 'card', card=C(t='rule', n=2, icon='frost', a='NO FLAME', b='Heat wakes them. Eat it frozen.'), au=au(tension=.6, hit=.8))
V("Three. Nobody sleeps beside a guest. You make your beds in the ice lock, where the door lets in minus twenty-two.", 'card', card=C(t='rule', n=3, icon='therm', a='SLEEP IN THE LOCK', b='Never beside a guest.'), au=au(tension=.6, hit=.8))
CARD(C(t='day', n=5), 1.0)

# ================= DAY 5 — HEART =================
V("Day five. Ilse teaches you to listen to ice. Tap it, and it sings. Thin ice sings higher.", 'icor', NIGHT, (900, 700, 1.3, 1.5, 0, 0), [IL(900, 1040, 1.5, 'point', 0, 'soft'), Y(500, 1040, 1.5, 'stand', 0, 'soft')], au=au(tapping=.8, warm=.5, wind=.3), day=5)
V("She gives you her chisel. The handle is worn smooth, where her thumb goes.", 'icor', NIGHT, (800, 780, 1.7, 1.9, 0, 0), [IL(900, 1040, 1.5, 'lift', 0, 'soft'), Y(500, 1040, 1.5, 'lift', 0, 'soft')], au=au(warm=1, sad=.4))
V("But in the lock, you sleep three hours a night. Shivering. Waking. Shivering again.", 'ilockb', NIGHT, (960, 780, 1.2, 1.4, 0, 0), au=au(tension=.5, wind=.8, silence=.3))
V("By day eight, Tor has stopped telling jokes. That's how you know it's bad.", 'ilockb', NIGHT, (1100, 760, 1.5, 1.7, 0, 0), [TR(1100, 1040, 1.5, 'sit', 0, 'sad')], au=au(sad=.8, tension=.4))
CARD(C(t='day', n=9), 1.0)

# ================= DAY 9 — THE NIGHT WALK =================
V("Day nine. Three in the morning, on your watch. You count the sleeping bags in the lock. Three. Then two.", 'ilockb2', NIGHT, (960, 780, 1.1, 1.3, 0, 0), [Y(960, 1040, 1.5, 'stand', 0, 'det')], au=au(tension=.8, hb=.6, silence=.3), day=9)
V("Tor's bag is empty. And a trail of wet footprints leads towards Room Seven.", 'icore', NIGHT, (500, 800, 1.1, 1.3, 0, 0), [Y(300, 1040, 1.5, 'crouchwalk', 0, 'fear', mv=80)], au=au(tension=1, stepssoft=1, hb=.8))
V("He's lying in the empty bed, fast asleep. Sleepwalking, for the third night.", 'iroom', NIGHT, (1200, 700, 1.1, 1.3, 0, 0), [TR(1500, 800, 1.5, 'sleep', 0, 'sleep'), Y(900, 1040, 1.5, 'crouchwalk', 0, 'fear')], au=au(tension=.9, breath=.6, hb=.8))
V("At minus fourteen, an exhausted brain goes hunting for a bed. Any bed.", 'iroomc', NIGHT, (1300, 700, 1.4, 1.6, 0, 0), [TR(1500, 800, 1.5, 'sleep', 0, 'sleep')], au=au(tension=.8, breath=.8, silence=.3))
V("Bed seven breathes out again. The left eye is open now, and it's looking at Tor.", 'iroome', NIGHT, (360, 650, 1.6, 2.0, 0, 0), au=au(tension=1, sting=1, hb=1, drip=.8), flash='red')
V("You can't shout. You can't run. So you take the biggest breath of your life, and you hold it.", 'iroome', NIGHT, (960, 640, 1.0, 1.2, 0, 0), [Y(960, 1040, 1.6, 'scared', 0, 'fear'), TR(1500, 800, 1.5, 'sleep', 0, 'sleep')], fx=['breath'], au=au(tension=1, hb=1, silence=.8, drop_after=1), bx=1010, by=800, gap=.5)
V("You roll Tor out of the bed in his bag, like a log, and drag him down the corridor, one metre at a time.", 'icore', NIGHT, (960, 760, 1.1, 1.3, 0, 0), [Y(1300, 1040, 1.5, 'pull', 1, 'fear', mv=-120), TR(960, 1030, 1.4, 'sleep', 0, 'sleep', mv=-120)], au=au(tension=1, drag=1, hb=1, silence=.3))
V("Ilse is already at the lever. The hatches slam open, and minus thirty-one rolls over the beds.", 'ihatcho', NIGHT, (800, 600, 1.0, 1.25, 0, 0, 8), [IL(640, 1040, 1.5, 'pull', 0, 'fear')], fx=['blizz'], au=au(hatch=1, wind=1, hit=1, riser=.7), flash='white')
V("The eye closes, with a tick of ice.", 'iroom', NIGHT, (360, 650, 1.6, 1.9, 0, 0), au=au(silence=.7, creak=1, sting=.5))
V("Did I snore?", 'icor', NIGHT, (960, 760, 1.2, 1.4, 0, 0), [TR(1000, 1040, 1.5, 'sit', 0, 'soft'), Y(600, 1040, 1.5, 'stand', 0, 'soft')], voice='tor', au=au(warm=.5), gap=.4)
V("Like a chainsaw. But Ilse isn't laughing.", 'icor', NIGHT, (900, 760, 1.2, 1.4, 0, 0), [Y(600, 1040, 1.5, 'stand', 0, 'soft'), IL(1400, 1040, 1.5, 'stand', 1, 'fear')], au=au(tension=.6, warm=.3))
V("She pushes a probe through bed seven's sleeping bag. The needle stops at minus twelve.", 'ibedp', NIGHT, (1000, 700, 1.2, 1.5, 0, 0), au=au(tension=1, tick=1, hb=.8))
V("Under the bag.", 'card', card=THERM('BED SEVEN — UNDER THE BAG', -14, -12, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1))
V("The air is minus fourteen. Under the bag, he's minus twelve. The bags that keep you alive have been keeping them warm.", 'ibedp', NIGHT, (1100, 720, 1.5, 1.7, 0, 0), au=au(tension=1, mystery=1, sting=.5))
V("Two degrees from the line. Every sleeper you haven't unzipped is thawing, a little more each night.", 'icor', NIGHT, (960, 640, 1.0, 1.25, 0, 0), au=au(tension=1, hb=.8, wind=.3))
V("Twenty days. Less, if Tor snores.", 'icor', NIGHT, (1400, 760, 1.7, 1.9, 0, 0), [IL(1400, 1040, 1.5, 'stand', 1, 'sad')], voice='ilse', au=au(sad=.8, tension=.6), gap=.4)
V("I'll sleep standing up, then.", 'icor', NIGHT, (1000, 760, 1.7, 1.9, 0, 0), [TR(1000, 1040, 1.5, 'stand', 0, 'soft')], voice='tor', au=au(warm=.6), gap=.7)
CARD(C(t='day', n=12), 1.0)

# ================= DAY 12 — PLAN ONE =================
V("Day twelve. Plan one: unzip every bag, and let the cold in. Sixteen bags. Forty seconds each, with your breath held.", 'icore', NIGHT, (960, 640, 1.0, 1.25, 0, 0), [Y(600, 1040, 1.5, 'stand', 0, 'det'), IL(1100, 1040, 1.5, 'point', 0, 'det')], au=au(tension=.6, wind=.4), day=12)
V("But nobody can hold their breath for sixteen bags. And every breath you let go is warm.", 'icore', NIGHT, (900, 760, 1.4, 1.6, 0, 0), [Y(600, 1040, 1.5, 'stand', 0, 'fear')], fx=['breath'], au=au(tension=.8, hb=.7), bx=640, by=800)
V("Tor goes quiet. Then he sprints for the ice bar. The beer line. Six metres of tube, twelve millimetres wide.", 'ibar', NIGHT, (960, 700, 1.1, 1.3, 0, 0), [TR(960, 1040, 1.5, 'lift', 0, 'soft')], au=au(tension=.4, glassclink=.8, warm=.4))
V("Breathe out through the tube, up through the roof hatch. Nothing warm ever reaches the dead.", 'card', card=RCPT('THE BEER LINE', ['TUBE ........... 6 m', 'LASTS ........ 90 sec', 'BAGS ........... 16', 'NEED ........ 11 min'], note='PLUGS', hi=1), au=au(tension=.6, tick=1))
V("It works. For ninety seconds. Then your breath freezes inside the tube, and it plugs solid.", 'ihatch', NIGHT, (960, 640, 1.0, 1.2, 0, 0), au=au(tension=.8, tick=1, hb=.6))
V("Three tubes. Six bags a night. If nothing goes wrong.", 'ibar', NIGHT, (900, 760, 1.4, 1.6, 0, 0), [TR(1000, 1040, 1.5, 'stand', 0, 'det')], au=au(tension=.6, tick=.6), gap=.5)
CARD(C(t='day', n=15), 1.0)

# ================= DAY 15 — 22 =================
V("Day fifteen. Six bags. Six guests turn white with fresh frost, and you taste blood from holding your breath.", 'icor', NIGHT, (960, 700, 1.1, 1.3, 0, 0), [Y(700, 1040, 1.5, 'crouch', 0, 'fear'), IL(1200, 1040, 1.5, 'crouch', 1, 'fear')], au=au(tension=.8, zip=1, hb=.8, wind=.5), day=15)
V("Day eighteen. Six more. Ilse's hands are blue. Ice is patient, she keeps saying. She isn't.", 'icor', NIGHT, (1200, 780, 1.6, 1.8, 0, 0), [IL(1200, 1040, 1.5, 'stand', 1, 'sad')], au=au(sad=.8, wind=.4))
V("Day twenty. The salmon pallet you stacked beside your beds has thawed. Thirty-six thousand calories, gone.", 'card', card=C(t='sup', day=20, rows=[['FOOD LEFT', 54000, ' cal', 'can', 5], ['DAYS LEFT', 10, '', 'can', 10]], note='NOW 1,800 EACH, EVERY DAY'), au=au(tension=.7, pops=1), day=20)
V("Day twenty-two. The wind turns warm. Minus thirty-one becomes minus eleven.", 'card', card=THERM('OUTSIDE', -31, -11, 'A WARM WIND'), au=au(tension=1, tick=1, wind=.8), day=22)
V("The hatches bring in almost no cold. The hotel creeps up to minus ten. And the wind splits two of your three tubes.", 'icorw', NIGHT, (960, 640, 1.0, 1.25, 0, 0), au=au(tension=1, groan=.5, creak=1, hb=.8, drip=.6))
V("Four guests left in their bags. One tube. And the line is right under your feet.", 'icor', NIGHT, (960, 700, 1.2, 1.4, 0, 0), [Y(700, 1040, 1.5, 'stand', 0, 'fear'), IL(1100, 1040, 1.5, 'stand', 0, 'fear'), TR(1400, 1040, 1.5, 'stand', 1, 'fear')], au=au(tension=1, hb=.9), gap=.5)
CARD(C(t='day', n=26), 1.0)

# ================= DAY 26 — CLIMAX =================
V("Day twenty-six. Midnight. The wind swings north, and the cold snap comes back. Minus twenty-nine. You have exactly one night.", 'ihatcho', NIGHT, (800, 620, 1.0, 1.2, 0, 0, 5), [IL(640, 1040, 1.5, 'pull', 0, 'det')], fx=['blizz'], au=au(tension=1, hatch=1, wind=1, riser=.6), day=26)
V("Ilse has dragged a bucket of snow behind her all night. You don't ask why. You will.", 'icor', NIGHT, (1200, 780, 1.5, 1.7, 0, 0), [IL(1200, 1040, 1.5, 'walk', 1, 'det', mv=-60)], au=au(tension=.8, drag=.6, hb=.8))
V("Bed three. Zip. Peel. Done, in thirty-eight seconds.", 'ibedz', NIGHT, (900, 640, 1.2, 1.5, 0, 0), au=au(tension=1, zip=1, hb=1))
V("On bed twelve, Tor's tube plugs. He doesn't tell you. He just breathes out into the corridor.", 'iroomc', NIGHT, (700, 660, 1.1, 1.3, 0, 0), [TR(1200, 1040, 1.5, 'crouch', 0, 'fear')], fx=['breath'], au=au(tension=1, hb=1, breath=1, sting=.5), bx=1240, by=820)
V("The guest in bed twelve sits up.", 'iroome', NIGHT, (700, 620, 1.3, 1.6, 0, 0, 6), [DD(500, 800, 1.6, 'reach', 0, 3, red=1)], au=au(tension=1, sting=1, groan=1, hb=1), flash='red')
V("Snow! Ilse screams. Down his collar, down his sleeves, packed round his throat. Minus twenty-nine, against his skin.", 'iroome', NIGHT, (800, 660, 1.2, 1.5, 0, 0, 10), [IL(1100, 1040, 1.5, 'lunge', 1, 'fear'), DD(560, 800, 1.6, 'reach', 0, 3, red=1)], fx=['blizz'], au=au(tension=1, hit=1, groan=1, hb=1, wind=.8), flash='white')
V("He locks mid-grab, with Tor's scarf still in his fist.", 'iroom', NIGHT, (600, 700, 1.3, 1.5, 0, 0), [DD(560, 800, 1.6, 'reach', 0, 3)], au=au(silence=.7, creak=1, tension=.8))
V("Bed fifteen. Done. And then only one left. Bed seven.", 'icorb', NIGHT, (960, 640, 1.1, 1.3, 0, 0), au=au(tension=1, zip=.6, hb=1, wind=.5))
V("Bed seven's guest is already awake. Eyes open. Breath clouding the air. And his hand is on the zip, from the inside.", 'iroome', NIGHT, (360, 650, 1.6, 2.1, 0, 0), au=au(tension=1, sting=1, groan=.6, hb=1, silence=.3), flash='red')
V("You don't breathe. You reach out and pull the zip down, forty centimetres. And his warm hand closes on your wrist.", 'ibede', NIGHT, (960, 640, 1.1, 1.4, 0, 0, 6), [Y(1500, 1040, 1.6, 'scared', 1, 'fear')], au=au(tension=1, zip=1, hb=1, sting=1, silence=.3))
V("Together! Ilse takes his feet. Tor takes his shoulders. You take the rope.", 'icore', NIGHT, (960, 700, 1.1, 1.3, 0, 0, 5), [IL(500, 1040, 1.5, 'pull', 0, 'fear', mv=100), Y(1100, 1040, 1.5, 'pull', 1, 'fear', mv=-100), TR(800, 1040, 1.5, 'pull', 0, 'fear', mv=100)], au=au(tension=1, drag=1, hb=1, groan=.6))
V("You haul the whole bag, with him in it, up the ramp and out through the roof hatch.", 'ihatcho', NIGHT, (1100, 520, 1.1, 1.3, 0, 0, 6), fx=['blizz'], au=au(wind=1, hatch=1, hb=1, tension=1))
V("Minus twenty-nine. Four seconds. His fingers go white, then hard, then still. Still holding your wrist.", 'iextl', NIGHT, (960, 800, 1.1, 1.4, 0, 0), [Y(800, 1030, 1.5, 'scared', 0, 'fear')], fx=['blizz'], au=au(wind=1, silence=.5, creak=1, sting=.7, hb=1))
V("Tor pries them off, one by one, with the bar tongs. You sit in the snow. And for the first time in twenty-six days, you breathe.", 'iextl', NIGHT, (900, 820, 1.4, 1.6, 0, 0), [Y(800, 1030, 1.5, 'sit', 0, 'soft'), TR(1100, 1030, 1.5, 'lift', 1, 'soft')], fx=['snow'], au=au(warm=.8, sad=.6, wind=.5), gap=.5)
V("Nineteen guests. No bags. Frozen solid at minus fourteen, with nothing between them and the cold.", 'icor', NIGHT, (960, 660, 1.0, 1.25, 0, 0), au=au(silence=.5, wind=.4, creak=1, mystery=.5))
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — THE ROAD =================
V("Day thirty. At dawn, an orange snow-cat crawls across the frozen river.", 'iextc', DAY, (960, 760, 1.0, 1.25, 0, 0), [Y(900, 1020, 1.0, 'stand', 0, 'soft'), IL(1030, 1020, 1.0, 'stand', 0, 'soft'), TR(780, 1020, 1.0, 'stand', 0, 'soft')], fx=['snow'], au=au(engine=.8, wind=.6, warm=.5, riser=.4), day=30)
V("You leave with three sleeping bags, one beer line and Ilse's chisel. Tor insists the bar tongs are his.", 'iextc', DAY, (960, 820, 1.4, 1.6, 0, 0), [Y(900, 1020, 1.0, 'stand', 0, 'soft'), IL(1030, 1020, 1.0, 'stand', 0, 'soft'), TR(780, 1020, 1.0, 'stand', 0, 'soft')], au=au(warm=1, engine=.6))
V("Before you go, Ilse carves your name above the door. Every hotel should remember who stayed, she says. In April, the river takes it all back. That is the point of ice.", 'iext', DAY, (960, 700, 1.3, 1.5, 0, 0), [IL(960, 1020, 1.0, 'lift', 0, 'soft')], au=au(warm=1, sad=.6, tapping=.5), gap=.6)
V("The snow-cat driver counts you twice. Six ice hotels across the north got the same radio call at ten to two. Yours is the only one that opened its vents.", 'iextc', DAY, (1300, 800, 1.3, 1.5, 0, 0), au=au(tension=.8, engine=.6, mystery=.8, wind=.5))
V("Then how did she know the exact minute?", 'iextc', DAY, (1030, 860, 1.9, 2.1, 0, 0), [IL(1030, 1020, 1.0, 'stand', 0, 'fear')], voice='ilse', au=au(tension=.8, sting=.6, silence=.4), gap=.7)
V("Behind you, the reception radio is still on, glowing in the dark. And at minus twenty, a calm woman's voice begins to count.", 'ilock', NIGHT, (960, 700, 1.1, 1.6, 0, 0), au=au(tension=1, static=1, mystery=1, hb=.8, wind=.4))
V("Nineteen asleep. Three awake. Thank you for keeping the count.", 'ilock', NIGHT, (960, 700, 1.8, 2.1, 0, 0), voice='summit', au=au(static=1, sting=1, mystery=1, hb=1, drop_after=1), gap=.8)
CARD(C(t='title', a='TO BE CONTINUED'), 2.5, au(hit=.8, drop=1))
