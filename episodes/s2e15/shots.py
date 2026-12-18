# S2E15 — "Zombie Outbreak: 30 Days Trapped In A Ski Resort Hotel"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1.4, p='stand', f=0, e='det', **k: A('you', x, y, s, p, f, e, **k)
ID = lambda x, y=1000, s=1.45, p='stand', f=0, e='det', **k: A('idris', x, y, s, p, f, e, **k)
LO = lambda x, y=1000, s=.9, p='stand', f=0, e='soft', **k: A('pip', x, y, s, p, f, e, **k)
DD = lambda x, y=1000, s=1.45, p='still', f=0, v=0, e='fear', **k: A('inf', x, y, s, p, f, e, v=v, **k)
PROP = lambda k, x=0, y=0, s=1, **kw: A(k, x, y, s, **kw)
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
DAY, DUSK, NIGHT = 'sday', 'sdusk', 'snight'

# ================= COLD OPEN — DAY 26 =================
V("Twenty-two doors. A frozen guest in every doorway. And one door is standing open.", 'hcorro', NIGHT, (800, 560, 1.0, 1.2, 0, 0), au=au(tension=1, hb=.8, sting=.6), day=26, flash='white')
V("The dead freeze below minus ten. Warm them, and they wake.", 'hcorro', NIGHT, (800, 640, 1.3, 1.55, 0, 0), au=au(tension=1, hb=1, mystery=.8))
V("Tonight, the corridor is minus eight. And warm air is pouring out of Room 12.", 'card', card=THERM('THE CORRIDOR', -20, -8, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, hb=1))
V("The guest nearest the light just turned his head.", 'hcorrw', NIGHT, (800, 560, 1.7, 2.05, 0, 0), au=au(tension=1, sting=1, groan=.8, hb=1), flash='red')
V("You never opened that door. So who is keeping Room 12 warm?", 'hdooro', NIGHT, (960, 560, 1.0, 1.15, 0, 0), [Y(430, 1040, 1.5, 'scared', 0, 'fear')], au=au(tension=1, sting=.7, hb=1, drop_after=1), gap=.6)
CARD(C(t='title', a='25 DAYS EARLIER'), 1.3, au(hit=.8, drop=1, rewind=1), flash='white')

