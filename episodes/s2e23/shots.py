# S2E23 — "Zombie Outbreak: 30 Days Trapped On An Ice-Locked Ship"  (3D toon engine: tools/make3d.sh)
# Actors: (kind, x, y, rot_deg_or_(tx,ty), pose, expr[, z])   kinds: you woman kid man walt zombie
S = []
def V(text, set_, cam='wide', actors=(), au=None, voice='nar', gap=.3, mood=None, move='in', snow=False, **kw):
    d = dict(text=text, set=set_, cam=cam, actors=[list(a) for a in actors], au=au or {}, voice=voice, gap=gap, mood=mood,
             move=move, snow=snow, fx=[], cuts=None, card=None)
    d.update(kw); S.append(d)
def CARD(a, b=None, dur=1.6, au=None, **kw):
    d = dict(text=None, dur=dur, set='card', card=dict(t='title', a=a, b=b), au=au or {'hit': .8, 'drop': 1}, gap=0, fx=[], cuts=None); d.update(kw); S.append(d)
au = lambda **k: k
X, XO, M, HD = 'sh_ext', 'sh_ext_open', 'sh_mess', 'sh_hold'
NIGHT, DAWN, COLD = 'night', 'dusk', 'cold'
DK = 5.05                                           # deck height
CREWPOS = [(-4.7, 12), (-4.7, 22), (-4.7, 32), (-4.7, 42), (5.2, 10), (5.2, 20), (5.2, 32), (5.2, 42), (-2.0, 16), (2.2, 26)]
def crew(face='out', expr='calm', pose='stand', skip=()):
    out = []
    for i, (x, y) in enumerate(CREWPOS):
        if i in skip: continue
        f = (x * 6, y) if face == 'out' else face
        out.append(('zombie', x, y, f, pose, expr, DK))
    return out
JONAS = ('zombie', 0.0, 50.3, (0, 30), 'wave', 'calm', DK)
YOU = lambda x=0.0, y=20.0, r=(0, 40), p='stand', e='fear', z=DK: ('you', x, y, r, p, e, z)
CAP = lambda x=0.0, y=20.0, r=(0, 40), p='stand', e='calm', z=DK: ('walt', x, y, r, p, e, z)
# mess-room actors (z = 0)
MY = lambda x=-1.6, y=2.6, r=None, p='stand', e='fear': ('you', x, y, r or (1.5, -3.0), p, e, 0)
MC = lambda x=-0.2, y=3.2, r=None, p='stand', e='calm': ('walt', x, y, r or (1.5, -3.0), p, e, 0)

# ================= COLD OPEN — DAY 20, DAWN, MINUS 31 =================
V("Eleven dead sailors on the deck. This morning, ten.", X, {'near': 5, 'dist': 1.9, 'th': 1.8, 'h': 0.05, 'lens': 42}, crew('out', 'angry'), au(tension=1, hit=1, sting=1, hb=1, wind=.5), mood=DAWN, move='fast', flash='red', gap=.15)
V("You count them every dawn, from the boarding ladder, with a bag of frozen fish on your back. It's minus thirty-one. The dead freeze below minus ten. Warm them, and they wake.", X, 'ladder', crew('out', 'calm') + [('you', 6.65, 28.0, (0, 28), 'hold', 'fear', 3.0)], au(tension=1, wind=.7, hb=.8, creak=.4), mood=DAWN, move='in')
V("Your grandfather, Captain Oskar, is seventy-one, with a failing heart. He lives behind that one lit porthole, because if his cabin gets any colder, he dies. And if this ship gets any warmer, they wake.", X, 'hull', [('you', 6.65, 28.0, (0, 28), 'hold', 'fear', 3.0)], au(tension=.9, wind=.6, sad=.4, mystery=.7), mood=DAWN, move='left')
V("The empty place at the bow rail belonged to your Uncle Jonas. The first mate. The Captain's only son.", X, 'bow', crew('out', 'calm'), au(tension=1, hit=.7, silence=.5, wind=.5), mood=DAWN, move='in')
V("The rule is painted on the mess wall, in your grandfather's hand. Count the crew at dawn. Eleven. If it's ten, someone is inside.", M, 'wall', [], au(tension=.9, mystery=1, silence=.4), mood=NIGHT, move='in')
V("At Jonas's place, the ice has melted into two boot prints. And wet footprints lead across the deck, to the cargo hatch. Which is open. And steaming.", XO, 'hatch', crew('out', 'calm', skip=(8, 9)), au(tension=1, hb=1, sting=.8, riser=.6, wind=.5), mood=DAWN, move='fast', flash='white', gap=.3)
V("Something warmed him up.", X, {'near': 0, 'dist': 1.7, 'th': 1.95, 'h': 0.0, 'lens': 40}, [('you', 3.0, 40.0, (3.0, 50.0), 'stand', 'scared', DK)], au(tension=1, silence=.7, hb=1), mood=DAWN, gap=.8)
CARD('19 DAYS EARLIER', dur=1.3, au=au(hit=.8, drop=1))

