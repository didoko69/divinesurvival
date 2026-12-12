# S2E13 — "Zombie Outbreak: 30 Days Trapped In A Snowplow"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('you', x, y, s, p, f, e, **k)
HE = lambda x, y=1000, s=1, p='stand', f=0, e='det', **k: A('hedda', x, y, s, p, f, e, **k)
OS = lambda x, y=1000, s=.75, p='stand', f=0, e='det', **k: A('oscar', x, y, s, p, f, e, **k)
KA = lambda x, y=1000, s=1, p='stand', f=0, e='sleep', **k: A('karl', x, y, s, p, f, e, **k)
SOL = lambda x, y=1000, s=1, p='stand', f=0, **k: A('sol', x, y, s, p, f, 'det', **k)
S = []
def V(text, env, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, **kw):
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
SUP = lambda day, rows, note=None, instant=0: C(t='sup', day=day, rows=rows, note=note, instant=instant)
ROAD = lambda a, b, note=None, title=None: C(t='road', from_=a, m=b, note=note, title=title)
FUEL = lambda a, b, note=None: C(t='gauge', from_=a, l=b, note=note)

# seats in the cab
def sH(e='det', **k): return HE(540, 975, 2.0, 'sit', 0, e, **k)
def sO(e='det', **k): return OS(960, 945, 1.55, 'sit', 0, e, **k)
def sY(e='det', **k): return Y(1380, 975, 2.0, 'sit', 1, e, **k)
def cab(e1='det', e2='det', e3='det'): return [sH(e1), sO(e2), sY(e3)]
CH = (540, 660, 1.9, 2.1, 0, 0)   # close on Hedda
CO = (960, 700, 1.9, 2.1, 0, 0)   # close on Oscar
CYo = (1380, 660, 1.9, 2.1, 0, 0) # close on you
NIGHT, DAYL, DUSK, CABL, WARM = 'snight', 'sday', 'sdusk', 'hcab', 'hwarm'
EN = {'engine': .7}
def au(**k): return k

