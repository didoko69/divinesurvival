# S2E31 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Library"  (3D toon engine: tools/make3d.sh)
# Actors: (kind, x, y, rot_deg_or_(tx,ty), pose, expr[, z])   kinds: you woman kid man walt zombie
import random
S = []
def V(text, set_, cam='wide', actors=(), au=None, voice='nar', gap=.3, mood=None, move='in', snow=False, **kw):
    d = dict(text=text, set=set_, cam=cam, actors=[list(a) for a in actors], au=au or {}, voice=voice, gap=gap, mood=mood,
             move=move, snow=snow, fx=[], cuts=None, card=None)
    d.update(kw); S.append(d)
def CARD(a, b=None, dur=1.6, au=None, **kw):
    d = dict(text=None, dur=dur, set='card', card=dict(t='title', a=a, b=b), au=au or {'hit': .8, 'drop': 1}, gap=0, fx=[], cuts=None); d.update(kw); S.append(d)
au = lambda **k: k
H, BO, X, XD, XL = 'lib_hall', 'lib_boiler', 'lib_ext', 'lib_ext_dusk', 'lib_ext_lamp'
NIGHT, LAMP, WARM, LIT = 'night', 'lamp', 'warm', 'lit'
TBL = [(tx, ty) for ty in (7, 11, 15, 19, 23) for tx in (-7.3, -3.3, 3.3, 7.3)]
SEATS = []
for (tx, ty) in TBL:
    SEATS.append((tx - 0.7, ty - 1.0, ty - 0.3, 1)); SEATS.append((tx + 0.7, ty + 1.0, ty + 0.3, -1))
random.seed(5)
SKIP = {7, 22}
SEATS = [s for i, s in enumerate(SEATS) if i not in SKIP]          # 38 dead readers
def dead(face='book', expr='calm', pose='hold', kind='zombie'):
    out = []
    for (x, y, by, d) in SEATS:
        f = (x, by) if face == 'book' else face
        out.append((kind, x, y, f, pose, expr, -0.45))
    return out
def live():
    out = []
    for i, (x, y, by, d) in enumerate(SEATS):
        out.append((('man', 'woman', 'kid')[i % 3] if i % 7 else 'woman', x, y, (x, by), 'hold', 'calm', -0.45))
    return out
MUM_D = ('zombie', 5.2, 1.9, (5.2, 10), 'hold', 'calm', 0.0)
MUM_L = lambda x=5.2, y=1.9, r=(5.2, 10), p='stand', e='calm': ('woman', x, y, r, p, e)
YOU = lambda x=-9.0, y=7.0, r=(-9.0, 14), p='crouch', e='fear', z=0: ('you', x, y, r, p, e, z)
THEO = lambda x=-8.9, y=6.2, r=(-9.0, 14), p='crouch', e='fear', z=0: ('kid', x, y, r, p, e, z)

# ================= COLD OPEN — DAY 16, 2 A.M. =================
FACE = ('zombie', 0.0, 9.0, (0.0, 0.0), 'zombie', 'angry', 0.0)
V("One page just turned. And thirty-eight dead readers opened their eyes.", H, {'near': 38, 'dist': 1.2, 'th': 1.85, 'h': 0.0, 'lens': 46}, dead() + [FACE], au(tension=1, hit=1, sting=1, hb=1, paper=1), mood=WARM, move='fast', flash='red', day=16, gap=.2)
V("Thirty-eight dead people, sitting at the reading tables, in the dark. Every book open. Every page still.", H, 'wide', dead(), au(tension=1, wind=.5, hb=.8, silence=.4), mood=NIGHT, gap=.2)
V("The dead freeze below minus ten. Warm them, and they wake. This hall is minus twelve. And a page only turns when warm air moves.", H, 'lampc', dead(), au(tension=1, motor=.6, hb=.8, riser=.7, mystery=.8), mood=LAMP, move='fast')
V("You're crouched in the stacks with your little brother, Theo. He's eight. And for three days, he has been swallowing a cough.", H, 'stacks', dead() + [YOU(), THEO()], au(tension=1, hb=1, silence=.5, wind=.4), mood=NIGHT)
V("At the front desk stands a frozen woman, holding a date stamp. Mum. The head librarian. And taped to the desk, in her handwriting, is the only rule she left.", H, 'mum', [MUM_D], au(tension=.9, sad=.5, mystery=.8, creak=.5), mood=NIGHT)
V("Silence. Never turn a page after dark.", H, 'desk', [MUM_D], au(tension=1, hit=.7, silence=.6), voice='mum', mood=NIGHT, move='in', gap=.8)
V("Thirty-eight heads lift from thirty-eight books.", H, 'down', dead((-9.0, 7.0), 'angry') + [YOU(), THEO()], au(tension=1, creak=1, groan=.6, hb=1, sting=1), mood=WARM, move='fast', flash='red', gap=.3)
V("And Theo coughs.", H, ((-6.6, 2.8, 1.75), (-9.1, 5.0, 1.5), 40), [YOU(-9.0, 3.0, (-9.0, 5.0), 'crouch', 'fear'), THEO(-9.1, 5.0, (-5.5, 3.0), 'scared', 'scream')], au(tension=1, hit=.9, silence=.6, hb=1), mood=WARM, move='fast', flash='red', gap=.8)
CARD('15 DAYS EARLIER', dur=1.3, au=au(hit=.8, drop=1))