# ================= DAY 1-4 — THE ICE =================
V("Day one. You're the summer deckhand on the Halden, a rusty cargo ship, with a crew of twelve, and your grandfather at the helm. Then the radio says the dead are walking in every port on the coast.", X, 'wide', [], au(tension=.6, wind=.6, mystery=.5, motor=.3), mood=DAWN, day=1, move='left')
V("We can't dock. But the dead can't live in the cold. So we go north, to the ice, and we wait.", M, 'wide', [MC(-0.2, 3.2), MY(-1.6, 2.6)], au(warm=.4, tension=.5, silence=.3), voice='ove', mood=NIGHT)
V("By day four, the Halden rams the pack ice at seventy-eight degrees north, and it closes behind you like a fist. The engines die. The ship is locked in, for good.", X, 'aerial', [], au(tension=.8, groan=.8, wind=.5, creak=.6), mood=NIGHT, move='out')
V("But the cold came too late. Half the crew are already sick. They stumble onto the deck, one by one, and they stop. Mid-step. Mid-reach. The ice takes them.", X, 'deck', crew('out', 'angry', 'zombie'), au(tension=1, creak=1, wind=.7, groan=.5), mood=NIGHT, move='in')
V("The last to go is Uncle Jonas. He's bitten on the stairs, and he knows it. He walks to the bow, where he has stood every watch of his life, and he raises one hand to his father. Goodbye.", X, 'bow', [JONAS] + [CAP(0.0, 44.0, (0, 50), 'stand', 'sad')], au(sad=1, wind=.6, silence=.4, steps=.4), mood=NIGHT, move='in', gap=.6)
V("Eleven, says your grandfather. We count them every dawn, mate. It's the only thing I can still do for them.", M, 'bunk', [MC(-2.2, 3.1, (3.0, 0.5), 'stand', 'sad')], au(sad=.9, silence=.5, warm=.3), voice='ove', mood=NIGHT, gap=.6)