# ================= DAY 1 =================
V("Day one. You carry suitcases at the Hotel Edelweiss, two thousand metres up a mountain.", 'hext', DUSK, (960, 640, 1.0, 1.2, 0, 0), [Y(480, 1010, 1.0, 'walk', 0, 'soft', mv=60)], fx=['snow'], au=au(tension=.3, wind=.7, stepssoft=1, warm=.3), day=1)
V("The night manager is Idris. Sixty-seven years old, with keys on a ring as big as a fist.", 'hlobby', DUSK, (1180, 700, 1.3, 1.45, 0, 0), [ID(1180, 1040, 1.5, 'stand', 1, 'soft'), Y(620, 1040, 1.45, 'stand', 0, 'soft')], au=au(warm=.6, click=.6))
V("Tonight, sixty-one guests are on the register. He counts them twice.", 'card', card=RCPT('GUEST REGISTER', ['HOTEL EDELWEISS', 'ROOMS ....... 1 – 30', 'GUESTS ...... 61', 'NIGHT MGR .... I. VOSS'], hi=2), au=au(tension=.4, tick=1))
V("At two in the morning, the lights die. Then every door on the second floor opens at once.", 'hlobbyd', NIGHT, (960, 600, 1.0, 1.25, 0, 0, 5), au=au(tension=1, hit=1, creak=1, hb=.8, drop_after=1), flash='red')
V("They come down the staircase in pyjamas. Grey faces. Open mouths.", 'hstair', NIGHT, (1100, 640, 1.1, 1.35, 0, 0), [DD(1100, 760, .9, 'shamble', 0, 1, mv=40), DD(1330, 640, .85, 'shamble', 0, 2, mv=40), DD(1500, 560, .8, 'shamble', 0, 3, mv=30), Y(460, 1040, 1.4, 'crouch', 0, 'fear'), ID(300, 1040, 1.4, 'crouch', 0, 'fear')], au=au(tension=1, groan=1, stepsmany=.8, hb=1))
V("Idris drags you behind the desk. Don't run, he whispers. They hunt by noise.", 'hlobbyd', NIGHT, (900, 760, 1.3, 1.5, 0, 0), [Y(700, 1040, 1.45, 'crouch', 0, 'fear'), ID(980, 1040, 1.45, 'crouch', 1, 'fear')], au=au(tension=1, hb=1, silence=.4, steps=.5))
V("Then the boiler coughs once, and dies. The hotel's last heat is gone.", 'hboil', NIGHT, (960, 560, 1.0, 1.25, 0, 0), au=au(tension=1, hum=.8, drop=1, metalcreak=.8))
V("Minus four. Minus nine. Minus fourteen. The windows crack with frost.", 'card', card=THERM('THE LOBBY', 6, -14, 'THE LINE IS MINUS TEN'), au=au(tension=1, tick=1, wind=.5))
V("At minus ten, the first guest stops mid-step. Then the whole staircase freezes.", 'hstairf', NIGHT, (1160, 640, 1.0, 1.3, 0, 0), au=au(tension=1, silence=.7, creak=1, sting=.6), flash='white')
V("Sixty guests, locked in place exactly where the cold caught them.", 'hstairf', NIGHT, (1300, 560, 1.4, 1.6, 0, 0), [Y(500, 1040, 1.4, 'stand', 0, 'fear'), ID(260, 1040, 1.4, 'stand', 0, 'fear')], au=au(mystery=.8, wind=.4, silence=.3))
V("They aren't dead twice. They're only asleep. Keep the hotel cold, and they stay that way.", 'hlobby', NIGHT, (1100, 700, 1.7, 1.9, 0, 0), [ID(1100, 1040, 1.5, 'still', 0, 'sad')], voice='idris', au=au(sad=.6, tension=.5, wind=.4))
V("He says it like a prayer. His hands shake on the keys.", 'hlobby', NIGHT, (1080, 800, 2.0, 2.2, 0, 0), [ID(1100, 1040, 1.5, 'still', 0, 'sad')], au=au(sad=.8, click=.8), gap=.5)
CARD(C(t='day', n=2), 1.0)

# ================= DAY 2 — NUMBERS + RULES =================
V("Day two. First problem: food. Idris counts every tin in the cellar.", 'hcell', NIGHT, (900, 760, 1.2, 1.35, 0, 0), [ID(720, 1040, 1.45, 'kneel', 0, 'det'), Y(1180, 1040, 1.45, 'stand', 1, 'det'), PROP('qlantern', 940, 1000)], au=au(tension=.3, cans=1, warm=.5), day=2)
V("Ninety-six thousand calories. Two people. Thirty days exactly.", 'card', card=C(t='sup', day=2, rows=[['FOOD', 96000, ' cal', 'can', 10], ['DAYS', 30, '', 'can', 10]], note='1,600 EACH, EVERY DAY'), au=au(tension=.4, pops=1))
V("Second problem: water. One gas canister melts forty litres of snow.", 'card', card=C(t='sup', day=2, rows=[['CANISTERS', 4, '', 'can', 4], ['WATER', 160, ' L', 'frost', 180]], note='YOU NEED 180 LITRES'), au=au(tension=.5, pops=1))
V("You're twenty litres short. So you ration, from the first day.", 'hcell', NIGHT, (1000, 780, 1.4, 1.55, 0, 0), [Y(1180, 1040, 1.45, 'stand', 1, 'det'), ID(720, 1040, 1.45, 'stand', 0, 'det'), PROP('qlantern', 940, 1000)], au=au(tension=.5, drip=.5))
V("One.", 'card', card=C(t='rule', n=1, icon='frost', a='KEEP IT COLD', b='Nothing warm on floor two.'), au=au(tension=.6, hit=.8))
V("Two. Walk. Never run.", 'card', card=C(t='rule', n=2, icon='therm', a='NEVER RUN', b='Sweat steams. Steam wakes them.'), au=au(tension=.6, hit=.8))
V("Three. Room 12 stays locked. I keep the only key.", 'hdoor', NIGHT, (960, 600, 1.0, 1.25, 0, 0), au=au(tension=.7, click=1, hit=.5), voice='idris')
V("You ask why. He studies the floor. Hot spring pipes, he says. Scalding. Stay away.", 'hcell', NIGHT, (760, 760, 1.6, 1.8, 0, 0), [ID(720, 1040, 1.45, 'still', 0, 'sad'), Y(1180, 1040, 1.45, 'stand', 1, 'soft'), PROP('qlantern', 940, 1000)], au=au(mystery=.7, silence=.3))
V("He's lying. You can tell. But then he hands you his spare gloves, one thumb worn through. And you let it go.", 'hcell', NIGHT, (1000, 800, 1.5, 1.7, 0, 0), [ID(760, 1040, 1.45, 'hold', 0, 'soft'), Y(1180, 1040, 1.45, 'lift', 1, 'soft'), PROP('qlantern', 940, 1000)], au=au(warm=.9, sad=.5), gap=.5)
CARD(C(t='day', n=5), 1.0)

