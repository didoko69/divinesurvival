# S2E29 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Post Office"  (3D toon engine: tools/make3d.sh)
# Daniel's thumb: "IT'S ADDRESSED TO ME / DAY 11" (letter in hand, grey hand out of the mailbag, frozen man in the doorway, frozen woman at the pigeonholes)
import random
S = []
def V(text, set_, cam='wide', actors=(), au=None, voice='nar', gap=.3, mood=None, move='in', snow=False, **kw):
    d = dict(text=text, set=set_, cam=cam, actors=[list(a) for a in actors], au=au or {}, voice=voice, gap=gap, mood=mood,
             move=move, snow=snow, fx=[], cuts=None, card=None)
    d.update(kw); S.append(d)
def CARD(a, b=None, dur=1.6, au=None, **kw):
    d = dict(text=None, dur=dur, set='card', card=dict(t='title', a=a, b=b), au=au or {'hit': .8, 'drop': 1}, gap=0, fx=[], cuts=None); d.update(kw); S.append(d)
au = lambda **k: k
H, X, XL, XD, B = 'po_hall', 'po_ext', 'po_ext_lit', 'po_ext_dusk', 'po_back'
NIGHT, LAMP, HAND, WARM, LIT = 'night', 'lamp', 'hand', 'warm', 'lit'
DOORMAN = ('zombie', 0.0, 1.0, (0.0, 8.0), 'zombie', 'calm', 0.0)          # frozen in the open doorway, in a postman's jacket
HALDEN = ('zombie', -3.2, 14.4, (-3.2, 16.5), 'hold', 'calm', 0.0)         # Mrs Halden, frozen at the pigeonholes
YOU = lambda x=2.2, y=11.0, r=(3.9, 9.0), p='crouch', e='fear', z=0: ('you', x, y, r, p, e, z)
GRAN = lambda x=-3.6, y=11.6, r=(0, 8), p='stand', e='calm', z=0: ('woman', x, y, r, p, e, z)
DAD = lambda x=0.0, y=1.0, r=(0, 8), p='stand', e='calm': ('man', x, y, r, p, e)
CROWD = [('zombie', -9 + (i % 9) * 2.2, -4.5 - (i // 9) * 3.4, (0, 5), 'zombie', 'calm', 0.0) for i in range(18)]

# ================= COLD OPEN — DAY 11, 3 A.M. =================
V("A dead hand slid out of the mailbag. Holding a letter. For you.", H, 'sack', [DOORMAN, HALDEN], au(tension=1, hit=1, sting=1, hb=1, paper=1), mood=HAND, move='fast', flash='red', day=11, gap=.2)
V("Day eleven. Pinewick Post Office. Minus twelve inside. The dead freeze below minus ten. Warm them, and they wake.", H, 'wide', [DOORMAN, HALDEN], au(tension=1, wind=.6, hb=.8, silence=.4), mood=HAND, gap=.2)
V("In the open doorway stands your dad. Arno. The village postman for thirty-one years. Frozen on the step, with the front door wedged open by a shovel, to keep the cold in.", H, 'door', [DOORMAN, HALDEN], au(tension=1, creak=.5, riser=.7, mystery=.8, hb=.8), mood=HAND, move='in')
V("Behind the counter, your Gran is asleep. She is eighty-two, and she hasn't heard a sound in twenty years. Not even her own snoring.", H, 'behind', [YOU(), GRAN(3.0, 11.2, (3.9, 9.0), 'crouch', 'calm')], au(tension=.9, hb=.9, silence=.5, wind=.4), mood=HAND)
V("Taped to the counter, in Dad's handwriting, is the only rule of the building. Nothing is delivered after dark.", H, 'counter', [DOORMAN, HALDEN], au(tension=1, hit=.7, silence=.6, mystery=.8), mood=HAND, gap=.4)
V("It is three a.m. And the envelope says, in Dad's handwriting: To the one in the red scarf.", H, {'near': 0, 'dist': 1.5, 'th': 1.8, 'h': 0.0, 'lens': 42}, [('you', 3.4, 7.6, (2.2, 3.5), 'hold', 'fear', 0.0)], au(tension=1, hb=1, silence=.5, sting=.7), mood=HAND, flash='white', gap=.4)
V("But Dad is standing in the doorway, frozen solid. So who just wrote it?", H, 'door', [DOORMAN, HALDEN, ('you', 3.4, 7.6, (0.0, 1.0), 'hold', 'scream', 0.0)], au(tension=1, hit=1, sting=1, hb=1, creak=.6), mood=HAND, move='fast', flash='red', gap=.8)
CARD('10 DAYS EARLIER', dur=1.3, au=au(hit=.8, drop=1))

# ================= DAY 1 =================
V("Day one. Saturday. You work the counter at Pinewick Post Office. Dad is the postman, and he has never been late. Gran lives upstairs, bakes for the whole village, and can't hear a thing.", H, 'wide', [YOU(2.0, 10.4, (2.0, 8.0), 'stand', 'calm'), GRAN(-3.5, 12.0, (2.0, 10.0), 'stand', 'calm'), DAD(0.0, 3.0, (2.0, 8.0), 'wave', 'calm')], au(warm=.7, hope=.3, motor=.3), mood=LIT, day=1, move='left')
V("The post doesn't stop for snow, kiddo. Not for snow, not for anything.", H, 'door', [DAD(0.0, 3.0, (0, 8), 'stand', 'calm')], au(warm=.8, hope=.3), voice='karl', mood=LIT)
V("Nine a.m. The blizzard closes the pass. And Dad comes in from his round, white to the eyebrows, with one glove missing.", H, 'door', [DAD(0.0, 2.2, (0, 8), 'walk', 'fear')], au(tension=.6, wind=.6, mystery=.5, steps=.4), mood=LIT, move='right')
V("He sets his sack on the counter, and ties the red cord twice. Then he looks at his bare hand. And you see four small teeth marks.", H, 'sack', [DAD(2.4, 7.2, (3.9, 9.0), 'hold', 'sad')], au(tension=1, hit=.8, hb=1, sting=.7, silence=.5), mood=LIT, flash='red')
V("Outside, a man is hammering the pass gate. Then he stops. The cold has taken him mid-swing. Twenty of them, standing in the road, like a queue.", XD, 'road', CROWD, au(tension=.9, wind=1, creak=.6, groan=.5), mood='dusk', snow=True, move='left')
V("Dad does the math in a heartbeat. He jams the front door open with the shovel, and minus twenty pours in. Gran can't hear him. So he writes the rule on a sheet of paper, big enough to read across the room.", H, 'counter', [DAD(3.2, 7.4, (3.2, 8.4), 'point', 'det')], au(tension=.8, wind=.8, paper=.6, sad=.3), mood=LIT)
V("Nothing is delivered after dark. Whatever comes in the night, don't read it. And never open the sack. Promise me.", H, 'counter', [DAD(3.2, 7.4, (1.0, 6.0), 'stand', 'sad'), YOU(1.6, 6.4, (3.2, 7.4), 'stand', 'sad')], au(sad=1, silence=.6, warm=.4), voice='karl', mood=LIT, gap=.7)
V("You promise. Dad goes out to close the gate, and the white swallows him. At dusk, you look up. A man in a postman's jacket is standing on the step, with his back to you. He is perfectly still.", H, 'door', [DOORMAN], au(sad=1, creak=.6, wind=.5, silence=.5), mood=NIGHT, gap=.7)
V("You don't see his face. You don't need to. You know that jacket.", H, 'door', [DOORMAN, YOU(1.8, 7.0, (0.0, 1.0), 'stand', 'sad')], au(sad=1, silence=.7), mood=NIGHT, gap=.8)

# ================= DAY 2-3 =================
CARD('DAY 2', dur=1.0)
V("Here's the problem with hiding in a post office. It is full of other people's Christmas. Fruitcake. Sausages. Chocolate. And a rule against opening a single parcel.", H, 'floor', [YOU(0.0, 5.2, (1.0, 4.0), 'crouch', 'det')], au(tension=.5, paper=.5, mystery=.4), mood=NIGHT, day=2, move='right')
V("You open them anyway. And on every box, you leave an I.O.U. Sorry. I owe you one. That's your food for thirty days, and nobody can say you didn't pay.", H, 'low', [YOU(1.0, 5.0, (2.0, 5.0), 'hold', 'calm'), GRAN(-1.0, 6.0, (1.0, 5.0), 'hold', 'calm')], au(warm=.6, hope=.3, paper=.7), mood=NIGHT)
V("Sleeping is the next puzzle. Four thousand letters, stuffed into mailbags, make a sleeping bag. Paper traps your body heat. And it keeps it away from the walls, where the dead can sense it.", H, 'bunk', [YOU(-5.2, 13.2, (-5.5, 13.0), 'hold', 'det')], au(tension=.5, rustle=.7, hope=.3), mood=NIGHT)
CARD('DAY 3', dur=1.0)
V("Day three. Gran is baking, in her head. She hums a hymn, loudly, and she can't hear one note of it.", H, 'bunk', [GRAN(-3.5, 12.4, (-3.5, 13.0), 'hold', 'calm'), YOU(-1.6, 12.0, (-3.5, 12.4), 'point', 'fear')], au(tension=.8, melody=.6, silence=.4, hb=.8), mood=NIGHT, day=3)
V("Outside, twenty heads swing toward the window. Not a foot moves. Not a hand. Only the heads. And a crack of ice runs down the glass.", XD, 'road', CROWD, au(tension=1, creak=1, groan=.8, hb=1, sting=1, snap=.5), mood='dusk', move='fast', flash='red', snow=True)
V("You tie a string to Gran's wrist. Three tugs mean hush. She can't hear the word. But she can feel the tug. And she squeezes your hand, to say sorry.", H, 'bunk', [GRAN(-3.5, 12.4, (-1.8, 12.0), 'stand', 'sad'), YOU(-1.8, 12.0, (-3.5, 12.4), 'hold', 'sad')], au(sad=.8, warm=.5, hope=.4, silence=.4), mood=NIGHT, gap=.6)

# ================= DAY 4 — THE FIRST LETTER =================
CARD('DAY 4', dur=1.0)
V("Day four. Three a.m. You wake up for no reason. A sound like paper sliding on wood.", H, 'wide', [HALDEN, DOORMAN], au(tension=1, paper=1, hb=1, silence=.5, sting=.5), mood=NIGHT, day=4)
V("In the morning, there's a letter on the counter, right beside the sack. A white envelope. For Maud. Gran. And it's in Dad's handwriting.", H, 'lampc', [], au(tension=1, mystery=1, hit=.7, hb=1), mood=LAMP, flash='white', gap=.3)
V("Maud. You burned the toast again. Love, Arno.", H, 'lampc', [], au(sad=.8, warm=.4, silence=.5), voice='karl', mood=LAMP, gap=.8)
V("Gran laughs, and then she cries, and then she holds the letter against her chest. And you check Dad's pockets from the doorway. His pencil is gone. The one he kept behind his ear.", H, 'bunk', [GRAN(-3.5, 12.4, (-3.5, 13.0), 'hold', 'sad')], au(sad=1, tension=.7, hb=.8, silence=.5), mood=NIGHT)

# ================= DAY 6 — THE SACK BREATHES =================
CARD('DAY 6', dur=1.0)
V("Day six. Every night, the frozen woman at the pigeonholes has moved one box to the left. Mrs. Halden. Her purple hat. Still waiting for her post.", H, 'pigeon', [HALDEN], au(tension=.8, tick=.6, mystery=.6, creak=.4), mood=NIGHT, day=6, move='left')
V("And the sack is getting warmer. You hold your palm an inch from the canvas, and the frost on it is gone. Something inside is breathing out. Slowly. Twice a minute.", H, 'sack', [YOU(2.7, 7.4, (3.9, 8.8), 'point', 'fear')], au(tension=1, hb=1, silence=.5, breath=.8, sting=.7), mood=LAMP, flash='white', gap=.5)
V("Gran can't hear it. But she sees you pull back. And she knows that look. She signs a word with her hands. Arno.", H, 'behind', [YOU(), GRAN(3.0, 11.2, (3.9, 9.0), 'point', 'sad')], au(sad=.8, tension=.7, silence=.5), mood=NIGHT)

# ================= DAY 8 — THE FACE IN THE DOORWAY =================
CARD('DAY 8', dur=1.0)
V("Day eight. You finally do it. You brush the frost off the face in the doorway, with the sleeve of your coat. A white moustache. Eighty years old. And it is not your dad.", H, {'near': 0, 'dist': 1.6, 'th': 1.85, 'h': 0.0, 'lens': 44}, [DOORMAN], au(tension=1, hit=1, hb=1, sting=1, creak=.6), mood=LAMP, flash='white', day=8, gap=.4)
V("Mr. Voss. The retired postmaster. Bitten on day one, and frozen standing at the door. Wearing your dad's jacket, with your dad's name badge pinned on the chest.", H, 'door', [DOORMAN, YOU(1.8, 5.4, (0.0, 1.0), 'point', 'scream')], au(tension=1, hb=1, riser=.8, mystery=1), mood=LAMP, move='in')
V("Dad never froze. He swapped coats with a dead man, so you'd stop looking for him. And then he climbed into the only warm place in the building. The sack.", H, 'sack', [YOU(2.7, 7.4, (3.9, 8.8), 'stand', 'fear')], au(tension=1, hit=1, hb=1, silence=.6, sting=.8), mood=LAMP, move='fast', flash='red', gap=.5)
V("Because the dead don't freeze in a sack full of letters. Paper keeps his heat in. Dad is still turning. Slowly. And he's been writing to you so you'd never open the cord.", H, 'sack', [YOU(2.7, 7.4, (3.9, 8.8), 'stand', 'sad')], au(sad=.8, tension=.8, mystery=1, silence=.5), mood=LAMP)
V("That night, you tell Gran with your hands. She nods. She already knew. She says, with her fingers, he's my boy. And you realise she has been sleeping with the scissors.", H, 'bunk', [GRAN(-3.5, 12.4, (-1.8, 12.0), 'hold', 'sad'), YOU(-1.8, 12.0, (-3.5, 12.4), 'hold', 'sad')], au(sad=1, tension=.8, silence=.6, hb=.8), mood=NIGHT, gap=.6)

# ================= DAY 9-10 =================
CARD('DAY 10', dur=1.0)
V("Day ten. A plan. You sprinkle flour on the counter, every inch, so Dad's hand will leave a print. You want to see how far he can reach.", H, 'counter', [YOU(1.4, 7.0, (3.4, 8.8), 'hold', 'det')], au(tension=.6, rustle=.6, hope=.3), mood=NIGHT, day=10)
V("The print is five fingers. A hand. And then it is gone. You follow it, along the counter, to the edge. It stops at the brass bars. And the prints on the other side are Gran's, going toward the scissors.", H, 'counter', [], au(tension=1, hit=.8, hb=1, silence=.5, mystery=.8), mood=LAMP, move='in', gap=.5)

# ================= DAY 11 — CLIMAX =================
CARD('DAY 11   3:00 A.M.', dur=1.3, au=au(hit=.8, drop=1, click=1))
V("The clock hits three. A hand slides out of the slit in the sack. Grey fingers. A white envelope. Your name, in Dad's writing.", H, 'sack', [DOORMAN, HALDEN], au(tension=1, hit=1, paper=1, sting=1, hb=1), mood=HAND, move='fast', flash='red')
V("You don't want to read it. But you do. And it says: Gran has the scissors. Stop her. Return to sender. Please.", H, {'near': 0, 'dist': 1.5, 'th': 1.8, 'h': 0.0, 'lens': 42}, [('you', 3.4, 7.6, (2.2, 3.5), 'hold', 'scream', 0.0)], au(tension=1, hb=1, silence=.5, riser=.8), voice='karl', mood=HAND, gap=.4)
V("You spin around. The bed is empty. Gran is standing at the counter, with the scissors in her fist, and the cord pulled tight.", H, 'behind', [YOU(2.2, 12.4, (3.9, 9.0), 'point', 'scream'), GRAN(3.6, 10.4, (3.9, 9.0), 'point', 'sad')], au(tension=1, hb=1, sting=.8, snap=.5, riser=.7), mood=HAND, move='fast', flash='red')
V("She can't hear you scream. She can't hear the snip. And she can't hear what comes out of the sack.", H, 'sack', [YOU(2.8, 8.0, (3.9, 9.0), 'run', 'scream'), GRAN(3.6, 10.4, (3.9, 9.0), 'point', 'sad')], au(tension=1, tear=1, hb=1, groan=.6, sting=1), mood=WARM, move='shake', flash='red')
V("Warm air rolls out over the counter. And at the pigeonholes, Mrs. Halden turns her head. And the man in the doorway takes his first step in eleven days.", H, 'wide', [DOORMAN, ('zombie', -3.2, 14.4, (-3.2, 8.0), 'zombie', 'angry', 0.0)], au(tension=1, creak=1, groan=1, hb=1, sting=1), mood=WARM, move='in', flash='red')
V("The sack falls open. And Dad is inside, curled on a bed of letters. His eyes are cloudy. His skin is the colour of an envelope. And he is looking at his mother.", H, 'sack', [], au(tension=1, hit=1, hb=1, silence=.7, sting=1), mood=WARM, move='fast', flash='white', gap=.4)
V("Mum. Go to bed.", H, 'sack', [], au(tension=1, silence=.8, hb=1, whisper=.7), voice='karl', mood=WARM, gap=.9)
V("Gran drops the scissors. She can't hear him. But she reads his lips. And she signs, once, slowly. I'm not going anywhere.", H, 'behind', [GRAN(3.6, 10.4, (3.9, 9.0), 'stand', 'sad'), YOU(2.2, 12.4, (3.9, 9.0), 'stand', 'sad')], au(sad=1, silence=.7, hb=1), mood=WARM, gap=.6)
V("Then his eyes slide to you. Return to sender, kid, he says. Post me. Now.", H, 'sack', [], au(tension=1, hb=1, silence=.5, sting=.6, sad=.5), voice='karl', mood=WARM, gap=.5)
V("The parcel hatch. Left wall. A steel chute, straight to the alley, and minus twenty-two. You grab the mail trolley. You tip the sack. Forty seconds, if you're fast. Dad's hand grabs your scarf, and lets go.", H, 'hatch', [YOU(-3.6, 10.2, (-6.9, 11.0), 'run', 'scream')], au(tension=1, run=1, hb=1, hatch=1, metalcreak=.7, drag=.6, steps=.6), mood=WARM, move='fast')
V("Mrs. Halden hits the trolley at full speed. The hatch slams shut. And outside, in the drift, a long breath turns to white smoke, and stops.", B, 'hatch', [], au(tension=1, slam=1, hb=1, wind=.8, silence=.6, hit=.8), mood=NIGHT, move='shake', flash='red', snow=True)
V("Silence. Then, thirty-eight seconds later, a single knock on the other side of the hatch. And a second. And a third. And Gran, who can't hear a thing, puts her palm flat on the steel. And smiles.", H, 'hatch', [GRAN(-5.6, 11.0, (-6.9, 11.0), 'hold', 'sad'), YOU(-4.2, 10.4, (-6.9, 11.0), 'stand', 'sad')], au(sad=1, knock3metal=1, silence=.6, hb=.8), mood=NIGHT, gap=.8)

# ================= DAY 12-30 =================
CARD('DAY 29', dur=1.0)
V("The last weeks are the quietest of your life. Gran writes a letter every night, and posts it through the hatch. Nobody writes back. You keep the one from Dad in your coat pocket, unopened. You can't. Not yet.", H, 'bunk', [GRAN(-3.5, 12.4, (-3.5, 13.0), 'hold', 'sad'), YOU(-1.8, 12.0, (-3.5, 12.4), 'hold', 'sad')], au(warm=.7, hope=.5, wind=.3, sad=.4), mood=NIGHT, day=29, move='out')
V("Day thirty. At dawn, a snowplow grinds up the pass. A driver in a green coat leans out of the cab. Post for Pinewick, he calls. Anyone here sign for the post?", XD, 'front', [('man', 2.0, 0.6, (1.0, 5.0), 'hold', 'calm')], au(hope=1, enginefar=.7, knock3=.4, wind=.5, warm=.4), mood='dusk', snow=True, day=30)
V("He holds out one envelope. Postmark, Summit Station. Tomorrow's date. And the handwriting is Dad's. Behind the hatch, the drift has a hole in it, shaped like a man. And a line of footprints, going up the mountain.", B, 'low', [], au(tension=1, mystery=1, wind=.8, hb=.9, sting=.7, steps=.5), mood=NIGHT, snow=True, move='right', gap=.5)
V("You take out the letter you've kept for nineteen days, and tear it open. Don't sign for the second one.", H, {'near': 0, 'dist': 1.5, 'th': 1.8, 'h': 0.0, 'lens': 42}, [('you', 3.4, 7.6, (2.2, 3.5), 'hold', 'scream', 0.0)], au(tension=1, hit=1, silence=.7, hb=1, sting=1), mood=HAND, move='fast', flash='red', gap=.9)
V("And the driver smiles, and holds out a clipboard. Sign here.", XD, 'front', [('man', 2.0, 0.6, (1.0, 5.0), 'point', 'calm')], au(tension=1, silence=.7, hb=1, sting=.7), mood='dusk', snow=True, move='in', gap=.9)
CARD('TO BE CONTINUED', 'What is in the second letter?', dur=3.0, au=au(hit=.6, endmelody=1))