# ================= DAY 3-6 — HOW TO BE QUIET =================
CARD('DAY 5', dur=1.0)
V("First problem: noise. A ship in ice is never quiet. Every forty minutes, the ice groans, one long moan through the hull. Learn it. Because that's the only time you're allowed to make a sound.", X, 'hull', [], au(tension=.6, groan=1, wind=.5, mystery=.4), mood=NIGHT, day=5, move='right')
V("So you chop, you cook, you drag the sled, only while the ice sings. Between the groans, you freeze, like them. One tap on the table from Grandpa means go. Two means stop.", M, 'table', [MC(0.0, 6.3, None, 'hold', 'det')], au(tension=.6, tick=.5, warm=.3), mood=NIGHT)
V("Second problem: water. Sea ice is salt. But old blue ice has had the salt squeezed out of it, over years. Chip the blue. Melt it on the cabin lamp. White ice makes you thirstier. Blue ice keeps you alive.", X, 'ice', [('you', 8.0, 34.0, (8.0, 30.0), 'hold', 'det', 0.55)], au(tension=.4, hope=.3, wind=.6), mood=NIGHT, move='left')
V("Third problem: food. And you can't cook, because a flame would warm the deck. So you cut a hole at the stern, and drop a bent fork on a string. Fish, at minus thirty-one. You shave it raw, paper thin, and it melts on your tongue. Grandpa calls it frozen sushi. He makes the same joke every day.", M, 'lamp', [MC(0.0, 5.5, (0.9, 2.2), 'hold', 'calm')], au(warm=.7, hope=.3, tick=.3), mood=NIGHT)
V("And every night, after the count, he says the same thing. Good watch, mate.", M, 'bunk', [MC(-2.2, 3.1, (3.0, 0.5), 'stand', 'calm')], au(warm=.8, hope=.4, silence=.4), voice='ove', mood=NIGHT, gap=.5)

# ================= DAY 6 — FIRST SCARE =================
CARD('DAY 6', dur=1.0)
V("Day six. You drag the sled past Dagny, the cook, and you stop. Yesterday, she faced the sea. Today, she faces the cabin. Her head has turned, a quarter turn, in the night.", X, {'near': 0, 'dist': 1.7, 'th': 1.85, 'h': 0.0, 'lens': 42}, [('zombie', -4.7, 22.0, (-4.7, 10.0), 'stand', 'angry', DK), ('you', -3.4, 18.0, (-4.7, 22.0), 'stand', 'fear', DK)], au(tension=1, hit=.8, hb=1, sting=1, creak=.7), mood=NIGHT, move='fast', flash='white', gap=.3)
V("Frost doesn't turn heads. Warmth does. And somewhere on this ship, something is warm.", X, 'deck', crew('out', 'calm'), au(tension=.9, silence=.6, mystery=1, wind=.4), mood=NIGHT, move='in', gap=.6)
V("Your grandfather says it's the ice, shifting the deck. Your grandfather has never lied well.", M, 'table', [MC(0.0, 6.3, None, 'stand', 'sad')], au(tension=.6, silence=.5, sad=.3), mood=NIGHT, gap=.5)

# ================= DAY 10 — MIDPOINT: THE FLASK =================
CARD('DAY 10', dur=1.0)
V("Day ten. Three a.m. The ice groans, and you wake. The lamp is lit. The bunk is empty. Your grandfather, who can barely walk, is gone.", M, 'bunk', [], au(tension=1, groan=.6, hb=.9, silence=.4, creak=.5), mood=NIGHT, day=10, move='in')
V("You follow the tap of his stick across the deck. And you find him at the bow, under the stars, with a steel flask in both hands. He's pressing it against Jonas's frozen palm.", X, 'bow', [JONAS, CAP(0.0, 47.8, (0, 50.3), 'hold', 'sad')], au(tension=1, hb=1, steps=.5, silence=.5, mystery=.8), mood=NIGHT, move='in')
V("Good morning, son.", X, {'near': 0, 'dist': 1.6, 'side': 0.9, 'th': 1.75, 'h': 0.0, 'lens': 40}, [CAP(0.0, 45.6, (0, 50.3), 'hold', 'sad')], au(sad=1, silence=.7, hb=.7), voice='ove', mood=NIGHT, gap=.7)
V("Every night for nine nights. A flask of warm water, from a hotplate he hid in the cargo hold, where the heat can't leak out. One minute on the hand. That's why Dagny turned her head. And the frost on Jonas's wrist has backed away by a finger's width.", XO, 'hatch', crew('out', 'calm'), au(tension=.8, mystery=1, hb=.8, wind=.4), mood=NIGHT, move='left')
V("And then Jonas's finger moves.", X, {'near': 0, 'dist': 1.8, 'th': 1.95, 'h': 0.0, 'lens': 44}, [('zombie', 0.0, 50.3, (0, 30), 'wave', 'angry', DK)], au(tension=1, hit=1, sting=1, hb=1, snap=.6), mood=NIGHT, move='fast', flash='red', gap=.3)
V("You make him promise. One minute. Only the hand. Never the face. And you make a rule of your own: you count the crew at dawn, and at dusk. Because now you're not only counting the dead. You're counting what he's doing to them.", M, 'table', [MC(0.4, 6.3, None, 'stand', 'sad'), MY(-1.6, 5.4, None, 'stand', 'det')], au(tension=.7, sad=.5, silence=.4), mood=NIGHT)