# ================= DAY 5 — KNOCKS + ORANGES =================
V("Day five. Three in the morning. The radiator beside your sleeping bag ticks. Three times.", 'hcell', NIGHT, (900, 800, 1.3, 1.5, 0, 0), [Y(1100, 1020, 1.35, 'sit', 1, 'fear')], au=au(tension=1, tick=1, hb=.8, silence=.3), day=5)
V("The pipes, Idris says. Shrinking in the cold. But his eyes say something else.", 'hcell', NIGHT, (780, 700, 1.7, 1.85, 0, 0), [ID(760, 1040, 1.45, 'stand', 0, 'fear')], voice='idris', au=au(mystery=.9, tension=.6))
V("He takes the lantern and climbs the stairs, to check the boiler. Forty minutes pass.", 'hstairf', NIGHT, (1000, 700, 1.1, 1.3, 0, 0), [ID(620, 1040, 1.4, 'walk', 0, 'det', mv=180), PROP('qlantern', 700, 960, mv=180)], au=au(stepssoft=1, creak=.6, wind=.5))
V("When he comes back, his hands are warm. And they smell of oranges.", 'hcell', NIGHT, (900, 800, 1.7, 1.9, 0, 0), [ID(900, 1040, 1.5, 'hold', 0, 'soft'), Y(1300, 1040, 1.4, 'stand', 1, 'fear')], au=au(mystery=1, warm=.5, sting=.4))
V("There is no fruit in this hotel. You checked every shelf.", 'hcell', NIGHT, (1300, 780, 1.8, 2.0, 0, 0), [Y(1300, 1040, 1.4, 'stand', 1, 'fear')], au=au(tension=.8, silence=.5), gap=.6)
CARD(C(t='day', n=8), 1.0)

# ================= DAY 8 — MISSING FOOD =================
V("Day eight. You count the cellar again, alone. Eight days of food should leave seventy thousand four hundred.", 'hcell', NIGHT, (760, 760, 1.3, 1.5, 0, 0), [Y(760, 1040, 1.45, 'kneel', 0, 'det'), PROP('qlantern', 1000, 1000)], au=au(tension=.5, cans=1, tick=.5), day=8)
V("The shelf says sixty-two thousand four hundred.", 'card', card=RCPT('THE COUNT', ['START ........ 96,000', 'EATEN ........ 25,600', 'SHOULD BE .... 70,400', 'ON THE SHELF . 62,400', 'MISSING ......  8,000'], hi=4), au=au(tension=1, mystery=1, hit=.8, tick=1))
V("Eight thousand calories gone. A thousand a day, since the first night.", 'hcell', NIGHT, (900, 780, 1.4, 1.6, 0, 0), [Y(900, 1040, 1.45, 'stand', 0, 'fear'), PROP('qlantern', 1200, 1000)], au=au(tension=.8, mystery=.7))
V("Somebody is eating for a third person. You could ask. Instead, you decide to follow him.", 'hcell', NIGHT, (900, 760, 1.7, 1.9, 0, 0), [Y(900, 1040, 1.45, 'stand', 0, 'det')], au=au(tension=.8, silence=.4), gap=.6)
CARD(C(t='day', n=11), 1.0)

