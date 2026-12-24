# S2E26 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Cinema"  (3D toon engine: tools/make3d.sh)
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
A, B, LB, X, XO, XP, XS = 'cin_aud', 'cin_booth', 'cin_lobby', 'cin_ext', 'cin_ext_off', 'cin_ext_plow', 'cin_ext_sold'
NIGHT, FILM, LIT, OPEN = 'night', 'film', 'lit', 'open'
# ---- auditorium: rows r=0..9 (front..back), y = 22-1.3r, z = .28r ; seat x in -8..-3 and 3..8 ; aisle |x|<2 ; screen at y=30.6
ry = lambda r: 22 - 1.3 * r
rz = lambda r: 0.28 * r
random.seed(11)
_all = [(r, x) for r in range(1, 9) for x in (-8, -7, -6, -5, -4, -3, 3, 4, 5, 6, 7, 8)]
_must = [(1, -3), (1, 3), (2, -3), (2, 3), (3, 3), (3, -3), (1, 4), (2, -4)]
_rest = [s for s in _all if s not in _must]; random.shuffle(_rest)
SEATS = _must + _rest[:33]      # 41 dead
def dead(face='screen', expr='calm', seats=None, pose='zombie'):
    out = []
    for (r, x) in (seats or SEATS):
        f = (x, 40) if face == 'screen' else face
        out.append(('zombie', x, ry(r), f, pose, expr, rz(r) - 0.5))
    return out
J12 = ('zombie', 5, ry(9), (5, 40), 'zombie', 'calm', rz(9) - 0.5)       # the 42nd, back row
BACKMAN = ('zombie', -9.0, 10.2, (0, 20), 'zombie', 'calm', rz(9) + 0.05)  # the 43rd, standing at the back wall
YOU = lambda x=0.9, y=15.5, r=(-3, 40), p='crouch', e='fear', z=None: ('you', x, y, r, p, e, rz(5) + 0.05 if z is None else z)
PIA = lambda x, y, r, p='stand', e='calm', z=0: ('kid', x, y, r, p, e, z)
ABEL_D = lambda r=(0, 3.4), e='calm': ('zombie', -1.9, 2.0, r, 'zombie', e, -0.5)
ABEL_S = lambda x=-0.6, y=1.4, r=(1.9, 0.9), e='calm': ('zombie', x, y, r, 'zombie', e, 0.0)
ABEL_L = lambda x=-1.9, y=2.0, r=(0, 3.4), p='stand', e='calm': ('walt', x, y, r, p, e)
LIVE = [('man', -4, ry(1), (-4, 40), 'stand', 'calm', rz(1) - 0.5), ('woman', 4, ry(1), (4, 40), 'stand', 'calm', rz(1) - 0.5),
        ('man', -6, ry(2), (-6, 40), 'stand', 'calm', rz(2) - 0.5), ('woman', 6, ry(2), (6, 40), 'stand', 'calm', rz(2) - 0.5),
        ('man', 4, ry(3), (4, 40), 'stand', 'calm', rz(3) - 0.5), ('kid', -3, ry(0), (-3, 40), 'stand', 'calm', rz(0) - 0.5),
        ('woman', -7, ry(4), (-7, 40), 'stand', 'calm', rz(4) - 0.5), ('man', 7, ry(4), (7, 40), 'stand', 'calm', rz(4) - 0.5)]