# ================= DAY 1 =================
V("Day one. You're the Saturday shelver at Alder Street Library. Your mother is the head librarian, and she runs it like a ship. Theo is allowed to be loud in the picture-book corner. Nowhere else.", H, 'wide', live(), au(warm=.7, hope=.3, motor=.3), mood=LIT, day=1, move='left')
V("Quiet voices, my loves. A library is a promise.", H, 'mum', [MUM_L()], au(warm=.8, hope=.3), voice='mum', mood=LIT)
V("Four p.m. A man with a cough sits down at table nine. He opens a book, and he doesn't turn one page. By six, the blizzard has closed every road.", H, 'table', live(), au(tension=.6, wind=.6, mystery=.5), mood=LIT, move='right')
V("He doesn't scream. He doesn't growl. He just turns to the woman beside him. And in a library, everyone is already whispering. By the time anyone notices, nine readers are turning.", H, 'top', live()[:20] + [('zombie', 3.3 - 0.7, 10.0, (3.3 - 0.7, 10.7), 'hold', 'angry', -0.45), ('woman', 3.3 + 0.7, 12.0, (3.3 + 0.7, 11.3), 'scared', 'scream', -0.45)], au(tension=1, whisper=.8, hb=1, sting=.7, paper=.5), mood=LIT, move='fast', flash='red')
V("Mum knows this building. She runs to the basement, and she shuts the boiler off at the main valve.", BO, 'boiler', [MUM_L(2.0, 8.0, (2.6, 8.9), 'point', 'det')], au(tension=1, clang=.8, steps=.6, hb=.8, powerdown=.6), mood=NIGHT)
V("Then she cranks open every roof window. Minus twenty pours in. And within three hours, the hall is minus twelve. And thirty-eight people stop, mid-sentence, mid-page.", H, 'top', dead('book', 'angry'), au(tension=1, wind=1, creak=1, silence=.5, groan=.5), mood=NIGHT, snow=True, move='left')
V("Mum is bitten, on her left hand. She doesn't scream. She just holds her date stamp, and looks at you.", H, 'mum', [MUM_L(5.2, 1.9, (5.2, 8), 'hold', 'sad')], au(sad=1, tension=.7, silence=.5), mood=NIGHT)
V("Take Theo to the stacks. Not a sound. And whatever happens, don't turn a page after dark. Promise me.", H, 'mum', [MUM_L(5.2, 1.9, (4.0, 2.4), 'hold', 'sad'), YOU(3.8, 2.6, (5.2, 1.9), 'stand', 'sad'), THEO(4.4, 3.6, (5.2, 1.9), 'stand', 'sad')], au(sad=1, silence=.6, warm=.4), voice='mum', mood=NIGHT, gap=.7)
V("You promise. And Mum stamps one last book, and sits very still. The frost comes over her like a blanket.", H, 'mum', [MUM_D], au(sad=1, creak=.6, wind=.4, silence=.5), mood=NIGHT, gap=.6)
V("Is Mum sleeping?", H, 'desk', [MUM_D, THEO(4.0, 5.0, (5.2, 1.9), 'stand', 'sad')], au(sad=1, silence=.6), voice='oscar', mood=NIGHT, gap=.5)
V("You tell him yes. It's the biggest lie of your life.", H, 'desk', [MUM_D, THEO(4.0, 5.0, (5.2, 1.9), 'stand', 'sad'), YOU(3.0, 5.2, (5.2, 1.9), 'stand', 'sad')], au(sad=1, silence=.7), mood=NIGHT, gap=.8)