# ================= DAY 11 — LOSS =================
V("Day eleven. A gas canister splits open in the frost. Forty litres of water, gone.", 'hcell', NIGHT, (900, 820, 1.3, 1.45, 0, 0, 6), [ID(760, 1040, 1.45, 'stand', 0, 'fear'), Y(1180, 1040, 1.45, 'stand', 1, 'fear')], au=au(tension=1, crash=.8, hit=1, drip=.6), day=11, flash='white')
V("Now you're sixty litres short. And somebody upstairs still needs to drink.", 'card', card=C(t='sup', day=11, rows=[['CANISTERS', 3, '', 'can', 4], ['WATER', 120, ' L', 'frost', 180]], note='NOW 60 SHORT'), au=au(tension=.9, tick=1))
CARD(C(t='day', n=14), 1.0)

# ================= DAY 14 — MIDPOINT =================
V("Day fourteen. Three a.m. He takes the lantern again. This time, you follow.", 'hstairf', NIGHT, (900, 700, 1.1, 1.3, 0, 0), [ID(1160, 1040, 1.4, 'walk', 0, 'det', mv=-150), Y(520, 1040, 1.4, 'crouchwalk', 0, 'fear', mv=60), PROP('qlantern', 1240, 960, mv=-150)], au=au(tension=.9, stepssoft=1, hb=.6, creak=.5), day=14)
V("Floor two. Twenty-two doors. A frozen guest in every doorway, white with frost.", 'hcorr', NIGHT, (500, 640, 1.0, 1.25, 700, 0), [Y(260, 1040, 1.4, 'crouchwalk', 0, 'fear', mv=80)], au=au(tension=1, wind=.4, hb=1, mystery=.6))
V("You tiptoe between them, close enough to count their eyelashes. Don't breathe on them.", 'hcorr', NIGHT, (1200, 700, 1.5, 1.7, 0, 0), [Y(1000, 1040, 1.4, 'crouchwalk', 0, 'fear', mv=60)], fx=['breath'], au=au(tension=1, silence=.5, hb=1))
V("At Room 12, a tall man stands pressed against the door. Both hands flat on the wood.", 'hdoor', NIGHT, (960, 560, 1.0, 1.25, 0, 0), au=au(tension=1, sting=.8, hb=1))
V("Idris kneels beside him, at a little square hatch in the wall. A food lift. He whispers into it.", 'hhatch', NIGHT, (900, 700, 1.1, 1.3, 0, 0), [ID(620, 1040, 1.5, 'kneel', 0, 'soft')], au=au(tension=.6, mystery=.8, silence=.3))
V("And a voice whispers back. A tiny one. Mister Idris? Is it morning yet?", 'hhatch', NIGHT, (940, 760, 1.8, 2.1, 0, 0), voice='pip', au=au(sting=1, hb=1, silence=.4), flash='white', gap=.6)
V("A little girl. Alive for fourteen days behind a door nobody can open.", 'hhatch', NIGHT, (900, 720, 1.4, 1.6, 0, 0), [ID(620, 1040, 1.5, 'turn', 0, 'fear'), Y(1300, 1040, 1.4, 'stand', 1, 'fear')], au=au(tension=.7, sad=.6))
V("Her name is Lotte. She's eight. Her father held that door shut all night, until the cold stopped him.", 'hdoor', NIGHT, (780, 620, 1.3, 1.5, 0, 0), voice='idris', au=au(sad=1, tension=.6, hit=.5))
V("She doesn't know. I told her he's keeping watch.", 'hhatch', NIGHT, (620, 760, 1.7, 1.9, 0, 0), [ID(620, 1040, 1.5, 'kneel', 0, 'sad')], voice='idris', au=au(sad=1, warm=.3), gap=.7)
V("Room 12 is the only warm room in the hotel. Spring water runs under it. That's why she's alive.", 'hroom', NIGHT, (1000, 700, 1.1, 1.3, 0, 0), [LO(1000, 1040, .95, 'sit', 0, 'soft')], au=au(warm=.9, tension=.4))
V("And every night, I send her what I can. Tins. Biscuits. That's your missing thousand.", 'hhatch', NIGHT, (620, 760, 1.6, 1.8, 0, 0), [ID(620, 1040, 1.5, 'kneel', 0, 'sad')], voice='idris', au=au(sad=.7, warm=.4))
V("You slide your torch into the hatch. She says thank you, very politely.", 'hroom', NIGHT, (1000, 740, 1.5, 1.7, 0, 0), [LO(1000, 1040, .95, 'lift', 0, 'soft')], au=au(warm=1, click=1))
V("Daddy is still guarding the door, isn't he?", 'hroom', NIGHT, (1000, 780, 1.8, 2.0, 0, 0), [LO(1000, 1040, .95, 'stand', 0, 'sad')], voice='pip', au=au(sad=1, warm=.4))
V("He is. He's the best guard in the hotel.", 'hhatch', NIGHT, (620, 760, 1.8, 2.0, 0, 0), [ID(620, 1040, 1.5, 'kneel', 0, 'sad')], voice='idris', au=au(sad=1, silence=.3), gap=.7)
V("The cellar radio crackles. A road crew, miles away. Edelweiss pass. Ploughs reach you on day thirty. Be at the door.", 'hcell', NIGHT, (1100, 720, 1.4, 1.6, 0, 0), [ID(760, 1040, 1.45, 'stand', 0, 'soft'), Y(1180, 1040, 1.45, 'stand', 1, 'soft'), PROP('qlantern', 940, 1000)], voice='radio', au=au(static=1, mystery=.4))
V("Sixteen days. Two grown-ups, and one little girl who must never see her father's face.", 'hcell', NIGHT, (900, 780, 1.3, 1.5, 0, 0), [ID(760, 1040, 1.45, 'stand', 0, 'det'), Y(1180, 1040, 1.45, 'stand', 1, 'det'), PROP('qlantern', 940, 1000)], au=au(tension=.6, sad=.4))
CARD(C(t='day', n=17), 1.0)

