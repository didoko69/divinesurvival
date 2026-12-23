# S2E24 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Gas Station"  (3D toon engine: tools/make3d.sh)
# Actors: (kind, x, y, rot_deg_or_(tx,ty), pose, expr)   kinds: you woman kid man walt zombie
S = []
def V(text, set_, cam='wide', actors=(), au=None, voice='nar', gap=.3, mood=None, move='in', snow=False, **kw):
    d = dict(text=text, set=set_, cam=cam, actors=[list(a) for a in actors], au=au or {}, voice=voice, gap=gap, mood=mood,
             move=move, snow=snow, fx=[], cuts=None, card=None)
    d.update(kw); S.append(d)
def CARD(a, b=None, dur=1.6, au=None, **kw):
    d = dict(text=None, dur=dur, set='card', card=dict(t='title', a=a, b=b), au=au or {'hit': .8, 'drop': 1}, gap=0, fx=[], cuts=None); d.update(kw); S.append(d)
au = lambda **k: k
EXT, INT = 'gas_ext', 'gas_int'
NIGHT = 'night'
# positions
DOOR = (7, -5.5)
ROSA = lambda x=3.6, y=-1.4, r=(0, -6), p='stand', e='calm': ('woman', x, y, r, p, e)
PIP = lambda x=2.4, y=-4.6, r=(0, -6), p='stand', e='calm': ('kid', x, y, r, p, e)
YOU = lambda x=5, y=-0.6, r=(0, -6), p='stand', e='det': ('you', x, y, r, p, e)
PUMPZ = [('zombie', -5.4, -0.3, (-8, -20), 'zombie', 'calm'), ('zombie', 0.6, -0.4, (6, 11), 'zombie', 'calm'), ('zombie', 4.6, -0.3, (20, -20), 'zombie', 'calm')]
MARCO = ('zombie', 0.6, -0.4, (6, 11), 'zombie', 'calm')
MARCO_NEAR = ('zombie', 3.5, 8.2, (3.5, 12), 'zombie', 'calm')