# ================= DAY 2-3 =================
CARD('DAY 2', dur=1.0)
V("Here's what nobody tells you about hiding in a library. Everything in it is loud. Paper. Chair legs. A spine cracking. So you and Theo invent a new language. Index cards.", H, 'stacks', dead() + [YOU(-9.0, 7.0, (-9.0, 6.2), 'hold', 'det'), THEO(-9.0, 6.2, (-9.0, 7.0), 'hold', 'calm')], au(tension=.6, paper=.5, mystery=.4), mood=NIGHT, day=2, move='right')
V("Every word, you write on a catalog card, and slide across the floor. Eat. Sleep. Stay close. Theo answers in drawings.", H, 'aisle', [YOU(-1.0, 4.0, (-1.0, 5.0), 'crouch', 'calm'), THEO(-1.0, 5.2, (-1.0, 4.0), 'crouch', 'calm')], au(warm=.6, hope=.3, paper=.7), mood=NIGHT)
V("Water is the same game. A jar of snow, zipped inside your jacket, against your ribs. Your body gives off eighty watts. A quarter of that melts one cup an hour. And not one drop of it goes near the dead.", H, 'stacks', [YOU(-9.0, 7.0, (-9.0, 14), 'hold', 'det')], au(tension=.5, drip=.7, hope=.3), mood=NIGHT)
V("Food is one box of cheese crackers from the staff room. A cracker a day, each. You don't talk about it.", H, 'low', [THEO(-0.6, 8.0, (0, 1), 'hold', 'sad'), YOU(0.8, 8.2, (0, 1), 'hold', 'sad')], au(sad=.6, warm=.3, silence=.4), mood=NIGHT)
CARD('DAY 3', dur=1.0)
V("Day three. Theo finds a picture book, and he can't help it. He's eight. He turns one page.", H, 'lampc', [THEO(-9.0, 14.0, (-8.0, 14.0), 'hold', 'calm')], au(tension=.8, paper=1, silence=.5, hb=.8), mood=NIGHT, day=3)
V("A soft sound. Paper on paper. And thirty-eight heads swing toward the corner. Not a hand moves. Not a chair. Just heads.", H, 'down', dead((-9.0, 14.0), 'angry') + [THEO(-9.0, 14.0, (-8.0, 14.0), 'scared', 'fear')], au(tension=1, creak=1, groan=.6, hb=1, sting=1), mood=NIGHT, move='fast', flash='red')
V("You pull Theo down, cover his mouth, and count to ninety. Slowly, the heads turn back to their books. Mum was right. Quiet isn't manners. Quiet is how you live here.", H, 'stacks', [YOU(-9.0, 7.0, (-9.0, 6.2), 'crouch', 'fear'), THEO(-9.0, 6.2, (-9.0, 7.0), 'crouch', 'fear')], au(tension=.8, hb=.9, silence=.6, sad=.3), mood=NIGHT)
V("That night, Theo reads to Mum anyway. With a finger on each picture, and no turning. One page is a whole story, he whispers, if you look long enough.", H, 'desk', [MUM_D, THEO(4.2, 4.4, (5.2, 1.9), 'hold', 'sad')], au(sad=1, warm=.6, hope=.4, silence=.4), mood=NIGHT, gap=.7)

# ================= DAY 5 — SOMETHING TALKS TO THEO =================
CARD('DAY 5', dur=1.0)
V("Day five. Midnight. You wake to the sound you fear most. Paper, turning. Slowly. And Theo's sleeping bag is empty.", H, 'stacks', dead() + [YOU(-9.0, 7.0, (-9.0, 6.2), 'crouch', 'fear')], au(tension=1, paper=1, hb=1, silence=.4, sting=.6), mood=NIGHT, day=5, move='in')
V("You find him at Mum's desk, on tiptoe, one finger on a picture book. He isn't turning pages. He's whispering. And Mum's frozen lips are moving too.", H, 'desk', [MUM_D, THEO(4.4, 4.0, (5.2, 1.9), 'hold', 'calm'), YOU(2.6, 6.4, (4.4, 4.0), 'point', 'fear')], au(tension=1, creak=.7, hb=1, whisper=.8, sting=.9), mood=NIGHT, flash='white', gap=.4)
V("She talks to me every night, he says. She says don't tell. She says page sixteen is hers.", H, {'near': 1, 'dist': 1.4, 'th': 1.55, 'h': 0.0, 'lens': 40}, [MUM_D, THEO(4.4, 4.6, (4.4, 12.0), 'hold', 'calm')], au(tension=1, silence=.6, mystery=1, hb=1), voice='oscar', mood=NIGHT, gap=.9)

