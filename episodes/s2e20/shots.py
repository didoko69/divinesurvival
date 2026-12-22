# S2E20 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Mine"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
OV = lambda x, y=1000, s=1.5, p='stand', f=0, e='det', **k: A('ove', x, y, s, p, f, e, **k)
HN = lambda x, y=1000, s=1.4, p='stand', f=0, e='soft', **k: A('hanne', x, y, s, p, f, e, **k)
GN = lambda x, y=1000, s=1.4, p='stand', f=0, e='soft', **k: A('gunnar', x, y, s, p, f, e, **k)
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

# ================= COLD OPEN — DAY 25 =================
V("Fourteen miners stand along the rails in the dark, frozen mid-step. And every one of them is looking at you.", 'mgalf', N, (960, 600, 1.0, 1.3, 0, 0), au=au(tension=1, hb=.8, sting=.7, wind=.4, creak=.6), day=25, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake. And tonight, the old silver mine you're trapped in is getting warmer.", 'card', card=THERM('THE GALLERY · DAY 25', -12.6, -10.4, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1))
V("Beside you, Hanne is seven months pregnant, one hand on her belly. The third man on the rails is her husband.", 'mgalf', N, (1000, 760, 1.1, 1.4, 0, 0), [Y(640, 1060, 1.6, 'scared', 0, 'fear'), HN(1100, 1060, 1.4, 'scared', 1, 'fear')], au=au(tension=1, sting=.6, hb=1, sad=.4))
V("Then, from deep behind a wall of rock, you hear it. Three knocks.", 'mplugk', N, (1180, 600, 1.0, 1.5, 0, 0, 2), au=au(tension=1, hb=1, silence=.5, mystery=1, sting=.8), flash='red', gap=.5)
V("The old foreman's rule is simple. Never knock back. And never, ever dig.", 'mplug', N, (960, 580, 1.0, 1.25, 0, 0), au=au(tension=1, mystery=.8, riser=.6, hb=1))
V("But tonight, you're the one holding the pickaxe.", 'mportm', N, (960, 700, 1.0, 1.35, 0, 0), [Y(500, 1050, 1.9, 'hold', 0, 'fear', pick=1)], fx=['snow'], au=au(tension=1, wind=.8, hb=1, riser=1, sting=.6), flash='red', gap=.6)
CARD(C(t='title', a='24 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You're the night guard at the Kallmark Silver Mine. It's a museum, with a gift shop, a café, and a hundred and forty years of tunnels.", 'mport', N, (960, 640, 1.0, 1.2, 0, 0), [Y(600, 1030, 1.7, 'walk', 0, 'soft', mv=40)], fx=['snow'], au=au(tension=.4, wind=.5, stepssoft=1), day=1)
V("At two in the morning, the outbreak reaches the valley. By three, an avalanche has buried the road, and the mine's only door is half sealed with snow.", 'mportd', N, (960, 640, 1.0, 1.25, 0, 0, 3), fx=['snow'], au=au(tension=1, hit=1, wind=.9, groan=.5, hb=.7), flash='white')
V("Down in the workings, the night shift was fourteen men. Fourteen bitten men, running for the daylight. They get two hundred metres.", 'mgalw', N, (960, 620, 1.0, 1.3, 0, 0), au=au(tension=1, stepsmany=.9, groan=.8, hb=.8))
V("Outside it's minus twenty-four, and the open door breathes that cold down the gallery. The dead stop one by one, mid-step, and freeze, still facing the way out.", 'mgalf', N, (960, 600, 1.0, 1.3, 0, 0), au=au(tension=.9, silence=.6, creak=1, wind=.5))
V("You find the survivors in the lamp room. Ove, sixty-eight, the old foreman, white beard, bad knee. And Hanne, thirty-one, a guide. Seven months pregnant.", 'mcamp', N, (900, 700, 1.0, 1.25, 0, 0), [OV(800, 1040, 1.5, 'stand', 0, 'soft'), HN(1100, 1040, 1.4, 'sit', 1, 'sad'), Y(1450, 1040, 1.5, 'stand', 1, 'det')], au=au(warm=.5, tension=.4, wind=.3))
V("Her husband Jonas was the shift foreman. He went down at midnight to check the pumps.", 'mcamp', N, (1100, 780, 1.4, 1.65, 0, 0), [HN(1100, 1040, 1.4, 'sit', 1, 'sad')], au=au(sad=1, warm=.3, silence=.3))
V("He's the third one on the left. He still has his ring on.", 'mface2', N, (900, 620, 1.0, 1.12, 0, 0), voice='hanne', au=au(sad=1, silence=.5, tension=.5), gap=.7)
V("Two rules in this mine, kid. I painted them in 1989, when the roof came down on my brother's crew. The rescuers knocked back at the trapped men, and the shaking brought down the rest.", 'mcamp', N, (1400, 740, 1.15, 1.4, 0, 0), [OV(1500, 1040, 1.5, 'point', 1, 'det')], voice='ove', au=au(tension=.6, warm=.2, wind=.3))
V("One. Never knock back. Two. Never dig.", 'card', card=C(t='rule', n=1, icon='frost', a='NEVER KNOCK BACK', b='Never dig. Foreman Lund, 1989.'), au=au(tension=.6, hit=.8))

# ================= DAY 2 — THE TRICK =================
V("First problem: water. The mine drips orange, and the drops are acid. The icicles at the door are clean, but you can't light a fire. Heat wakes the dead.", 'mcamp', N, (700, 740, 1.15, 1.4, 0, 0), au=au(tension=.5, wind=.4, drip=.6), day=2)
V("So Ove shows you the miner's trick. A body gives off a hundred watts. That melts a litre of ice an hour. Three bottles of ice under your coat, and you stay cold so the water doesn't.", 'card', card=C(t='sup', day=2, rows=[['ICE', 6, ' L/day', 'can', 10], ['FIRES', 0, '', 'frost', 10]], note='MELTED BY YOUR BODY'), au=au(tension=.5, pops=1))
V("Second problem: the door. Fresh snow drifts over it every night. If the gap closes, the cold stops flowing in, and the rock's warmth, six degrees, creeps up the gallery.", 'mportd', N, (960, 700, 1.0, 1.3, 0, 0), fx=['snow'], au=au(tension=.8, wind=.8, riser=.4, creak=.5))
V("Every night, somebody has to dig the door open. Forty minutes, in minus twenty-four. That's the only digging allowed in this mine.", 'mport', N, (960, 760, 1.0, 1.3, 0, 0), [Y(900, 1050, 1.8, 'push', 0, 'det', mv=30, pick=1)], fx=['snow'], au=au(tension=.6, wind=1, strain=.6, hb=.5))
V("Three. Keep the door open.", 'card', card=C(t='rule', n=3, icon='therm', a='KEEP THE DOOR OPEN', b='Dig the door. Never the rock.'), au=au(tension=.6, hit=.8))
CARD(C(t='day', n=3), 1.0)

# ================= DAY 3-8 — THE KNOCKING + HEART =================
V("Day three. Noon. Hanne is counting miners, the way she does every morning, when the mine knocks.", 'mcamp', N, (1100, 760, 1.1, 1.35, 0, 0), [HN(1100, 1040, 1.4, 'stand', 1, 'fear')], au=au(tension=.8, silence=.4, mystery=.6), day=3)
V("Three knocks. From the rockfall at the far end, where the old workings begin. Then nothing.", 'mplugk', N, (1180, 600, 1.0, 1.5, 0, 0, 3), au=au(tension=1, sting=1, hb=1, silence=.5, mystery=1), flash='red')
V("Just the rock settling, kid.", 'mcamp', N, (1400, 780, 1.6, 1.8, 0, 0), [OV(1400, 1040, 1.5, 'stand', 1, 'fear')], voice='ove', au=au(tension=.8, silence=.5, sad=.3), gap=.6)
V("But every noon after that, the knocks come back. Three. Always three. And Ove always seems to be somewhere else.", 'mgal', N, (960, 600, 1.0, 1.35, 0, 0), au=au(tension=.8, mystery=.8, tick=.8, wind=.3))
V("Every morning, Hanne talks to her husband. About the baby's name. About whether the café's coffee was ever any good.", 'mface2', N, (900, 640, 1.1, 1.35, 0, 0), [HN(300, 1060, 1.6, 'stand', 0, 'sad')], au=au(sad=.8, warm=.5, silence=.3), day=5)
V("A miner never says goodbye, she tells you. He says: see you after the shift.", 'mface2', N, (900, 700, 1.3, 1.5, 0, 0), [HN(300, 1060, 1.6, 'stand', 0, 'soft')], voice='hanne', au=au(sad=1, warm=.5, silence=.4), gap=.7)
V("Day eight. Plan one: walk out. You crawl through the gap. The snow is waist deep for twenty kilometres, and the whole village below stands frozen in the street. Hanne would never make it.", 'mportd', N, (960, 680, 1.0, 1.3, 0, 0, 3), [Y(560, 1040, 1.6, 'crouchwalk', 0, 'fear', mv=40)], fx=['snow'], au=au(tension=.8, wind=1, hb=.7, stepssoft=.8), day=8)
V("Plan one is dead. And on the way back, you notice that Ove isn't in his bunk.", 'mcamp', N, (900, 700, 1.0, 1.3, 0, 0), [HN(1300, 1040, 1.4, 'sit', 1, 'det')], au=au(tension=.9, mystery=.8, silence=.5, hb=.7))

# ================= DAY 9-12 — THE TWIST =================
V("Day nine. At noon, you and Hanne follow him down the gallery, past fourteen frozen men, to the rockfall.", 'mgalf', N, (960, 640, 1.0, 1.4, 0, 0), [Y(500, 1060, 1.5, 'crouchwalk', 0, 'fear', mv=40), HN(780, 1060, 1.35, 'crouchwalk', 0, 'fear', mv=40)], au=au(tension=1, stepssoft=1, hb=.8, silence=.3), day=9)
V("Ove is standing with his palm flat against the stone, the way you'd hold a hand. Three knocks come, right through his fingers.", 'mplugk', N, (1180, 600, 1.1, 1.6, 0, 0, 2), [OV(700, 1040, 1.7, 'hold', 0, 'sad')], au=au(tension=1, sad=.8, sting=1, hb=1, silence=.5), flash='red')
V("Hold on, boy. Hold on.", 'mplug', N, (700, 760, 1.5, 1.75, 0, 0), [OV(700, 1040, 1.7, 'hold', 0, 'sad')], voice='ove', au=au(sad=1, silence=.6), gap=.7)
V("His grandson. Gunnar, seventeen, an apprentice on the night shift. At three that morning, the mine phone rang once, before it died. Grandpa, I'm in Rescue Chamber Two. The door's sealed.", 'mchamb', N, (960, 560, 1.0, 1.25, 0, 0), au=au(tension=.8, sad=.8, static=.5, mystery=.6, silence=.3), day=10)
V("He's eighty metres behind the rockfall, in the warm. He has air for twenty-six days. And so, Ove says, do the thirty-one men of the lower shift. Awake. Hungry. Waiting on the other side of the stones.", 'mplugo', N, (960, 540, 1.0, 1.35, 0, 0, 3), au=au(tension=1, groan=.9, hb=1, sting=.8, mystery=.7), flash='red')
V("A frozen man on the rails, you can say goodbye to. A living boy behind thirty-one dead, you can't dig out.", 'mcamp', N, (1300, 780, 1.5, 1.8, 0, 0), [OV(1300, 1040, 1.5, 'stand', 1, 'sad')], voice='ove', au=au(sad=1, tension=.5, silence=.5), gap=.7)
V("Hanne doesn't speak for a day. Then she walks to the portal, takes a shovel, and starts digging the door.", 'mport', N, (960, 760, 1.0, 1.25, 0, 0), [HN(900, 1050, 1.6, 'push', 0, 'det', mv=30)], fx=['snow'], au=au(wind=1, strain=.6, sad=.6, hb=.5), day=12)

# ================= DAY 13-24 — PLAN TWO =================
V("Plan two. At minus fourteen, a walker freezes in about ninety seconds. Colder, faster. At minus nineteen, nine seconds. If you can drag the gallery to minus nineteen, you can open the rockfall, and every dead man will freeze before he reaches you.", 'card', card=C(t='sup', day=13, rows=[['FREEZE TIME', 90, ' s', 'frost', 90], ['AT −19', 9, ' s', 'frost', 90]], note='COLDER = FASTER'), au=au(tension=.6, pops=1), day=13)
V("The trick is the wind. You and Hanne dig the door three times wider, and build a funnel from planks and packed snow. Every night, a metre of fresh snow. Every night, you dig it out again.", 'mport', N, (960, 740, 1.0, 1.3, 0, 0), [Y(1000, 1050, 1.8, 'push', 0, 'det', mv=30, pick=1), HN(1400, 1050, 1.6, 'push', 1, 'det', mv=-30)], fx=['snow'], au=au(tension=.5, wind=1, strain=.7, hb=.5, stepssoft=.5))
V("Day eighteen. The knocks drop to two. Day twenty-two, to one. Ove stops talking. Hanne's ankles swell, and she stops sleeping.", 'mplugk', N, (1180, 640, 1.0, 1.4, 0, 0), au=au(tension=1, sad=.8, silence=.6, hb=.8, tick=.7), day=18)
V("Minus seventeen point five, the wall says. Two degrees short, with five days of air left.", 'card', card=THERM('THE GALLERY · DAY 24', -14, -17.5, 'TWO DEGREES SHORT'), au=au(tension=.8, tick=1, wind=.5), day=24)

# ================= DAY 25 — CLIMAX =================
V("Day twenty-five. Three in the morning. A storm drops a metre of snow in four hours, and the door closes like a mouth.", 'mportx', N, (960, 640, 1.0, 1.3, 0, 0, 5), fx=['snow'], au=au(wind=1, hit=1, riser=.8, hb=.8, tension=1), day=25, flash='white')
V("Minus twelve. Minus eleven. Behind you, the third man's finger lifts off his thigh.", 'mface3', N, (1100, 700, 1.0, 1.4, 0, 0, 3), au=au(tension=1, sting=1, hb=1, silence=.5, tick=1, creak=.8), flash='red')
V("Jonas?", 'mface3', N, (900, 600, 1.3, 1.5, 0, 0), voice='hanne', au=au(sad=1, silence=.6, tension=.8), gap=.7)
V("And Hanne gasps, and grabs the wall. Her waters have just broken. In a gallery, at minus ten point four, a birth is a furnace.", 'mgalf', N, (1000, 700, 1.0, 1.35, 0, 0, 4), [HN(1300, 1060, 1.5, 'scared', 1, 'fear')], au=au(tension=1, hb=1, sad=.6, riser=.7, groan=.6))
V("Down the rails, fourteen lamps flicker on. One by one. Fourteen men are waking up.", 'mgalw', N, (960, 640, 1.0, 1.5, 0, 0, 6), au=au(tension=1, groan=1, hb=1, riser=1, stepsmany=.8), flash='red')
V("You grab the pickaxe, and you run for the door. Three metres of fresh snow, and every swing is two seconds you don't have.", 'mportx', N, (960, 700, 1.0, 1.4, 0, 0, 6), [Y(600, 1050, 1.9, 'push', 0, 'fear', mv=40, pick=1)], fx=['snow'], au=au(tension=1, strain=1, hb=1, riser=1, run=.6, wind=.8))
V("The first dead miner is thirty metres behind you. Twenty. You swing, and the snow cracks, and the storm comes through the gap like a wall.", 'mportm', N, (960, 640, 1.0, 1.4, 0, 0, 8), [Y(500, 1060, 1.9, 'push', 0, 'fear', pick=1)], fx=['snow', 'kwind'], au=au(tension=1, wind=1, hit=1, riser=1, hb=1, groan=.8), flash='white')
V("Minus twenty. Minus twenty-two. Every lamp on the rails stops. Frosted white, mid-step, a hand's width from your back.", 'mgaln', N, (960, 620, 1.0, 1.3, 0, 0), fx=['kwind'], au=au(silence=.8, creak=1, sting=.6, wind=.6, drop_after=1), gap=.6)
V("Minus nineteen. Nine seconds. Ove looks at the rockfall. Then he looks at you, and he picks up a shovel. Now, he says. Now we dig.", 'card', card=THERM('THE GALLERY · NOW', -10.4, -19.2, 'NINE SECONDS'), au=au(tension=1, tick=1, wind=.8, hb=1))
V("It takes four hours to open a hole the size of a boy. Then a hand comes through, and it's warm, and it's alive.", 'mplugh', N, (960, 620, 1.0, 1.4, 0, 0, 3), [OV(560, 1040, 1.6, 'push', 0, 'fear'), Y(1360, 1040, 1.5, 'push', 1, 'fear', pick=1)], au=au(tension=1, strain=.8, hb=1, sad=.6, sting=.7), flash='white')
V("Behind it, the wall of stones falls open. Thirty-one dead men come out of the dark, running. And they stop. One by one, nine seconds each, until the rails are lined with ice.", 'mplugf', N, (960, 560, 1.0, 1.3, 0, 0, 5), fx=['kwind'], au=au(tension=1, groan=1, hb=1, riser=1, silence=.3, wind=.6), flash='white')
V("A boy in a yellow jacket crawls out between them. Grandpa?", 'mplugf', N, (800, 760, 1.4, 1.7, 0, 0), [GN(700, 1060, 1.6, 'crouch', 0, 'fear'), OV(1200, 1060, 1.6, 'stand', 1, 'soft')], voice='gunnar', au=au(sad=1, silence=.6, warm=.4, tension=.5), gap=.7)
V("Ove doesn't answer. He just holds him, a long time, with his white beard in the boy's hair.", 'mplugf', N, (960, 780, 1.4, 1.6, 0, 0), [GN(900, 1060, 1.6, 'stand', 0, 'soft'), OV(1040, 1060, 1.6, 'stand', 1, 'soft')], au=au(sad=1, warm=.9, silence=.4), gap=.5)

# ================= DAY 26-30 =================
V("The baby comes at dawn, in the lamp room, under every foil blanket in the mine. A girl. Hanne names her Jonna.", 'mcamp', N, (900, 760, 1.2, 1.5, 0, 0), [HN(900, 1040, 1.5, 'sit', 0, 'soft'), OV(1400, 1040, 1.5, 'stand', 1, 'soft')], au=au(warm=1, sad=.6, silence=.3), day=26)
V("That evening, she walks down the rails, past the thirty-one, to the third man on the left. She takes his hand, and she says it.", 'mface2', N, (900, 640, 1.1, 1.4, 0, 0), [HN(300, 1060, 1.6, 'stand', 0, 'sad')], au=au(sad=1, silence=.5, warm=.4))
V("See you after the shift.", 'mface2', N, (900, 720, 1.4, 1.6, 0, 0), [HN(300, 1060, 1.6, 'stand', 0, 'soft')], voice='hanne', au=au(sad=1, silence=.7), gap=.9)
V("Day thirty. At eight in the morning, a snowcat rolls up to the door, and a radio crackles.", 'mportdawn', N, (960, 680, 1.0, 1.3, 0, 0), au=au(warm=1, engine=.8, riser=.6, wind=.4, static=.4), day=30, flash='white')
V("Kallmark, Kallmark, this is Snowcat Three. Is anyone alive in there?", 'mportdawn', N, (1500, 780, 1.4, 1.7, 0, 0), voice='radio', au=au(static=1, warm=.4, hb=.5))
V("Gunnar is carrying the baby out into the light when he stops, and looks at his grandfather.", 'mportdawn', N, (960, 780, 1.0, 1.3, 0, 0), [GN(800, 1050, 1.6, 'walk', 0, 'det'), OV(1000, 1050, 1.6, 'stand', 0, 'det')], au=au(tension=.6, warm=.3, stepssoft=.7, silence=.3))
V("But Grandpa, he says, I never knocked. I couldn't. The chamber door is solid steel, eighty metres from the rockfall.", 'mportdawn', N, (900, 780, 1.6, 1.85, 0, 0), [GN(800, 1050, 1.6, 'stand', 0, 'fear')], voice='gunnar', au=au(tension=1, sting=.8, silence=.6, hb=.8), gap=.7)
V("Then who has been knocking for twenty-six days?", 'mplugf', N, (960, 560, 1.0, 1.3, 0, 0), au=au(tension=1, mystery=1, sting=1, hb=1, silence=.5), flash='red', gap=.6)
V("Far below the last frozen man, in a part of the mine nobody has dug, three knocks come out of the dark. Slow. Patient. And this time, they're not waiting for an answer. They're waiting for you to leave.", 'mplugk', N, (1180, 600, 1.5, 1.95, 0, 0, 2), au=au(tension=1, sting=1, silence=.6, mystery=1, hb=1, drop_after=1), gap=.8)
CARD(C(t='title', a='TO BE CONTINUED'), 2.5, au(hit=.8, drop=1))