# ================= COLD OPEN — DAY 23 =================
V("Three dead men stand at three gas pumps in a blizzard. Frozen solid. And every night at two a.m., one of them takes a step toward the door.", EXT, 'wide', PUMPZ, au(tension=1, wind=1, hb=.8, sting=.7), mood=NIGHT, snow=True, day=23, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake. Light is warmth. So in this gas station, there is one rule.", EXT, 'pumps', PUMPZ, au(tension=1, wind=.8, mystery=.8), mood=NIGHT, snow=True, move='left')
V("Lights off after dark. Every light. Every night.", INT, 'counter', [ROSA(4.2, -0.8, (4, -6), 'point', 'det')], au(tension=1, hit=.7, silence=.5), voice='rosa', move='fast')
V("Rosa owns this place. She's seventy-one. And the dead man at pump two is her son.", INT, {'near': 0, 'dist': 2.6, 'side': .5}, [ROSA(3.4, -2.0, (0, -6), 'stand', 'sad')], au(sad=.8, tension=.6))
V("Tonight, at two a.m., the big sign outside flickers on. Nobody touched it.", EXT, 'sign', [], au(tension=1, flickerbuzz=1, hb=1, sting=.8), mood=NIGHT, snow=True, move='up', flash='white')
V("And when you look out at pump two, Rosa's son isn't at the pump anymore.", EXT, 'pumps', PUMPZ[:1] + PUMPZ[2:], au(tension=1, silence=.7, hb=1, riser=1), mood=NIGHT, snow=True, move='fast', flash='red', gap=.6)
CARD('22 DAYS EARLIER', dur=1.3, au=au(hit=.8, drop=1))

# ================= DAY 1 =================
V("Day one. You're a truck driver hauling frozen fish over the mountain pass. The radio says the city fell overnight.", EXT, 'road', [], au(tension=.6, wind=.6, enginefar=1), snow=True, day=1, move='right')
V("Then the snow closes the pass. The only light for forty kilometres is a gas station called Gas and Go.", EXT, 'wide', [], au(tension=.5, wind=.9), snow=True, move='in')
V("Three men are filling up at the pumps when you pull in. Except they're not filling up. They're bitten. And they're turning grey.", EXT, 'pumps', [('man', -5.4, -0.3, (-5.4, -6), 'stand', 'fear'), ('man', 0.6, -0.4, (0.6, -6), 'scared', 'fear'), ('man', 4.6, -0.3, (4.6, -6), 'stand', 'calm')], au(tension=.9, groan=.5, hb=.6), snow=True)
V("It's minus twenty-five. In front of you, all three stop moving, mid-breath, and freeze where they stand.", EXT, 'low', PUMPZ, au(tension=1, silence=.6, creak=1, wind=.6), snow=True, move='up')
V("Inside, behind the counter, an old woman with a shotgun and a boy of eight hiding behind her legs.", INT, 'counter', [ROSA(4.6, -1.0, (4, -6), 'hold', 'det'), PIP(5.6, -1.2, (4, -6), 'scared', 'fear')], au(tension=.8, hb=.6))
V("Rosa. Her grandson, Pip. And Pip's father, Marco, is the one at pump two. Still holding the nozzle.", EXT, {'near': 0, 'dist': 2.4, 'side': .3, 'lens': 40}, [MARCO], au(sad=.8, tension=.5, wind=.5), snow=True, move='in')
V("Turn the canopy lights off. Now. Those bulbs are hot.", INT, {'near': 0, 'dist': 2.2, 'side': -.4}, [ROSA(4.6, -1.0, (4, -6), 'point', 'det')], au(tension=1, hit=.6), voice='rosa', move='fast')
V("She's right. Under the canopy, twelve hundred watts of lamps are warming three frozen men like a heat lamp warms a pizza.", EXT, 'pumps', PUMPZ, au(tension=1, hb=1, riser=.8), snow=True)
V("You find the breaker. Click. The pumps go dark. And for the first time since you arrived, nobody at the pumps is breathing.", INT, 'aisle', [YOU(-2, 3.8, (-2, 6), 'stand', 'det')], au(tension=.8, silence=.6, thud=.5))
CARD('LIGHTS OFF', 'Every light. Every night.', dur=1.8, au=au(hit=.8))

# ================= DAY 2-4 — THE COOLER =================
V("Day two. The power is on, but the heating has to stay off. Heat leaks out through the windows, and the pumps are only twenty metres away.", INT, 'wide', [ROSA(-2, -3, (3, 0), 'stand', 'calm'), PIP(-1, -3.5, (3, 0), 'stand', 'calm')], au(tension=.5, wind=.7), day=2)
V("So Rosa teaches you the strangest survival trick you've ever heard. You sleep in the beer cooler.", INT, 'fridge', [ROSA(-1.5, 3.2, (-2, 6), 'point', 'calm')], au(mystery=.4, warm=.3), move='in')
V("Outside, it's minus twenty-five. A cooler is built to hold plus four. Its walls are ten centimetres of foam. With the motor unplugged, it's the warmest room in the building.", INT, 'fridge', [YOU(-2.2, 3.8, (-2, 6), 'hold', 'calm')], au(warm=.5, tension=.3), move='left')
V("Three people, three sleeping bags, a box of lighter-than-air potato chips. And the only sound is the wind.", INT, ((-2, -2.2, 1.1), (-2, 2.6, 0.9), 26), [YOU(-2.6, 2.6, (-2, -2), 'crouch', 'calm'), PIP(-2.0, 2.9, (-2, -2), 'crouch', 'calm'), ROSA(-1.4, 2.6, (-2, -2), 'crouch', 'calm')], au(warm=.8, wind=.6, sad=.3))
V("Pip asks you if frozen people can hear. You tell him you don't know. He says, good. Then dad can hear me.", INT, {'near': 0, 'dist': 2.0, 'side': .4}, [PIP(-2.2, 2.5, (0, -6), 'crouch', 'sad')], au(sad=1, warm=.5, silence=.4), gap=.6)
CARD('DAY 4', dur=1.0)

# ================= DAY 4-9 — THE SIGN =================
V("Day four. Two a.m. You wake up because the cooler door is glowing red.", INT, 'fridge', [YOU(-2.2, 3.8, (-2, -6), 'scared', 'fear')], au(tension=1, hb=1, sting=1, flickerbuzz=.6), day=4, flash='red')
V("Out in the snow, the big price sign is on. Eight metres tall. Every bulb burning.", EXT, 'sign', [], au(tension=1, flickerbuzz=1, wind=.8, hb=1), mood=NIGHT, snow=True, move='up')
V("You run to the breaker. It's off. It's been off for three days. And the sign is still on.", INT, 'aisle', [YOU(-2, 2.2, (-2, 6), 'run', 'fear')], au(tension=1, run=1, hb=1), move='shake')
V("The sign isn't on the shop's power, kid. It has its own line. From the pole.", INT, {'near': 0, 'dist': 2.3, 'side': .5}, [ROSA(0.8, -3, (0, -6), 'stand', 'fear')], au(tension=.9, mystery=1), voice='rosa', gap=.5)
V("So who turned it on?", EXT, 'pumps', PUMPZ, au(tension=1, silence=.8, sting=.7), mood=NIGHT, snow=True, move='fast')
V("At four a.m. the sign goes dark again on its own. By morning, the dead at the pumps are covered in fresh frost. They haven't moved.", EXT, 'wide', PUMPZ, au(tension=.6, wind=.6, creak=.4), snow=True, day=5)
V("At least, that's what you tell yourself. Until you count the footprints.", EXT, 'low', PUMPZ, au(tension=1, mystery=1, riser=.8), snow=True, move='up')
V("In the fresh snow, there's a line of prints from the shop door to pump two. Small ones. And they only go one way.", EXT, {'near': 0, 'dist': 3.2, 'side': -.8, 'h': .6, 'lens': 30}, [MARCO], au(tension=1, hb=1, sting=1, silence=.5), snow=True, flash='white', gap=.6)

# ================= DAY 9 — PLAN ONE =================
V("Day nine. Plan one. Your truck has a radio with a range of fifty kilometres. But the truck is parked under the canopy. Right between the pumps.", EXT, 'road', [YOU(-14, -12, (0, 2), 'stand', 'det')], au(tension=.8, wind=.8), snow=True, day=9)
V("If you start the engine, its heat will wake all three of them in about ten minutes. So you don't start it. You just need the battery.", INT, {'near': 0, 'dist': 2.4, 'side': .4}, [YOU(4.6, -1.2, (4, -6), 'hold', 'det')], au(tension=.8, tick=.8))
V("You crawl under the canopy on your belly, past Marco's frozen boots. Close enough to smell the gasoline on his jacket.", EXT, 'low', [MARCO, ('you', -1.5, -2.6, (0.6, -0.4), 'crouch', 'fear')], au(tension=1, hb=1, cloth=1, wind=.5), snow=True, move='in')
V("Twelve kilograms of battery. Forty metres back to the door. Every metre, you listen for ice cracking.", EXT, 'door', [YOU(5.5, 6, (7, 11), 'hold', 'fear')], au(tension=1, hb=1, steps=1, creak=.6), snow=True, move='right')
V("You make it. The radio hisses alive. And on channel nine, a voice answers.", INT, 'counter', [YOU(5, -2.6, (5, -2), 'hold', 'det'), ROSA(3.8, -2.4, (5, -2), 'stand', 'fear')], au(tension=.8, static=1, sting=.6), flash='white')
V("Mountain road crew. We've got one plow working. We clear the pass on day thirty. We stop wherever we see a light. Only where we see a light.", INT, ((2.6, -5.4, 1.9), (4.6, -2.8, 1.8), 30), [YOU(4.4, -3.6, (4, -6), 'hold', 'det')], au(tension=.6, static=1), voice='radio', gap=.6)
V("A light. In a place where the only rule is lights off.", EXT, 'sign', [], au(tension=1, silence=.7, mystery=1, riser=.6), mood=NIGHT, snow=True, move='up', gap=.6)
CARD('DAY 14', dur=1.0)

# ================= DAY 14 — THE TRUTH =================
V("Day fourteen. You stop sleeping. At one fifty-eight a.m., you're sitting in the dark aisle with your back to the chips, watching the shop door.", INT, 'aisle', [YOU(-2, 0.5, (-2, -6), 'crouch', 'det')], au(tension=1, tick=1, hb=.6), day=14, move='in')
V("At two, the door opens. A small shape in a huge yellow coat walks out into the snow.", INT, 'window', [PIP(0.5, -5.2, (0, -12), 'walk', 'calm')], au(tension=1, wind=1, hb=1, sting=.8), move='fast')
V("Pip walks straight to the pole behind the sign. Opens a little metal box. And flips the switch.", EXT, 'sign', [PIP(12.3, -5.0, (13, -6), 'point', 'det')], au(tension=1, flickerbuzz=1, hit=.6), mood=NIGHT, snow=True, move='up', flash='white')
V("Then he walks to pump two, and stands in front of his father, and he talks to him. For two hours. In the light.", EXT, {'near': 0, 'dist': 3.6, 'side': 1.2, 'h': .4, 'lens': 32}, [MARCO, PIP(1.1, -1.6, (0.6, -0.4), 'stand', 'sad')], au(sad=1, wind=.6, warm=.4), mood=NIGHT, snow=True, gap=.6)
V("Every night the light warms Marco a little more. Every night he takes one step toward the voice he knows.", EXT, 'pumps', [MARCO, PIP(1.1, -1.6, (0.6, -0.4), 'stand', 'sad')], au(tension=1, hb=1, creak=1, groan=.4), mood=NIGHT, snow=True, move='left')
V("When you bring Pip back inside, he isn't scared. He's angry.", INT, {'near': 0, 'dist': 1.9, 'side': .3}, [PIP(1, -3, (0, -6), 'stand', 'det')], au(tension=.6, sad=.6))
V("He's waking up. He moved his fingers. He's going to come home.", INT, {'near': 0, 'dist': 1.9, 'side': -.3}, [PIP(1, -3, (0, -6), 'stand', 'fear')], voice='pip', au=au(sad=1, silence=.5), gap=.6)
V("Rosa holds him all night. In the morning, she hides the key to the little metal box in her shoe.", INT, ((-2, -2.2, 1.1), (-2, 2.6, 0.9), 26), [ROSA(-2.4, 2.6, (-2, -2), 'crouch', 'sad'), PIP(-1.7, 2.8, (-2, -2), 'crouch', 'sad')], au(sad=1, warm=.5, wind=.5))
CARD('DAY 23', dur=1.0)

# ================= DAY 23 — THE CLIMAX =================
V("Day twenty-three. Two a.m. The sign comes on. But Rosa still has the key in her shoe.", EXT, 'sign', [], au(tension=1, flickerbuzz=1, hb=1, sting=1), mood=NIGHT, snow=True, day=23, flash='red')
V("Pip didn't use the key. He used a screwdriver. And this time, he didn't stop at the sign.", INT, 'aisle', [YOU(-2, 1, (-2, -6), 'run', 'fear')], au(tension=1, run=1, hb=1), move='shake')
V("He's found the canopy breaker. Twelve hundred watts of lamps blaze over the pumps. Over all three of them.", EXT, 'pumps', PUMPZ, au(tension=1, hit=1, flickerbuzz=1, riser=1), mood=NIGHT, snow=True, move='fast', flash='white')
V("Frost slides off Marco's shoulders. His head turns. Not toward the light. Toward the shop.", EXT, {'near': 0, 'dist': 2.4, 'side': .3, 'lens': 40}, [('zombie', 0.6, -0.4, (6, 11), 'zombie', 'angry')], au(tension=1, creak=1, groan=.8, hb=1), mood=NIGHT, snow=True, move='in')
V("And the other two turn with him.", EXT, 'low', [('zombie', -5.4, -0.3, (6, 11), 'zombie', 'angry'), ('zombie', 0.6, -0.4, (6, 11), 'zombie', 'angry'), ('zombie', 4.6, -0.3, (6, 11), 'zombie', 'angry')], au(tension=1, groan=1, sting=1), mood=NIGHT, snow=True, move='up', flash='red')
V("You have one chance. The breaker is in the back room. Forty steps. The dead are twenty metres from the door.", INT, 'aisle', [YOU(-2, -1, (-2, 6), 'run', 'fear')], au(tension=1, run=1, hb=1, tick=1), move='fast')
V("Rosa runs the other way. Out the front door. Into the light. To get her grandson.", EXT, 'door', [ROSA(6.5, 7.5, (1, 1), 'run', 'fear'), PIP(2.5, 3, (0.6, -0.4), 'stand', 'fear')], au(tension=1, run=1, wind=1, scream=.3), mood=NIGHT, snow=True, move='right')
V("Marco is three steps from his son. Two. His hand comes up.", EXT, {'near': 0, 'dist': 2.6, 'side': -1.0, 'lens': 35}, [('zombie', 1.8, 1.6, (2.5, 3), 'zombie', 'angry'), PIP(2.5, 3, (1.8, 1.6), 'scared', 'fear')], au(tension=1, hb=1, groan=1, riser=1), mood=NIGHT, snow=True, move='fast')
V("You hit the breaker.", INT, 'aisle', [YOU(-2, 4.4, (-2, 6), 'point', 'det')], au(hit=1, powerdown=1, silence=1), move='none', flash='white', gap=.8)
V("Darkness. Minus twenty-five. And snow so thick you can't see your own hand.", EXT, 'wide', [], au(silence=.6, wind=1, tension=.8), mood=NIGHT, snow=1.0, move='out')
V("When the wind drops, Rosa is kneeling in the snow with Pip in her arms. And Marco is standing over them. Frozen again. One hand reaching out. Ten centimetres from his son's face.", EXT, {'near': 0, 'dist': 3.8, 'side': 1.4, 'h': .6, 'lens': 30}, [('zombie', 1.8, 1.6, (2.5, 3), 'zombie', 'calm'), ROSA(2.6, 3.1, (1.8, 1.6), 'crouch', 'sad'), PIP(2.3, 3.4, (1.8, 1.6), 'crouch', 'sad')], au(sad=1, silence=.6, wind=.6, hb=.5), mood=NIGHT, snow=True, move='in', gap=.8)

# ================= DAY 30 — RESOLUTION + CLIFFHANGER =================
CARD('DAY 30', dur=1.0)
V("Day thirty. You hear the plow before you see it. A yellow blade throwing snow ten metres high.", EXT, 'road', [], au(enginefar=1, wind=.6, warm=.6, hope=1), snow=True, day=30, move='right')
V("They stop wherever they see a light. So at noon, for the first and last time, you turn on the sign. In daylight. Where it can't warm anyone.", EXT, 'sign', [], au(warm=1, melody=1, flickerbuzz=.4), snow=True, move='up')
V("Pip asks if he can say goodbye. Rosa says yes. He doesn't say goodbye. He says: see you after work.", EXT, {'near': 0, 'dist': 3.0, 'side': 1.0, 'h': .4, 'lens': 32}, [('zombie', 1.8, 1.6, (2.5, 3), 'zombie', 'calm'), PIP(2.6, 2.9, (1.8, 1.6), 'stand', 'sad')], au(sad=1, warm=.6, silence=.5), snow=True, gap=.8)
V("As the plow pulls away, you look back at the gas station one last time.", EXT, 'aerial', [('zombie', 1.8, 1.6, (2.5, 3), 'zombie', 'calm')], au(tension=.4, wind=.6, enginefar=.6), snow=True, move='out')
V("The sign is off. The breaker is off. There's no one left inside.", EXT, 'wide', [('zombie', 1.8, 1.6, (2.5, 3), 'zombie', 'calm')], au(tension=.8, silence=.6, mystery=1), snow=True, move='in')
V("And the shop lights just came on.", EXT, 'door', [], au(tension=1, hit=1, sting=1, flickerbuzz=1, hb=1), mood=NIGHT, snow=True, move='fast', flash='white', gap=.8)
CARD('TO BE CONTINUED', 'Who turned the lights on?', dur=3.0, au=au(hit=.6, endmelody=1))
