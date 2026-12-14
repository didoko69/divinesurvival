# S2E19 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In School"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
ID = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('idris', x, y, s, p, f, e, **k)
NE = lambda x, y=1000, s=1.05, p='stand', f=0, e='det', **k: A('nell', x, y, s, p, f, e, **k)
DESK = lambda x, y=1080, s=1, **k: A('desk', x, y, s, **k)
S = []
def V(text, env, light='sday', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='sday', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, **kw):
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
au = lambda **k: k
BOARD = lambda *m, **k: C(t='bboard', msg=list(m), **k)
PUFFS = lambda a, b, note=None: C(t='puffs', from_=a, n=b, note=note)
TIMER = lambda note=None: C(t='boiler', note=note)
THERM = lambda title, a, b, note=None: C(t='therm', title=title, from_=a, temp=b, note=note, dark=1)
DAY, DUSK, NIGHT = 'sday', 'sdusk', 'snight'

def den(e1='det', e2='det', e3='det'):
    return [Y(620, 1000, 1.7, 'sit', 0, e1), NE(980, 990, 1.3, 'sit', 0, e2), ID(1340, 1000, 1.7, 'sit', 1, e3)]
DY, DN, DI = (620, 740, 1.7, 1.85, 0, 0), (980, 800, 1.9, 2.1, 0, 0), (1340, 740, 1.7, 1.85, 0, 0)

