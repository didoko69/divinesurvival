# S2E21 — "Zombie Outbreak: 30 Days Trapped In A Snowed-In Hospital"  (3D toon engine: tools/make3d.sh)
# Actors: (kind, x, y, rot_deg_or_(tx,ty), pose, expr[, z])   kinds: you woman kid man walt zombie
S = []
def V(text, set_, cam='wide', actors=(), au=None, voice='nar', gap=.3, mood=None, move='in', snow=False, **kw):
    d = dict(text=text, set=set_, cam=cam, actors=[list(a) for a in actors], au=au or {}, voice=voice, gap=gap, mood=mood,
             move=move, snow=snow, fx=[], cuts=None, card=None)
    d.update(kw); S.append(d)
def CARD(a, b=None, dur=1.6, au=None, **kw):
    d = dict(text=None, dur=dur, set='card', card=dict(t='title', a=a, b=b), au=au or {'hit': .8, 'drop': 1}, gap=0, fx=[], cuts=None); d.update(kw); S.append(d)
au = lambda **k: k
W, C, EXT, LIT, HELO = 'hosp_ward', 'hosp_corr', 'hosp_ext', 'hosp_lit', 'hosp_helo'
NIGHT = 'night'
# ---- ward: 7 beds at x = -9 -6 -3 0 3 6 9 (bed 4 = the warm one, bed 5 = Mara)
def DEAD(xs, expr='calm', face=(0, 0.5)):
    return [('zombie', x, 5.0, face, 'zombie', expr, -0.2) for x in xs]
SIX = DEAD([-9, -6, -3, 3, 6, 9])
TWO = DEAD([-9, 6])
MARA = ('zombie', 3, 5.0, (0.5, 4.3), 'zombie', 'calm', -0.2)
MARA_F = ('zombie', 3, 5.0, (3, -6), 'zombie', 'calm', -0.2)
MARA_RISE = ('zombie', 3, 4.6, (3, -6), 'zombie', 'angry', 0.1)
AGNES = lambda x=-1.8, y=2.0, r=(0, 4), p='stand', e='calm': ('woman', x, y, r, p, e)
YOU = lambda x=2.4, y=1.0, r=(0, 4), p='stand', e='det': ('you', x, y, r, p, e)
SAMIR = lambda x=0, y=-6, r=(0, 9), p='stand', e='fear': ('man', x, y, r, p, e)