# ================= COLD OPEN — DAY 7, 3 A.M. =================
V("Forty-one dead people sit in rows, in the dark, facing a blank screen. And at three a.m., the projector clicks on by itself.", A, 'back', dead(), au(tension=1, wind=.5, hb=.8, click=1, sting=.7), mood=NIGHT, day=7, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake. This hall is minus fourteen. And that beam is a two-thousand-watt heater.", A, 'beam', dead(), au(tension=1, motor=.8, hb=.8, riser=.7, mystery=.8), mood=FILM, move='fast')
V("You're crouched in the aisle, in the middle of them. And your elbow just knocked a popcorn bucket off a seat.", A, 'aisle', dead() + [YOU()], au(tension=1, plastic=1, silence=.5, hb=1), mood=FILM)
V("Forty-one heads turn. Not toward the film. Toward you.", A, 'front', dead((0.9, 15.5), 'angry') + [YOU()], au(tension=1, creak=1, groan=.6, hb=1, sting=1), mood=FILM, move='fast', flash='red', gap=.6)
V("Pia's sleeping bag is empty. She's eight years old. And today is her birthday.", LB, 'bags', [], au(tension=.9, sad=.5, silence=.4, hb=.8), mood=NIGHT)
V("And up those stairs, her grandfather sits frozen at the projector. Abel. The man who raised you. On his door, he left one rule.", LB, 'bdoor', [], au(tension=.9, mystery=.9, creak=.5), mood=NIGHT, move='in')
V("No show. Not ever.", LB, 'bdoor', [PIA(7.6, 3.2, (9.3, 4.5))], au(tension=1, hit=.7, silence=.5), voice='ove', mood=NIGHT, move='fast', gap=.8)
CARD('6 DAYS EARLIER', dur=1.3, au=au(hit=.8, drop=1))

# ================= DAY 1 — THE LAST SHOW =================
V("Day one. You're the night usher at the Palace Cinema. You tear tickets, you sweep popcorn, and Abel, the projectionist, is the only family you've got.", X, 'front', [], au(tension=.5, wind=.7, warm=.3), mood='night', snow=True, day=1)
V("He found you asleep in the lobby when you were sixteen. He's called you kid ever since. And his granddaughter Pia is the little sister you never asked for.", B, 'wide', [ABEL_L(-1.9, 2.0, (0, 3.4)), ('you', 1.6, 1.4, (-1.9, 2.0), 'stand', 'calm'), PIA(0.2, 1.6, (-1.9, 2.0))], au(warm=.8, hope=.3, motor=.4), mood=FILM, move='left')
V("The show goes on, kid. Always.", B, 'lamp', [ABEL_L(-0.5, 1.4, (1.9, 0.9), 'stand', 'calm')], au(warm=.6, motor=.5), voice='ove', mood=FILM)
V("Saturday, nine p.m. Forty-one people, one old black-and-white film called The Last Train, and the worst blizzard in forty years.", A, 'wide', LIVE + [PIA(-3, ry(0), (-3, 40), 'stand', 'calm', rz(0) - 0.5)], au(warm=.4, tension=.4, wind=.5), mood=FILM, move='right')
V("Row J. A man coughs. A woman screams. By the time the lights come up, nine people have been bitten.", A, 'side', LIVE + [('zombie', -4, ry(9), (-3, ry(8)), 'zombie', 'angry', rz(9) - 0.5), ('woman', -3, ry(8), (-4, ry(9)), 'scared', 'scream', rz(8) - 0.5)], au(tension=1, scream=.8, crowdpanic=.7, hb=1, sting=.7), mood=LIT, move='fast', flash='red')
V("Abel does what no projectionist has ever done. He kills the film. And he opens every fire door in the building.", A, 'exit', [ABEL_L(-8.4, 16.8, (-9.8, 16.6), 'point', 'det', ) if False else ('walt', -7.0, 16.6, (-9.8, 16.6), 'point', 'det')], au(tension=.9, doorbang=1, wind=1, hit=.7, powerdown=.6), mood=OPEN)
V("Minus twenty outside. The wind roars down the hall. In ten minutes, forty-one people stop mid-scream, frozen in their seats, still facing the screen.", A, 'side', dead('screen', 'angry'), au(tension=1, wind=1, creak=1, silence=.5, groan=.5), mood=OPEN, move='left')
V("Abel pushes you and Pia through the lobby doors. He's the last one out. And one of them has his sleeve.", LB, 'doors', [('walt', 8.0, -2.4, (6, 0), 'scared', 'fear'), PIA(5.5, -2.0, (0, -6), 'scared', 'fear'), ('you', 4.5, -3.0, (0, -6), 'scared', 'fear')], au(tension=1, run=.8, hb=1, doorslide=.6), mood=NIGHT, move='fast')
V("He climbs to the booth with his arm bleeding. He turns off the lamp. He locks the door, and tapes a note to the glass.", LB, 'bdoor', [('walt', 8.2, 3.4, (9.3, 4.5), 'stand', 'sad')], au(tension=.8, sad=.7, steps=.6, lock=.8), mood=NIGHT)
V("No show. The lamp is a heater. Keep it dark.", LB, 'bdoor', [PIA(7.6, 3.2, (9.3, 4.5), 'stand', 'sad'), ('you', 6.4, 2.6, (9.3, 4.5), 'stand', 'sad')], au(sad=1, silence=.5, paper=.5), voice='ove', mood=NIGHT, gap=.6)
V("By dawn, the booth is minus eleven. Abel sits at his projector, frost on his glasses, one hand still on the switch.", B, 'abel', [ABEL_D()], au(sad=1, wind=.5, creak=.6, silence=.4), mood=NIGHT)
V("Pia presses her palm to the glass. Grandpa's just watching the film, she says. And you don't have the heart to say otherwise.", LB, 'bdoor', [PIA(8.4, 4.4, (9.3, 4.5), 'stand', 'sad'), ('you', 7.2, 3.6, (9.3, 4.5), 'stand', 'sad')], au(sad=1, warm=.4, silence=.6), mood=NIGHT, gap=.7)

# ================= DAY 2-3 — COLD LIGHT =================
CARD('DAY 2', dur=1.0)
V("Here's the problem with a snowed-in cinema. Nothing in it is warm. And everything warm is dangerous. So you learn to live in cold light.", LB, 'posters', [], au(tension=.6, wind=.5, mystery=.4), mood=NIGHT, day=2, move='right')
V("The poster boxes glow, and give no heat. And for water, you fill soda cups with snow and stack them on the back of the drinks fridge. The only warm metal in the building. One cup an hour.", LB, 'soda', [('you', -2.2, 6.0, (-3.5, 9.6), 'hold', 'det')], au(tension=.5, drip=.7, clinkfaint=.6, hope=.3), mood=NIGHT)
V("Food is easy. Forty kilos of popcorn kernels. Pia eats hers one piece at a time, so it lasts. Best birthday week ever, she says. It isn't her birthday yet.", LB, 'counter', [PIA(-3.0, 4.6, (-4, 6.5), 'stand', 'calm'), ('you', -1.0, 4.8, (-4, 6.5), 'stand', 'calm')], au(warm=.7, hope=.4), mood=NIGHT)
V("Day seven is my birthday. Grandpa always shows The Last Train on my birthday. He promised.", LB, 'bags', [PIA(0.3, -4.8, (4, -8), 'stand', 'sad')], au(sad=.8, warm=.3, silence=.4), voice='pip', mood=NIGHT, gap=.5)
V("You tell her we'll see. You can't tell her that the show is the one thing that could kill everyone in this building.", LB, 'bags', [('you', -1.0, -6.4, (0.3, -4.8), 'stand', 'sad')], au(sad=.7, tension=.5), mood=NIGHT)

# ================= DAY 4 — THE COUNT =================
CARD('DAY 4', dur=1.0)
V("Every morning you count the audience. Frost on every eyelash means they're still frozen. Forty-one. Forty-one. Forty-one.", A, 'front', dead(), au(tension=.7, wind=.5, tick=.7, mystery=.5), mood=NIGHT, day=4, move='left')
V("Day four. You count again. Forty-two.", A, 'top', dead() + [J12], au(tension=1, hit=.9, hb=1, silence=.6, sting=.8), mood=NIGHT, move='in', flash='white', gap=.6)
V("Nobody came in. The doors are buried under two metres of snow. And the new man in seat J12 is wearing a red usher's vest. Exactly like yours.", A, 'aisle', dead() + [J12, YOU(0.9, ry(5), (5, ry(9)), 'stand', 'fear')], au(tension=1, mystery=1, hb=1, creak=.7), mood=NIGHT, gap=.5)
V("You don't tell Pia. You just move her sleeping bag a little further from the doors.", LB, 'wide', [PIA(1.2, -4.4, (0, -6), 'stand', 'calm'), ('you', 3.0, -3.5, (6, 0), 'stand', 'fear')], au(tension=.7, sad=.4, wind=.4), mood=NIGHT, move='out')

# ================= DAY 6 — THE BLANKET =================
CARD('DAY 6', dur=1.0)
V("Can I give Grandpa my blanket? He looks so cold.", LB, 'bdoor', [PIA(8.4, 4.4, (9.3, 4.5), 'stand', 'sad')], au(sad=1, silence=.5, wind=.4), voice='pip', mood=NIGHT, day=6)
V("You say no. It's the hardest no of your life. A blanket is heat. Heat wakes Abel. And an awake Abel would do the one thing he's done every night for forty years. Run the show.", LB, 'bdoor', [PIA(8.2, 3.4, (7, 0), 'stand', 'sad'), ('you', 6.6, 3.0, (8.2, 3.4), 'crouch', 'sad')], au(sad=.8, tension=.7), mood=NIGHT)
V("That night, you make her a birthday cake. Popcorn glued together with syrup, and a glow stick for a candle. Cold light. The only birthday candle that can't wake the dead.", LB, 'machine', [PIA(-5.4, 4.4, (-7.5, 8.4), 'hold', 'calm'), ('you', -3.8, 4.6, (-5.4, 4.4), 'hold', 'calm')], au(warm=1, hope=.7, sad=.3), mood=NIGHT)
V("Pia laughs for the first time in six days. Then, just before she falls asleep, she whispers one more thing. Grandpa said I'd see my show.", LB, 'bags', [PIA(0.3, -4.8, (0, -6), 'stand', 'calm')], au(warm=.6, hope=.4, tension=.4, silence=.5, mystery=.6), voice='nar', mood=NIGHT, gap=.7)

# ================= DAY 7 — THE FILM IS ON =================
CARD('DAY 7  3 A.M.', dur=1.1, au=au(hit=.8, drop=1, click=1))
V("A speaker in the ceiling crackles. And a tiny voice sings, off key.", A, 'beam', dead() + [YOU()], au(pa=1, tension=1, hb=.8, motor=.6), mood=FILM, move='in')
V("Happy birthday to me.", A, 'aisle', dead((0.9, 15.5)) + [YOU()], au(pa=1, tension=1, hb=1, silence=.5, motor=.5), voice='pip', mood=FILM, move='shake', gap=.5)
V("The dead watch whatever moves. So you freeze, and count. At the front, the ice on their shoulders starts to slide.", A, 'front2', dead((0.9, 15.5), 'angry') + [YOU()], au(tension=1, creak=.8, drip=.8, hb=1), mood=FILM)
V("You crawl to the stairs. Up to the booth, and through its open door. The air in here is minus nine. And Pia is standing on a milk crate, both hands on the machine.", B, 'in', [PIA(0.9, 3.0, (0, 3.0), 'hold', 'calm', 0.45), ABEL_D((0.9, 3.0)), ('you', 2.2, 0.9, (0, 3.4), 'crouch', 'fear')], au(tension=1, steps=.8, motor=1, hb=1, creak=.6), mood=FILM, move='left')
V("She found the spare key in the popcorn warmer. She's watched her grandfather do this a hundred times. She didn't mean any harm. She just wanted her show.", B, 'proj', [PIA(0.9, 3.0, (0, 3.0), 'hold', 'sad', 0.45), ABEL_D((0.9, 3.0))], au(sad=.8, tension=.7, motor=.8), mood=FILM)
V("He promised.", B, 'in', [PIA(0.9, 3.0, (0, 3.0), 'stand', 'sad', 0.45), ABEL_D((0.9, 3.0))], au(sad=1, silence=.5, motor=.5), voice='pip', mood=FILM, gap=.6)
V("And Abel is awake. Frost is running off his glasses. His hand is still on the switch. And his eyes are on his granddaughter.", B, 'abel', [ABEL_D((0.9, 3.0), 'angry')], au(tension=1, hb=1, creak=1, groan=.5, sting=.8), mood=FILM, flash='white')
V("You reach for the switch, and his hand closes on your wrist. Cold, hard, stronger than any living man. He doesn't bite. He just holds on. Forty years of habit. Nobody stops a show.", B, 'lamp2', [ABEL_D((1.0, 1.5), 'angry'), ('you', 1.0, 1.5, (0, 2.2), 'point', 'scream')], au(tension=1, hb=1, hit=.7, metalgrab=.8, motor=.7), mood=FILM, move='shake')
V("You can't stop the lamp. You can't carry Pia out. And downstairs, the front row is thawing. Two kilowatts, for ninety-four minutes. Eleven megajoules of heat, aimed at a hall full of ice.", A, 'top', dead('screen', 'angry'), au(tension=1, tick=1, hb=1, riser=.8), mood=FILM, move='in')
V("Then you remember the fire doors. Outside, a hundred tonnes of snow, at minus fourteen. And every kilo of snow has to melt before the dead can warm up. Three hundred thousand joules a kilo. Snow is a shield.", A, 'exit', [('you', -7.4, 16.6, (-9.8, 16.6), 'point', 'det')], au(tension=.9, wind=1, mystery=.6, hit=.5), mood=OPEN, move='in')
V("You kick the fire door open. Minus fourteen hits your lungs like a slap. And you start to run. Popcorn bucket after popcorn bucket, from the drift to the front row.", A, 'exit', [('you', -8.2, 16.6, (-3, 24), 'run', 'fear')], au(tension=1, run=1, hb=1, wind=1, plastic=.6), mood=OPEN, move='fast')
V("Shoulder. Lap. Shoulder. Forty-one dead people, and every head follows you. But a head is all they can move. Not yet.", A, 'front', dead((-2.0, 20), 'angry') + [('you', -2.2, 21.2, (-3, 24), 'hold', 'fear', 0)], au(tension=1, creak=.8, hb=1, slosh=.4, sandsteps=.6), mood=FILM)
V("The snow hisses in the beam, and steam rolls across the hall. Every hiss is heat that never reaches a face.", A, 'beam', dead(), au(tension=.9, drip=.6, hb=.8, whisper=.5, motor=.6), mood=FILM, move='left')
V("At minute sixty, a man in row B pulls his hand off the armrest. Ice cracks like a pistol shot. You throw a whole bucket on his arm, and hold it down with both hands, until the hand stops.", A, 'row', dead((-2.5, 14.5), 'angry') + [('you', -3.6, 21.0, (-3, ry(1)), 'crouch', 'scream', 0.0)], au(tension=1, snap=1, hb=1, scream=.3, groan=.8), mood=FILM, move='shake', flash='red')
V("Upstairs, Pia climbs down from her crate. She stands beside her grandfather, and she takes his hand. It's the first time anyone has held it in six days.", B, 'abel', [ABEL_D((0.2, 3.0), 'calm'), PIA(-0.8, 1.7, (-1.9, 2.0), 'stand', 'sad')], au(sad=1, warm=.7, motor=.4, silence=.3), mood=FILM, gap=.6)
V("At minute ninety-two, the train on the screen reaches the end of the line. The picture shakes. The credits start to roll.", A, 'screen', dead(), au(motor=.8, hope=.4, tension=.7, riser=.5), mood=FILM, move='in')
V("And Abel stands up. Slowly, the way he's stood up every night for forty years. He lets go of your wrist. He walks to the lamp, and switches it off himself.", B, 'lamp2', [ABEL_S(-0.7, 1.5, (0, 2.1), 'calm'), PIA(1.2, 1.4, (-0.7, 1.5), 'stand', 'sad'), ('you', 2.2, 1.0, (0, 2.1), 'stand', 'sad')], au(tension=.8, powerdown=1, hit=.6, sad=.5), mood=FILM, move='in')
V("He takes off his frosted glasses, and folds them, and puts them in your hand. He nods at Pia, once, the way he nodded at the end of every show. Then he sits down, and the frost comes back over him like a blanket.", B, 'abel', [ABEL_D((0, 3.4), 'calm'), PIA(-0.8, 1.7, (-1.9, 2.0), 'stand', 'sad')], au(sad=1, warm=.5, silence=.5, creak=.4, wind=.4), mood=NIGHT, gap=.8)
V("Happy birthday, Grandpa, Pia whispers. Best show ever.", B, 'in', [ABEL_D((0, 3.4), 'calm'), PIA(-0.8, 1.7, (-1.9, 2.0), 'stand', 'sad'), ('you', 2.2, 0.9, (-0.8, 1.7), 'stand', 'sad')], au(sad=1, silence=.7, warm=.4), voice='pip', mood=NIGHT, gap=.8)

# ================= DAY 8-30 — RESOLUTION + CLIFFHANGER =================
CARD('DAY 29', dur=1.0)
V("The last weeks are quiet. You shovel the fire doors shut. Pia reads every page of Abel's notebook, and swears she'll never touch a switch again. And nobody says the word show.", LB, 'wide', [PIA(1.2, -4.4, (0, -6), 'stand', 'calm'), ('you', 3.0, -3.5, (1.2, -4.4), 'stand', 'calm')], au(warm=.6, hope=.5, wind=.4), mood=NIGHT, day=29, move='out')
V("Valley convoy. Main Street. Six a.m., day thirty. Bring only what you can carry.", LB, 'counter', [], au(static=1, hope=.6, tension=.5), voice='radio', mood=NIGHT, move='in')
V("At six sharp, a snowplow comes down Main Street with its lights on. Pia holds her grandfather's glasses in both hands. She doesn't look back.", XP, 'plow', [PIA(0.5, -10.0, (10, -18), 'stand', 'calm'), ('you', -0.8, -9.4, (10, -18), 'stand', 'calm')], au(hope=1, enginefar=.7, wind=.6, warm=.5), mood='dusk', snow=True, day=30)
V("But before you go, you count them one last time. Row by row. Frost on every eyelash. Forty-one in the rows. One in seat J12. And one more, standing at the very back, by the booth wall.", A, 'back', dead() + [J12, BACKMAN], au(tension=1, mystery=1, hb=1, creak=.7, sting=.8), mood=NIGHT, move='in', gap=.5)
V("Forty-three. And nobody has come in since day one.", A, 'top', dead() + [J12, BACKMAN], au(tension=1, hit=.8, silence=.7, hb=1), mood=NIGHT, move='in', gap=.7)
V("Behind the plow, in the middle of the empty street, the marquee lights up by itself. It doesn't say The Last Train anymore. It says, sold out.", XS, 'marquee', [], au(tension=1, flickerbuzz=1, sting=1, hit=.9, hb=1), mood='night', snow=True, move='fast', flash='white', gap=.8)
CARD('TO BE CONTINUED', 'Who keeps buying tickets?', dur=3.0, au=au(hit=.6, endmelody=1))