# ================= COLD OPEN — NIGHT 20 =================
V("Eleven teachers are standing at the blackboard. None of them is breathing.", 'kroomq', NIGHT, (1100, 560, 1.0, 1.12, 0, 0), au=au(tension=1, wind=.6, hb=.8, sting=.5), day=20, flash='white')
V("You're under a desk in Room Six. Thirty days trapped in a snowed-in school.", 'kroomq', NIGHT, (600, 760, 1.35, 1.5, 0, 0), [Y(380, 1060, 1.75, 'crouch', 0, 'fear'), DESK(400, 1080, 1.15)], au=au(tension=1, hb=1, breath=1))
V("The dead freeze below minus ten. Warm them, and they wake.", 'kroomq', NIGHT, (1150, 640, 1.6, 1.8, 0, 0), au=au(tension=1, hb=1, mystery=.8))
V("And a warm wind has just hit the windows.", 'kroomqw', NIGHT, (430, 420, 1.5, 1.7, 0, 0, 3), au=au(tension=1, wind=1, drip=1, riser=.6))
V("Beside you, an eight-year-old girl is about to cough.", 'kroomqw', NIGHT, (640, 800, 1.7, 1.9, 0, 0), [NE(640, 1060, 1.35, 'crouch', 0, 'fear'), Y(380, 1060, 1.75, 'crouch', 0, 'fear'), DESK(470, 1080, 1.3)], au=au(tension=1, hb=1, breath=1, silence=.3))
V("One grey head turns.", 'kroomqk', NIGHT, (1150, 690, 2.0, 2.5, 0, 0, 5), au=au(tension=1, sting=1, groan=.8, hb=1, drop_after=1), flash='red', gap=.5)
CARD(C(t='title', a='20 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You're the new supply teacher, and it's the last afternoon of term.", 'koutb', DAY, (900, 640, 1.0, 1.15, 0, 0), [Y(420, 1010, 1.15, 'walk', 0, 'soft', mv=40)], fx=['snow'], au=au(tension=.3, wind=.4, stepssoft=1), day=1)
V("Then the slope above the village lets go, and buries the only road.", 'koutav', DAY, (960, 540, 1.0, 1.15, 0, 0, 10), [A('aval', 0, 1080)], au=au(tension=1, rumble=1, crash=1, hit=1), flash='white')
V("The buses are gone. Three people are left inside.", 'kout', DUSK, (960, 640, 1.2, 1.35, 0, 0), [Y(760, 1010, 1.0, 'stand', 0, 'fear'), NE(960, 1010, .75, 'stand', 0, 'fear'), ID(1160, 1010, 1.0, 'stand', 1, 'det')], fx=['snow'], au=au(tension=.5, wind=.8))
V("Idris, the caretaker. Sixty-three years old, with thirty keys on one ring.", 'khall', DAY, (640, 640, 1.5, 1.65, 0, 0), [ID(640, 1000, 1.5, 'radio', 0, 'det')], au=au(tension=.3, keys=1, mystery=.3))
V("Nell, eight, waiting for her mum, who teaches here. And you.", 'khall', DAY, (1050, 720, 1.4, 1.55, 0, 0), [NE(960, 1000, 1.15, 'stand', 0, 'soft'), Y(1320, 1000, 1.5, 'stand', 1, 'soft')], au=au(tension=.3, warm=.4))
V("Then the screaming starts in the staff meeting.", 'khall', DAY, (800, 640, 1.2, 1.4, 0, 0, 6), [NE(560, 1020, 1.2, 'scared', 0, 'fear')], au=au(tension=1, scream=1, hit=1), flash='red')
V("Idris runs. You've never seen an old man move so fast.", 'khall', DAY, (960, 640, 1.2, 1.35, 0, 0), [ID(420, 1010, 1.4, 'run', 0, 'fear', mv=180)], au=au(tension=1, run=1, keys=1, hb=.8))
V("He slams the door of Room Six, and turns the key.", 'khall', DAY, (880, 640, 1.4, 1.55, 0, 0), [ID(720, 1010, 1.45, 'push', 0, 'fear')], au=au(tension=1, slam=1, lock=1, hb=.8))
V("Something hits it from the other side. Again. And again.", 'khallb', DAY, (960, 480, 1.8, 2.1, 0, 0, 12), au=au(tension=1, doorhits=1, growl=.8, hb=1))
V("Someone came in with a bite. Now all of them have it.", 'khall', DAY, (640, 660, 1.6, 1.75, 0, 0), [ID(640, 1010, 1.45, 'still', 0, 'sad')], voice='idris', au=au(tension=.8, thud=.5))
V("Where's my mum?", 'khall', DAY, (960, 750, 2.0, 2.15, 0, 0), [NE(960, 1000, 1.2, 'stand', 0, 'fear')], voice='nell', au=au(tension=.6, mystery=.5))
V("She went down to get help, love. Before the road went.", 'khall', DAY, (800, 680, 1.4, 1.5, 0, 0), [ID(640, 1010, 1.45, 'stand', 0, 'sad'), NE(960, 1000, 1.2, 'stand', 1, 'det')], voice='idris', au=au(tension=.5, warm=.3))
V("He doesn't look at you when he says it.", 'khall', DAY, (640, 660, 2.0, 2.2, 0, 0), [ID(640, 1010, 1.45, 'still', 0, 'sad')], au=au(tension=.7, mystery=1))
V("Then he tapes a sheet of paper over the little window in the door.", 'khall', DAY, (960, 440, 2.0, 2.2, 0, 0), au=au(tension=.6, paper=1, doorhit1=.6))
V("At four o'clock, something clicks in the walls.", 'krad', DUSK, (960, 600, 1.0, 1.2, 0, 0), au=au(tension=.7, click=1, silence=.5))
V("The holiday timer has switched the heating off. Next start: day thirty, six a.m.", 'card', card=TIMER('HEATING OFF FOR THE HOLIDAYS'), au=au(tension=.5, tick=1, mystery=.5))
V("Outside, Idris reaches up with a long pole, and pushes two windows of Room Six wide open.", 'kyard', DUSK, (900, 600, 1.0, 1.15, 0, 0), [ID(1180, 1010, 1.25, 'lift', 1, 'det')], fx=['snow'], au=au(tension=.7, wind=1, creak=1))
V("By midnight it's minus sixteen in there. The hammering slows. Then it stops.", 'card', card=THERM('ROOM 6 · NIGHT ONE', 19, -16, 'THE HAMMERING STOPPED'), au=au(tension=.8, tick=1, doorhit1=.5))
V("That's rule one. Nothing warm ever goes near Room Six.", 'card', card=C(t='rule', n=1, icon='knoheat', a='NOTHING WARM NEAR ROOM 6', b='Cold keeps the dead asleep.'), au=au(tension=.5, hit=.8))
CARD(C(t='day', n=2), 1.0)

# ================= DAY 2 =================
V("Day two. Idris empties the canteen and the tuck shop onto one table.", 'kcant', DAY, (960, 640, 1.0, 1.14, 0, 0), [ID(420, 1020, 1.4, 'hold', 0, 'det'), Y(1500, 1020, 1.4, 'reach', 1, 'det')], au=au(tension=.3, cans=1), day=2)
V("Ninety thousand calories. A thousand each, every day, for thirty days.", 'card', card=C(t='sup', day=2, rows=[['FOOD', 90000, ' cal', 'xcrate', 9], ['INHALER', 40, ' puffs', 'kinh', 8]], note='THREE PEOPLE · 30 DAYS'), au=au(tension=.4, pops=1))
V("No stove. You soak oats in cold water, and melt snow in bottles inside your coats.", 'kcant', DAY, (1300, 700, 1.3, 1.45, 0, 0), [Y(1500, 1020, 1.4, 'hold', 1, 'det'), NE(1150, 1010, 1.1, 'stand', 0, 'sad')], au=au(tension=.3, water=1))
V("Then Nell coughs. A tight, whistling cough.", 'kden', DAY, DN, den('fear', 'sad', 'fear'), au=au(tension=.8, breath=1, hb=.6))
V("Cold air does that to her. Two puffs a day, and the counter says forty.", 'card', card=PUFFS(44, 40, '2 A DAY = 20 DAYS'), au=au(tension=.6, tick=1))
V("It's okay. Mum keeps a spare one in her desk.", 'kden', DAY, DN, den('det', 'soft', 'fear'), voice='nell', au=au(tension=.4, warm=.5))
V("Idris's keys start to jingle. It's his hand. It won't stop shaking.", 'kden', DAY, DI, den('det', 'soft', 'fear'), au=au(tension=.8, keys=1, mystery=.8))
V("That evening, Nell yells down the corridor, just to hear it echo.", 'khall', DUSK, (700, 720, 1.3, 1.45, 0, 0), [NE(560, 1010, 1.2, 'press', 0, 'soft')], au=au(tension=.4, namecall=.6))
V("Something hits the door of Room Six, so hard the paper jumps.", 'khallb', DUSK, (960, 460, 1.8, 2.1, 0, 0, 12), au=au(tension=1, doorhit1=1, sting=.8, hb=1), flash='red')
V("Rule two. In this building, we whisper.", 'card', card=C(t='rule', n=2, icon='kshh', a='WE WHISPER', b='Frozen ears still hear.'), au=au(tension=.5, hit=.8, whisper=.6))
CARD(C(t='day', n=3), 1.0)

# ================= DAY 3 — THE SOUND =================
V("Day three. Noon. The sun comes out for the first time.", 'kout', DAY, (500, 300, 1.2, 1.4, 0, 0), au=au(tension=.3, birds=.4, warm=.4), day=3)
V("You're piling chairs outside Room Six when you hear it.", 'khall', DAY, (800, 640, 1.2, 1.35, 0, 0), [Y(620, 1010, 1.45, 'push', 0, 'det')], au=au(tension=.6, scrape=.5, silence=.4))
V("A squeak. Slow. Careful. Exactly like chalk.", 'khall', DAY, (960, 470, 1.8, 2.15, 0, 0), au=au(tension=.9, chalk=1, silence=.6, hb=.6))
V("Pipes. Old pipes.", 'khall', DAY, (640, 660, 1.7, 1.8, 0, 0), [ID(640, 1010, 1.45, 'still', 0, 'det')], voice='idris', au=au(tension=.5))
V("You've heard chalk your whole life. That wasn't pipes.", 'khall', DAY, (1280, 650, 1.6, 1.8, 0, 0), [Y(1280, 1010, 1.45, 'still', 1, 'det')], au=au(tension=.7, chalk=.6, mystery=.8), gap=.5)
CARD(C(t='day', n=8), 1.0)

# ================= DAY 8 — ONE LETTER =================
V("Day eight. The counter says twenty-six.", 'card', card=PUFFS(40, 26, 'DAY 8'), au=au(tension=.6, tick=1), day=8)
V("You climb the drift behind the school, and look in through the open window.", 'kyard', DAY, (700, 500, 1.1, 1.5, 0, 0), [Y(620, 880, 1.2, 'peek', 0, 'det')], fx=['snow'], au=au(tension=.6, wind=.8, stepssoft=1))
V("Eleven teachers. Standing. Frost on their eyelashes.", 'kroom', DAY, (1050, 700, 1.3, 1.6, 0, 0), au=au(tension=.9, wind=.5, hb=.6, silence=.3))
V("All facing the front, as if the meeting never ended.", 'kroom', DAY, (1100, 580, 1.0, 1.12, 0, 0), au=au(tension=.8, mystery=.6, clock=1))
V("And on the blackboard, in shaky white chalk, one letter.", 'kroomn', DAY, (1060, 340, 1.4, 2.0, 0, 0), au=au(tension=1, riser=.6, silence=.4, hb=.8))
V("N.", 'card', card=BOARD('N'), au=au(tension=1, chalk=1, sting=.7))
V("Frozen people don't write.", 'kyard', DAY, (620, 620, 1.8, 2.0, 0, 0), [Y(620, 880, 1.2, 'peek', 0, 'fear')], au=au(tension=.9, hb=1))
V("Kids did that. Kids write on everything.", 'kden', DAY, DI, den('det', 'sleep', 'sad'), voice='idris', au=au(tension=.6))
V("There are no other kids. There haven't been for eight days.", 'kden', DAY, DY, den('det', 'sleep', 'sad'), au=au(tension=.8, mystery=.9), gap=.5)
CARD(C(t='day', n=11), 1.0)

# ================= DAY 11 — HEART =================
V("Day eleven. Idris breaks the last biscuit into three, and keeps the smallest piece.", 'kden', NIGHT, (960, 760, 1.3, 1.45, 0, 0), den('soft', 'soft', 'soft'), au=au(wind=.6, warm=.6), day=11)
V("My wife will have the kettle on. Forty-one years. She's going to be so cross.", 'kden', NIGHT, DI, den('soft', 'soft', 'soft'), voice='idris', au=au(warm=.8, sad=.4))
V("Nell draws the three of you on the library wall. You get the red scarf.", 'kdend', NIGHT, (1540, 370, 1.6, 1.8, 0, 0), au=au(warm=1, scrape=.2))
V("Then she draws a fourth person, in a yellow cardigan, and saves a space beside her.", 'kdend2', NIGHT, (1620, 370, 1.9, 2.15, 0, 0), au=au(sad=1, warm=.4), gap=.7)
CARD(C(t='day', n=14), 1.0)

# ================= DAY 14 — MIDPOINT =================
V("Day fourteen. Clear sky. You're at the window at five to twelve.", 'kyard', DAY, (700, 560, 1.2, 1.35, 0, 0), [Y(620, 880, 1.2, 'peek', 0, 'det')], au=au(tension=.6, clock=1, wind=.3), day=14)
V("The sun slides across Room Six, onto one woman in a yellow cardigan.", 'krooms', DAY, (640, 660, 1.3, 1.6, 0, 0), au=au(tension=.8, warm=.3, mystery=.8, silence=.3))
V("Sunlight through glass. The only warm thing in that room.", 'card', card=THERM('WHERE THE SUN LANDS', -18, -9, 'A FEW MINUTES A DAY'), au=au(tension=.8, tick=1, drip=1))
V("Water drips from her hair. Her fingers move.", 'kroomsw', DAY, (560, 700, 2.0, 2.4, 0, 0, 3), au=au(tension=1, drip=1, sting=.8, hb=1), flash='white')
V("She lifts the chalk slowly, like it weighs ten kilos.", 'kroomwr', DAY, (640, 560, 1.5, 1.7, 0, 0), au=au(tension=1, chalk=1, hb=1, silence=.4))
V("N. E. L. L.", 'card', card=BOARD('NELL'), au=au(tension=1, chalk=1, mystery=1, hb=.8))
V("Around her neck there's a name card. Mrs. Carter. Class Three.", 'card', card=C(t='idcard'), au=au(tension=.8, hit=.8, sad=.5))
V("Nell Carter is asleep in the library, twenty meters away.", 'kden', DAY, DN, den('fear', 'sleep', 'sad'), au=au(sad=1, hb=.8, breath=.4))
V("A cloud covers the sun, and her arm stops halfway down.", 'kroom', DAY, (620, 620, 1.6, 1.8, 0, 0), au=au(tension=.6, wind=.6, sad=.6))
V("You ask Idris one question. Did she ever leave?", 'khall', DUSK, (960, 680, 1.3, 1.45, 0, 0), [ID(720, 1010, 1.45, 'still', 0, 'sad'), Y(1200, 1010, 1.45, 'stand', 1, 'det')], au=au(tension=.8, silence=.4))
V("No. She was bitten first. She's the one who told me to lock it.", 'khall', DUSK, (720, 660, 1.8, 2.0, 0, 0), [ID(720, 1010, 1.45, 'still', 0, 'sad'), Y(1200, 1010, 1.45, 'stand', 1, 'det')], voice='idris', au=au(sad=1, tension=.5))
V("She said, don't let my girl see me like this.", 'khall', DUSK, (720, 640, 2.2, 2.4, 0, 0), [ID(720, 1010, 1.45, 'still', 0, 'sad')], voice='idris', au=au(sad=1), gap=.8)
V("He's carried that lie for two weeks. Now you're carrying it too.", 'khall', DUSK, (1200, 660, 1.6, 1.8, 0, 0), [Y(1200, 1010, 1.45, 'still', 1, 'sad')], au=au(sad=.8, mystery=.6), gap=.6)
CARD(C(t='day', n=17), 1.0)

# ================= DAY 17 — THE WARNING =================
V("Day seventeen. Noon again. She writes more.", 'kroomwr6', DAY, (900, 450, 1.1, 1.3, 0, 0), au=au(tension=.9, chalk=1, hb=.8), day=17)
V("Six. A. M.", 'card', card=BOARD('NELL', '6 AM'), au=au(tension=1, chalk=1, sting=.8))
V("All the color leaves Idris's face.", 'kyard', DAY, (900, 620, 1.7, 2.0, 0, 0), [ID(900, 900, 1.3, 'still', 0, 'fear')], au=au(tension=1, hb=1, mystery=.6))
V("The timer. Day thirty, six a.m., the heating comes back on.", 'card', card=TIMER('RADIATOR UNDER EVERY WINDOW'), au=au(tension=1, tick=1, hb=.8))
V("Eleven warm bodies, and one old wooden door between them and her daughter.", 'khallb', DUSK, (960, 500, 1.3, 1.6, 0, 0, 4), au=au(tension=1, doorhit1=.6, hb=1))
V("Her mother pinned that timetable up for nine years. Some part of her still knows it.", 'kroom', DUSK, (540, 620, 1.7, 1.9, 0, 0), au=au(sad=.7, mystery=.8))
V("The boiler room is under the fallen gym roof. But the gas comes from a tank outside.", 'kdig', NIGHT, (960, 620, 1.0, 1.15, 0, 0), fx=['snow'], au=au(tension=.7, wind=1))
V("Nine meters of snow to tunnel through. Seventy centimeters a night. Thirteen nights.", 'card', card=C(t='tunnel', from_=0, m=0, note='13 NIGHTS LEFT'), au=au(tension=.8, tick=1))
V("This is the only key I never used. Now I know what it's for.", 'khall', NIGHT, (760, 680, 1.8, 2.0, 0, 0), [ID(720, 1010, 1.45, 'radio', 0, 'det')], voice='idris', au=au(keys=1, warm=.3, tension=.6))
V("You start digging that night, with a coal shovel, in complete silence.", 'kdig', NIGHT, (760, 760, 1.5, 1.7, 0, 0), [Y(640, 1020, 1.4, 'push', 0, 'det')], au=au(tension=.7, scrape=1, breath=.8, wind=.6))
V("Day nineteen. The radio in the school office crackles into life.", 'card', card=C(t='radio', a='RESCUE · SNOW-CAT 2', b='SIGNAL FOUND'), au=au(tension=.6, static=1, click=1), day=19)
V("We reach you on day thirty. Zero six hundred. Not before.", 'card', card=C(t='radio', a='ARRIVAL: DAY 30', b='06:00'), voice='cat', au=au(static=1, tension=.6))
V("The same minute as the heating.", 'kden', NIGHT, DY, den('fear', 'sleep', 'fear'), au=au(tension=1, hb=1, silence=.4), gap=.6)
CARD(C(t='day', n=20), 1.0)

# ================= DAY 20 — ROOM SIX =================
V("Day twenty. The counter says zero.", 'card', card=PUFFS(2, 0, 'DAY 20'), au=au(tension=1, hb=1, drop_after=1), day=20)
V("By midnight, Nell's lips are grey. Every breath sounds like sucking through a straw.", 'kden', NIGHT, DN, den('fear', 'fear', 'fear'), au=au(tension=1, breath=1, hb=1))
V("I'll go. It's my lie. I'll go.", 'kden', NIGHT, DI, den('fear', 'fear', 'det'), voice='idris', au=au(tension=.9, hb=.8))
V("But his fingers can't even hold the keys. So you take them.", 'kden', NIGHT, (1000, 760, 1.5, 1.65, 0, 0), den('det', 'fear', 'sad'), au=au(tension=1, keys=1, hb=1))
V("Minus twenty-four. They're frozen solid. You crawl in between their legs.", 'kroom', NIGHT, (900, 800, 1.3, 1.45, 0, 0), [Y(520, 1050, 1.3, 'crawl', 0, 'fear', mv=40)], au=au(tension=1, silence=.5, hb=1, breath=.6), flash='white')
V("Her desk is right under the blackboard. You slide the drawer open, one finger at a time.", 'kroom', NIGHT, (560, 740, 1.5, 1.7, 0, 0), [Y(420, 1040, 1.5, 'kneel', 0, 'det'), DESK(620, 1080, .95)], au=au(tension=1, drawers=1, silence=.5, hb=1))
V("Chalk. A crayon picture. And one blue inhaler.", 'kdrawer', NIGHT, (960, 540, 1.0, 1.2, 0, 0), au=au(tension=.6, warm=.6, hb=.8))
V("Then a tiny voice, right behind you. Is that my mum?", 'kroom', NIGHT, (650, 760, 1.7, 1.9, 0, 0), [NE(700, 1050, 1.3, 'stand', 1, 'sad'), Y(380, 1050, 1.5, 'kneel', 0, 'fear')], au=au(tension=1, sting=.7, hb=1, breath=.6))
V("Nell has followed you in. Above her mother's head are two new words.", 'kroomq', NIGHT, (800, 420, 1.3, 1.6, 0, 0), au=au(tension=1, riser=.6, hb=1))
V("Stay quiet.", 'card', card=BOARD('STAY', 'QUIET'), au=au(tension=1, chalk=1, sting=1, silence=.4))
V("She wrote it at noon. She knew something was coming.", 'kroomq', NIGHT, (560, 560, 1.6, 1.8, 0, 0), au=au(tension=1, mystery=1, hb=.8))
V("Then you feel it. The air from the window isn't cold anymore.", 'kroomqw', NIGHT, (400, 420, 1.4, 1.7, 0, 0), au=au(tension=1, wind=1, drip=.8, riser=.8))
V("The warm wind off the mountain. It can lift the temperature seventeen degrees in an hour.", 'card', card=THERM('THE WARM WIND', -24, -7, 'DAY 20 · 01:00'), au=au(tension=1, wind=1, tick=1, hb=1))
V("You drag Nell under a desk. Water drips from the headmaster's fingers. A jaw clicks.", 'kroomqw', NIGHT, (900, 760, 1.2, 1.4, 0, 0), [NE(640, 1060, 1.35, 'crouch', 0, 'fear'), Y(380, 1060, 1.75, 'crouch', 0, 'fear'), DESK(470, 1080, 1.3)], au=au(tension=1, drip=1, creak=1, hb=1))
V("Her chest heaves. You press the inhaler to her mouth.", 'kroomqw', NIGHT, (560, 800, 1.7, 1.9, 0, 0), [NE(640, 1060, 1.35, 'crouch', 0, 'fear'), Y(380, 1060, 1.75, 'reach', 0, 'fear'), DESK(470, 1080, 1.3)], au=au(tension=1, breath=1, hb=1, silence=.4))
V("It hisses. In that silent room, it's as loud as a scream.", 'kroomqk', NIGHT, (1100, 680, 1.3, 1.55, 0, 0, 4), au=au(tension=1, static=.7, sting=1, hb=1), flash='red')
V("Every head turns. A grey hand grips the desk above you, and the wood splits.", 'kroomqk', NIGHT, (760, 780, 1.5, 1.7, 0, 0, 10), [NE(640, 1060, 1.35, 'crouch', 0, 'fear'), Y(380, 1060, 1.75, 'crouch', 0, 'fear'), DESK(470, 1080, 1.3, broken=1)], au=au(tension=1, snap=1, growl=1, hb=1))
V("Then a yellow cardigan steps in front of it.", 'kroomm', NIGHT, (760, 700, 1.3, 1.5, 0, 0), au=au(tension=.9, hit=.8, silence=.3), flash='white')
V("Mrs. Carter. Dripping. Shaking. Awake.", 'kroomm', NIGHT, (760, 640, 1.9, 2.1, 0, 0), au=au(tension=.9, drip=1, hb=1))
V("She looks down at her daughter for a very long time. Then she puts one finger to her lips.", 'kroommsh', NIGHT, (760, 640, 2.0, 2.3, 0, 0), au=au(sad=1, warm=.4, silence=.4), gap=.6)
V("Mummy?", 'kroommsh', NIGHT, (660, 800, 1.6, 1.7, 0, 0), [NE(560, 1060, 1.35, 'stand', 0, 'sad')], voice='nell', au=au(sad=1))
V("Her mum turns, wraps both arms around the headmaster, and holds on.", 'kroomhold', NIGHT, (940, 800, 1.75, 2.0, 0, 0, 4), au=au(tension=1, groan=1, sad=.6, hb=1))
V("You run. Idris hauls you through, and slams the door.", 'khallb', NIGHT, (900, 620, 1.3, 1.45, 0, 0, 10), [NE(580, 1020, 1.15, 'run', 1, 'fear', mv=-30), ID(720, 1010, 1.45, 'push', 0, 'fear'), Y(1350, 1010, 1.45, 'run', 0, 'fear')], au=au(tension=1, slam=1, run=1, doorhits=.7, hb=1))
V("His bare hand freezes to the steel handle. He leaves the skin of his palm behind.", 'khall', NIGHT, (760, 640, 1.7, 1.9, 0, 0), [ID(720, 1010, 1.45, 'still', 0, 'fear')], au=au(tension=.6, breath=1, sad=.6))
CARD(C(t='day', n=22), 1.0)

# ================= DAY 22-29 — THE TUNNEL =================
V("Day twenty-two. The wind is gone, and they're stiff again. Idris can't hold a shovel. So it's you.", 'kdig', NIGHT, (760, 760, 1.4, 1.6, 0, 0), [Y(700, 1020, 1.4, 'push', 0, 'det')], fx=['snow'], au=au(tension=.7, scrape=1, wind=.8), day=22)
V("Nell sits at the tunnel mouth, counting your shovel loads in a whisper.", 'kdig', NIGHT, (600, 800, 1.5, 1.65, 0, 0), [NE(420, 1030, 1.2, 'sit', 0, 'det'), Y(820, 1020, 1.4, 'push', 0, 'det')], au=au(scrape=.8, whisper=.6, warm=.4))
V("She knew, you know. My mum. She wrote my name first.", 'kden', NIGHT, DN, den('soft', 'sad', 'sad'), voice='nell', au=au(sad=1, warm=.5), gap=.6)
V("Day twenty-six. Six meters in. Then the roof of your tunnel drops.", 'kdigc', NIGHT, (900, 700, 1.1, 1.3, 0, 0, 12), au=au(tension=1, crash=1, rumble=1, hit=1), flash='white', day=26)
V("It takes the shovel. It very nearly takes you.", 'kdigc', NIGHT, (760, 800, 1.6, 1.8, 0, 0, 4), [Y(620, 1040, 1.4, 'fallen', 0, 'fear')], au=au(tension=1, breath=1, hb=1))
V("So you dig with a canteen tray. All night. Then the next.", 'kdig', NIGHT, (760, 780, 1.5, 1.7, 0, 0), [Y(700, 1020, 1.4, 'crawl', 0, 'det')], au=au(tension=.8, scrape=1, breath=1))
V("Day twenty-nine. Your tray hits metal. The valve box is sealed under solid ice.", 'kvalve', NIGHT, (960, 560, 1.0, 1.2, 0, 0), au=au(tension=.8, metalcrash=.6, tick=1), day=29)
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — SIX A.M. =================
V("Day thirty. Five fifty-one. The last of the ice breaks away.", 'kvalve', NIGHT, (960, 560, 1.15, 1.3, 0, 0), au=au(tension=1, snap=.8, tick=1, hb=1), day=30)
V("The brass key goes in. It won't turn.", 'kvalvek', NIGHT, (960, 560, 1.3, 1.5, 0, 0, 3), au=au(tension=1, keys=1, strain=1, hb=1))
V("Five fifty-eight. You can't feel your fingers. Then two small hands close over yours.", 'kvalveh', NIGHT, (960, 580, 1.2, 1.4, 0, 0), au=au(tension=1, hb=1, warm=.4, tick=1))
V("Pull. Together.", 'kvalveh', NIGHT, (960, 560, 1.6, 1.9, 0, 0, 8), voice='nell', au=au(tension=1, strain=1, riser=1, hb=1))
V("Six o'clock. Under the snow, something goes whump.", 'card', card=C(t='title', a='06:00'), au=au(tension=1, explode=.4, thud=1, hit=1))
V("The key gives. The gas shuts. But the boiler has already burned for one full minute.", 'kvalvet', NIGHT, (960, 560, 1.1, 1.3, 0, 0), au=au(tension=1, unlock=1, hb=1))
V("You run for the window of Room Six. The radiators are ticking.", 'krad', NIGHT, (900, 640, 1.2, 1.5, 0, 0, 3), au=au(tension=1, tick=1, clunks=1, drip=1, hb=1))
V("Eleven heads are lifting. The old wooden door is starting to crack.", 'kroomk', DUSK, (1150, 640, 1.2, 1.45, 0, 0, 6), au=au(tension=1, growl=1, doorhits=1, hb=1), flash='red')
V("And the woman in the yellow cardigan is walking. Not toward the door.", 'kroomwalk', DUSK, (620, 700, 1.3, 1.45, 0, 0), [A('mumw', 760, 990, 1.4)], au=au(tension=.9, silence=.3, hb=.8, mystery=.8))
V("Toward the windows. Four are still shut. She wrenches them open, one by one.", 'kroomopen', DUSK, (600, 500, 1.0, 1.15, 0, 0), au=au(tension=1, wind=1, creak=1, slam=.5))
V("Twenty-seven below pours in. The room steams. Then stiffens. Then stops.", 'kroomfreeze', DUSK, (960, 600, 1.0, 1.1, 0, 0), fx=['blizz'], au=au(tension=.7, wind=1, gendown=1, silence=.3))
V("With the last of her warmth, she walks to the blackboard.", 'kroomwr2', DUSK, (700, 480, 1.3, 1.45, 0, 0), au=au(sad=1, chalk=1, wind=.4))
V("Class dismissed.", 'card', card=BOARD('CLASS', 'DISMISSED'), au=au(sad=1, chalk=.8, silence=.4), gap=1.0)
V("Bye, Mum.", 'kyard', DUSK, (760, 700, 1.7, 1.85, 0, 0), [NE(700, 900, 1.15, 'stand', 0, 'sad'), Y(940, 900, 1.3, 'stand', 1, 'sad')], voice='nell', au=au(sad=1, warm=.4), gap=1.0)

# ================= RESCUE + HOOK =================
V("Orange lights climb over the drift. The snow-cat is here.", 'koutc', DUSK, (900, 640, 1.0, 1.15, 0, 0), au=au(warm=1, engine=.7), day=30)
V("Idris is crying about his kettle. Nell is asleep in your red scarf.", 'koutc', DUSK, (700, 800, 1.6, 1.8, 0, 0), [ID(520, 1030, 1.3, 'still', 0, 'soft'), Y(760, 1030, 1.3, 'hold', 0, 'soft'), NE(890, 990, .85, 'still', 1, 'sleep')], au=au(warm=1, engine=.3))
V("Lucky your heating never came on. Every school in this valley is on that same timer.", 'koutc', DUSK, (1350, 700, 1.5, 1.65, 0, 0), [A('medic', 1330, 1030, 1.3, 'stand', 1, 'soft')], voice='cat', au=au(tension=.6, engine=.3, static=.2))
V("You look down the mountain. It's six oh four.", 'kvalley0', DUSK, (960, 600, 1.0, 1.15, 0, 0), au=au(tension=.9, wind=.8, clock=1, hb=.8))
V("One by one, four school chimneys begin to smoke.", 'kvalley', DUSK, (960, 600, 1.05, 1.18, 0, 0), [A('smoke', 411, 581, 0.28, delay=0.20), A('smoke', 847, 549, 0.22, delay=0.75), A('smoke', 1324, 582, 0.34, delay=1.30), A('smoke', 1739, 560, 0.25, delay=1.85)], au=au(tension=1, riser=1, mystery=1, hb=1, drop_after=1), gap=1.0)
CARD(C(t='blackend'), 1.4, au(silence=1))
V("To be continued. Next: thirty days trapped in a frozen supermarket.", 'card', card=C(t='title', a='NEXT · THE SUPERMARKET'), au=au(tension=.5, mystery=1))
V("Would you have gone into Room Six for that inhaler? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'GO IN?']), au=au(tension=.4, mystery=.8, endtail5=1), gap=1.4)
CARD(C(t='blackend'), 2.5, au(silence=1, tension=.2))