# ================= DAY 17 — THE WARM WALL =================
V("Day seventeen. You read the thermometer on floor two. Minus twenty-two.", 'card', card=THERM('FLOOR TWO', -26, -22, 'WARMING'), au=au(tension=.8, tick=1), day=17)
V("The spring pipe is warming the wall. More than a degree, every day.", 'card', card=RCPT('THE WARM WALL', ['DAY 17 ....... −22 °C', 'DAY 20 ....... −18 °C', 'DAY 23 ....... −14 °C', 'DAY 26 ....... −10 °C', 'THE LINE ..... −10 °C'], hi=3), au=au(tension=1, tick=1, hb=.8))
V("There's a valve in the cellar that feeds the pipe. Idris leans on the wheel with all his weight.", 'hboil', NIGHT, (960, 600, 1.1, 1.3, 0, 0), [ID(300, 1040, 1.5, 'push', 0, 'fear')], au=au(tension=.9, strain=1, creak=1, drip=.5))
V("It won't move. He takes a hammer to the ice. The wheel itself snaps in half.", 'hboilb', NIGHT, (960, 600, 1.2, 1.4, 0, 0, 8), [ID(300, 1040, 1.5, 'lift', 0, 'fear')], au=au(tension=1, metalcrash=1, hit=1), flash='white')
V("Now nothing can cool that corridor. So Lotte has to leave before the wall hits minus ten.", 'hboilb', NIGHT, (760, 700, 1.5, 1.7, 0, 0), [ID(300, 1040, 1.5, 'stand', 0, 'sad')], au=au(tension=.8, sad=.5), gap=.5)
CARD(C(t='day', n=21), 1.0)