# ================= DAY 14-17 — HE WAKES =================
CARD('DAY 14', dur=1.0)
V("Day fourteen. The frost on Jonas has crept back to his elbow. His eyes have changed. They're not glass anymore. They're wet. And when the Captain lifts the flask, they follow it.", X, {'near': 0, 'dist': 1.9, 'th': 1.95, 'h': 0.0, 'lens': 42}, [('zombie', 0.0, 50.3, (0, 30), 'wave', 'angry', DK)], au(tension=1, hb=1, silence=.5, creak=.5, sting=.7), mood=NIGHT, day=14, move='in')
V("You tell your grandfather it's time to stop. He tells you about the night Jonas was born, in a storm, on this very deck. Small, loud, furious. The sea gave me one son, he says. I won't let the ice keep him.", M, 'lamp', [MC(0.0, 5.5, (0.9, 2.2), 'hold', 'sad')], au(sad=1, warm=.5, silence=.4), voice='ove', mood=NIGHT)
V("That night, you hide the flask. And you lie awake and listen to him whisper to a son who can't answer. In the morning, you put it back in his hands.", M, 'bunk', [MC(-2.2, 3.1, (3.0, 0.5), 'stand', 'sad')], au(sad=.9, silence=.6, warm=.3), mood=NIGHT, move='out')
CARD('DAY 17', dur=1.0)
V("Day seventeen. The ice groans at the wrong time. Twice. Then you hear boots on the deck above your bunk. One. Two. A pause.", M, 'top', [MC(-1.4, 4.9, (0, 3.5), 'stand', 'fear')], au(tension=1, creak=1, steps=.9, hb=1, silence=.4, sting=.5), mood=COLD, day=17, move='in')
V("Then three taps, on the ceiling, right over your head. The way a captain knocks, when he wants to be let in.", M, 'low', [MC(0.0, 4.4, None, 'scared', 'fear')], au(tension=1, knock3=1, hb=1, silence=.7, sting=.8), mood=COLD, flash='red', gap=.6)
V("It's the ice, your grandfather whispers. And his hands shake, so badly, the lamp rattles.", M, 'lamp', [MC(0.0, 5.5, (0.9, 2.2), 'hold', 'fear')], au(tension=.9, sad=.4, silence=.5, hb=.8), mood=NIGHT, gap=.6)

# ================= DAY 19 =================
CARD('DAY 19', dur=1.0)
V("Day nineteen. At the evening count, it's eleven. Then your grandfather's heart gives out on the stairs, and you drag him to his bunk, and you find his pills. He sleeps. And in all that, nobody goes down to switch off the hotplate, or to close the hatch.", M, 'bunk', [MC(-2.2, 3.5, (3.0, 0.5), 'scared', 'sad'), MY(-1.0, 2.4, (3.0, 0.5), 'crouch', 'fear')], au(tension=.9, sad=.7, hb=1, riser=.4), mood=COLD, day=19, move='in')
V("Which brings you back to the ladder. Day twenty. Dawn. And ten.", X, 'ladder', crew('out', 'calm') + [('you', 6.65, 28.0, (0, 28), 'hold', 'fear', 3.0)], au(tension=1, wind=.7, hb=.9, silence=.4), mood=DAWN, move='in', gap=.5)