# ================= DAY 9 — DUE 16 =================
CARD('DAY 9', dur=1.0)
V("Every morning you count the readers. Frost on every eyelash. Thirty-eight. And on day nine, you notice the book in front of the man at table nine.", H, 'table', dead(), au(tension=.7, tick=.6, mystery=.6), mood=NIGHT, day=9, move='left')
V("A stamp, in red ink. Your mother's handwriting. Due, sixteen. You check the next book. The same stamp. And the next. All thirty-eight.", H, 'lampc', dead(), au(tension=1, hit=.8, hb=1, silence=.5, sting=.8), mood=LAMP, move='in', flash='white', gap=.5)
V("Mum didn't just freeze. She walked this hall, table by table, while the cold came in. And she stamped every book. Because she knew something was coming on day sixteen.", H, 'top', dead(), au(tension=.9, mystery=1, hb=.8, creak=.5), mood=NIGHT)
V("On her desk calendar, day sixteen is circled in red. Two a.m. And under it, three words. Boiler test cycle.", H, 'desk', [MUM_D], au(tension=1, mystery=1, hit=.6, silence=.5), mood=NIGHT, gap=.5)
V("The council wired this old boiler to test itself, every sixteen days, at two in the morning. It heats the pipes under every reading table. Mum shut the boiler off for the winter. But she couldn't shut off the council.", BO, 'boiler', [], au(tension=.9, mystery=.8, motor=.4, clang=.4), mood=NIGHT)
V("So the goal changes. You're not waiting for rescue anymore. You have seven days to stop a boiler, in a building full of the dead, without making a sound.", H, 'far', dead() + [YOU(0.0, 3.0, (0, 20), 'stand', 'det')], au(tension=1, hb=.9, riser=.6, wind=.4), mood=NIGHT, move='out')

# ================= DAY 12 — THE KEY =================
CARD('DAY 12', dur=1.0)
V("The boiler room key hangs on a lanyard, around Mum's neck. Taking it means touching her. And warm hands wake the dead. So you rub your hands in the snow, until you can't feel them.", H, 'mum', [MUM_D, YOU(3.2, 3.0, (5.2, 1.9), 'hold', 'det')], au(tension=.8, wind=.5, sad=.4), mood=NIGHT, day=12)
V("You lift the lanyard over her beanie, one centimetre at a time. Her eyes are open. Her lashes are white. And Theo whispers the first thing he's said all week.", H, 'mum', [MUM_D, {'x': 0}] if False else [MUM_D, YOU(4.2, 2.7, (5.2, 1.9), 'point', 'fear'), THEO(3.6, 4.2, (5.2, 1.9), 'stand', 'sad')], au(tension=1, hb=1, silence=.6, creak=.4), mood=NIGHT, move='in')
V("Say sorry to Mum.", H, 'desk', [MUM_D, THEO(4.0, 4.4, (5.2, 1.9), 'stand', 'sad')], au(sad=1, silence=.7), voice='oscar', mood=NIGHT, gap=.7)
V("You whisper it. And her hand, with the stamp in it, doesn't move.", H, 'mum', [MUM_D, YOU(4.2, 2.7, (5.2, 1.9), 'stand', 'sad')], au(sad=1, warm=.3, silence=.6), mood=NIGHT, gap=.6)

# ================= DAY 14 — THE BOILER ROOM =================
CARD('DAY 14', dur=1.0)
V("Day fourteen. You find the boiler room. A concrete box under the stairs, at minus nine, with a red tank, and one small white box on the wall. The sensor.", BO, 'wide', [YOU(-0.5, 3.0, (0, 6), 'walk', 'det')], au(tension=.7, steps=.6, wind=.3, mystery=.5), mood=NIGHT, day=14, move='left')
V("A frost-protection thermostat. It fires the boiler whenever the sensor reads below five degrees. And this room is minus nine. So to stop the heat, you have to make heat.", BO, 'thermo', [YOU(-3.9, 3.0, (-4.8, 3.0), 'hold', 'det')], au(tension=.8, mystery=.8, tick=.5), mood=NIGHT)
V("A candle stub. A steel cup. A flask of water, kept warm in your jacket. You have a plan, and nobody to test it on.", BO, 'table', [YOU(-2.3, 6.0, (-3.0, 7.4), 'hold', 'det')], au(hope=.4, tension=.6, drip=.5), mood=NIGHT)
CARD('DAY 15', dur=1.0)
V("Day fifteen. Theo's cough gets worse. It has a sound now, wet and low. You press his scarf to his mouth, and hum against his back, so the cough has nowhere to go.", H, 'stacks', [YOU(-9.0, 7.0, (-9.0, 6.2), 'crouch', 'fear'), THEO(-9.0, 6.2, (-9.0, 7.0), 'crouch', 'sad')], au(sad=.8, tension=.7, hb=.8, silence=.4), mood=NIGHT, day=15)