# ================= DAY 21 — THE PLAN =================
V("Day twenty-one. Six fire extinguishers hang in this hotel. Carbon dioxide. Minus seventy-eight degrees.", 'card', card=C(t='sup', day=21, rows=[['EXTINGUISHERS', 6, '', 'can', 6], ['SECONDS EACH', 20, ' s', 'can', 20]], note='MINUS 78 °C'), au=au(tension=.6, pops=1), day=21)
V("The plan: freeze each waking guest, one at a time, and carry Lotte down the stairs.", 'hcell', NIGHT, (900, 760, 1.4, 1.6, 0, 0), [ID(760, 1040, 1.45, 'point', 0, 'det'), Y(1180, 1040, 1.45, 'stand', 1, 'det'), PROP('qlantern', 940, 1000)], voice='idris', au=au(tension=.6, mystery=.4))
V("That night, a drawing slides out of the hatch. Three stick people, and an orange sun.", 'hhatch', NIGHT, (900, 760, 1.5, 1.7, 0, 0), [ID(620, 1040, 1.5, 'kneel', 0, 'soft')], au=au(warm=1, sad=.4))
V("She's drawn you with a red scarf. Idris has a very large nose. He pretends to be offended.", 'hhatch', NIGHT, (700, 740, 1.7, 1.9, 0, 0), [ID(620, 1040, 1.5, 'kneel', 0, 'soft')], au=au(warm=1, sad=.3), gap=.6)
CARD(C(t='day', n=25), 1.0)

# ================= DAY 25 — THE EDGE =================
V("Day twenty-five. Minus twelve. The frost on every door has gone wet, and starts to drip.", 'hcorr', NIGHT, (900, 640, 1.1, 1.3, 0, 0), fx=['breath'], au=au(tension=1, drip=1, hb=.8, groan=.3), day=25)
V("Idris hasn't eaten in two days. He's sent it all up the hatch.", 'hcell', NIGHT, (780, 700, 1.5, 1.7, 0, 0), [ID(760, 1040, 1.45, 'sit', 0, 'sad')], au=au(sad=.8, warm=.3))
V("You make him eat a biscuit. He makes you promise something.", 'hcell', NIGHT, (900, 780, 1.4, 1.6, 0, 0), [ID(760, 1020, 1.45, 'sit', 0, 'soft'), Y(1180, 1020, 1.45, 'sit', 1, 'soft'), PROP('qlantern', 940, 1000)], au=au(warm=1, sad=.4))
V("If the corridor goes, you take her and run. Not me. And you don't turn around.", 'hcell', NIGHT, (760, 700, 1.8, 2.0, 0, 0), [ID(760, 1020, 1.45, 'sit', 0, 'sad')], voice='idris', au=au(sad=1, tension=.5), gap=.7)
CARD(C(t='day', n=26), 1.0)