# ================= DAY 20 — THEY'RE INSIDE =================
V("You follow the wet boots across the deck. Warm air pours out of the hatch, like breath. The sailors nearest it have water running down their faces. The frost on their eyelashes is dripping.", XO, 'deck', crew('out', 'calm') + [YOU(0.0, 22.0, (0, 30), 'walk', 'fear')], au(tension=1, hb=1, drip=.8, wind=.4, creak=.5), mood=DAWN, move='in')
V("And the one beside the hatch lowers her head, an inch, toward the warm air.", XO, {'near': 0, 'dist': 1.4, 'th': 1.85, 'h': 0.0, 'lens': 44}, [('zombie', 2.2, 26.0, (0, 30), 'stand', 'angry', DK)], au(tension=1, hit=1, sting=1, hb=1, creak=.8), mood=DAWN, move='fast', flash='red', gap=.3)
V("You climb down the ladder, into the hold. Minus eight. Orange light. And at the far end, the hotplate, glowing. And crouched in front of it, hands out, with his back to you, is Jonas.", HD, 'corner', [('zombie', 3.4, 19.6, (4.0, 19.5), 'crouch', 'calm', 0.0), YOU(-0.2, 9.0, (3.4, 19.6), 'stand', 'scared', 0.0)], au(tension=1, hb=1, motor=.3, silence=.5, creak=.6, mystery=.7), mood=NIGHT, move='in')
V("Cold.", HD, {'near': 0, 'dist': 1.9, 'th': 1.95, 'h': 0.0, 'lens': 40}, [('zombie', 3.4, 19.6, (4.0, 12.0), 'zombie', 'sad', 0.0)], au(tension=1, silence=.8, hb=1), voice='arne', mood=NIGHT, gap=.8)
V("He turns. His eyes are clear, and wet, and almost human. And behind them, something is waking up, and it is hungry for heat.", HD, {'near': 0, 'dist': 1.8, 'th': 1.95, 'h': 0.0, 'lens': 42}, [('zombie', 3.4, 19.6, (0.0, 9.0), 'stand', 'angry', 0.0)], au(tension=1, hit=.9, sting=1, hb=1, groan=.6), mood=NIGHT, move='fast', flash='red', gap=.3)
V("He isn't looking at you. He's looking up. At the hatch. At the warm air. At the cabin, where the lamp burns. He doesn't want you. He wants the warmest thing on the ship. His father.", HD, 'wide', [('zombie', 0.4, 9.6, (0, 12), 'stand', 'angry', 0.0)], au(tension=1, hb=1, silence=.4, riser=.7, mystery=.6), mood=NIGHT, move='in')
V("Above you, boots scrape. Three sailors are turning toward the hatch. You have thirty seconds before the whole deck wakes.", HD, 'down', [YOU(0.0, 7.4, (0, 12), 'point', 'scream', 0.0)], au(tension=1, steps=.9, creak=1, hb=1, riser=.8), mood=NIGHT, move='fast')
V("You grab the flask, and you throw the water on the hotplate. A hiss. Steam. And the hold goes black. In the dark, Jonas screams. The sound goes through the whole ship.", HD, 'corner', [YOU(1.6, 17.0, (4.0, 19.5), 'point', 'scream', 0.0), ('zombie', 3.4, 19.6, (1.6, 17.0), 'zombie', 'scream', 0.0)], au(tension=1, hit=1, scream=.6, thud=.7, hb=1, powerdown=.7), mood=COLD, move='shake', flash='red', gap=.3)
V("Then silence. And a voice from the top of the ladder. Not yours.", HD, 'up', [], au(tension=1, silence=.9, hb=1, sting=.5), mood=NIGHT, gap=.9)
V("Mister Halden. To your station.", HD, 'up', [CAP(0.0, 10.6, (0, 6.0), 'point', 'angry', 9.2)], au(tension=1, hit=.8, silence=.5, hb=.8), voice='ove', mood=NIGHT, move='in', gap=.8)
V("Your grandfather has dragged himself, bent double, to the hatch, with his lamp. He's using the old voice. The captain's voice. And Jonas goes still. A first mate always obeys.", XO, 'hatch', crew('out', 'calm', skip=(8, 9)) + [CAP(1.0, 26.0, (0, 30), 'point', 'sad')], au(tension=.8, sad=.8, silence=.5, steps=.5, hb=.8), mood=DAWN, move='in')
V("Jonas climbs the ladder, and walks to the bow, with his father limping beside him. At the rail, he stops, in the minus thirty-one. He turns to the Captain. And he lifts his hand, to wave goodbye. Again.", X, 'bow', [('zombie', 0.0, 50.3, (0, 40), 'wave', 'sad', DK), CAP(0.0, 46.0, (0, 50), 'stand', 'sad')] + crew('out', 'calm')[:0], au(sad=1, wind=.8, silence=.5, steps=.5), mood=DAWN, move='in', gap=.7)
V("The frost comes over him slowly, like a closing hand. Your grandfather doesn't look away. Eleven, he says. And it's the last time he ever warms the flask.", X, {'near': 0, 'dist': 2.3, 'th': 1.9, 'h': 0.0, 'lens': 38}, [('zombie', 0.0, 50.3, (0, 40), 'wave', 'sad', DK), CAP(0.0, 47.0, (0, 50), 'stand', 'sad')], au(sad=1, silence=.7, wind=.6, warm=.2), voice='nar', mood=DAWN, move='out', gap=.8)