# ================= COLD OPEN — NIGHT 22 =================
V("Your back wheels are spinning. The snowplow isn't moving. And the snow in front of you has faces.", 'xpov', CABL, (960, 520, 1.0, 1.14, 0, 0, 3), au=au(tension=1, engine=.9, hb=1, wind=.6), day=22, flash='white')
V("Thirty days trapped in a snowplow. This is night twenty-two.", 'xstuck', NIGHT, (900, 640, 1.0, 1.12, 0, 0, 3), fx=['blizz'], au=au(tension=1, engine=1, wind=.8, hb=1))
V("Your headlights are full of people, packed into the snow, shoulder to shoulder. And your engine is melting them out.", 'xpovd', CABL, (960, 560, 1.15, 1.35, 0, 0), au=au(tension=1, engine=.6, drip=1, hb=1, mystery=.6))
V("One finger moves. Then an eye opens.", 'xpovw', CABL, (960, 640, 1.6, 2.0, 0, 0, 4), au=au(tension=1, sting=1, groan=.6, hb=1), flash='red')
V("Don't stop plowing. If we stop, we die right here.", 'xcab', CABL, CH, cab('fear', 'fear', 'fear'), voice='hedda', au=au(tension=1, engine=.6, hb=1))
V("But the plow has already stopped.", 'xstuck', NIGHT, (500, 800, 1.5, 1.75, 0, 0, 4), au=au(tension=1, riser=.8, engine=1, hb=1, drop_after=1), gap=.5)
CARD(C(t='title', a='21 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. The valley is burning behind you, and you're walking up the pass road in the dark.", 'xroade', NIGHT, (960, 780, 1.6, 1.85, 0, 0), [Y(960, 1000, .9, 'walk', 0, 'fear', mv=50)], fx=['snow'], au=au(tension=.6, wind=1, stepssoft=1), day=1)
V("Then orange lights. A county snowplow, blade down, grinding toward you.", 'xroadf', NIGHT, (760, 740, 1.3, 1.45, 0, 0), [Y(380, 1000, 1.0, 'lift', 0, 'fear')], fx=['snow'], au=au(tension=.5, engine=1, wind=.6))
V("The door swings open. Get in. Quick. And shut that door.", 'xcab', CABL, (960, 640, 1.0, 1.12, 0, 0), [sH('det'), sO('soft'), sY('fear')], au=au(tension=.4, engine=.8, slam=.6))
V("Her name is Hedda. Fifty-eight years old. She has plowed this road for thirty-one winters.", 'xcab', CABL, CH, cab(), au=au(engine=.5, mystery=.3))
V("Next to her sits a nine-year-old in a blue jacket. This is Oscar. He missed the last bus.", 'xcab', CABL, CO, cab('det', 'sad', 'det'), au=au(engine=.5))
V("My mum's a nurse. She's on the other side of the tunnel.", 'xcab', CABL, CO, cab('det', 'soft', 'soft'), voice='oscar', au=au(engine=.4, warm=.6))
V("Then the whole mountain roars.", 'xslide', NIGHT, (900, 600, 1.0, 1.15, 0, 0, 10), au=au(tension=1, rumble=1, hit=1, crash=1), flash='white')
V("An avalanche drops across the road. Two hundred meters of snow between you and the tunnel.", 'card', card=ROAD(0, 200, 'THE ONLY WAY OUT'), au=au(tension=.8, hit=.8, wind=.5))
V("And it didn't just bury the road. It buried the cars that were on it.", 'xroad', NIGHT, (500, 700, 1.3, 1.5, 0, 0), au=au(tension=.8, wind=.8, mystery=.6))
V("An arm's length from your exhaust pipe, a man sits frozen behind the glass.", 'xcar', NIGHT, (960, 520, 1.05, 1.25, 0, 0), au=au(tension=.9, engine=.7, hb=.6))
V("The warm fumes roll across his window.", 'xcarx', NIGHT, (960, 520, 1.3, 1.45, 0, 0), au=au(tension=1, engine=.8, hb=1, riser=.8))
V("And his fingers curl.", 'xcarw', NIGHT, (850, 500, 1.6, 2.1, 0, 0, 5), au=au(tension=1, sting=1, groan=.8, hb=1), flash='red')
V("Hedda kills the engine. The fumes fade. And the hand goes still.", 'xcar', NIGHT, (900, 520, 1.5, 1.6, 0, 0), au=au(tension=.8, gendown=1, silence=.5, hb=.6), gap=.5)
V("Below minus ten, they freeze solid. Warm them up, and they wake.", 'card', card=C(t='therm', title='ARLEN PASS · NIGHT ONE', from_=-4, temp=-21, note='HEAT WAKES THEM', dark=1), au=au(tension=.7, tick=1))
V("So that's rule one. The engine only runs while the blade is moving. No heater. No idling.", 'card', card=C(t='rule', n=1, icon='xengine', a='NO IDLING. EVER.', b='The engine runs only while the blade moves.'), au=au(tension=.5, hit=.8))
CARD(C(t='day', n=2), 1.0)

# ================= DAY 2 — THE MATH =================
V("Day two. It snowed forty centimeters overnight. Hedda stares at it for a long time.", 'xday', DAYL, (900, 700, 1.0, 1.15, 0, 0), [HE(1640, 1000, 1.1, 'stand', 1, 'det')], fx=['snow'], au=au(tension=.4, wind=.6), day=2)
V("Skip one night, and the blade can push it. Skip two, and this truck never moves again.", 'xcab', CABL, CH, cab('det', 'fear', 'det'), voice='hedda', au=au(tension=.6))
V("Rule two. You plow every single night. When it's coldest, and they're frozen hardest.", 'card', card=C(t='rule', n=2, icon='xblade', a='PLOW EVERY NIGHT', b='One hour. After midnight. Never skip.'), au=au(tension=.5, hit=.8))
V("Rule three. Nobody steps down from the cab while that engine is running.", 'card', card=C(t='rule', n=3, icon='xboot', a='NOBODY STEPS DOWN', b='Not while the engine is running.'), au=au(tension=.5, hit=.8))
V("Then you count. Two hundred and twenty liters of diesel. And the county's emergency crate.", 'card', card=SUP(2, [['DIESEL', 220, ' L', 'xjerry', 11], ['FOOD', 90000, ' cal', 'xcrate', 9]], 'ONE HOUR OF PLOWING BURNS 14 LITERS'), au=au(tension=.5, pops=1))
V("It won't last thirty days. Neither will the snow, you tell yourself.", 'xcab', CABL, CYo, cab('det', 'det', 'sad'), au=au(tension=.4, wind=.5))
V("Midnight. The blade bites into the slide. The plow shudders, backs up, and bites again.", 'xface', NIGHT, (900, 650, 1.0, 1.15, 0, 0, 5), au=au(tension=.6, engine=1, strain=1))
V("Eight meters. That's all a night is worth.", 'card', card=ROAD(200, 192, 'ONE HOUR · ONE NIGHT'), au=au(tension=.5, tick=1))
CARD(C(t='day', n=3), 1.0)

# ================= DAY 3 — THE RADIO =================
V("Night three. Three a.m. The radio clicks on by itself.", 'xradio', NIGHT, (960, 540, 1.0, 1.15, 0, 0), au=au(tension=.9, static=1, click=1, silence=.3), day=3)
V("Don't... stop...", 'xradio', NIGHT, (960, 500, 1.3, 1.45, 0, 0), voice='karl', au=au(tension=1, static=1, mystery=1, hb=.8))
V("Hedda reaches across you and snaps it off. Her hand is shaking.", 'xcabr', CABL, (540, 660, 1.5, 1.7, 0, 0), cab('fear', 'sleep', 'fear'), au=au(tension=.8, click=1, hb=.8))
V("Nobody. Old signal. Go to sleep.", 'xcab', CABL, CH, cab('sad', 'sleep', 'det'), voice='hedda', au=au(tension=.5))
V("She's lying. And you both know it.", 'xcab', CABL, CYo, cab('sad', 'sleep', 'det'), au=au(tension=.6, mystery=.8), gap=.5)
CARD(C(t='day', n=5), 1.0)

# ================= DAY 5 — THE TRENCH =================
V("Day five. The cut behind you is a trench now, with walls taller than the cab.", 'xdayc', DAYL, (900, 640, 1.0, 1.14, 0, 0), au=au(tension=.3, wind=.6), day=5)
V("That night, the blade peels a slab of snow away. There's a boot in it. Then a backpack. Then a face.", 'xpov', CABL, (600, 640, 1.3, 1.6, 0, 0), au=au(tension=1, engine=.6, sting=.6, hb=.8), flash='white')
V("Is he sleeping?", 'xcab', CABL, CO, cab('det', 'fear', 'det'), voice='oscar', au=au(tension=.5))
V("Yes, love. So we're very, very quiet.", 'xcab', CABL, CH, cab('soft', 'fear', 'det'), voice='hedda', au=au(tension=.4, warm=.5))
V("Before every shift, Hedda taps the horn twice. So softly you can barely hear it.", 'xcab', CABL, (420, 660, 1.5, 1.65, 0, 0), cab('sad', 'det', 'det'), au=au(tension=.3, mystery=.5, clunks=.3))
V("My husband and me. Thirty-one winters. Two taps means I'm home.", 'xcab', CABL, CH, cab('sad', 'soft', 'soft'), voice='hedda', au=au(sad=1, warm=.3))
V("Oscar breathes on the side window and draws a line for every night. One for each cut into the slide.", 'xcabm', CABL, (940, 420, 1.5, 1.7, 0, 0), [sO('soft')], au=au(warm=.6))
V("Outside, the temperature keeps falling. You're almost glad. Cold keeps the walls asleep.", 'card', card=C(t='therm', title='THE WALL · NIGHT SEVEN', from_=-21, temp=-27, note='COLDER = SAFER', dark=1), au=au(tension=.4, tick=1))
CARD(C(t='day', n=9), 1.0)

# ================= DAY 9 — THE TIMBER TRUCK =================
V("Day nine. A hundred and forty-one meters to go. And a hundred liters left.", 'card', card=FUEL(220, 100, 'SEVEN NIGHTS OF PLOWING'), au=au(tension=.8, tick=1, hb=.6), day=9)
V("Then the blade uncovers a timber truck, lying on its side.", 'xtruck', DUSK, (900, 700, 1.0, 1.15, 0, 0), au=au(tension=.6, metalcrash=.3, mystery=.6))
V("You crawl down with a hose and a jerrycan, and suck on the line until diesel fills your mouth.", 'xtruck', DUSK, (760, 860, 1.6, 1.8, 0, 0), [Y(560, 1050, 1.0, 'crouch', 0, 'det')], au=au(tension=.6, slosh=1, breath=1))
V("The driver is still in his seat. His window is down. Right beside your ear.", 'xtruck', DUSK, (1150, 730, 2.0, 2.3, 0, 0), au=au(tension=1, hb=1, silence=.3))
V("Your own breath drifts toward him, warm and white. His eyelid flickers.", 'xtruck', DUSK, (1180, 720, 2.6, 3.1, 0, 0, 4), au=au(tension=1, sting=1, breath=1, hb=1), flash='red')
V("You hold your breath, and count to sixty, while diesel spills down your wrist.", 'xtruck', DUSK, (700, 900, 1.9, 2.0, 0, 0), [Y(560, 1050, 1.0, 'shh', 0, 'fear')], au=au(tension=1, hb=1, drip=1, tick=1))
V("A hundred and eighty liters. And his food box. Together, the crate and the box make thirty days, exactly.", 'card', card=SUP(9, [['DIESEL', 280, ' L', 'xjerry', 14], ['FOOD', 79200, ' cal', 'xcrate', 8]], '3,600 CAL A DAY FOR THREE PEOPLE'), au=au(tension=.3, pops=1, warm=.5), gap=.6)
CARD(C(t='day', n=12), 1.0)

# ================= DAY 12 =================
V("Day twelve. Minus fourteen inside the cab. Hedda gives Oscar her own socks.", 'xcab', CABL, (760, 700, 1.3, 1.45, 0, 0), cab('soft', 'sad', 'det'), au=au(wind=.5, warm=.4), day=12)
V("Do you have a husband?", 'xcab', CABL, CO, cab('det', 'soft', 'det'), voice='oscar', au=au(mystery=.4))
V("He drives a plow, too.", 'xcab', CABL, CH, cab('sad', 'soft', 'det'), voice='hedda', au=au(sad=1))
V("She looks through the windshield, toward the tunnel, and doesn't say anything else.", 'xpov', CABL, (960, 480, 1.0, 1.1, 0, 0), au=au(sad=.6, mystery=.6), gap=.6)
CARD(C(t='day', n=15), 1.0)

# ================= DAY 15 — THE VOICE =================
V("Night fifteen. Minus twenty-eight. Three a.m. The radio clicks. And this time, the voice is clear.", 'xradio', NIGHT, (960, 540, 1.0, 1.2, 0, 0), au=au(tension=.9, static=1, click=1, silence=.3), day=15)
V("Seven to Four. Seven to Four. Don't stop plowing.", 'xradio', NIGHT, (900, 460, 1.4, 1.6, 0, 0), voice='karl', au=au(tension=1, static=.8, mystery=1, hb=1))
V("All the color leaves Hedda's face.", 'xcabr', CABL, CH, cab('fear', 'sleep', 'fear'), au=au(tension=1, sting=.8, hb=1), flash='white')
V("We're Four. Seven is his truck. That's my Karl.", 'xcab', CABL, CH, cab('sad', 'sleep', 'fear'), voice='hedda', au=au(tension=.8, mystery=1))
V("On day one he radioed that he was coming to get me. Then nothing. He's in that slide, kid. And he's talking.", 'xcab', CABL, (620, 660, 1.7, 1.9, 0, 0), cab('fear', 'sleep', 'det'), voice='hedda', au=au(tension=.9, mystery=.8, hb=.8))
V("So it isn't just a way out anymore. Somewhere in that snow, there's a man waiting.", 'card', card=ROAD(141, 98, 'PLOW SEVEN IS SOMEWHERE IN HERE'), au=au(tension=.8, mystery=1, hit=.6))
V("Now Hedda wants two hours a night. Double the fuel. Double the heat, pressed into that wall.", 'xface', NIGHT, (1150, 640, 1.2, 1.4, 0, 0, 5), au=au(tension=.9, engine=1, strain=1))
V("You tell her it's too much. She doesn't raise her voice.", 'xcab', CABL, (960, 660, 1.2, 1.3, 0, 0), cab('det', 'sad', 'fear'), au=au(tension=.6))
V("If it was your person in there, would you drive slower?", 'xcab', CABL, CH, cab('det', 'sad', 'sad'), voice='hedda', au=au(sad=.8, tension=.5))
V("You don't have an answer. So you pick up the shovel, and clear her headlights.", 'xdayc', NIGHT, (1100, 780, 1.4, 1.6, 0, 0), [Y(1560, 1040, 1.1, 'push', 1, 'sad')], au=au(tension=.5, scrape=1, wind=.6), gap=.6)
CARD(C(t='day', n=18), 1.0)

# ================= DAY 18 =================
V("Day eighteen. The walls are full now. You stop counting the faces.", 'xpov', CABL, (960, 600, 1.0, 1.25, 0, 0), au=au(tension=.8, engine=.7, hb=.6), day=18)
V("A coach of evacuees was caught in this slide. Forty seats. You're driving straight through the middle of it.", 'xface', NIGHT, (1450, 620, 1.5, 1.7, 0, 0), au=au(tension=1, engine=.6, mystery=.8, hb=.8))
V("And every time the engine runs hot, a few of them sag a little lower in the snow.", 'xfaced', NIGHT, (1550, 640, 1.8, 2.05, 0, 0), au=au(tension=1, engine=.8, drip=1, hb=1), gap=.6)
CARD(C(t='day', n=22), 1.0)

# ================= DAY 22 — STUCK =================
V("Night twenty-two. Forty-six meters to go. Eighty liters left.", 'card', card=ROAD(98, 46, 'NIGHT 22'), au=au(tension=.9, tick=1, hb=.8), day=22)
V("Minus thirty-one. Oscar's lips are blue, and he's stopped complaining.", 'xcab', CABL, CO, cab('fear', 'sleep', 'fear'), au=au(tension=.9, wind=1, breath=.8, hb=.8))
V("That's when the blade drops into a soft pocket. The back wheels spin. The plow settles.", 'xstuck', NIGHT, (560, 800, 1.3, 1.5, 0, 0, 8), au=au(tension=1, engine=1, thud=1, rumble=.6))
V("You're stuck. With the engine screaming, and Oscar shaking so hard his teeth click.", 'xcab', CABL, (900, 680, 1.2, 1.4, 0, 0, 6), cab('fear', 'fear', 'fear'), au=au(tension=1, engine=1, hb=1))
V("Hedda looks at him. Then she breaks rule one, and turns the heater to full.", 'xcabwr', WARM, (1500, 720, 1.4, 1.6, 0, 0), cab('det', 'fear', 'fear'), au=au(tension=1, switch=1, engine=.8, hb=1))
V("In the headlights, the wall begins to shine. Then it begins to run.", 'xpovd', CABL, (960, 560, 1.05, 1.25, 0, 0), au=au(tension=1, engine=.8, drip=1, riser=.8, hb=1))
V("Snow chains are bolted to the side of the plow. Somebody has to go out and fit them.", 'xcab', CABL, (960, 660, 1.1, 1.2, 0, 0), cab('fear', 'fear', 'det'), au=au(tension=1, engine=.7, hb=1))
V("You look at rule three. Then you step down.", 'xchain', NIGHT, (600, 700, 1.2, 1.35, 0, 0), [Y(960, 1040, 1.6, 'crouch', 1, 'fear')], au=au(tension=1, engine=1, wind=1, hb=1), flash='white')
V("Chain over the tire. Hook. Pull. Your fingers won't close.", 'xchain', NIGHT, (500, 700, 1.4, 1.55, 0, 0, 3), [Y(940, 1040, 1.6, 'pull', 1, 'fear')], au=au(tension=1, engine=.9, chainclink=1, chainstrain=1, hb=1))
V("Behind you, the wall cracks. A grey hand shoots out, and clamps onto your boot.", 'xchaing', NIGHT, (900, 800, 1.4, 1.65, 0, 0, 10), [Y(720, 1020, 1.6, 'scared', 0, 'fear')], au=au(tension=1, snap=1, sting=1, growl=1, hb=1), flash='red')
V("It's strong. Much stronger than anything that cold should be. It drags you backward through the slush.", 'xchaing2', NIGHT, (960, 800, 1.45, 1.7, 0, 0, 12), [Y(820, 1010, 1.6, 'fallen', 1, 'fear', mv=20)], au=au(tension=1, drag=1, groan=1, hb=1))
V("Then the horn blasts. Two long blasts, from the cab. Oscar is leaning on it with both hands.", 'xcab', CABL, CO, cab('fear', 'det', 'fear'), au=au(tension=1, horn=2, hb=1))
V("Every head in the wall turns toward the sound. The hand loosens, just for a second.", 'xpovx', CABL, (960, 560, 1.05, 1.2, 0, 0, 4), au=au(tension=1, groan=1, hb=1))
V("You kick free. It keeps your boot.", 'xchaing', NIGHT, (900, 800, 1.3, 1.45, 0, 0, 8), [Y(520, 1030, 1.6, 'run', 1, 'fear', mv=-60)], au=au(tension=1, run=1, thud=1, hb=1))
V("Go! Go now!", 'xcab', CABL, CYo, cab('det', 'fear', 'fear'), voice='hedda', au=au(tension=1, engine=1, hb=1))
V("The chains bite. The plow rips out of the hole, and the wall collapses where you were kneeling.", 'xchained', NIGHT, (800, 680, 1.0, 1.15, 0, 0, 10), au=au(tension=1, engine=1, crash=1, rumble=1), flash='white')
V("Something under the floor tears. Hot green coolant sprays across the snow.", 'xhose', CABL, (960, 640, 1.0, 1.15, 0, 0, 5), au=au(tension=.9, tear=1, engine=.5, sting=.6))
V("The heater hose. You're free. And you will never be warm in this cab again.", 'card', card=C(t='therm', title='INSIDE THE CAB · HEATER DEAD', from_=4, temp=-18, note='NO HEAT FOR THE REST OF THE ROAD', dark=1), au=au(tension=.6, gendown=1, silence=.4), gap=.6)
CARD(C(t='day', n=24), 1.0)

# ================= DAY 24 =================
V("Day twenty-four. You sleep in a row, Oscar in the middle, both jackets wrapped around all three of you.", 'xcab', CABL, (960, 680, 1.15, 1.3, 0, 0), [HE(720, 975, 2.0, 'sit', 0, 'sleep'), OS(960, 945, 1.55, 'sit', 0, 'sleep'), Y(1200, 975, 2.0, 'sit', 1, 'sleep')], au=au(wind=.7, warm=.5, breath=.5), day=24)
V("Hedda holds your bare foot inside her coat until the feeling comes back.", 'xcab', CABL, (620, 720, 1.5, 1.65, 0, 0), cab('soft', 'sleep', 'sad'), au=au(warm=.8))
V("You'd have done it for me.", 'xcab', CABL, CH, cab('soft', 'sleep', 'soft'), voice='hedda', au=au(warm=1))
V("The strange part is that it helps. A cold cab, a cold block, and nothing in those walls wakes up.", 'xpov', CABL, (960, 560, 1.0, 1.12, 0, 0), au=au(tension=.4, wind=.6, mystery=.4), gap=.6)
CARD(C(t='day', n=27), 1.0)

# ================= DAY 27 — PLOW SEVEN =================
V("Day twenty-seven. The needle is sitting on empty.", 'card', card=FUEL(60, 3, 'PLOW FOUR'), au=au(tension=1, tick=1, hb=.8), day=27)
V("Then the blade goes clang. Orange metal. A big black number on the door. Seven.", 'xseven', DUSK, (900, 660, 1.0, 1.25, 0, 0), au=au(tension=.9, metalcrash=1, sting=.8, hb=.8), flash='white')
V("Hedda is down from the cab before you can stop her.", 'xseven', DUSK, (700, 720, 1.3, 1.45, 0, 0), [HE(300, 1020, 1.1, 'walk', 0, 'fear', mv=80)], au=au(tension=.8, stepssoft=1, wind=.6, hb=.6))
V("Karl is at the wheel. Grey. Frozen. One hand still resting beside the radio.", 'xk7', NIGHT, (930, 620, 1.1, 1.35, 0, 0), au=au(tension=.6, silence=.5, sad=1), gap=.5)
V("And then you understand the three a.m. voice. It was never live.", 'xk7r', NIGHT, (1450, 900, 1.6, 1.8, 0, 0), au=au(tension=.6, mystery=1, static=.6))
V("Below minus twenty-five, his plow starts its own engine at three, to stop it freezing. And the radio replays the last thing he recorded.", 'card', card=C(t='radio', a='PLOW 7 · AUTO START 03:00', b='RECORDING FROM DAY 2 · REPEAT'), au=au(tension=.6, static=.8, mystery=.8))
V("Hedda presses play.", 'xk7r', NIGHT, (1500, 930, 2.0, 2.2, 0, 0), au=au(click=1, silence=.6, hb=.6))
V("Seven to Four. Hed, it's day two. I got bit digging out. I'm not coming home.", 'xk7r', NIGHT, (930, 560, 1.4, 1.55, 0, 0), voice='karl', au=au(static=.5, sad=1))
V("You'll hear me at three. Don't stop plowing. Don't you dare stop for me.", 'xk7r', NIGHT, (930, 520, 1.7, 1.85, 0, 0), voice='karl', au=au(static=.5, sad=1))
V("And when you get home, two taps. So I know.", 'xk7r', NIGHT, (930, 500, 2.0, 2.2, 0, 0), voice='karl', au=au(static=.4, sad=1), gap=.9)
V("She doesn't cry. She picks up his old thermos, and holds it against her chest.", 'xk7', NIGHT, (700, 700, 1.3, 1.45, 0, 0), [HE(360, 1120, 1.8, 'stand', 0, 'sad')], au=au(sad=1, warm=.4))
V("His tank has a hundred and forty liters. You pump out a hundred and twenty.", 'card', card=FUEL(3, 123, '20 LITERS LEFT IN PLOW SEVEN'), au=au(tension=.3, slosh=.6, tick=.6))
V("We leave him twenty. So he's not sitting in the dark.", 'xsevenl', NIGHT, (900, 600, 1.3, 1.45, 0, 0), [HE(360, 1030, 1.1, 'stand', 0, 'sad')], voice='hedda', au=au(sad=.8, warm=.5))
V("You should argue. You don't.", 'xsevenl', NIGHT, (1000, 600, 1.6, 1.75, 0, 0), [Y(330, 1030, 1.0, 'still', 0, 'sad')], au=au(sad=.6, mystery=.5))
V("She shuts his door very gently. She doesn't touch his heater dial. It's turned all the way up.", 'xk7', NIGHT, (300, 900, 2.0, 2.4, 0, 0), au=au(tension=.8, slam=.3, mystery=1, hb=.8), gap=.7)
CARD(C(t='day', n=29), 1.0)

# ================= DAY 29 =================
V("Day twenty-nine. Sixteen meters. You can hear something through the snow ahead. A generator.", 'card', card=ROAD(24, 16, 'ALMOST THERE'), au=au(tension=.5, hum=1, warm=.3), day=29)
V("At three a.m., far back in the cut, Plow Seven's engine starts. Like it does every freezing night.", 'xradio', NIGHT, (960, 500, 1.2, 1.35, 0, 0), au=au(tension=.9, enginefar=1, static=.8, mystery=.8))
V("But tonight, it doesn't stop after twenty minutes.", 'xcab', CABL, CYo, cab('sleep', 'sleep', 'fear'), au=au(tension=1, enginefar=1, hb=1), gap=.6)
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — BREAKTHROUGH =================
V("Day thirty. Two forty in the morning. Four meters.", 'xpov', CABL, (960, 540, 1.0, 1.15, 0, 0, 3), au=au(tension=1, engine=.7, hb=1), day=30)
V("Hold on to the boy.", 'xcab', CABL, CH, cab('det', 'fear', 'det'), voice='hedda', au=au(tension=1, engine=.8, hb=1))
V("She drops the blade, and floors it.", 'xface', NIGHT, (700, 700, 1.2, 1.45, 0, 0, 10), au=au(tension=1, engine=1, riser=1, hb=1))
V("The wall of snow explodes. And behind it, there's nothing. Black air. Then floodlights.", 'xtunnel', NIGHT, (1000, 600, 1.0, 1.12, 0, 0, 8), au=au(tension=.6, crash=1, hit=1, rumble=.6), flash='white')
V("The Arlen tunnel. Soldiers. A steel gate. And a voice on their radio asking for a boy called Oscar.", 'xtunnel', NIGHT, (1150, 700, 1.3, 1.45, 0, 0), [SOL(1520, 1000, 1.0, 'radio', 1)], au=au(warm=.8, static=.4))
V("Mum? It's me. I came in a snowplow.", 'xcab', CABL, CO, cab('soft', 'soft', 'soft'), voice='oscar', au=au(warm=1))
V("Hedda laughs, for the first time in thirty days. The gate rattles down behind you. It's over.", 'xcab', CABL, CH, cab('soft', 'soft', 'soft'), au=au(warm=1, doorslide=1), gap=.8)

# ================= THE HOOK =================
V("Then it's three a.m.", 'card', card=C(t='title', a='03:00'), au=au(tick=1, silence=.6, hb=.8))
V("Through the bars, far down your long white cut, two headlights come on.", 'xgate0', '', (960, 600, 1.2, 1.5, 0, 0), au=au(tension=.9, enginefar=1, mystery=1, hb=.8))
V("A blade, down. Pushing the snow aside, just the way she does it.", 'xgate1', '', (960, 620, 1.2, 1.4, 0, 0), au=au(tension=1, engine=.6, scrapeslow=1, hb=1))
V("Plow Seven. Karl is at the wheel, grey, and both of his hands are moving.", 'xgate2', '', (960, 560, 1.5, 1.9, 0, 0), au=au(tension=1, sting=1, engine=.8, hb=1), flash='white')
V("Thirty-one winters. Some things a body remembers.", 'xgate2', '', (960, 560, 1.9, 2.1, 0, 0), au=au(tension=1, engine=.8, mystery=1, hb=1))
V("And behind him, walking in the clean lane he has just cleared for them, are hundreds.", 'xgate3', '', (960, 600, 1.0, 1.15, 0, 0), au=au(tension=1, groan=1, engine=.6, hb=1))
V("He stops at the gate. And the horn sounds. Twice.", 'xgate2', '', (960, 700, 1.2, 1.35, 0, 0), au=au(tension=.8, horn=2, silence=.4), gap=1.0)
V("Hedda's hand is already on the gate lever.", 'xlever', '', (960, 540, 1.0, 1.25, 0, 0), au=au(tension=1, creak=1, hb=1, drop_after=1), gap=1.0)
CARD(C(t='blackend'), 1.4, au(silence=1))
V("To be continued. Next: thirty days trapped in a mountain observatory.", 'card', card=C(t='title', a='NEXT · THE OBSERVATORY'), au=au(tension=.5, mystery=1))
V("Would you let her open it? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'OPEN THE GATE?']), au=au(tension=.4, mystery=.8, endtail5=1), gap=1.4)
CARD(C(t='blackend'), 2.5, au(silence=1, tension=.2))