# ================= DAY 26 — CLIMAX =================
V("Day twenty-six. Midnight. Minus nine. The whole hotel groans.", 'hcorr', NIGHT, (900, 640, 1.1, 1.3, 0, 0, 5), au=au(tension=1, groan=1, creak=1, hb=1, drip=.8), day=26)
V("The tall man's fingers twitch. The door gives way, and swings open.", 'hdooro', NIGHT, (960, 560, 1.1, 1.3, 0, 0), [DD(760, 1040, 1.7, 'reach', 0, 4, red=1)], au=au(tension=1, creak=1, sting=1, hb=1), flash='red')
V("Warm air rolls into the corridor. Lotte stands in the doorway, in her green hat, holding an orange.", 'hdooro', NIGHT, (1150, 700, 1.3, 1.55, 0, 0), [LO(1150, 1040, .95, 'stand', 0, 'fear')], au=au(tension=1, hb=1, warm=.4, silence=.3))
V("Daddy?", 'hdooro', NIGHT, (1150, 760, 2.0, 2.3, 0, 0), [LO(1150, 1040, .95, 'stand', 0, 'fear')], voice='pip', au=au(sad=1, tension=1, hb=1), gap=.5)
V("Behind me, Lotte! You pull the extinguisher pin, and fire.", 'hdooro', NIGHT, (800, 700, 1.3, 1.5, 0, 0, 8), [Y(520, 1040, 1.5, 'point', 0, 'det'), DD(780, 1040, 1.7, 'reach', 0, 4, red=1), PROP('qcloud', 780, 1040, grow=1)], au=au(tension=1, hiss=1, hit=1, static=.5), flash='white')
V("White snow at minus seventy-eight. His arms lock, a hand's width from her face.", 'hdooro', NIGHT, (700, 700, 1.5, 1.7, 0, 0), [DD(780, 1040, 1.7, 'reach', 0, 4), PROP('qcloud', 760, 1040)], au=au(silence=.5, creak=1, tension=.8))
V("Behind you, the next guest cracks the frost off his shoulders. Then the next.", 'hcorrw', NIGHT, (1300, 620, 1.4, 1.6, 0, 0), au=au(tension=1, groan=1, creak=1, hb=1))
V("Four extinguishers left. Three. Two. Each one buys you twenty seconds.", 'card', card=C(t='sup', day=26, rows=[['EXTINGUISHERS', 2, '', 'can', 6], ['SECONDS LEFT', 40, ' s', 'can', 120]], note='TWELVE GUESTS ARE MOVING'), au=au(tension=1, tick=1, hb=1))
V("You carry Lotte, eyes shut, towards the stairs. Twelve guests are moving now. Slowly. Like swimmers.", 'hcorro', NIGHT, (500, 680, 1.2, 1.4, 700, 0), [Y(700, 1040, 1.45, 'run', 0, 'fear', mv=-120), LO(640, 1040, .8, 'hold', 0, 'fear', mv=-120), ID(940, 1040, 1.45, 'walk', 0, 'fear', mv=-100)], au=au(tension=1, groan=1, steps=.8, hb=1))
V("The last extinguisher coughs, and goes empty. And a waking guest has the stairwell door.", 'hcorro', NIGHT, (300, 640, 1.5, 1.7, 0, 0), [DD(220, 1040, 1.6, 'reach', 0, 2, red=1), Y(700, 1040, 1.45, 'scared', 0, 'fear')], au=au(tension=1, hiss=.8, groan=1, hb=1, sting=.8))
V("Idris looks past it. At the window at the end of the corridor. Let the mountain in, he says.", 'hcorro', NIGHT, (1500, 620, 1.3, 1.5, 0, 0), [ID(1500, 1040, 1.5, 'point', 0, 'det')], voice='idris', au=au(tension=1, hb=1, wind=.4))
V("Minus twenty-two outside. Minus eight in here. He swings the fire axe into the glass.", 'hcorro', NIGHT, (1700, 600, 1.4, 1.6, 0, 0, 12), [ID(1560, 1040, 1.6, 'lunge', 1, 'fear')], fx=['blizz'], au=au(crash=1, glass=1, wind=1, hit=1), flash='white')
V("The blizzard roars down the corridor like a train. Frost races up every wall.", 'hcorro', NIGHT, (700, 600, 1.1, 1.3, 0, 0, 6), fx=['blizz'], au=au(wind=1, tension=1, riser=.8, creak=1))
V("Minus eight. Minus twelve. Minus nineteen.", 'card', card=THERM('THE CORRIDOR', -8, -19, 'BLIZZARD'), au=au(tension=1, tick=1, wind=1, drop=1))
V("One by one, they lock. An arm half-raised. A mouth wide open. Frozen, an arm's length from you.", 'hcorrf', NIGHT, (900, 640, 1.2, 1.45, 0, 0), [Y(500, 1040, 1.5, 'scared', 0, 'fear'), ID(1300, 1040, 1.5, 'stand', 1, 'fear')], fx=['snow'], au=au(silence=.5, wind=.7, creak=1, sad=.4), gap=.5)
V("Only the wind. And Lotte, whispering into your scarf. Is Daddy asleep?", 'hcorrf', NIGHT, (600, 700, 1.7, 1.9, 0, 0), [Y(500, 1040, 1.5, 'stand', 0, 'soft'), LO(520, 1000, .8, 'hold', 0, 'sad')], voice='pip', au=au(sad=1, wind=.4), gap=.5)
V("Yes, sweetheart. He's the best guard in the whole hotel.", 'hcorrf', NIGHT, (1300, 720, 1.7, 1.9, 0, 0), [ID(1300, 1040, 1.5, 'stand', 1, 'sad')], voice='idris', au=au(sad=1, warm=.5, wind=.3), gap=.8)
CARD(C(t='day', n=30), 1.0)