# ================= DAY 30 — THE RESCUE AND THE TWELFTH CUP =================
CARD('DAY 30', dur=1.0)
V("Ten days pass like a held breath. Your grandfather counts every dawn. Eleven. Eleven. Eleven. And every morning, he sits with Jonas, without the flask, and tells him the weather.", X, 'rail', crew('out', 'calm') + [JONAS], au(sad=.7, hope=.4, wind=.7), mood=DAWN, day=30, move='left')
V("Day thirty. A horn, from the north. A red icebreaker, grinding through the pack, with a helicopter ahead of it, throwing a white circle of light. The whole hull of the Halden hums like a plucked string.", X, 'aerial', [], au(hope=1, enginefar=.8, wind=.5, riser=.5), mood=DAWN, move='out')
V("You help your grandfather down the ladder, into a stranger's arms. He stops, at the last rung, and he looks back. Wait, mate. I forgot the count.", X, 'ladder', [('walt', 6.5, 28.0, (0, 28), 'hold', 'calm', 3.0), YOU(0.0, 20.0, (0, 40), 'stand', 'calm', DK)] + crew('out', 'calm', skip=(5,)), au(hope=.6, steps=.4, wind=.6, sad=.3), voice='ove', mood=DAWN, move='in')
V("So you go back to the mess, one last time. The long table is set. Twelve plates. Twelve cups. Eleven of them white with frost.", M, 'table', [], au(tension=.8, silence=.6, mystery=.8, hb=.7), mood=COLD, move='in')
V("The twelfth cup is steaming.", M, 'lamp', [], au(tension=1, hit=1, sting=1, hb=1, silence=.5), mood=NIGHT, move='fast', flash='red', gap=.5)
V("Twelve signed on, in port, says your grandfather. Eleven on deck. In thirty days, I never counted the twelfth. Because nobody ever saw him freeze. And the stove has been cold since day four.", M, 'wide', [MC(-0.2, 3.2, None, 'stand', 'fear'), MY(-1.6, 2.6, None, 'stand', 'fear')], au(tension=1, mystery=1, silence=.5, hb=.9), voice='ove', mood=NIGHT, move='in')
V("And from under the floor, from the cargo hold, someone knocks. Three times. Soft. The way you knock when you expect an answer.", HD, 'ladder', [], au(tension=1, knock3=1, hb=1, silence=.7, sting=1, mystery=1), mood=COLD, move='fast', flash='red', gap=.9)
CARD('TO BE CONTINUED', 'Who is the twelfth sailor?', dur=3.0, au=au(hit=.6, endmelody=1))