# ================= DAY 16 — CLIMAX =================
CARD('DAY 16   1:58 A.M.', dur=1.3, au=au(hit=.8, drop=1, click=1))
V("You wake to a clunk, far below. Then a hum, climbing through the floor. Two a.m. You slept through your own alarm.", H, 'low', dead(), au(tension=1, motor=1, hb=1, clunks=.8, riser=.6), mood=WARM, move='in')
V("Then a sound like a flock of birds taking off. Thirty-eight books riffle open, all at once. Nobody touched them. The warm air is turning every page.", H, 'wide', dead(), au(tension=1, paper=1, hb=1, motor=.7, sting=.6), mood=WARM, move='left')
V("The floor is minus twelve. The pipes are sixty. You have nine minutes, before the first hands thaw.", H, 'table', dead(), au(tension=1, tick=1, hb=1, riser=.8), mood=WARM, move='in')
V("You can't outrun them. But you can out-noise them. You grab the heaviest book on the shelf, an atlas, and you hurl it at the far window.", H, 'far', dead((-9.0, 7.0), 'angry') + [YOU(-9.0, 7.0, (0, 30), 'point', 'scream'), THEO(-8.9, 6.2, (-9.0, 7.0), 'crouch', 'fear')], au(tension=1, hb=1, thud=1, glass=.5), mood=WARM, move='fast')
V("It hits the floor like a gunshot. Thirty-eight heads whip toward the window. And you run. Along the shelves, with Theo on your back. Past table nineteen. Past table twelve. Past Mum.", H, 'right', dead((0, 30), 'angry') + [YOU(9.0, 16.0, (9.0, 2.0), 'run', 'fear'), THEO(9.0, 16.7, (9.0, 2.0), 'scared', 'fear', 0.6)], au(tension=1, run=1, hb=1, steps=.8), mood=WARM, move='fast')
V("The staff door sticks. The key shakes in your hand. And behind you, ice cracks. A hand has come loose, at table nine.", H, 'mum', [MUM_D, YOU(6.4, 0.9, (6.8, 0.0), 'point', 'scream'), THEO(5.9, 1.2, (6.8, 0.0), 'scared', 'fear')], au(tension=1, snap=1, hb=1, groan=.6, metalgrab=.4), mood=WARM, move='shake', flash='red')
V("You pull the door shut behind you. And you take the stairs three at a time. Seven minutes left.", BO, 'stairs', [YOU(3.6, 0.55, (3.6, 6.0), 'run', 'fear', 1.12), THEO(3.6, -0.35, (3.6, 6.0), 'scared', 'fear', 0.56)], au(tension=1, run=.9, hb=1, steps=1), mood=WARM, move='fast')
V("The boiler room is roaring. Orange light, and the smell of hot metal. The cycle runs until the sensor reads five degrees.", BO, 'boiler2', [YOU(-1.2, 3.6, (0, 6.4), 'stand', 'fear')], au(tension=1, motor=1, hb=.8, riser=.5), mood=WARM)
V("The sensor reads minus three. You light the candle. You press the steel cup of warm water against it, and the number starts to climb. Minus one. One. Two.", BO, 'thermo', [YOU(-3.9, 3.0, (-4.8, 3.0), 'hold', 'det')], au(tension=1, tick=1, hb=1, hit=.5), mood=WARM, move='in')
V("Upstairs, the floor creaks. A chair scrapes. Someone is standing up.", H, 'far', dead() + [('zombie', 3.3 + 0.7, 11.0, (0, 0), 'zombie', 'angry', 0.0)], au(tension=1, creak=1, hb=1, groan=.8, sting=.8), mood=WARM, move='in', gap=.5)
V("Three. Four. Your hand is shaking, and the cup is cooling. So you pour in the last of your warm water, and you hold it there with both hands.", BO, 'thermo', [YOU(-3.9, 3.0, (-4.8, 3.0), 'hold', 'scream')], au(tension=1, tick=1, hb=1, drip=.5, riser=.7), mood=WARM, move='shake')
V("Five. And with a clunk, like a heavy door closing, the whole building goes quiet.", BO, 'thermo', [YOU(-3.9, 3.0, (-4.8, 3.0), 'stand', 'calm')], au(hit=1, powerdown=1, silence=.7, sad=.2), mood=NIGHT, gap=.9)
V("Upstairs, thirty-eight pages fall back, one table at a time. Frost creeps over the heads that had lifted. And the man who stood up at table nine sits down again, and goes still.", H, 'down', dead(), au(tension=.7, paper=.8, creak=.5, silence=.5, sad=.3, wind=.4), mood=NIGHT, move='out', gap=.6)
V("When you carry Theo back up, Mum is looking at him. Her eyes are open. And the frost on her lashes is melting, even though the boiler is dead.", H, {'near': 0, 'dist': 1.5, 'th': 1.9, 'h': 0.0, 'lens': 44}, [('zombie', 5.2, 1.9, (4.0, 8.0), 'hold', 'angry', 0.0)], au(tension=1, hit=1, hb=1, sting=1, creak=.7), mood=NIGHT, flash='white', gap=.5)
V("Page seventeen, my love.", H, 'mum', [MUM_D, THEO(4.4, 4.0, (5.2, 1.9), 'stand', 'calm'), YOU(3.4, 4.6, (5.2, 1.9), 'point', 'scream')], au(tension=1, silence=.7, hb=1, whisper=.6), voice='mum', mood=NIGHT, gap=.7)
V("You drag Theo away. And he doesn't fight. He just keeps looking back at her, and smiling.", H, 'door', [YOU(0.0, 6.0, (0, 0), 'walk', 'fear'), THEO(0.0, 6.8, (5.2, 1.9), 'scared', 'calm', 0.6)], au(tension=.9, steps=.6, sad=.3, mystery=.8), mood=NIGHT, move='in')