# ================= COLD OPEN — DAY 18, 3 A.M. =================
V("Six dead patients sit up in their beds. Last night, it was two. Frozen solid, and every face turned the same way. Toward the one warm bed.", W, 'wide', SIX, au(tension=1, wind=.6, hb=.8, sting=.7), mood=NIGHT, day=18, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake. The thermometer by the door says minus eleven. And it's rising.", W, 'door', [], au(tension=1, creak=.8, mystery=.8), mood=NIGHT, move='left')
V("Bed four holds a baby girl, seventeen days old, under a sixty-watt lamp. And Agnes, the night nurse, has one rule for this ward.", W, 'bed4', [AGNES(-0.9, 2.6, (0.3, 4.3), 'stand', 'det')], au(tension=.8, warm=.4, hb=.6), mood=NIGHT)
V("Nobody says the baby's name. Not out loud. Not ever.", W, {'near': 0, 'dist': 2.4, 'side': .4}, [AGNES(-1.8, 2.0, (0, -6), 'point', 'det')], au(tension=1, hit=.7, silence=.5), voice='ilse', move='fast', mood=NIGHT)
V("Because in bed five sits her mother. Frozen, with her arms out. And the one night somebody said the name, she turned her head.", W, {'near': 0, 'dist': 3.2, 'side': .8, 'lens': 36}, [MARA_F], au(sad=.8, tension=.7, creak=.6), mood=NIGHT)
V("Tonight at three a.m., a man's voice comes down the corridor. And it says the name.", C, 'down', [], au(tension=1, silence=.7, hb=1, riser=1, doorbang=.6), mood=NIGHT, move='fast', flash='red', gap=.5)
V("Wren!", C, 'door', [], au(tension=1, hit=1, sting=1), voice='tomas', mood=NIGHT, move='fast', gap=.8)
CARD('17 DAYS EARLIER', dur=1.3, au=au(hit=.8, drop=1))

# ================= DAY 1 — THE BITTEN =================
V("Day one. You're the night porter at St. Brigid's Hospital. You push beds, you carry laundry, and nobody ever learns your name.", EXT, 'front', [], au(tension=.6, wind=.7), mood='night', snow=True, day=1, move='in')
V("At midnight, the city falls. By dawn, the snow has closed the only road. And the bitten arrive first. Forty of them, through the front doors.", EXT, 'wide', [], au(tension=.9, wind=.8, groan=.4, crowdpanic=.3), mood='snow', snow=True, move='right')
V("The staff strap them to beds on the fourth floor, to keep everyone safe. Then the power dies. Then the heating dies.", W, 'row', [('man', -9, 5.0, (-9, -6), 'stand', 'fear', -0.2), ('man', -6, 5.0, (-6, -6), 'scared', 'fear', -0.2), ('man', 6, 5.0, (6, -6), 'stand', 'fear', -0.2)], au(tension=.9, groan=.5, hb=.6), mood=NIGHT)
V("By the third night, it's minus twelve inside, and every bitten patient stops mid-scream. Frozen. Still strapped to their beds.", W, 'wide', SIX, au(tension=1, silence=.6, creak=1, wind=.6), mood=NIGHT, move='up')
V("Agnes finds you in the dark. Seventy years old. A torch in her teeth, and a tiny bundle against her chest.", W, {'near': 0, 'dist': 2.6, 'side': .4}, [AGNES(0.5, 1.5, (0, -6), 'hold', 'det')], au(tension=.7, warm=.4, hb=.5), mood=NIGHT)
V("On the stairs, a woman named Mara was bitten. She held on for nine minutes. Long enough to have her baby, and to say one word. Wren.", C, 'back', [('woman', 0, 2, (0, -18), 'stand', 'sad'), ], au(sad=1, tension=.5, wind=.5), mood=NIGHT, gap=.5)
V("Then Mara sat down in bed five, and the cold took her. Her arms are still out, reaching for the cot.", W, {'near': 0, 'dist': 3.2, 'side': -.9, 'lens': 34}, [MARA_F], au(sad=1, silence=.6, wind=.5), mood=NIGHT)
V("Wren is six weeks early. One point nine kilos. She can't shiver. In a cold room, she loses a degree every twenty minutes.", W, 'bed4', [AGNES(-0.9, 2.6, (0.3, 4.3), 'stand', 'fear')], au(tension=.9, hb=.8, tick=.8), mood=NIGHT)
V("So Agnes makes a plan, and it's the strangest you've ever heard. She opens every window in the ward.", W, 'wide', [AGNES(-3, 1.8, (-3, 6), 'point', 'det')], au(tension=.8, wind=1, mystery=.6), mood=NIGHT, move='fast')
V("Minus twenty-five outside, kid. The dead stay frozen. The baby gets the lamp. And you and I sleep in the linen cupboard.", W, {'near': 0, 'dist': 2.2, 'side': -.4}, [AGNES(-1.8, 2.0, (0, -6), 'point', 'det')], au(tension=.6, warm=.3), voice='ilse', mood=NIGHT)
V("A sixty-watt lamp. A foil tent. A car battery from the ambulance bay. Together, they make one bed at thirty-six and a half degrees, in a ward at minus eighteen.", W, 'bed4', [], au(warm=.8, tension=.4, hope=.3), mood=NIGHT, move='left')
V("That first night, Agnes whispers the baby's name while she tucks her in. Just once.", W, {'near': 0, 'dist': 2.4, 'side': .5}, [AGNES(-0.6, 3.0, (0.3, 4.3), 'stand', 'sad')], au(sad=1, warm=.5, silence=.5), mood=NIGHT, gap=.5)
V("And in bed five, the frost on Mara's eyelashes drips. One drop. Her head has turned toward the cot.", W, {'near': 0, 'dist': 2.4, 'side': .3, 'lens': 40}, [MARA_F], au(tension=1, hb=1, sting=1, drip=1, silence=.5), mood=NIGHT, move='in', flash='white', gap=.6)
V("Agnes doesn't say it again. And neither will you.", W, 'wide', [AGNES(-1.8, 2.0, (0, 4), 'stand', 'calm'), YOU(2.4, 1.0, (0, 4), 'stand', 'calm')], au(tension=.6, sad=.4), mood=NIGHT, move='out')

# ================= DAY 3-5 — THE EYELASHES, THE SECOND BOTTLE, THE BATTERY =================
V("Day three. Agnes teaches you to read the dead like a thermometer. Frost on the eyelashes means minus fifteen. Dripping eyelashes mean minus ten. And minus ten means run.", W, 'row', SIX, au(tension=.8, wind=.7, creak=.5), mood=NIGHT, day=3, move='right')
V("Every three hours, Wren gets sixty millilitres of formula. Eight bottles a day. But every night, Agnes warms nine.", W, 'shelf', [AGNES(11.2, -0.8, (13.4, -0.5), 'hold', 'calm')], au(tension=.7, clinkfaint=.6, mystery=.7), mood=NIGHT, move='in')
V("Spare, she says. And she won't look you in the eye.", W, {'near': 0, 'dist': 2.2, 'side': -.5}, [AGNES(11.2, -0.8, (9, -6), 'stand', 'sad')], au(tension=.7, silence=.5, mystery=1), voice='ilse', mood=NIGHT, gap=.6)
CARD('DAY 5', dur=1.0)
V("Day five, four a.m. The lamp dies. A car battery lasts twelve hours. Nobody counted.", W, 'bed4', [], au(tension=1, powerdown=.8, hb=1, sting=.8), mood=NIGHT, day=5, flash='red')
V("You run. Down four floors, through the lobby, into the ambulance bay. Minus twenty-five. Your breath freezes in your scarf.", EXT, 'bay', [('you', -12, -3, (-20, 3), 'run', 'fear')], au(tension=1, run=1, wind=1, hb=1), mood='night', snow=True, move='right')
V("The ambulance is ringed by frozen paramedics. You crawl past their boots for the batteries. Forty kilos. And you can't feel your fingers.", EXT, 'bay', [('zombie', -15, -1, (-20, 3), 'zombie', 'calm'), ('zombie', -24, -1, (-20, 3), 'zombie', 'calm'), ('you', -15.5, -3.2, (-20, 2), 'crouch', 'fear')], au(tension=1, hb=1, cloth=1, creak=.6), mood='night', snow=True, move='in')
V("When you plug the lamp back in, the cot is at thirty-four degrees. And Wren has stopped crying. That's the worst part. A cold baby goes quiet.", W, {'near': 0, 'dist': 2.0, 'side': -.3, 'th': 1.3}, [YOU(-0.3, 2.3, (0.3, 4.5), 'hold', 'fear')], au(tension=1, silence=.7, hb=1, sad=.4), mood=NIGHT)
V("Three of your fingertips stay white. Agnes holds your hands in hers until the feeling comes back. Nobody has held your hands since your mother.", W, {'near': 0, 'dist': 2.6, 'side': .4}, [AGNES(-0.8, 2.4, (0, -6), 'hold', 'sad'), YOU(-0.1, 2.5, (-0.8, 2.4), 'hold', 'sad')], au(sad=1, warm=.8, silence=.4), mood=NIGHT, gap=.7)
CARD('DAY 12', dur=1.0)

# ================= DAY 12 — THE KNOCKING =================
V("Day twelve. The thermometer says minus sixteen. Yesterday, it said minus eighteen. The ward is getting warmer, and you haven't touched a thing.", W, 'door', [], au(tension=.9, creak=.6, mystery=.8), mood=NIGHT, day=12, move='left')
V("Agnes says it's the lamp. But you do the maths. Sixty watts can't warm a room this size. Not by two degrees. Not in a week.", W, 'wide', [AGNES(-1.8, 2.0, (0, 4), 'stand', 'calm'), YOU(2.4, 1.0, (0, 4), 'stand', 'det')], au(tension=.7, tick=.8), mood=NIGHT)
V("That night at one a.m., you hear it. Under the floor. Under bed four. Three knocks. A pause. Three knocks.", W, 'low', [], au(tension=1, knock3wall=1, hb=1, sting=.9, silence=.5), mood=NIGHT, move='in', flash='white')
V("Someone is alive underneath the hospital.", W, 'top', [], au(tension=1, mystery=1, hb=.8, riser=.7), mood=NIGHT, move='down', gap=.6)
V("The boiler room flooded on day one, Agnes whispers. Nobody is down there. Her hands are shaking. She's lying, and you both know it.", W, {'near': 0, 'dist': 2.1, 'side': .5}, [AGNES(-1.8, 2.0, (0, -6), 'scared', 'fear')], au(tension=1, hb=.8, mystery=.9), voice='ilse', mood=NIGHT, gap=.5)
V("You answer anyway. Three taps on the pipe, with a wrench. And the pipes begin to tick. Hot. Hotter than anything in this building for twelve days.", W, 'low', [('you', -2.6, 1.0, (0, 4.3), 'crouch', 'det')], au(tension=1, clunks=.9, hb=.8, riser=.7), mood=NIGHT, move='in')
V("Every time you answer, the ward gets warmer. And in bed five, the frost on a dead woman's arms begins to run.", W, {'near': 0, 'dist': 3.0, 'side': -.8, 'lens': 36}, [MARA_F], au(tension=1, drip=1, creak=.8, hb=.8, sting=.6), mood=NIGHT, move='in', flash='white', gap=.6)
CARD('DAY 15', dur=1.0)

# ================= DAY 15-17 — THE TRUTH =================
V("Day fifteen. Minus thirteen. Four dead patients sit up now. Their joints crack every time the pipes tick. Nobody is awake. Not yet.", W, 'row', DEAD([-9, -3, 3, 9]), au(tension=1, creak=1, tick=.8, hb=.7), mood=NIGHT, day=15, move='left')
V("You make Agnes tell you the truth. Mara's husband, Samir, is the hospital's boiler engineer. He went down on day one to restart the generator. The door locked behind him.", W, {'near': 0, 'dist': 2.4, 'side': .4}, [AGNES(-1.8, 2.0, (0, -6), 'stand', 'sad')], au(sad=.8, tension=.6), mood=NIGHT)
V("I couldn't tell her. She asked, with her last breath. Where's Samir? And I said, he's on his way.", W, {'near': 0, 'dist': 1.9, 'side': -.3}, [AGNES(-1.8, 2.0, (0, -6), 'stand', 'sad')], au(sad=1, silence=.5, warm=.3), voice='ilse', mood=NIGHT, gap=.7)
V("Samir isn't trying to wake the dead. He's trying to stay alive. And every pipe he heats pours warmth into a ward full of sleeping corpses.", W, 'top', SIX, au(tension=.9, tick=.8, mystery=.6), mood=NIGHT, move='in')
V("If you tell him to stop, he freezes. If you don't, the ward wakes. Either way, someone dies. And you have two days to choose.", W, {'near': 0, 'dist': 2.2, 'side': .4}, [YOU(2.4, 1.0, (0, -6), 'scared', 'fear')], au(tension=1, hb=.9, tick=1), mood=NIGHT)
V("On day seventeen, the knocking changes. Not three. Not a code. Just one knock, over and over, like a heartbeat. And it's speeding up.", W, 'low', [], au(tension=1, knock3wall=1, hb=1, riser=1, creak=.6), mood=NIGHT, day=17, move='fast')
V("That night you sit beside the cot with the thermometer. Minus eleven. Minus ten and a half.", W, 'bed4', [YOU(-1.0, 2.2, (0.3, 4.3), 'crouch', 'fear')], au(tension=1, tick=1, hb=.8, silence=.4), mood=NIGHT)
CARD('DAY 18', dur=1.0)

# ================= DAY 18 — THE CLIMAX =================
V("Day eighteen. Two fifty-nine a.m. The thermometer says minus ten.", W, 'door', [], au(tension=1, tick=1, hb=1, silence=.6), mood=NIGHT, day=18, move='in')
V("At three, a stairwell door bangs open at the end of the corridor. Heavy boots. A man running, and shouting one word.", C, 'door', [], au(tension=1, doorbang=1, steps=1, hb=1, sting=1), mood=NIGHT, move='fast', flash='white')
V("Wren! Wren!", C, 'down', [SAMIR(0, -2, (0, -18), 'run', 'scream')], au(tension=1, run=1, hb=1, scream=.3), voice='tomas', mood=NIGHT, move='in')
V("Six dead heads turn toward the door. And bed five turns first.", W, 'wide', DEAD([-9, -6, -3, 6, 9], 'angry', (0, -6)) + [('zombie', 3, 5.0, (3, -6), 'zombie', 'angry', -0.2)], au(tension=1, creak=1, groan=.8, hb=1, sting=1), mood=NIGHT, move='fast', flash='red')
V("He doesn't know! Stop him!", W, {'near': 0, 'dist': 2.0, 'side': .3}, [AGNES(-1.8, 2.0, (0, -6), 'scared', 'scream')], au(tension=1, hb=1, scream=.3), voice='ilse', mood=NIGHT, move='shake')
V("You run. Forty steps down the corridor, with ice cracking in the walls. A man in a black boiler suit, soot to his elbows, a wrench in his fist.", C, 'back', [YOU(0.4, 5, (0, -18), 'run', 'fear'), SAMIR(-0.4, -4, (0, 9), 'run', 'scream')], au(tension=1, run=1, hb=1, steps=1), mood=NIGHT, move='fast')
V("Samir. Mara's husband. He's alive. Her last text said, she's here, her name is Wren. He's read it two hundred times in the dark.", C, {'near': 1, 'dist': 2.2, 'side': .3}, [YOU(0.4, 1, (0, -18), 'stand', 'fear'), SAMIR(0, -3, (0, 9), 'stand', 'fear')], au(sad=1, tension=.7, silence=.4), mood=NIGHT)
V("You grab his arm. Don't say it again. He asks why. And behind you, in bed five, a frozen hand begins to move.", C, 'door', [YOU(0.3, 7.5, (0, -18), 'point', 'fear'), SAMIR(-0.5, 7.2, (0, 9), 'stand', 'fear')], au(tension=1, creak=1, hb=1, groan=.6), mood=NIGHT, move='in', flash='white', gap=.5)
V("Think. The heat comes from his boiler. The feed valve is in the corridor, the red wheel on the left. Three minutes before the ward reaches minus nine. And Samir is already walking into the ward.", C, 'valve', [YOU(-1.2, -6.8, (-2.4, -8), 'run', 'fear')], au(tension=1, tick=1, hb=1, run=1), mood=NIGHT, move='in')
V("He sees the lamp. He sees the cot. And he sees the woman in bed five, with her arms out, and the frost running off her face like tears.", W, {'near': 0, 'dist': 3.4, 'side': -1.0, 'lens': 32}, [MARA_F, SAMIR(2, 2, (3, 5), 'stand', 'sad')], au(sad=1, tension=.9, silence=.5, drip=1), mood=NIGHT, move='in')
V("Mara?", W, {'near': 1, 'dist': 2.0, 'side': .4}, [MARA_F, SAMIR(2, 2, (3, 5), 'stand', 'sad')], au(sad=1, silence=.8), voice='tomas', mood=NIGHT, move='in', gap=.8)
V("She sits all the way up. Her eyes find him. And behind her, bed one, bed two, bed three begin to rise.", W, 'wide', [('zombie', -9, 5.0, (0, -6), 'zombie', 'angry', 0.1), ('zombie', -6, 4.9, (0, -6), 'zombie', 'angry', 0.1), ('zombie', -3, 4.9, (0, -6), 'zombie', 'angry', 0.1), MARA_RISE], au(tension=1, groan=1, hb=1, riser=1, creak=1), mood=NIGHT, move='fast', flash='red')
V("You throw your whole weight on the wheel. The valve shrieks, and a hundred degrees of water stops mid-pipe. The ticking slows. The ward drops a degree. And another.", C, 'valve', [YOU(-1.5, -6.8, (-2.4, -8), 'point', 'det')], au(tension=1, hit=.8, clunks=1, powerdown=1, silence=.5), mood=NIGHT, move='shake')
V("Mara stops. One foot out of the bed, her fingers stretched toward the cot. Samir stands between them. He doesn't move. He just says, I'm here.", W, ((1.6, -1.2, 1.8), (1.8, 4.6, 1.2), 30), [SAMIR(1.5, 3.7, (3, 4.8), 'stand', 'sad'), ('zombie', 3, 4.4, (1.5, 3.7), 'zombie', 'calm', 0.05)], au(sad=1, silence=.6, creak=.5, hb=.6), mood=NIGHT, move='in', gap=.7)
V("Skin to skin, Samir. Under your coat. Thirty-seven degrees, and the dead can't feel it. A coat keeps its heat to itself.", W, {'near': 0, 'dist': 2.4, 'side': .4}, [AGNES(-0.8, 2.6, (0, -6), 'point', 'det')], au(tension=.6, sad=.5, warm=.5), voice='ilse', mood=NIGHT)
V("Heat that's hidden is safe. It's heat that spreads that wakes them. A lamp spreads. A fire spreads. A father doesn't.", W, 'bed4', [SAMIR(0, 3.2, (0, 4.3), 'hold', 'sad')], au(warm=1, sad=.8, silence=.4), mood=NIGHT, move='in')
V("Samir switches off the lamp himself. Then he sits at the foot of bed five with his daughter against his chest. He doesn't say a word. He just stays where his wife can see him. By morning, the frost is back on her face.", W, 'right', [SAMIR(3.6, 2.6, (3, 5), 'hold', 'sad'), ('zombie', 3, 5.0, (3.6, 2.6), 'zombie', 'calm', -0.2)], au(sad=1, warm=.6, wind=.5, hope=.5), mood=NIGHT, move='in', gap=.8)

# ================= DAY 30 — RESOLUTION + CLIFFHANGER =================
CARD('DAY 29', dur=1.0)
V("The last days are quiet. A father, a nurse, a porter, and a baby who gains a hundred grams every four days. Skin to skin, in shifts. Nobody says her name.", W, 'wide', [AGNES(-1.8, 2.0, (0, 4), 'stand', 'calm'), SAMIR(1.0, 2.4, (0, -6), 'hold', 'calm'), YOU(4.4, 1.0, (0, 4), 'stand', 'calm')], au(warm=.8, hope=.6, wind=.4), mood=NIGHT, day=29, move='out')
V("Mountain air rescue. We fly thermal. Everything below us is minus twenty-five. If you're warm, we'll see you.", EXT, 'front', [], au(static=1, helicopterfar=.8, wind=.6), voice='pilot', mood='snow', snow=True, day=30, move='in')
V("So at dawn you stand on the roof, in the open, with a baby inside a coat. Thirty-seven degrees. The only warm thing for forty kilometres. The one thing the dead hunt is the thing that saves you.", EXT, 'roofclose', [('you', 14, 20.6, (12, 5), 'stand', 'det', 19.1), ('man', 12.6, 22.4, (12, 5), 'hold', 'calm', 19.1), ('woman', 15.6, 22.6, (12, 5), 'stand', 'calm', 19.1)], au(wind=1, helicopterfar=.8, hope=.8, warm=.5), mood='snow', snow=True, move='right')
V("The helicopter finds you in four minutes.", HELO, 'helo', [], au(helicopterfar=1, wind=.8, hope=1, riser=.5), mood='snow', snow=True, move='in')
V("Agnes holds your hand the whole way up, and she doesn't let go. Below, the hospital shrinks into the snow. One window on the fourth floor. Dark.", HELO, 'lift', [], au(helicopterfar=.9, wind=.7, warm=.5, tension=.4), mood='snow', snow=True, move='out')
V("Wait. The pilot's voice crackles in your headset. Strange. My thermal shows something warm in that building. Fourth floor. Bed four.", HELO, 'lift', [], au(static=1, tension=1, helicopterfar=.8, hb=.8, mystery=1), voice='pilot', mood='snow', snow=True, move='in', gap=.6)
V("Bed four. The lamp is off. The cot is empty. Wren is in her father's arms.", W, 'bed4', [], au(tension=1, silence=.8, creak=.6, mystery=1), mood=NIGHT, move='in', gap=.6)
V("Agnes whispers the thing she's hidden since day one. Nine bottles. Eight for the baby. And one for someone else.", HELO, 'lift', [], au(tension=1, hb=1, mystery=1, sad=.6, silence=.4), voice='ilse', mood='snow', snow=True, move='in', gap=.7)
V("And in the fourth-floor window, the lamp comes on. By itself.", LIT, 'win', [], au(tension=1, hit=1, sting=1, flickerbuzz=1, hb=1), mood=NIGHT, snow=True, move='fast', flash='white', gap=.8)
CARD('TO BE CONTINUED', 'Who was the ninth bottle for?', dur=3.0, au=au(hit=.6, endmelody=1))
