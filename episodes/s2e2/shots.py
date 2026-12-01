# S2E2 — "Zombie Outbreak: 30 Days Trapped In A Cable Car"
def A(k, x, y=1000, s=1, p='stand', f=0, e=None, mv=0, **kw):
    d = dict(k=k, x=x, y=y, s=s, p=p, f=f, mv=mv); d.update(kw)
    if e: d['e'] = e
    return d
Y = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('you', x, y, s, p, f, e, **k)
W = lambda x, y=1000, s=1, p='stand', f=0, e=None, **k: A('walt', x, y, s, p, f, e, **k)
Z = lambda x, y=1000, s=1, p='shamble', f=1, v=0, **k: A('inf', x, y, s, p, f, None, v=v, **k)
def fc(a, z=2.4, z1=None, shake=0, dx=0):
    return dict(cam=(a['x'] + dx, a['y'] - 210 * a['s'] + 40, z, z1 or z * 1.08, 0, 0, shake), actors=[a])
S = []
def V(text, env, light='brnight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), au=None, voice='nar', card=None, gap=.3, fc_=None, cuts=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(text=text, env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card, au=au or {}, gap=gap, voice=voice)
    if cuts: d['cuts'] = cuts
    d.update(kw); S.append(d)
def CUT(env=None, light='brnight', cam=(960, 540, 1, 1.08, 0, 0), actors=(), fx=(), card=None, fc_=None, **kw):
    if fc_: cam = fc_['cam']; actors = list(fc_['actors']) + list(actors)
    d = dict(env='card' if card else env, light='' if card else light, cam=list(cam if not card else (960, 540, 1, 1, 0, 0)), actors=list(actors), fx=list(fx), card=card); d.update(kw); return d
def CARD(c, dur=2.0, au=None, **kw):
    d = dict(text=None, dur=dur, env='card', card=c, cam=[960, 540, 1, 1, 0, 0], actors=[], fx=[], light='', au=au or {'hit': .8, 'drop': 1}, gap=0); d.update(kw); S.append(d)
C = lambda **k: k
wat = lambda L: ['WATER', L, ' L', 'bottle', min(10, max(1, int(L / 2)))]
SUP = lambda day, rows, note=None, instant=0: C(t='sup', day=day, rows=rows, note=note, instant=instant)
R = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('ruth', x, y, s, p, f, e, **k)
F = lambda x, y=1000, s=1.0, p='stand', f=0, e='soft', **k: A('finn', x, y, s, p, f, e, **k)
FZ = lambda x, y=1000, s=1.0, v=0, p='still', **k: Z(x, y, s, p, 1, v=v, fz=1, **k)
def fcz(a, z=2.6, z1=None):
    return dict(cam=(a['x'], a['y'] - 190 * a['s'], z, z1 or z * 1.08, 0, 0, 0), actors=[a])
SX, SW, SL, SK = 'sext', 'swin', 'slobby', 'skit'
D, N, FR, RD = 'sday', 'snight', 'sfire', 'sred'
FROZEN = [FZ(1250, 880, .65, 9), FZ(1600, 880, .7, 7), FZ(1400, 890, .7, 8), FZ(1060, 900, .75, 6), FZ(980, 1010, 1.0, 0), FZ(1150, 960, .9, 1),
          FZ(1320, 1020, 1.05, 2), FZ(1500, 950, .85, 3), FZ(1680, 1010, 1.0, 4), FZ(1820, 970, .9, 5)]
FROZEN_D = FROZEN
FAR = [Z(1300 + i * 90, 835 + (i % 2) * 14, .38, 'shamble', 1, v=i, mv=-20) for i in range(8)]
SIX = lambda x0, mv: [Z(x0 + i * 90, 1000 + (i % 2) * 20, 1.0, 'shamble', 1, v=i, mv=mv) for i in range(6)]
SNOW = ['snow']; BLIZ = ['blizz']
CB, CO, CR, CS, CT, CC, CK = 'ccab', 'cout', 'croof', 'cstn', 'ctop', 'cctrl', 'cout'
CAB = (1130, 560)
def inside(z0=1.0, z1=1.08, x=960, y=600, sh=0, dy=0):  # camera inside the cabin
    return (x, y, z0, z1, 0, dy, sh)
YR = lambda: [Y(560, 1000, 1.25, 'stand', 0, 'fear'), R(960, 1000, 1.25, 'stand', 0, 'det'), F(1360, 1000, 1.25, 'stand', 1, 'soft')]
def huddle(e='soft', pose='sleep'):
    return [Y(640, 1010, 1.2, pose, 0, e), R(960, 1010, 1.2, pose, 0, e), F(1280, 1010, 1.2, pose, 0, e)]
def foodrows(L, cal):
    return [['FOOD', cal, ' cal', 'can', max(1, min(10, int(cal / 13500)))], wat(L)]

# ================= COLD OPEN — DAY 60, 12:07 =================
V("Your hand is frozen to the glass. And the whole cabin just shook.", CB, 'sday', inside(1.0, 1.12, 960, 560, 3), [Y(520, 1000, 1.25, 'stand', 0, 'fear')], fx=['climb', 'snow'], cn=1, cd=900, cw=0, au={'tension': .9, 'wind': .9, 'hit': .6, 'strain': .5})
V("You're forty-two meters above the snow, in a glass box hanging from one steel cable. And outside, the dead are climbing it.", CO, 'sday', (1000, 520, 1.0, 1.35, 0, 0), fx=['climb', 'snow'], cn=8, cd=260, ca=1, au={'tension': .9, 'wind': .8, 'groan': .5, 'mystery': .5})
V("Thirty days. One cable car. And no way down.", CO, 'sday', (1130, 560, 1.8, 2.2, 0, 0), fx=['climb', 'snow'], cn=8, cd=200, ca=1, au={'tension': 1, 'wind': .8, 'riser': .5})
V("They wake at minus ten. Right now, it's minus nine.", 'card', card=C(t='therm', title='THE LINE', from_=-12, temp=-9, note='ONE MORE DEGREE'), au={'tension': 1, 'hb': .8, 'pops': 1})
V("The nearest one is almost at the cabin. Frost is cracking off his fingers, one by one.", CO, 'sday', (1010, 540, 3.0, 3.4, 0, 0), fx=['climb', 'snow'], cn=8, cd=96, ca=1, au={'tension': 1, 'hb': 1, 'wind': .6, 'groan': .6})
V("And then, under your feet, the cable begins to move.", CB, 'sday', inside(1.1, 1.3, 960, 560, 4), [Y(520, 1000, 1.25, 'stand', 0, 'fear'), R(960, 1000, 1.25, 'stand', 0, 'fear'), F(1360, 1000, 1.25, 'stand', 1, 'fear')], fx=['climb', 'snow'], cn=8, cd=120, ca=1, au={'tension': 1, 'strain': 1, 'hit': .8, 'riser': .8}, gap=.5, flash='white')
V("Who started it? And how did you ever end up trapped up here?", CB, 'sred', fc_=fc(Y(560, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.7, flash='red')
CARD(C(t='title', a='30 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 30 — THE VOICE =================
V("Day thirty. Minus twenty-two. You're one of three survivors in a ski lodge: you, Ruth from ski patrol, and Finn, nineteen, who ran the lifts.", SL, N, (960, 700, 1.1, 1.25, 0, 0), [Y(640, 1000, 1.0, 'stand', 0, 'fear'), R(960, 1000, 1.0, 'stand', 0, 'det'), F(1280, 1000, 1.0, 'stand', 1, 'soft')], au={'tension': .5, 'wind': .6}, day=30)
V("Out in the valley, the infected freeze solid below minus ten. Above it, they wake. That cold is the only reason you're alive.", SX, N, (1000, 700, 1.3, 1.5, 0, 0), FROZEN[:6], fx=BLIZ, au={'tension': .8, 'wind': .9, 'mystery': .5})
V("Tonight the patrol radio crackled. A calm woman's voice, and she knew all three of your names.", SL, N, (700, 760, 1.5, 1.7, 0, 0), [Y(640, 1000, 1.0, 'radio', 0, 'fear'), R(900, 1000, 1.0, 'stand', 1, 'fear')], au={'tension': .9, 'static': .8, 'hb': .7})
V("The valley thaws on day forty-five. All of it, at once. Take the gondola up the mountain before then. It's still running.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), voice='summit', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .6})
V("Finn knows the gondola. Eight towers. Two point six kilometers. Eleven minutes to the top.", 'card', card=C(t='cline', title='THE GONDOLA · SILVERPEAK'), voice='finn', au={'tension': .6, 'pops': 1})
V("At two-thirty, you walk to the station. Forty frozen infected watch you pass.", CS, N, (1000, 700, 1.2, 1.4, 0, 0), [Y(500, 1000, 1.0, 'crouchwalk', 0, 'fear', mv=30), R(380, 1000, 1.0, 'crouchwalk', 0, 'det', mv=30), F(260, 1000, 1.0, 'crouchwalk', 0, 'fear', mv=30), FZ(1250, 960, 1.0, 1), FZ(1500, 980, 1.0, 2), FZ(800, 970, .9, 3)], fx=BLIZ, au={'tension': .9, 'stepssoft': .8, 'wind': .9})
V("The last cabin is number nine. Red paint, a frosted window, and a steel crate under the bench.", CB, N, inside(1.0, 1.1, 960, 620), YR(), au={'tension': .6, 'hum': .4, 'mystery': .5})
V("Finn throws the lever. The cable groans. And the mountain starts to slide past the glass.", CB, N, inside(1.0, 1.15, 960, 560, 2), YR(), fx=['climb'], cn=0, au={'tension': .7, 'strain': .9, 'engine': .5, 'riser': .5})
V("Minute six. Tower four. And the engine coughs.", CO, N, (1130, 560, 1.4, 1.7, 0, 0, 4), au={'tension': .9, 'engine': .8, 'hit': .6, 'strain': .6})
V("Then it dies. Silence. The cabin swings once, twice, and stops.", CO, N, (1130, 560, 1.7, 1.9, 0, 0, 6), au={'tension': 1, 'silence': .7, 'drop': 1, 'wind': .5}, gap=.8)
V("Forty-two meters above the snow. Eleven hundred meters from the top. Fifteen hundred from the bottom.", 'card', card=C(t='cline', title='STOPPED AT TOWER FOUR'), au={'tension': .9, 'pops': 1, 'riser': .5})
V("The emergency drive is a button, inside the station. And nobody is at the station.", CB, N, fc_=fc(F(1360, 1000, 1.25, 'stand', 1, 'fear'), 2.4, 2.6), voice='finn', au={'tension': .9, 'wind': .8, 'hb': .6}, gap=.6)
CARD(C(t='day', n=31), 1.4)

# ================= DAY 31 — THE CRATE =================
V("Day thirty-one. Minus twenty-four inside the cabin. Your breath freezes on the ceiling.", CB, N, inside(1.0, 1.1, 960, 620), huddle('sad'), fx=['snow'], au={'tension': .5, 'wind': .8, 'sad': .5}, day=31)
V("Ruth cracks the crate open with her ice axe. Stenciled on the lid: SUMMIT SUPPLY.", CB, 'sdusk', inside(1.2, 1.4, 1100, 700), [R(1200, 1000, 1.3, 'kneel', 1, 'det'), Y(760, 1000, 1.3, 'stand', 0, 'fear')], au={'tension': .7, 'hit': .6, 'strain': .5})
V("Ninety ration bars. Fifteen hundred calories each. And on top, a note, in careful handwriting.", 'card', card=C(t='loot', title='THE CRATE', items=[['can', '90 RATION BARS'], ['drop', 'FOIL BLANKETS'], ['flame', 'NO STOVE']], note='135,000 CALORIES'), au={'tension': .6, 'pops': 1})
V("If you are reading this, the lift has stopped. Don't cut the rope. Don't climb down. Wait for me. S.", 'card', card=C(t='bnote', lines=['DO NOT CUT', 'THE ROPE.', 'DO NOT CLIMB DOWN.', 'WAIT FOR ME. — S.'], type=1, red=1), voice='summit', au={'tension': 1, 'mystery': 1, 'riser': .6})
V("She knew the lift would stop. Whoever S is, she planned this.", CB, N, fc_=fc(Y(560, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': .9, 'hb': .7, 'mystery': .8}, gap=.6)
V("First problem: food.", 'card', card=C(t='prob', n=1, icon='can', a='FOOD', b='Ninety bars. No way to get more.'), au={'tension': .7, 'hit': .8})
V("In this cold, you burn thirty-eight hundred calories a day. A bar gives fifteen hundred. The gap comes out of you.", 'card', card=C(t='math', title='THE GAP', lines=['BURN 3,800 · EAT 1,500', ['= 2,300 A DAY FROM YOU', '#c33a2f', 100], '30 DAYS = 69,000 CAL = 9 KG EACH']), au={'tension': .8, 'pops': 1})
V("But ninety bars, three a day, is exactly thirty days. The last bar is for day sixty.", 'card', card=C(t='math', title='THE COUNTDOWN', lines=['135,000 ÷ 4,500', ['= 30 DAYS', '#c33a2f', 130], 'LAST BAR: DAY 60']), au={'tension': .8, 'pops': 1, 'riser': .4})
V("Rule one. One bar each, at noon. Not a crumb more.", 'card', card=C(t='rule', n=1, icon='can', a='ONE BAR, AT NOON', b='Three a day. No exceptions.'), au={'tension': .7, 'hit': .8})
V("Rule two. Three in one pile, under every blanket. And one person always awake.", 'card', card=C(t='rule', n=2, icon='bed', a='ONE PILE · ONE WATCH', b='Body heat is the only heater'), au={'tension': .6, 'hit': .6})
V("Rule three. No noise. A steel cable carries sound like a phone line, straight down to the tower, and the frozen crowd around it.", 'card', card=C(t='rule', n=3, icon='skull', a='NO NOISE', b='The cable is a phone line'), au={'tension': .8, 'hit': .8})
CARD(C(t='day', n=35), 1.4)

# ================= DAY 35 — WATER =================
V("Second problem: water. Six liters a day, and every drop is ice.", 'card', card=C(t='prob', n=2, icon='drop', a='WATER', b='6 liters a day. All of it ice.'), au={'tension': .7, 'hit': .8}, day=35)
V("Ruth clips her harness to the hanger arm and climbs out through the roof hatch, forty-two meters over the snow.", CR, 'sday', (960, 700, 1.1, 1.25, 0, 0, 2), [R(960, 860, 1.2, 'crouch', 0, 'det')], fx=['snow'], au={'tension': .8, 'wind': .9, 'strain': .5})
V("A black ski bag of snow, lying in the sun, melts three liters a day. For free. The other three, you melt inside your jackets.", 'card', card=C(t='math', title='WATER MATH', lines=['SUN BAG: 3 L · FREE', ['JACKETS: 3 L = 315 CAL', '#c33a2f', 100], '6 liters a day']), au={'tension': .5, 'pops': 1})
V("On the roof, Ruth takes off her hat and lets the sun hit her face. Just one minute. Then she clips back in.", CR, 'sday', fc_=fc(R(960, 860, 1.2, 'stand', 0, 'soft'), 2.3, 2.5), fx=['snow'], au={'tension': .2, 'sad': .5, 'wind': .4, 'warm': .4}, gap=.7)
V("Day forty. Finn turns twenty. You can't sing, so you whisper it, over one ration bar with a toothpick in it.", CB, N, (960, 760, 1.4, 1.55, 0, 0), [F(1280, 1000, 1.25, 'sit', 1, 'soft'), Y(700, 1000, 1.25, 'stand', 0, 'soft'), R(960, 1000, 1.25, 'stand', 0, 'soft')], au={'tension': .2, 'warm': .8, 'sad': .5}, day=40, gap=.5)
V("It's the best party of my life, he says. He's lying. He's smiling anyway.", CB, N, fc_=fc(F(1280, 1000, 1.25, 'stand', 1, 'soft'), 2.5, 2.7), voice='finn', au={'tension': .2, 'warm': .8, 'sad': .6}, gap=.8)
V("Day forty-four. Clear sky. One more week, Finn says, and we're at the top. Hot chocolate. A real bed. Don't promise that, Ruth says.", CB, 'sday', fc_=fc(R(960, 1000, 1.25, 'stand', 0, 'sad'), 2.4, 2.6), au={'tension': .3, 'sad': .8}, gap=.7, day=44)
V("That night, the wind turns. A soft wind, from the south.", CO, 'snight', (1130, 560, 1.2, 1.4, 0, 0), fx=['gust'], au={'tension': .8, 'wind': 1, 'mystery': .6}, gap=.5)
CARD(C(t='day', n=45), 1.4)

# ================= DAY 45 — THE THAW =================
V("Day forty-five. The thaw.", 'card', card=C(t='therm', title='THE THAW', from_=-14, temp=3, note='THE VALLEY WAKES'), au={'tension': 1, 'hb': .8, 'riser': .8, 'hit': .6}, day=45)
V("Down in the valley, something spreads like wind across wheat. Forty thousand heads, lifting.", CO, 'sday', (1000, 780, 1.3, 1.5, 0, 0), fx=['snow'], au={'tension': 1, 'groan': 1, 'wind': .7, 'mystery': .6})
V("At the foot of tower four, three hundred of them turn their faces up. Toward the cabin.", CO, 'sday', (330, 800, 2.4, 2.8, 0, 0), fx=['snow'], au={'tension': 1, 'groan': .9, 'hb': 1})
V("Finn goes white. Tower four has a maintenance ladder. Up the leg. Along the arm. Onto the rope.", CB, 'sday', fc_=fc(F(1360, 1000, 1.25, 'stand', 1, 'fear'), 2.4, 2.6), voice='finn', au={'tension': 1, 'hb': .9}, gap=.5)
V("Day forty-seven. The first one reaches the top of the tower. He's slow. But he has nothing else to do.", CO, 'sday', (330, 700, 2.2, 2.5, 0, 0), fx=['snow'], au={'tension': 1, 'groan': .8, 'stepssoft': .5, 'hb': .8}, day=47)
V("He steps onto the cable. And swings, hand over hand, toward you. Sixty meters. Fifty-five.", CO, 'sday', (780, 560, 1.5, 1.7, 0, 0), fx=['climb', 'snow'], cn=1, cd=480, ca=1, au={'tension': 1, 'hb': 1, 'strain': .5, 'wind': .6})
V("Then three o'clock comes. The sun drops behind the ridge. Minus eleven. And he freezes mid-rope, hanging by one hand.", CO, 'sdusk', (780, 560, 1.5, 1.7, 0, 0), fx=['climb', 'snow'], cn=1, cd=440, cw=0, au={'tension': .9, 'wind': .8, 'silence': .3}, gap=.6)
V("They wake between eleven and three. They move closer. Then they freeze where they hang.", 'card', card=C(t='math', title='THE WINDOW', lines=['AWAKE 11:00 – 15:00', ['FROZEN THE REST', '#2a6ab0', 100], 'EACH DAY: 5 METERS CLOSER']), au={'tension': .8, 'pops': 1})
CARD(C(t='day', n=49), 1.4)

# ================= DAY 49 — PLAN ONE =================
V("Day forty-nine. Six of them hang on the cable. You have to knock them off.", CO, 'sday', (850, 560, 1.4, 1.6, 0, 0), fx=['climb', 'snow'], cn=6, cd=240, cw=0, au={'tension': .8, 'wind': .8}, day=49)
V("Ruth climbs up with the avalanche shovel and swings at the rope. Once. Twice. Rule three, forgotten for one second.", CR, 'sday', (960, 560, 1.15, 1.3, 0, 0, 5), [R(960, 860, 1.3, 'push', 0, 'fear')], fx=['climbroof', 'snow'], cn=5, cd=420, cw=0, au={'tension': 1, 'hit': 1, 'strain': .9, 'wind': .8})
V("Three of them fall. Forty-two meters. You hear it. And the shovel goes down with them.", CO, 'sday', (780, 760, 1.4, 1.6, 0, 0), fx=['snow'], au={'tension': 1, 'hit': .9, 'drop_after': 1, 'silence': .4}, gap=.7)
V("But the sound runs down the cable. And at the foot of the tower, every head turns at once.", CO, 'sred', (330, 800, 2.4, 2.8, 0, 0), fx=['snow'], au={'tension': 1, 'groan': 1, 'hb': 1, 'riser': .8}, flash='red')
V("Eleven bodies on the rope. Nearly a ton of ice. And the cabin has started to slide a meter a day, toward them.", 'card', card=C(t='math', title='THE WEIGHT', lines=['11 BODIES ≈ 825 KG', ['CABIN SLIDES 1 m A DAY', '#c33a2f', 100], 'TOWARD THE TOWER']), au={'tension': .9, 'pops': 1, 'strain': .6})
CARD(C(t='day', n=55), 1.4)

# ================= DAY 55 — PLAN TWO =================
V("Day fifty-five. Plan two. Ruth's rescue rope is forty-five meters. Just long enough to reach the snow.", CB, N, (960, 700, 1.2, 1.4, 0, 0), [R(1000, 1000, 1.25, 'stand', 0, 'det'), F(1360, 1000, 1.25, 'stand', 1, 'soft'), Y(600, 1000, 1.25, 'hold', 0, 'det')], au={'tension': .7, 'wind': .7}, day=55)
V("Three in the morning. Minus twenty-three. Finn goes down first, because he's the lightest.", CB, N, fc_=fc(F(1360, 1000, 1.25, 'stand', 1, 'fear'), 2.3, 2.5), fx=['snow'], au={'tension': .9, 'wind': 1, 'hb': .7}, gap=.5)
V("Forty-two meters down, into a forest of frozen infected. His boots touch the snow. Six of them are within three meters.", CS, 'snight', (1000, 740, 1.5, 1.7, 0, 0), [F(1000, 1000, 1.0, 'crouchwalk', 0, 'fear'), FZ(850, 990, 1.0, 1), FZ(1160, 1000, 1.0, 2), FZ(1300, 980, 1.0, 3), FZ(700, 1010, 1.0, 4)], fx=BLIZ, au={'tension': 1, 'wind': 1, 'hb': 1, 'stepssoft': .6})
V("His body is thirty-seven degrees. Four minutes, and they thaw. The nearest one's eyelid twitches.", 'card', card=C(t='math', title='FOUR MINUTES', lines=['37 °C VS −23 °C', ['THAW: 4 MINUTES', '#c33a2f', 100], 'the nearest eyelid just moved']), au={'tension': 1, 'pops': 1, 'tick': 1, 'riser': .8})
V("Pull! You and Ruth haul with everything you have. Finn comes up, hand over frozen hand.", CB, N, (960, 700, 1.1, 1.3, 0, 3), [R(1000, 1000, 1.25, 'pull', 0, 'fear'), Y(640, 1000, 1.25, 'pull', 0, 'fear')], au={'tension': 1, 'strain': 1, 'run': .5, 'hb': 1}, voice='ruth')
V("He makes it. Two fingers are white with frostbite. And there is no way down. Not for anyone.", CB, N, (1180, 800, 1.5, 1.7, 0, 0), [F(1280, 1010, 1.25, 'sleep', 0, 'sad'), R(1000, 1000, 1.25, 'kneel', 1, 'fear')], au={'tension': .7, 'sad': .8, 'wind': .8}, gap=.7)
V("Twenty-seven thousand calories left. Six days. And the nearest climber is twenty-seven meters out.", 'card', card=SUP(55, foodrows(0, 27000), 'DAY 55 · 6 DAYS OF BARS LEFT'), au={'tension': .8, 'pops': 1})
CARD(C(t='day', n=58), 1.4)

# ================= DAY 58 — THE VOICE AGAIN =================
V("Day fifty-eight. Minus twenty-one. And the radio crackles awake.", CB, N, (700, 760, 1.5, 1.7, 0, 0), [Y(560, 1000, 1.25, 'radio', 0, 'fear'), R(960, 1000, 1.25, 'stand', 1, 'fear')], au={'tension': .9, 'static': .8, 'hb': .8, 'riser': .5}, day=58)
V("Day sixty. Twelve forty. I start the engine. Tie yourselves to the bench. And whatever you do, don't look down.", 'card', card=C(t='dradio', mode='voice', ch='UNKNOWN'), voice='summit', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .8})
V("Finn does the math on the frosted glass. Five meters a day. The nearest climber reaches the cabin at twelve thirty-five on day sixty. Five minutes before she starts the engine.", 'card', card=C(t='math', title='FINN\'S MATH', lines=['12 m LEFT ÷ 5 m A DAY', ['= 12:35, DAY 60', '#c33a2f', 110], 'engine starts at 12:40']), au={'tension': .9, 'pops': 1, 'riser': .5})
CARD(C(t='day', n=60), 1.4)

# ================= DAY 60 — THE CLIMAX =================
V("Day sixty. Twelve twenty. You tie each other to the bench with ski straps. Nobody says a word.", CB, 'sday', inside(1.0, 1.1, 960, 620), [Y(640, 1000, 1.25, 'sit', 0, 'fear'), R(960, 1000, 1.25, 'sit', 0, 'fear'), F(1280, 1000, 1.25, 'sit', 1, 'fear')], fx=['climb', 'snow'], cn=11, cd=100, cw=0, au={'tension': 1, 'wind': .8, 'hb': .8, 'tick': .6}, day=60)
V("Twelve-thirty. The sun hits the glass. Minus nine. And the first climber opens his eyes.", CO, 'sday', (1040, 540, 3.2, 3.6, 0, 0), fx=['climb', 'snow'], cn=11, cd=86, ca=1, au={'tension': 1, 'hb': 1, 'groan': .8, 'riser': .8}, gap=.4)
V("His face is against the window, a hand's width from yours. Frost cracks off his lips.", CB, 'sday', (1000, 520, 1.5, 1.8, 0, 0, 3), [Y(560, 1000, 1.25, 'scared', 0, 'fear'), Z(1250, 790, 1.5, 'climb', 1, v=2)], fx=['snow'], au={'tension': 1, 'hb': 1, 'groan': 1, 'silence': .3}, gap=.3)
V("And then, the cable jerks.", CB, 'sday', (960, 560, 1.1, 1.3, 0, 0, 10), YR(), fx=['snow'], au={'tension': 1, 'strain': 1, 'hit': 1, 'riser': 1}, flash='white', gap=.1)
V("The cabin lurches uphill. The climber loses one hand. Then two. And he drops away into the white.", CO, 'sday', (1130, 580, 1.4, 1.8, 0, 0, 8), fx=['climb', 'snow'], cn=11, cd=100, ca=1, au={'tension': 1, 'strain': 1, 'groan': .8, 'wind': 1})
V("But the rest are riding the rope with you, hanging on as the cable moves.", CO, 'sday', (950, 540, 1.3, 1.5, 0, 0, 5), fx=['climb', 'snow'], cn=10, cd=240, cw=1, ca=0, au={'tension': 1, 'strain': .8, 'groan': .6, 'wind': .8})
V("Tower five is coming. And Finn screams the one thing you forgot. At every tower, the rope runs over a row of steel wheels.", CB, 'sday', fc_=fc(F(1280, 1000, 1.25, 'sit', 1, 'fear'), 2.2, 2.5), voice='finn', au={'tension': 1, 'strain': .9, 'hb': 1, 'riser': .6}, gap=.2)
V("We ride under the rope! They ride on top!", CB, 'sday', fc_=fc(F(1280, 1000, 1.25, 'sit', 1, 'fear'), 2.7, 3.0), voice='finn', au={'tension': 1, 'strain': 1, 'hit': .6}, gap=.2)
V("The cabin roars through the tower. Behind you, the wheels sweep them off the rope, one by one.", CO, 'sday', (1700, 330, 1.6, 2.0, 0, 0, 9), fx=['snow'], au={'tension': 1, 'strain': 1, 'hit': 1, 'groan': .6, 'wind': 1, 'riser': .5}, flash='white')
V("Then, nothing. Blue sky. A clean cable. And the cabin gliding the last few hundred meters.", CO, 'sday', (1500, 300, 1.2, 1.4, 0, 0), fx=['snow'], au={'tension': .4, 'wind': .5, 'engine': .4, 'mystery': .5}, gap=.8)
V("Finn is crying and laughing at once. Ruth hasn't let go of your hand. The last bar is still in your pocket.", CB, 'sday', (960, 740, 1.3, 1.5, 0, 0), [Y(640, 1000, 1.25, 'sit', 0, 'soft'), R(960, 1000, 1.25, 'sit', 0, 'soft'), F(1280, 1000, 1.25, 'sit', 1, 'soft')], au={'tension': .2, 'warm': .9, 'sad': .5}, gap=.8)

# ================= THE TOP STATION =================
V("The cabin slides into a dark concrete hall. The cable stops. The first quiet in thirty days.", CT, N, (960, 620, 1.1, 1.25, 0, 0), [Y(500, 1000, 1.0, 'stand', 0, 'fear'), R(700, 1000, 1.0, 'stand', 0, 'det'), F(300, 1000, 1.0, 'limp', 0, 'sad')], au={'tension': .7, 'silence': .5, 'wind': .5, 'hum': .3})
V("Empty. A chair, pushed back. And on the wall, a log, written in pencil.", CC, N, (400, 340, 1.4, 1.6, 0, 0), [Y(900, 1000, 1.0, 'stand', 0, 'fear')], au={'tension': .8, 'mystery': .8, 'hum': .4})
V("Day thirty-one, two forty-one. Stopped by hand. Day sixty, twelve forty. Started by hand.", 'card', card=C(t='bnote', lines=['D31  02:41', 'STOPPED BY HAND', 'D60  12:40', 'STARTED BY HAND'], type=1, red=1), au={'tension': 1, 'hit': .8, 'mystery': 1, 'riser': .6})
V("The engine never failed. Somebody pressed stop the night you left, and kept you up there for thirty days.", CC, N, fc_=fc(Y(900, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'hb': .8, 'mystery': .8}, gap=.6)
V("On the desk, a mug. And the steam is still rising from it.", CC, N, (1650, 640, 2.6, 3.0, 0, 0), fx=['mugsteam'], au={'tension': 1, 'riser': .8, 'silence': .4, 'mystery': .8}, gap=.6)
V("Whoever started the lift was standing right here. And out the back door, footprints lead up the mountain.", CT, 'sred', (1250, 640, 1.6, 1.9, 0, 0), au={'tension': 1, 'wind': .7, 'hb': 1, 'drop_after': 1}, gap=.8)
V("So why did she keep you in that cabin for thirty days? And what did she need the valley to do first?", CC, 'sred', fc_=fc(Y(900, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: a frozen radio station, and the footprints that only go up.", 'card', card=C(t='title', a='NEXT · THE RADIO STATION'), au={'tension': .5, 'mystery': 1})
V("Would you have swung the shovel, knowing the noise would wake the tower? Tell me below. And subscribe, so you're here when we reach the radio station.", 'card', card=C(t='chalk', msg=['WOULD YOU', 'HAVE SWUNG IT?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