# ================= DAY 17-30 =================
CARD('DAY 29', dur=1.0)
V("The last two weeks are the quietest of your life. You read every book in the picture corner, without turning a page. Theo's cough dries up. And he draws Mum a hundred pictures, and leaves them on her desk.", H, 'desk', [MUM_D, THEO(4.4, 4.0, (5.2, 1.9), 'hold', 'calm')], au(warm=.7, hope=.6, wind=.3), mood=NIGHT, day=29, move='out')
V("Day thirty. At dawn, there's a knock on the glass. Three taps, soft. A man in a green coat holds a card up to the door. We read the sign.", XD, 'door', [('man', 0.6, 0.2, (0.6, 5.0), 'hold', 'calm')], au(hope=1, knock3=1, wind=.5, warm=.4), mood='dusk', snow=True, day=30)
V("You carry Theo out, past the desk. You don't look back. Theo does. And you let him.", H, 'door', [YOU(0.0, 6.0, (0, 0), 'walk', 'sad'), THEO(0.0, 6.8, (0, 0), 'scared', 'sad', 0.6)], au(sad=.8, warm=.5, hope=.5, steps=.4), mood=NIGHT, move='in')
V("But as the rescue truck pulls away, Theo presses his face to the rear window, and smiles. Mum's place behind the desk is empty, he whispers. She's gone to read.", XD, 'cat', [], au(tension=.9, enginefar=.7, wind=.6, mystery=1, sad=.2), mood='dusk', snow=True, move='right')
V("In the middle of the dark hall, the lamp clicks on by itself. The book on the round table turns a page. And another. The boiler has been dead for fourteen days.", H, 'lampc', [], au(tension=1, click=1, paper=1, mystery=1, hb=1, sting=1), mood=LAMP, move='fast', flash='white', gap=.5)
V("Then it stops, on page seventeen. And in fresh, wet ink, in your mother's handwriting: Don't let him read it.", H, 'lampc', [], au(tension=1, hit=1, silence=.7, hb=1, sting=1), mood=LAMP, move='fast', flash='red', gap=.9)
CARD('TO BE CONTINUED', 'What is on page seventeen?', dur=3.0, au=au(hit=.6, endmelody=1))