# ================= DAY 30 — THE ROAD =================
V("Day thirty. At dawn, the ploughs break through, orange lights flashing in the snow.", 'hext', DAY, (960, 640, 1.0, 1.2, 0, 0), [Y(900, 1020, 1.0, 'stand', 0, 'soft'), ID(1040, 1020, 1.0, 'stand', 0, 'soft'), LO(970, 1020, .65, 'stand', 0, 'soft')], fx=['snow'], au=au(engine=.8, wind=.6, warm=.5, riser=.4), day=30)
V("Lotte rides in the cab between you and Idris, wrapped in a blanket. She peels her last orange.", 'hext', DAY, (960, 760, 1.4, 1.6, 0, 0), [Y(900, 1020, 1.0, 'stand', 0, 'soft'), ID(1040, 1020, 1.0, 'stand', 0, 'soft'), LO(970, 1030, .65, 'stand', 0, 'soft')], au=au(warm=1, engine=.6))
V("Wait. Where did you get that? There's no fruit in this hotel.", 'hext', DAY, (960, 760, 1.7, 1.9, 0, 0), [ID(1040, 1020, 1.0, 'stand', 0, 'fear'), LO(970, 1030, .65, 'stand', 0, 'soft')], voice='idris', au=au(tension=.8, mystery=.8, silence=.3))
V("From the man in the wall. He leaves one in the hatch every night. Before you come.", 'hext', DAY, (970, 800, 2.1, 2.3, 0, 0), [LO(970, 1030, .65, 'stand', 0, 'soft')], voice='pip', au=au(sting=1, mystery=1, hb=.8, silence=.4), gap=.7)
V("You pass the cellar on the way out. The valve you broke has been turned. Fully open.", 'hboilh', NIGHT, (960, 600, 1.1, 1.3, 0, 0), [Y(220, 1040, 1.4, 'stand', 0, 'fear')], au=au(tension=1, hum=.6, mystery=1, hb=.8))
V("And in the frost on the wheel, a handprint. Melted. Still warm.", 'hboilh', NIGHT, (1000, 560, 1.6, 2.0, 0, 0), au=au(sting=1, silence=.5, hb=1, drip=.6), flash='white', gap=.6)
V("Sixty frozen guests. Sixty-one on the register. And on the third floor, one window is glowing warm.", 'hextl', NIGHT, (960, 520, 1.1, 1.5, 0, 0), fx=['snow'], au=au(tension=1, wind=.8, sting=1, mystery=1, hb=1, drop_after=1), gap=.8)
CARD(C(t='title', a='TO BE CONTINUED'), 2.5, au(hit=.8, drop=1))
