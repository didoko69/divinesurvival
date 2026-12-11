# S2E12 — "Zombie Outbreak: 30 Days Trapped In A Ski Patrol Hut"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('you', x, y, s, p, f, e, **k)
Z = lambda x, y=1000, s=1, p='shamble', f=1, v=0, **k: A('inf', x, y, s, p, f, None, v=v, **k)
def fc(a, z=2.4, z1=None, shake=0, dx=0):
    return dict(cam=(a['x'] + dx, a['y'] - 210 * a['s'] + 40, z, z1 or z * 1.08, 0, 0, shake), actors=[a])
S = []
def V(text, env, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='snight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, fc_=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
wat = lambda L: ['WATER', L, ' L', 'bottle', min(10, max(1, int(L / 2)))]
SUP = lambda day, rows, note=None, instant=0: C(t='sup', day=day, rows=rows, note=note, instant=instant)

# ---------- S2E12 helpers ----------
MA = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', v=1, **k: A('mara', x, y, s, p, f, e, v=v, **k)
PL = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('sol', x, y, s, p, f, e, **k)
def fcb(a, z=2.2, z1=None):   # close-up framing face + baby on the chest
    return dict(cam=(a['x'], a['y'] - 170 * a['s'], z, z1 or z * 1.07, 0, 0, 0), actors=[a])
NIGHT, DAYL, DUSK, WARM = 'snight', 'sday', 'sdusk', 'hwarm'
HANDS = lambda hw=0, **k: dict(fx=['dhands'] + k.pop('fx', []), hw=hw, **k)
DIAL = lambda a, b, **k: dict(fx=['ddial'] + k.pop('fx', []), dv0=a, dv1=b, **k)
HELI = lambda x, y, s, vx=0, vy=0, f=1, **k: dict(fx=['heli'] + k.pop('fx', []), hp=[x, y, s, vx, vy, f], **k)
BT = lambda a, b, note, title=None, scarf=0, dark=1: C(t='btemp', from_=a, temp=b, note=note, title=title, scarf=scarf, dark=dark)

# ================= COLD OPEN — DAY 360 =================
V("Minus twenty-seven outside. A blizzard. And you just lit the stove.", 'pinl', WARM, (1230, 700, 1.4, 1.6, 0, 0), [Y(980, 1000, 1.05, 'crouch', 0, 'fear')], fx=['glowin'], au={'tension': 1, 'campfire': 1, 'wind': .8, 'hb': 1}, day=360, flash='white')
V("Thirty days trapped in a ski patrol hut. With a baby. And thirty-eight of them outside.", 'pexth', NIGHT, (900, 640, 1.0, 1.14, 0, 0), fx=['blizz'], au={'tension': 1, 'wind': 1, 'groan': .6, 'hb': 1})
V("The baby's lips are blue. Her mother is holding her against the stove.", 'pinl', WARM, fc_=fcb(MA(1000, 1000, 1.05, 'hold', 0, 'fear'), 2.2, 2.45), au={'tension': 1, 'hb': 1, 'breath': .6})
V("You lay your palm flat on the red steel door. It's warm.", 'pdoori', WARM, (960, 560, 1.0, 1.1, 0, 0), [Y(760, 1080, 1.5, 'push', 0, 'fear')], au={'tension': 1, 'hb': 1, 'creak': .4})
V("And from the other side, something presses back.", 'pdoorx', NIGHT, (960, 600, 1.1, 1.3, 0, 0, 4), au={'tension': 1, 'sting': 1, 'thump': 1, 'hb': 1}, flash='red', **HANDS(1, nh=3))
V("Grey hands. Dozens of them. Spreading all over the door.", 'pdoorx', NIGHT, (960, 560, 1.0, 1.15, 0, 0, 3), au={'tension': 1, 'pound': 1, 'groan': .8, 'hb': 1}, **HANDS(1, nh=8))
V("Tonight, the warmest thing on this mountain is a red door. And they have found it.", 'pexth', NIGHT, (1020, 700, 1.8, 2.15, 0, 0, 3), fx=['blizz'], au={'tension': 1, 'pound': .8, 'riser': .8, 'hb': 1, 'drop_after': 1}, gap=.5)
CARD(C(t='title', a='29 DAYS EARLIER'), 1.3, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 331 =================
V("Day three hundred thirty-one. Eleven months since the outbreak. You're crossing the ridge alone, and a storm is chasing you.", 'pridge', DUSK, (960, 700, 1.0, 1.12, 0, 0), [Y(260, 1000, .7, 'walk', 0, 'det', mv=60)], fx=['snow'], au={'tension': .7, 'wind': 1, 'stepssoft': 1}, day=331)
V("Up here, the cold keeps you alive. Below minus ten, the infected freeze solid. Warm them up, and they wake.", 'card', card=C(t='therm', title='THE RIDGE · 2,460 m', from_=-9, temp=-16, note='WARMTH WAKES THEM', dark=1), au={'tension': .7, 'tick': 1, 'pops': .5})
V("Through the snow, you see a tiny wooden hut with a red door. A ski patrol hut.", 'pext', DUSK, (900, 600, 1.0, 1.12, 0, 0), fx=['snow'], au={'tension': .6, 'wind': .8, 'mystery': .6})
V("And around it, standing perfectly still, thirty-eight frozen people.", 'pext', DUSK, (900, 760, 1.4, 1.6, 0, 0), fx=['snow'], au={'tension': 1, 'mystery': 1, 'hb': .8})
V("Skiers. Lift staff. A man still holding his poles. Every one of them facing the red door.", 'pext', DUSK, (560, 780, 1.9, 2.1, 0, 0), au={'tension': 1, 'wind': .6, 'hb': .7})
V("Three are pressed flat against it. Their grey hands spread on the steel.", 'pdoorx', DUSK, (960, 600, 1.0, 1.1, 0, 0), au={'tension': 1, 'sting': .6, 'hb': .8}, **HANDS(0, nh=6))
V("Your boot breaks through a crust of ice. Crack.", 'pext', DUSK, (1300, 860, 2.0, 2.2, 0, 0, 6), [Y(1500, 1000, 1.0, 'still', 1, 'fear')], au={'tension': 1, 'snap': 1, 'hb': 1}, flash='white')
V("At the door, one head turns. Slowly. Toward you.", 'pextt', DUSK, (1020, 760, 2.4, 2.8, 0, 0, 2), au={'tension': 1, 'sting': 1, 'groan': .6, 'hb': 1}, flash='red')
V("Then a window scrapes open at the back of the hut. Back window. Now. Don't touch the door.", 'pext', DUSK, (700, 620, 1.6, 1.75, 0, 0), voice='mara', au={'tension': 1, 'scrape': .8, 'hb': 1})
V("You climb through into the dark. A woman in a red ski-patrol jacket shuts the window behind you.", 'pin', NIGHT, (700, 640, 1.1, 1.25, 0, 0, 3), [Y(420, 1000, 1.05, 'crouch', 0, 'fear'), MA(760, 1000, 1.05, 'push', 1, 'det')], au={'tension': .8, 'thud': 1, 'slam': .4, 'hb': .8})
V("On her chest, wrapped in a yellow blanket, a baby is asleep.", 'pin', NIGHT, fc_=fcb(MA(760, 1000, 1.05, 'stand', 1, 'soft'), 2.4, 2.6), au={'tension': .3, 'mystery': .4})
V("This is Noa. She was born in this. She's never seen a summer.", 'pin', NIGHT, fc_=fc(MA(760, 1000, 1.05, 'stand', 1, 'soft'), 2.4, 2.6), voice='mara', au={'tension': .2})
V("Her name is Mara. Ski patrol. This was her hut, before.", 'pin', NIGHT, (700, 700, 1.3, 1.45, 0, 0), [MA(760, 1000, 1.05, 'stand', 1, 'det'), Y(480, 1000, 1.05, 'sit', 0, 'soft')], au={'tension': .2})
V("Put your hand on the door. Tell me it's cold.", 'pin', NIGHT, fc_=fc(MA(760, 1000, 1.05, 'point', 1, 'fear'), 2.4, 2.6), voice='mara', au={'tension': .7, 'hb': .6})
V("You touch the red door from the inside. Ice cold. She breathes out, like she's been holding it in all day.", 'pdoori', NIGHT, (960, 560, 1.0, 1.08, 0, 0), [Y(760, 1080, 1.5, 'push', 0, 'det')], au={'tension': .6, 'hb': .5}, gap=.6)
CARD(C(t='day', n=332), 1.2)

# ================= DAY 332 =================
V("Day three thirty-two. Mara's rules are carved into the bunk.", 'pin', DAYL, (760, 700, 1.4, 1.55, 0, 0), [MA(1000, 1000, 1.05, 'point', 1, 'det')], au={'tension': .3, 'scrape': .4}, day=332)
V("Rule one. The stove burns twenty minutes a night. And only if the door is cold.", 'card', card=C(t='rule', n=1, icon='flame', a='20 MINUTES A NIGHT', b='Only when the door is cold to the touch.'), au={'tension': .5, 'hit': .8})
V("Twenty minutes takes the hut from minus fifteen to plus five. Enough to melt snow, and warm Noa's feet.", 'pinl', WARM, (1100, 700, 1.2, 1.35, 0, 0), [MA(900, 1000, 1.05, 'sit', 0, 'soft'), Y(620, 1000, 1.05, 'crouch', 0, 'soft')], au={'tension': .1, 'campfire': 1})
V("A baby loses heat four times faster than you. Below thirty-six degrees, she's in danger.", 'card', card=BT(36.8, 36.8, 'TOO COLD = BELOW 36.0 °C'), au={'tension': .5, 'tick': 1})
V("Rule two. Nobody touches the outside of that door. Ever.", 'card', card=C(t='rule', n=2, icon='hand', a='NEVER TOUCH THE DOOR', b='In and out by the back window only.'), au={'tension': .5, 'hit': .8})
V("You count the food. Ninety thousand calories. Mara is feeding a baby. She needs more than you.", 'pin', DAYL, (760, 600, 1.25, 1.38, 0, 0), [Y(760, 1000, 1.05, 'reach', 0, 'det')], au={'tension': .4, 'paper': .6})
V("That's twenty days of food. And sixty-one logs.", 'card', card=SUP(332, [['FOOD', 90000, ' cal', 'cbox', 9], ['LOGS', 61, '', 'plog', 10]], '4,500 CAL + 3 LOGS A DAY = 20 DAYS'), au={'tension': .6, 'pops': 1})
V("Mara turns on the patrol radio. Every thirty days, at noon, an army helicopter crosses this ridge. Counting who's still alive.", 'pin', DAYL, (640, 420, 1.8, 2.0, 0, 0), au={'tension': .4, 'static': .8, 'mystery': .5})
V("Census flight. Day three-sixty. Twelve hundred hours. Survivors, stand on a marked helipad.", 'card', card=C(t='radio', a='DAY 360 · 12:00', b='SURVIVORS: STAND ON A HELIPAD'), voice='radio', au={'tension': .5, 'static': 1})
V("The pad is sixty meters up the ridge. Through them.", 'pridge', DAYL, (1000, 700, 1.1, 1.25, 0, 0), au={'tension': .8, 'wind': .6, 'hb': .6}, gap=.6)
CARD(C(t='day', n=334), 1.2)

# ================= DAY 334 — THE WARM DOOR =================
V("Day three thirty-four. No fire for two nights. Mara is saving wood.", 'pin', DAYL, (900, 700, 1.1, 1.25, 0, 0), [MA(700, 1000, 1.05, 'sit', 0, 'det'), Y(980, 1000, 1.05, 'sit', 1, 'det')], au={'tension': .3, 'wind': .5}, day=334)
V("At two in the afternoon, you lean on the door. And jump back.", 'pdoori', DAYL, (960, 600, 1.1, 1.25, 0, 0, 5), [Y(760, 1080, 1.5, 'scared', 0, 'fear')], au={'tension': 1, 'sting': 1, 'hb': 1}, flash='white')
V("It's warm.", 'pdoori', DAYL, (900, 500, 1.6, 1.8, 0, 0), au={'tension': 1, 'hb': 1}, gap=.5)
V("Mara checks the stove. Cold as stone. The ashes are frozen.", 'pin', DAYL, (1230, 700, 1.6, 1.8, 0, 0), [MA(1060, 1000, 1.05, 'crouch', 0, 'fear')], au={'tension': .9, 'clunks': .6, 'hb': .8})
V("Through the crack under the door, you watch a grey finger slide across the steel. One centimeter.", 'pdoorx', DAYL, (660, 640, 2.4, 2.7, 0, 0), au={'tension': 1, 'scrapeslow': 1, 'hb': 1}, **HANDS(1, nh=6))
V("Then the sun goes behind the ridge. And the finger stops.", 'pdoorx', DUSK, (660, 640, 2.4, 2.5, 0, 0), au={'tension': .7, 'wind': .6, 'hb': .6}, gap=.6, **HANDS(0, nh=6))
CARD(C(t='day', n=337), 1.2)

# ================= DAY 337 — THE CRY =================
V("Day three thirty-seven. Three in the morning. Noa wakes up hungry. And she cries.", 'pin', NIGHT, (760, 700, 1.4, 1.55, 0, 0), [MA(760, 1000, 1.05, 'hold', 0, 'fear')], au={'tension': 1, 'hb': 1}, day=337)
V("Outside, thirty-eight heads lift toward the sound.", 'pextw', NIGHT, (900, 640, 1.1, 1.25, 0, 0, 2), au={'tension': 1, 'groan': .8, 'hb': 1}, flash='red')
V("Mara feeds her inside her jacket, skin to skin, humming without making a sound.", 'pin', NIGHT, fc_=fcb(MA(760, 1000, 1.05, 'sit', 0, 'soft'), 2.3, 2.5), au={'tension': .5, 'breath': .5})
V("You sit with your back against the door, so nothing can push it open.", 'pin', NIGHT, (1500, 760, 1.5, 1.65, 0, 0), [Y(1520, 1000, 1.05, 'sit', 1, 'fear')], au={'tension': .8, 'hb': .8})
V("Her dad picked the name. Noa. It means rest. Funny, right?", 'pin', NIGHT, fc_=fc(MA(760, 1000, 1.05, 'sit', 0, 'sad'), 2.4, 2.6), voice='mara', au={'tension': .2, 'sad': 1})
V("He went down to the valley for medicine on day one ninety. She doesn't say the rest.", 'pin', NIGHT, (760, 700, 1.5, 1.6, 0, 0), [MA(760, 1000, 1.05, 'sit', 0, 'sad')], au={'tension': .2, 'sad': 1}, gap=.6)
CARD(C(t='day', n=340), 1.2)

# ================= DAY 340 — PLAN ONE =================
V("Day three-forty. Plan one. The patrol keeps a supply box on the helipad. If you dig it out now, you eat.", 'pridge', DAYL, (1300, 620, 1.3, 1.45, 0, 0), au={'tension': .5, 'wind': .6}, day=340)
V("You go at dawn. Minus twenty-four. The coldest hour. When they're frozen hardest.", 'pext', DUSK, (700, 760, 1.5, 1.65, 0, 0), [Y(420, 1000, .9, 'crouchwalk', 0, 'fear', mv=40)], au={'tension': 1, 'stepssoft': 1, 'breath': 1, 'hb': 1})
V("You slip between them. Close enough to see the frost in their eyelashes.", 'pext', DUSK, (420, 820, 2.2, 2.4, 0, 0), [Y(440, 1000, .9, 'crouchwalk', 0, 'fear', mv=30)], au={'tension': 1, 'stepssoft': 1, 'hb': 1})
V("At the pad you dig for an hour with the hut's only shovel. Thirty thousand calories. Chocolate. Soup. Oats.", 'pridge', DAYL, (1560, 560, 2.0, 2.2, 0, 0), [Y(1540, 590, .45, 'crouch', 0, 'det')], au={'tension': .4, 'scrape': 1, 'breath': .6})
V("Coming back, the sun hits the hut. And the red door starts to shine.", 'pextd', DAYL, (900, 640, 1.2, 1.35, 0, 0), fx=['sunb'], au={'tension': 1, 'riser': .6, 'hb': .8})
V("A hand by the door catches your sleeve. It's slow. But it's moving.", 'pextd', DAYL, (1020, 760, 2.4, 2.7, 0, 0, 6), [Y(1240, 1000, .95, 'pull', 1, 'fear'), Z(1100, 1000, .95, 'reach', 0, 2, fz=1)], au={'tension': 1, 'metalgrab': .6, 'groan': 1, 'hb': 1}, flash='red')
V("You rip free. The shovel falls. Half the box spills into the snow between them.", 'pextd', DAYL, (900, 820, 1.4, 1.6, 0, 0, 8), [Y(1400, 1000, .95, 'run', 0, 'fear', mv=120)], au={'tension': 1, 'run': 1, 'cans': .8, 'hb': 1})
V("You make it back with fifteen thousand calories, and two white fingertips.", 'card', card=SUP(340, [['FOOD', 64500, ' cal', 'cbox', 7], ['SHOVEL', 0, '', 'plog', 1]], 'LOST: HALF THE BOX · THE SHOVEL'), au={'tension': .6, 'pops': 1})
V("Mara cuts the food to three thousand a day. For two people. One of them feeding a baby.", 'pin', NIGHT, fc_=fc(MA(760, 1000, 1.05, 'stand', 1, 'det'), 2.4, 2.6), au={'tension': .5, 'sad': .6}, gap=.6)
CARD(C(t='day', n=345), 1.2)

# ================= DAY 345 — THE TWIST =================
V("Day three forty-five. You tape the dial thermometer to the inside of the door. And you write down every hour.", 'pdoori', DAYL, (960, 520, 1.0, 1.1, 0, 0), au={'tension': .5, 'tick': 1}, day=345, **DIAL(-18, -18))
V("Night. Minus eighteen. Morning. Minus fifteen.", 'pdoori', DUSK, (960, 400, 1.6, 1.7, 0, 0), au={'tension': .6, 'tick': 1}, **DIAL(-18, -15))
V("Then the sun clears the ridge, and the needle starts to climb.", 'pdoori', DAYL, (960, 400, 1.6, 1.85, 0, 0), au={'tension': 1, 'tick': 1, 'riser': .8, 'hb': 1}, **DIAL(-15, 2))
V("Two in the afternoon. The air outside is minus sixteen. The door is plus nine.", 'card', card=C(t='therm', title='THE DOOR · 2 PM', from_=-16, temp=9, note='OUTSIDE AIR: −16 °C', dark=1), au={'tension': 1, 'tick': 1, 'sting': .8, 'hb': 1})
V("It was never the stove. It's the sun.", 'pextd', DAYL, (1020, 700, 2.0, 2.3, 0, 0), fx=['sunb'], au={'tension': .8, 'silence': .4, 'hb': .8})
V("A dark red door in mountain sun soaks up heat like a stove plate. Every bright afternoon, the ones on it wake up a little. And move a little.", 'pdoorx', DAYL, (960, 560, 1.0, 1.12, 0, 0), au={'tension': 1, 'scrapeslow': .8, 'hb': .8}, **HANDS(1, nh=6, heat=1))
V("That's why they're here. The warmest thing on the whole ridge is this door.", 'pextd', DAYL, (900, 600, 1.0, 1.1, 0, 0), fx=['sunb'], au={'tension': .8, 'mystery': .8})
V("Patrol doors are painted red so rescuers can find them in the snow.", 'pin', DAYL, fc_=fc(Y(800, 1000, 1.05, 'stand', 0, 'det'), 2.4, 2.6), au={'tension': .4})
V("Not this one. This door was green. On day two I came back from the lodge, and someone had painted it red.", 'pin', DAYL, fc_=fc(MA(1060, 1000, 1.05, 'stand', 1, 'fear'), 2.4, 2.6), voice='mara', au={'tension': 1, 'mystery': 1, 'sting': .6, 'hb': .8})
V("Someone made this door warm. On purpose.", 'pdoori', DAYL, (960, 560, 1.0, 1.15, 0, 0), au={'tension': 1, 'mystery': 1, 'hb': 1, 'drop_after': 1}, gap=.6)
V("Rule three. The door stays in the shade.", 'card', card=C(t='rule', n=3, icon='pshade', a='KEEP THE DOOR IN SHADE', b='White reflects the sun. Red drinks it.'), au={'tension': .5, 'hit': .8})
V("That night you climb onto the roof and hang both white bedsheets over the door.", 'pexts', NIGHT, (900, 640, 1.2, 1.35, 0, 0), [Y(1000, 420, .55, 'crouch', 0, 'det')], au={'tension': .9, 'cloth': 1, 'wind': .6, 'hb': .8})
V("Next afternoon, the dial says minus fourteen. Mara laughs for the first time.", 'pin', DAYL, (900, 700, 1.3, 1.45, 0, 0), [MA(1000, 1000, 1.05, 'stand', 1, 'soft'), Y(760, 1000, 1.05, 'stand', 0, 'soft')], au={'tension': .1, 'warm': .8}, gap=.6)
CARD(C(t='day', n=350), 1.2)

# ================= DAY 350 — THE BLIZZARD =================
V("Day three-fifty. The blizzard comes. Five days of it. Minus thirty at night.", 'pexts', NIGHT, (900, 600, 1.0, 1.1, 0, 0, 3), fx=['blizz'], au={'tension': .9, 'wind': 1}, day=350)
V("The hut drops to minus twenty-two. Your breath freezes on the blanket.", 'pinb', NIGHT, (700, 700, 1.2, 1.35, 0, 0), [MA(700, 1000, 1.05, 'sit', 0, 'sad'), Y(950, 1000, 1.05, 'sit', 1, 'sad')], au={'tension': .8, 'wind': 1, 'hb': .6})
V("Noa stops crying. That's worse.", 'card', card=BT(36.4, 35.9, 'SHE STOPS CRYING'), au={'tension': 1, 'tick': 1, 'hb': 1})
V("You dig your spare red scarf out of your pack and wrap her in it, over the blanket. Mara looks away so you won't see her face.", 'pinb', NIGHT, fc_=fcb(MA(760, 1000, 1.05, 'sit', 0, 'sad', v=2), 2.3, 2.5), au={'tension': .2, 'cloth': .6, 'sad': 1})
V("On the fourth night, the wind rips the sheets off the door and throws them down the mountain.", 'pext', NIGHT, (1020, 680, 1.5, 1.7, 0, 0, 6), fx=['blizz'], au={'tension': 1, 'wind': 1, 'tear': 1, 'hb': .8}, gap=.6)
CARD(C(t='day', n=355), 1.2)

# ================= DAY 355 =================
V("Day three fifty-five. The storm breaks. The sun comes out. And the door is bare.", 'pextd', DAYL, (900, 620, 1.0, 1.15, 0, 0), fx=['sunb'], au={'tension': .9, 'riser': .5, 'hb': .6}, day=355)
V("By evening, the ring around the hut is two meters closer than it was this morning.", 'pextc', DUSK, (900, 700, 1.1, 1.25, 0, 0), au={'tension': 1, 'sting': .8, 'hb': 1}, flash='red')
V("Food, nineteen thousand. Logs, six. Mara gives you half her bar and says she isn't hungry.", 'card', card=SUP(355, [['FOOD', 19500, ' cal', 'cbox', 3], ['LOGS', 6, '', 'plog', 6]], 'FIVE DAYS TO THE HELICOPTER'), au={'tension': .6, 'pops': 1}, gap=.6)
CARD(C(t='day', n=359), 1.2)

# ================= DAY 359 — THE NIGHT BEFORE =================
V("Day three fifty-nine. Midnight. Minus twenty-seven, and the wind is back.", 'pin', NIGHT, (900, 640, 1.0, 1.1, 0, 0), [MA(760, 1000, 1.05, 'sit', 0, 'fear', v=2), Y(1000, 1000, 1.05, 'sit', 1, 'fear')], au={'tension': .9, 'wind': 1}, day=359)
V("Noa is limp. Her lips are blue.", 'card', card=BT(35.9, 34.9, 'HYPOTHERMIA', scarf=1), au={'tension': 1, 'tick': 1, 'hb': 1, 'silence': .3})
V("Mara doesn't look at the door. She looks at you.", 'pin', NIGHT, fc_=fc(MA(760, 1000, 1.05, 'sit', 0, 'fear', v=2), 2.4, 2.6), au={'tension': 1, 'hb': 1})
V("You break rule one. You light the stove. All of it.", 'pinl', WARM, (1230, 700, 1.4, 1.6, 0, 0), [Y(980, 1000, 1.05, 'crouch', 0, 'det')], fx=['glowin'], au={'tension': 1, 'campfire': 1, 'whoosh': .8, 'hb': 1}, flash='white')
V("In ten minutes, the hut is warm. In twenty, the door is warm.", 'pdoori', WARM, (960, 420, 1.5, 1.7, 0, 0), au={'tension': 1, 'tick': 1, 'hb': 1}, **DIAL(-20, 4))
V("And outside, through the blizzard, the orange window is the only light for fifty kilometers.", 'pexth', NIGHT, (900, 640, 1.0, 1.15, 0, 0), fx=['blizz'], au={'tension': 1, 'wind': 1, 'groan': 1, 'hb': 1})
V("They come in from every side, and press their hands on the warm door.", 'pdoorx', NIGHT, (960, 560, 1.0, 1.15, 0, 0, 4), au={'tension': 1, 'pound': 1, 'groan': 1, 'hb': 1}, flash='red', **HANDS(1, nh=8))
V("Then you see it. If they're all at the door, they're not at the back window.", 'pin', WARM, fc_=fc(Y(900, 1000, 1.05, 'stand', 0, 'det'), 2.4, 2.65), au={'tension': .8, 'riser': .6, 'hb': .8})
V("You don't fight the warm door. You feed it.", 'pinl', WARM, (1230, 680, 1.3, 1.45, 0, 0), [Y(1000, 1000, 1.05, 'lift', 0, 'det')], fx=['glowin'], au={'tension': .8, 'wood': 1, 'campfire': 1}, gap=.6)
V("The last six logs. Then the shelves. Then the bunk. All night, Mara holds Noa to the stove.", 'pinx', WARM, (1000, 700, 1.1, 1.25, 0, 0), [MA(1000, 1000, 1.05, 'sit', 0, 'soft', v=2), Y(760, 1000, 1.05, 'crouch', 0, 'det')], fx=['glowin'], au={'tension': .7, 'wood': 1, 'campfire': 1, 'pound': .6})
V("At dawn, Noa grabs your finger and squeezes. Hard.", 'card', card=BT(34.9, 36.6, 'SHE IS WARM', scarf=1, dark=0), au={'tension': .2, 'warm': 1}, gap=.6)
CARD(C(t='day', n=360), 1.2)

# ================= DAY 360 — CLIMAX =================
V("Day three-sixty. The storm is gone. Every one of them is pressed against the front of the hut.", 'pextw', DAYL, (900, 640, 1.0, 1.12, 0, 0, 2), fx=['sunb'], au={'tension': 1, 'pound': 1, 'groan': 1, 'hb': 1}, day=360)
V("Eleven fifty. Far down the valley, rotor blades.", 'pin', WARM, (640, 420, 1.6, 1.8, 0, 0), au={'tension': 1, 'helicopterfar': 1, 'pound': .6, 'hb': 1})
V("You open the back window. Mara climbs out first, with Noa inside her jacket.", 'pin', WARM, (420, 640, 1.3, 1.45, 0, 0), [MA(330, 1000, 1.05, 'lift', 0, 'fear', v=2), Y(620, 1000, 1.05, 'push', 1, 'fear')], au={'tension': 1, 'scrape': 1, 'hb': 1})
V("Sixty meters of deep snow, uphill. Behind you, they're beating on the warm door.", 'pridget', DAYL, (900, 700, 1.0, 1.12, 0, 0), [Y(760, 860, .45, 'run', 0, 'fear', mv=40), MA(900, 830, .45, 'run', 0, 'fear', mv=40, v=2)], fx=['snow'], au={'tension': 1, 'run': 1, 'pound': .8, 'breath': 1, 'hb': 1})
V("Forty meters. The helicopter rises over the ridge.", 'pridget', DAYL, (1300, 560, 1.4, 1.55, 0, 0), [Y(1150, 700, .45, 'run', 0, 'fear', mv=30), MA(1260, 660, .45, 'run', 0, 'fear', mv=30, v=2)], au={'tension': 1, 'helicopterfar': 1, 'run': 1, 'hb': 1}, **HELI(1750, 260, .45, -40, 10, -1))
V("Then one of them turns away from the door. It's the man with the ski poles. And he's running.", 'pextw', DAYL, (560, 760, 2.0, 2.3, 0, 0, 6), [Z(560, 1000, 1.0, 'run', 1, 3, mv=-160)], au={'tension': 1, 'sting': 1, 'growl': 1, 'run': 1, 'hb': 1}, flash='red')
V("Mara slips. She falls on her back, arms locked around Noa.", 'pridget', DAYL, (1300, 680, 2.2, 2.4, 0, 0, 8), [MA(1300, 700, .5, 'fallen', 0, 'fear', v=2), Y(1420, 660, .5, 'scared', 1, 'fear')], au={'tension': 1, 'thud': 1, 'hb': 1})
V("You grab a ski pole out of the snow, and swing it into his knees.", 'pridget', DAYL, (1200, 700, 2.4, 2.7, 0, 0, 10), [Y(1260, 700, .5, 'push', 0, 'det'), Z(1120, 720, .5, 'reach', 0, 3)], au={'tension': 1, 'hit': 1, 'metalcrash': .6, 'growl': 1, 'hb': 1}, flash='white')
V("He tumbles down the slope, all the way back to the warm door.", 'pridget', DAYL, (900, 760, 1.4, 1.55, 0, 0), au={'tension': .9, 'thud': .8, 'pound': .6})
V("The helicopter touches the pad. A soldier pulls Mara in. Then Noa. Then you.", 'pridget', DAYL, (1560, 540, 1.8, 2.0, 0, 0), [Y(1500, 590, .45, 'climb', 0, 'det')], au={'tension': .8, 'helicopterfar': 1, 'wind': .8}, **HELI(1580, 470, .45))
V("As you lift off, the front door of the hut gives way. Thirty-eight of them pour inside. Into the warm.", 'pridgeo', DAYL, (500, 800, 1.7, 1.9, 0, 0, 3), au={'tension': .7, 'crash': 1, 'groan': .8, 'helicopterfar': 1}, gap=.7)
CARD(C(t='day', n=360), 1.0, {'silence': 1})

# ================= DAY 360 — THE HOOK =================
V("Inside the helicopter, Noa is asleep in your red scarf. Mara hasn't let go of your hand.", 'hcab', 'hcab', fc_=fcb(MA(900, 1000, 1.05, 'sit', 0, 'soft', v=2), 2.2, 2.4), au={'tension': .1, 'helicopterfar': .6, 'warm': 1})
V("Eleven patrol huts on this mountain. We check them every month. Every one has a red door, and a crowd around it.", 'hcab', 'hcab', fc_=fc(PL(1100, 1000, 1.05, 'stand', 1, 'det'), 2.3, 2.5), voice='pilot', au={'tension': .5, 'helicopterfar': .6, 'mystery': .8})
V("Those doors were green. All of them.", 'hcab', 'hcab', fc_=fc(MA(900, 1000, 1.05, 'sit', 0, 'fear', v=2), 2.4, 2.6), voice='mara', au={'tension': .8, 'mystery': 1, 'hb': .6})
V("Out the window, you see them. Red doors all down the ridge. A grey ring around every one.", 'paerial', DUSK, (900, 640, 1.0, 1.15, 0, 0), au={'tension': .9, 'helicopterfar': .6, 'mystery': 1, 'hb': .8})
V("Someone spent the first week of the outbreak gathering the dead on this mountain. One warm door at a time.", 'paerial', DUSK, (800, 760, 1.3, 1.45, 0, 0), au={'tension': 1, 'mystery': 1, 'hb': .8})
V("Except one. The highest hut, right under the summit. Its door is still green.", 'paerial', DUSK, (1040, 330, 3.0, 3.6, 0, 0), au={'tension': 1, 'sting': .6, 'hb': 1})
V("And in its window, a light is on.", 'paerial', DUSK, (1010, 320, 4.2, 4.8, 0, 0), au={'tension': 1, 'silence': .3, 'hb': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a snowplow.", 'card', card=C(t='title', a='NEXT · THE SNOWPLOW'), au={'tension': .5, 'mystery': 1})
V("Who painted the doors red? And who lives behind the green one? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WHO PAINTED', 'THE DOORS RED?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
