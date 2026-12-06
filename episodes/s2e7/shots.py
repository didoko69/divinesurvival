# S2E7 — "Zombie Outbreak: 30 Days Trapped In A Mountain Hut"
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
R = lambda x, y=1000, s=1.0, p='stand', f=0, e='det', **k: A('ruth', x, y, s, p, f, e, **k)
F = lambda x, y=1000, s=1.0, p='stand', f=0, e='soft', **k: A('finn', x, y, s, p, f, e, **k)


# ---------- S2E7 helpers ----------
BN = lambda x, y=1000, s=1.1, p='stand', f=0, e='det', **k: A('bran', x, y, s, p, f, e, **k)
NI = lambda x, y=1000, s=1.05, p='stand', f=0, e='fear', **k: A('nina', x, y, s, p, f, e, **k)
HD, HI, HX, HXC, HW = 'hdoor', 'hdoori', 'hext', 'hextc', 'hin'
FR = lambda x, y=1000, s=1.0, p='shamble', v=0, **k: Z(x, y, s, p, 0, v, fz=1, **k)
WARM, NIGHT, DUSK, DAYL = 'hwarm', 'snight', 'sdusk', 'sday'
SX = dict(sx=1410, sy=720)

# ================= COLD OPEN — DAY 13 =================
V("Two knocks on the door. Slow. Polite. The signal for a survivor.", HI, NIGHT, (960, 640, 1.25, 1.4, 0, 0), [Y(500, 1010, 1.5, 'stand', 0, 'fear'), BN(1480, 1010, 1.5, 'stand', 1, 'fear')], au={'tension': 1, 'knock1': 1, 'hb': .8, 'sting': .6, 'wind': .4})
V("Thirty days trapped in a mountain hut. And on day thirteen, someone wants in.", HI, NIGHT, (800, 700, 1.4, 1.6, 0, 0), [Y(520, 1010, 1.5, 'hold', 0, 'fear')], au={'tension': 1, 'mystery': .8, 'riser': .4, 'wind': .4})
V("Your hand is on the bar. Then you see the window.", HW, WARM, (770, 480, 1.3, 1.6, 0, 0), [Y(560, 1000, 1.15, 'stand', 0, 'fear')], fx=['wstove'], **SX, au={'tension': 1, 'silence': .6, 'hb': .9})
V("A grey hand. Flat against the frosted glass.", 'hwin', WARM, (960, 560, 1.0, 1.1, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1}, flash='white')
V("It knocks. Twice. Exactly like the code.", 'hwin2', WARM, (960, 560, 1.05, 1.15, 0, 0), au={'tension': 1, 'knock1': 1, 'hb': 1, 'wind': .5})
V("For thirteen days, the dead only pounded. So who taught them to knock?", HW, WARM, fc_=fc(BN(1100, 1000, 1.2, 'stand', 0, 'fear'), 2.2, 2.4), fx=['wstove'], **SX, au={'tension': 1, 'mystery': 1, 'drop_after': 1}, gap=.6)
CARD(C(t='title', a='13 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 1 =================
V("Day one. The outbreak reaches the valley while you're hiking the ridge, on your day off.", 'cout', DAYL, (960, 700, 1.0, 1.15, 0, 0), [Y(760, 900, .8, 'walk', 0, 'det', mv=60)], fx=['snow'], au={'tension': .5, 'wind': .6, 'crowdpanic': .3}, day=1)
V("Then the blizzard. Minus twenty-two. Wind that knocks you flat. You can't see your own boots.", 'cout', DUSK, (960, 700, 1.1, 1.25, 0, 0, 4), [Y(560, 1000, .75, 'walk', 0, 'fear', mv=40)], fx=['blizz', 'whiteout'], au={'tension': .9, 'wind': 1, 'storm': .8, 'hb': .5})
V("You walk into a stone wall. A door. It opens one inch.", HXC, DUSK, (1300, 720, 1.5, 1.7, 0, 0, 3), [Y(1140, 1000, .9, 'push', 0, 'fear')], fx=['blizz', 'whiteout'], au={'tension': .8, 'wind': 1, 'doorslide': .6})
V("An old man grabs your scarf, pulls you inside, and drops the bar behind you.", HW, DUSK, (960, 600, 1.1, 1.2, 0, 0), [Y(520, 1000, 1.1, 'scared', 0, 'fear'), BN(380, 1000, 1.15, 'stand', 0, 'det')], au={'tension': .7, 'slam': .8, 'wind': .3, 'silence': .5})
V("His name is Bran. Seventy-one. A shepherd. Fifty summers in this hut.", HW, DUSK, fc_=fc(BN(1100, 1000, 1.2, 'stand', 0, 'det'), 2.3, 2.5), au={'tension': .4, 'warm': .5})
V("Through the window, shapes in the snow. Standing perfectly still.", 'hwin0', DUSK, (960, 560, 1.0, 1.08, 0, 0), au={'tension': .8, 'mystery': .8, 'wind': .5})
V("Eleven hikers. Frozen white to the shoulders. The storm caught them on the terrace.", HX, NIGHT, (500, 800, 1.3, 1.45, 0, 0), au={'tension': .9, 'hb': .7, 'wind': .6, 'riser': .4})
V("Below minus ten, the infected freeze solid. Above it, they wake. Outside, it's minus twenty-two.", 'card', card=C(t='therm', title='THE TERRACE', from_=-8, temp=-22, note='THEY FREEZE BELOW −10 · THEY WAKE WHEN WARM'), au={'tension': .7, 'pops': 1})
V("Bran lights the stove. The first warmth in days. Your fingers burn as they thaw.", HW, WARM, (1250, 780, 1.3, 1.45, 0, 0), [Y(1120, 1000, 1.1, 'crouch', 1, 'soft'), BN(1260, 1000, 1.15, 'crouch', 1, 'soft')], fx=['wstove'], **SX, au={'tension': .2, 'warm': 1, 'campfire': .6})
V("Four minutes later, the frost on the window begins to melt. A small, clear circle.", 'hwin0', WARM, (960, 560, 1.05, 1.2, 0, 0), au={'tension': .9, 'drip': .8, 'hb': .6})
V("On the other side of the glass, a finger moves.", 'hwin', WARM, (960, 600, 1.2, 1.5, 0, 0), au={'tension': 1, 'silence': .5, 'sting': 1, 'hb': 1}, flash='white')
V("Bran throws snow into the stove. Hiss. Steam. The glow dies.", HW, DUSK, (1300, 760, 1.4, 1.5, 0, 0), [BN(1260, 1000, 1.15, 'push', 1, 'fear'), Y(1100, 1000, 1.1, 'scared', 0, 'fear')], au={'tension': .9, 'water': 1, 'hit': .6, 'hb': .7})
V("Rule one. Shutter first. Then fire. Two hours a day, never more.", 'card', card=C(t='rule', n=1, icon='flame', a='SHUTTER FIRST. THEN FIRE.', b='Two hours a day. Never more.'), au={'tension': .6, 'hit': .8})
V("Cheese, flour, potatoes. One hundred ninety thousand calories. Two people. Thirty-one days.", 'card', card=SUP(1, [['FOOD', 190000, ' cal', 'bar', 10], ['FIREWOOD', 60, ' logs', 'bar', 6]], 'BRAN\'S PANTRY · 3,000 CAL EACH A DAY'), au={'tension': .5, 'pops': 1})
V("That night, you lie awake. And you hear Bran tap the wall. Twice. Softly.", HW, NIGHT, (1000, 700, 1.4, 1.55, 0, 0), [BN(1150, 1000, 1.15, 'stand', 0, 'soft'), Y(640, 1010, 1.05, 'sleep', 0, 'soft')], au={'tension': .4, 'knock1': .6, 'sad': .5, 'silence': .4})
V("Good night, Hanna.", HW, NIGHT, fc_=fc(BN(1150, 1000, 1.2, 'stand', 0, 'sad'), 2.5, 2.7), voice='bran', au={'tension': .2, 'sad': 1, 'warm': .3, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=4), 1.3)

# ================= DAY 4 =================
V("Day four. Fists on the door. Boom. Boom. Boom boom boom.", HI, NIGHT, (960, 640, 1.3, 1.35, 0, 0, 8), [Y(520, 1010, 1.5, 'scared', 0, 'fear')], au={'tension': 1, 'doorhits': 1, 'hb': 1, 'hit': .8}, day=4)
V("You reach for the bar. Bran's hand slams down over yours.", HI, NIGHT, (800, 720, 1.5, 1.6, 0, 0, 3), [Y(640, 1010, 1.5, 'hold', 0, 'fear'), BN(420, 1010, 1.5, 'push', 0, 'fear')], au={'tension': 1, 'hb': .9, 'slam': .5})
V("Fists. The dead pound. They never wait. Only a person knocks twice, and then breathes.", HI, NIGHT, fc_=fc(BN(1060, 1000, 1.2, 'stand', 0, 'det'), 2.3, 2.5), voice='bran', au={'tension': .8, 'silence': .5, 'mystery': .5})
V("Rule two. Two knocks, then wait. Anything else, you never open.", 'card', card=C(t='rule', n=2, icon='hand', a='TWO KNOCKS, THEN WAIT', b='Anything else: never open.'), au={'tension': .6, 'hit': .8})
V("It's the old code. Every shepherd's hut on this ridge uses it. Bran carves it into the door, in case a stranger comes.", HD, NIGHT, (960, 400, 1.2, 1.45, 0, 0), au={'tension': .3, 'scrape': .8, 'hammer': .3, 'wind': .5})
V("In the morning, you count the hikers through the crack. Eleven. But one of them has moved. He's standing on the step.", HX, DAYL, (1480, 880, 1.7, 1.9, 0, 0), [FR(1400, 1000, 1.1, 'shamble', 2)], au={'tension': 1, 'hb': .8, 'sting': .8, 'mystery': .8, 'wind': .5})
V("Who moved him? Bran says the wind. You don't believe him.", HW, DAYL, fc_=fc(Y(780, 1000, 1.15, 'stand', 0, 'det'), 2.3, 2.5), au={'tension': .7, 'mystery': 1, 'drop_after': 1}, gap=.6)
V("Day five. Two hours of stove is three logs. Sixty logs is twenty days of heat. You have thirty-one days to cover.", 'card', card=C(t='math', title='THE WOOD', lines=['60 LOGS ÷ 3 A DAY = 20 DAYS', 'FOOD LASTS 31 DAYS', ['11 DAYS WITHOUT A FIRE', '#c33a2f', 100]]), au={'tension': .7, 'pops': 1})
CARD(C(t='day', n=7), 1.3)

# ================= DAY 7 — HEART =================
V("Day seven. Bran bakes flatbread in the stove hour. Cheese melts on top. It's the best thing you've ever eaten.", HW, WARM, (1100, 800, 1.3, 1.45, 0, 0), [BN(1260, 1000, 1.15, 'crouch', 1, 'soft'), Y(900, 1010, 1.1, 'sit', 0, 'soft')], fx=['wstove'], **SX, au={'tension': .1, 'warm': 1, 'campfire': .5}, day=7)
V("He tells you about Hanna. Forty-four years in this hut. Last March, her heart simply got tired.", HW, WARM, fc_=fc(BN(1100, 1000, 1.2, 'stand', 0, 'sad'), 2.4, 2.6), fx=['wstove'], **SX, au={'tension': .1, 'sad': 1, 'warm': .5})
V("I say good night to her every night. Two taps on the wall. Forty-four years of habit. It's all my hands remember.", HW, WARM, (1000, 760, 2.2, 2.4, 0, 0), [BN(1100, 1000, 1.2, 'stand', 0, 'soft')], fx=['wstove'], **SX, voice='bran', au={'tension': .1, 'sad': 1, 'warm': .6}, gap=.6)
CARD(C(t='day', n=9), 1.3)

# ================= DAY 9 — PLAN ONE =================
V("Day nine. The wind drops. Plan one: walk down. Bran's knee won't make it, so you go alone, to the ridge, to look.", 'cout', DAYL, (960, 700, 1.1, 1.25, 0, 0), [Y(700, 900, .8, 'walk', 0, 'det', mv=80)], fx=['snow'], au={'tension': .4, 'wind': .5, 'stepssoft': .6}, day=9)
V("Down in the valley it's minus two. Every town that burned its furniture for heat woke up.", 'card', card=C(t='math', title='THE WAY DOWN', lines=['VALLEY: −2 °C · AWAKE', 'HUT: 2,050 m · −22 °C · ASLEEP', ['NOBODY WALKS DOWN', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1, 'crowdpanic': .5})
V("You climb back. Plan one is dead. This hut is the only cold, quiet place for twenty kilometers.", HX, DUSK, (1100, 800, 1.2, 1.3, 0, 0), [Y(1000, 1000, .9, 'walk', 0, 'sad', mv=40)], fx=['snow'], au={'tension': .5, 'sad': .8, 'wind': .5, 'drop_after': 1}, gap=.6)
CARD(C(t='day', n=11), 1.3)

# ================= DAY 11 — THE RADIO =================
V("Day eleven. Bran's old radio hisses. Then a girl whispers through the static.", 'card', card=C(t='radio', a='"…ANYONE NEAR HOHE ALM?"', b='SIGNAL 12 % · BATTERY 11 %'), au={'tension': .7, 'static': 1, 'mystery': .6}, day=11)
V("Is anyone near the Hohe Alm hut? I saw smoke. I'm alone. My battery is at eleven percent.", HW, NIGHT, (1150, 800, 1.5, 1.6, 0, 0), [Y(1050, 1010, 1.1, 'sit', 0, 'fear')], voice='nina', au={'tension': .8, 'static': 1, 'radio': .6})
V("Then the signal dies. You answer into dead static for an hour.", HW, NIGHT, fc_=fc(Y(1050, 1010, 1.1, 'sit', 0, 'sad'), 2.4, 2.6), au={'tension': .3, 'static': .6, 'sad': .8, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=13), 1.3)

# ================= DAY 13 — THE TWIST =================
V("Day thirteen. The stove hour. Two knocks on the door.", HI, NIGHT, (960, 640, 1.25, 1.4, 0, 0), [Y(500, 1010, 1.5, 'stand', 0, 'fear'), BN(1480, 1010, 1.5, 'stand', 1, 'fear')], au={'tension': 1, 'knock1': 1, 'hb': .9}, day=13)
V("The girl from the radio. You lift the bar an inch. Bran slams it back down.", HI, NIGHT, (800, 720, 1.5, 1.6, 0, 0, 3), [Y(640, 1010, 1.5, 'hold', 0, 'fear'), BN(420, 1010, 1.5, 'push', 0, 'fear')], au={'tension': 1, 'hb': 1, 'slam': .7})
V("Because Bran has already looked at the window.", HW, WARM, (770, 480, 1.4, 1.7, 0, 0), [BN(1100, 1000, 1.15, 'stand', 0, 'fear')], fx=['wstove'], **SX, au={'tension': 1, 'silence': .6, 'hb': .9})
V("The frost has melted. And a hand is pressed against the glass.", 'hwin', WARM, (960, 560, 1.0, 1.12, 0, 0), au={'tension': 1, 'sting': 1, 'hb': 1})
V("It knocks again. Two slow taps. A pause. Exactly Bran's rhythm.", 'hwin2', WARM, (960, 560, 1.1, 1.25, 0, 0), au={'tension': 1, 'knock1': 1, 'hb': 1, 'sting': .6})
V("Two taps on the wall. Every night. For forty-four years.", HW, WARM, fc_=fc(BN(1100, 1000, 1.2, 'stand', 0, 'sad'), 2.4, 2.6), fx=['wstove'], **SX, au={'tension': .9, 'mystery': 1, 'hb': .6})
V("Eleven of them have stood against this wall for thirteen nights, listening to him say good night.", HX, NIGHT, (500, 800, 1.3, 1.45, 0, 0), au={'tension': 1, 'riser': .8, 'wind': .5, 'hb': .8})
V("They didn't learn to knock. They learned that two taps means someone warm is behind the wall.", HW, WARM, (960, 560, 1.0, 1.1, 0, 0), [Y(760, 1000, 1.15, 'stand', 0, 'fear'), BN(1100, 1000, 1.15, 'stand', 1, 'sad')], fx=['wstove'], **SX, au={'tension': 1, 'mystery': 1, 'hb': .8})
V("Bran sits down on the floor. I taught them. I rang their dinner bell, every night.", HW, WARM, fc_=fc(BN(1100, 1010, 1.2, 'sit', 0, 'sad'), 2.3, 2.5), fx=['wstove'], **SX, voice='bran', au={'tension': .3, 'sad': 1})
V("You kneel next to him. You didn't know. Nobody knew.", HW, WARM, (1000, 780, 1.6, 1.8, 0, 0), [Y(860, 1010, 1.1, 'sit', 0, 'soft'), BN(1100, 1010, 1.15, 'sit', 1, 'sad')], fx=['wstove'], **SX, au={'tension': .2, 'sad': 1, 'warm': .5})
V("Rule three. No taps. No songs. At the wall, you whisper.", 'card', card=C(t='rule', n=3, icon='hand', a='NO TAPS. NO SONGS.', b='At the wall, you whisper.'), au={'tension': .6, 'hit': .8})
V("The stove drops to one log a day. Twenty-one logs left, seventeen days to go.", 'card', card=C(t='math', title='THE WOOD · DAY 13', lines=['60 − 39 USED = 21 LOGS', '1 LOG A DAY × 17 DAYS = 17', ['4 LOGS TO SPARE', '#c33a2f', 100]]), au={'tension': .7, 'pops': 1})
V("That night, nobody taps. The hut is so quiet you can hear the frost growing on the glass.", HW, NIGHT, (960, 560, 1.0, 1.1, 0, 0), [Y(640, 1010, 1.05, 'sleep', 0, 'soft'), BN(1220, 1010, 1.05, 'sleep', 0, 'soft')], au={'tension': .5, 'silence': 1, 'wind': .3, 'drop_after': 1}, gap=.8)
CARD(C(t='day', n=17), 1.3)

# ================= DAY 17 =================
V("Day seventeen. Four days of silence, and it works. The hands refreeze. The hut feels almost peaceful.", HW, DUSK, (960, 600, 1.0, 1.12, 0, 0), [Y(760, 1000, 1.1, 'sit', 0, 'soft'), BN(1160, 1000, 1.1, 'sit', 1, 'soft')], au={'tension': .2, 'warm': .6, 'wind': .3}, day=17)
V("At three in the morning, you wake to a sound. Tap. Tap.", HW, NIGHT, (1000, 760, 1.5, 1.7, 0, 0), [BN(1120, 1010, 1.05, 'sleep', 0, 'soft')], au={'tension': .9, 'knock1': .8, 'silence': .6, 'hb': .7})
V("Bran is asleep. His hand is tapping the wall. In his sleep.", HW, NIGHT, fc_=fc(BN(1120, 1010, 1.05, 'sleep', 0, 'soft'), 2.4, 2.6), au={'tension': 1, 'knock1': .8, 'hb': .9})
V("And outside, the hands answer. Tap. Tap. Then tap tap tap tap tap. All of them at once.", 'hwin3', WARM, (960, 560, 1.0, 1.15, 0, 0, 4), au={'tension': 1, 'knocks': 1, 'knock1': 1, 'hb': 1, 'riser': .8}, flash='red')
V("You grab his wrist. He wakes. Hanna? he says.", HW, NIGHT, (1000, 780, 1.6, 1.8, 0, 0), [Y(900, 1010, 1.1, 'hold', 0, 'fear'), BN(1120, 1010, 1.05, 'sit', 1, 'soft')], voice='bran', au={'tension': .7, 'sad': 1, 'silence': .5})
V("Plan two. Bran ties his own hand to the bedpost. It's the only thing my hands remember, he says. Tie it tight.", HW, NIGHT, (1100, 780, 1.7, 1.9, 0, 0), [BN(1120, 1010, 1.05, 'sit', 1, 'sad'), Y(920, 1010, 1.1, 'crouch', 0, 'soft')], au={'tension': .5, 'sad': 1, 'rope': .6, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=20), 1.3)

# ================= DAY 20 =================
V("Day twenty. Seventy thousand calories. Fourteen logs. Ten days left, and almost nothing to spare.", 'card', card=SUP(20, [['FOOD', 70000, ' cal', 'bar', 7], ['FIREWOOD', 14, ' logs', 'bar', 5]], 'TEN DAYS × 6,000 CAL = 60,000'), au={'tension': .7, 'pops': 1}, day=20)
V("Every night you call into the radio. Every night, only static. Bran says nothing, but he starts leaving the lantern lit in the window for her.", HW, NIGHT, (1000, 760, 1.4, 1.55, 0, 0), [Y(1000, 1010, 1.1, 'sit', 0, 'sad'), BN(1220, 1010, 1.05, 'sit', 1, 'soft')], au={'tension': .3, 'static': .6, 'sad': .8, 'warm': .5})
CARD(C(t='day', n=24), 1.3)

# ================= DAY 24 — THE CLIMAX =================
V("Day twenty-four. Minus twenty-nine. A blizzard that sounds alive.", HX, NIGHT, (960, 700, 1.0, 1.15, 0, 0, 4), fx=['blizz'], au={'tension': .9, 'wind': 1, 'storm': .9, 'hb': .5}, day=24)
V("Fists on the door. Seven blows. No pause. Nothing like the code.", HI, NIGHT, (960, 640, 1.3, 1.35, 0, 0, 8), [Y(500, 1010, 1.5, 'scared', 0, 'fear'), BN(1480, 1010, 1.5, 'stand', 1, 'fear')], au={'tension': 1, 'doorhits': 1, 'hb': 1, 'hit': .8, 'wind': .8})
V("Behind the wood, something is crying out. Wind and stone swallow the words. You can't tell a voice from a hand.", HI, NIGHT, fc_=fc(Y(560, 1010, 1.3, 'hold', 0, 'fear'), 2.2, 2.4, 3), au={'tension': 1, 'wind': 1, 'hb': 1, 'doorhits': .4})
V("At minus twenty-nine, in this wind, a person lasts twenty minutes.", 'card', card=C(t='math', title='OUTSIDE · −29 °C · 70 km/h', lines=['FROSTBITE: 5 MINUTES', 'DEAD: ~20 MINUTES', ['ONE DOOR. ONE GUESS.', '#c33a2f', 100]]), au={'tension': 1, 'tick': 1, 'hb': 1})
V("Open for a hand, and eleven wake up. Don't open, and you let someone freeze.", HW, NIGHT, fc_=fc(Y(780, 1000, 1.15, 'stand', 0, 'fear'), 2.4, 2.6), au={'tension': 1, 'hb': 1, 'wind': .6})
V("Then Bran remembers something older than the knock.", HW, NIGHT, fc_=fc(BN(1100, 1000, 1.2, 'stand', 0, 'det'), 2.3, 2.5), au={'tension': .8, 'mystery': .8})
V("Shepherds never knocked across the valley. They signaled with a lantern. Three flashes. I see you. The dead can't answer a light.", HW, NIGHT, (1000, 760, 1.5, 1.65, 0, 0), [BN(1100, 1000, 1.2, 'point', 0, 'det'), Y(780, 1000, 1.1, 'stand', 0, 'det')], voice='bran', au={'tension': .7, 'mystery': .6})
V("You hold the lantern to the shutter crack. Flash. Flash. Flash.", HW, NIGHT, (780, 440, 1.5, 1.7, 0, 0), [Y(620, 1000, 1.1, 'lift', 0, 'fear')], fx=['lflash'], lfx=800, lfy=440, lf0=.9, au={'tension': 1, 'click': 1, 'wind': .6, 'hb': .8})
V("Silence. Ten seconds. Fifteen. Bran counts on his fingers.", HI, NIGHT, (960, 640, 1.25, 1.35, 0, 0), [Y(500, 1010, 1.5, 'stand', 0, 'fear'), BN(1480, 1010, 1.5, 'stand', 1, 'fear')], au={'tension': 1, 'silence': 1, 'hb': 1, 'wind': .3})
V("Then, far out in the white, a tiny light. One flash. Two. Three.", HX, NIGHT, (900, 800, 1.2, 1.3, 0, 0, 3), [NI(980, 1000, .5, 'stand', 0, 'fear')], fx=['blizz', 'lflash'], lfx=1000, lfy=860, lf0=.7, au={'tension': 1, 'wind': 1, 'sting': .8, 'riser': .5, 'hb': 1}, flash='white')
V("It's her. She can see. She can think. She's alive.", HW, NIGHT, fc_=fc(Y(780, 1000, 1.15, 'stand', 0, 'soft'), 2.4, 2.6), au={'tension': .8, 'hb': .8, 'warm': .3})
V("Open it. Cold is on our side. The moment that door opens, they refreeze.", HI, NIGHT, (960, 680, 1.3, 1.45, 0, 0), [BN(1450, 1010, 1.5, 'point', 1, 'det'), Y(560, 1010, 1.5, 'hold', 0, 'fear')], voice='bran', au={'tension': 1, 'hb': 1, 'unlock': .8})
V("The door flies open. Minus twenty-nine pours in like water. Two hikers reaching for the step freeze, mid-reach.", HX, NIGHT, (1450, 860, 1.5, 1.7, 0, 0, 6), [FR(1420, 1000, 1.1, 'lift', 2), FR(1330, 1000, 1.05, 'lift', 1)], fx=['blizz'], au={'tension': 1, 'wind': 1, 'door': .8, 'slam': .6, 'hb': 1}, flash='white')
V("A girl in a yellow jacket falls through the doorway. You slam it. Drop the bar. Silence.", HW, NIGHT, (900, 760, 1.2, 1.3, 0, 0), [NI(560, 1020, 1.05, 'sit', 0, 'fear'), Y(380, 1000, 1.1, 'push', 0, 'fear'), BN(760, 1000, 1.1, 'stand', 0, 'soft')], au={'tension': .6, 'slam': 1, 'silence': .8, 'wind': .2})
V("Nina. Fifteen. I followed your chimney smoke for two days. It was the only thing that kept me walking.", HW, WARM, fc_=fc(NI(700, 1010, 1.15, 'sit', 0, 'soft'), 2.4, 2.6), fx=['wstove'], **SX, voice='nina', au={'tension': .2, 'warm': 1, 'sad': .5})
V("Bran puts his own scarf around her. Slowly, he says. Warm slowly.", HW, WARM, (900, 780, 1.6, 1.8, 0, 0), [NI(780, 1010, 1.1, 'sit', 0, 'soft'), BN(1000, 1010, 1.1, 'crouch', 1, 'soft')], fx=['wstove'], **SX, au={'tension': .1, 'warm': 1, 'sad': .6})
V("Her radio has four percent left. And a message she's been hearing for three days.", 'card', card=C(t='radio', a='EVACUATION · ROTE SCHARTE PASS', b='DAY THIRTY · NOON · ONE LANDING ONLY'), voice='radio', au={'tension': .7, 'static': 1, 'mystery': .8})
V("Four kilometers, over the ridge. Three people now, six days of food. Seven thousand two hundred calories a day. Exactly enough.", 'card', card=SUP(24, [['FOOD', 46000, ' cal', 'bar', 5], ['FIREWOOD', 10, ' logs', 'bar', 4]], '3 PEOPLE × 2,400 = 7,200 · SIX DAYS'), au={'tension': .5, 'pops': 1})
V("That night, nobody sleeps. Bran sits by the shutter and keeps the lantern lit, just in case somebody else is out there.", HW, NIGHT, (1000, 780, 1.4, 1.55, 0, 0), [Y(700, 1010, 1.05, 'sit', 0, 'soft'), NI(860, 1010, 1.0, 'sleep', 0, 'soft'), BN(1160, 1010, 1.1, 'sit', 1, 'soft')], au={'tension': .2, 'warm': .6, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=30), 1.3)

# ================= DAY 30 — OUT =================
V("Day thirty. Four in the morning. Minus thirty-one. The coldest hour of the whole month.", 'card', card=C(t='therm', title='THE TERRACE · DAY 30', from_=-22, temp=-31, note='EVERY ONE OF THEM IS SOLID ICE'), au={'tension': .7, 'pops': 1, 'tick': .5}, day=30)
V("Bran stands at the wall one last time. His hand rises. And stops. He doesn't tap. Goodbye, Hanna, he whispers.", HW, NIGHT, fc_=fc(BN(1150, 1000, 1.2, 'stand', 0, 'sad'), 2.5, 2.7), voice='bran', au={'tension': .2, 'sad': 1, 'silence': .5}, gap=.6)
V("You open the door. Eleven hikers, white as sugar, all turned toward the warm window. Not one of them moves.", HX, NIGHT, (700, 820, 1.2, 1.35, 0, 0), [Y(1450, 1000, .9, 'walk', 0, 'fear', mv=-60), NI(1560, 1000, .9, 'walk', 0, 'fear', mv=-60), BN(1680, 1000, .95, 'walk', 0, 'sad', mv=-60)], au={'tension': .9, 'hb': .8, 'silence': .6, 'wind': .4})
V("You walk through them. Single file. Silent. Whisper only. Past the hiker who stood on the step. His hand is raised, still waiting for someone to open.", HX, NIGHT, (900, 840, 1.6, 1.8, 0, 0), [FR(900, 1000, 1.2, 'lift', 2), Y(1200, 1000, .9, 'walk', 0, 'fear', mv=-200), NI(1330, 1000, .9, 'walk', 0, 'fear', mv=-200)], au={'tension': .8, 'stepssoft': 1, 'hb': .7, 'wind': .4})
V("Four kilometers. Four hours. At the pass, the sun comes up pink on the glacier.", 'cout', DUSK, (960, 700, 1.0, 1.1, 0, 0), [Y(700, 900, .8, 'stand', 0, 'soft'), NI(840, 900, .8, 'stand', 0, 'soft'), BN(980, 900, .85, 'stand', 0, 'soft')], au={'tension': .2, 'warm': 1, 'wind': .4})
V("Then the sound you've been waiting thirty days for. Rotors.", 'cout', DUSK, (960, 600, 1.0, 1.1, 0, 0), [Y(700, 900, .8, 'lookup', 0, 'soft'), NI(840, 900, .8, 'lookup', 0, 'soft'), BN(980, 900, .85, 'lookup', 0, 'soft')], fx=['heli2'], au={'tension': .5, 'helicopterfar': 1, 'riser': .8})
V("A helicopter. Real. Warm. Nina is crying. Bran puts his hat over his eyes.", 'cout', DUSK, (960, 700, 1.3, 1.45, 0, 0), [NI(840, 900, .9, 'stand', 0, 'soft'), BN(980, 900, .95, 'stand', 0, 'sad')], fx=['heli2'], au={'tension': .2, 'helicopterfar': 1, 'warm': 1, 'sad': .7})
V("Inside, the cabin is silent. Then Nina's radio crackles. A calm woman's voice. Almost kind.", 'hcab', 'hcab', (960, 560, 1.0, 1.1, 0, 0), [Y(640, 1000, .95, 'sit', 0, 'soft'), NI(780, 1000, .95, 'sit', 0, 'soft')], au={'tension': .6, 'static': .8, 'mystery': .8})
V("Welcome aboard. One rule. Do not open for anyone who knocks twice.", 'card', card=C(t='radio', a='"DO NOT OPEN FOR ANYONE', b='WHO KNOCKS TWICE."'), voice='summit', au={'tension': 1, 'static': 1, 'mystery': 1, 'riser': .6})
V("Then, on the helicopter door, from the outside, at six hundred meters. Two slow, polite knocks.", 'hcabk', 'hcabk', (1340, 400, 1.6, 1.9, 0, 0), au={'tension': 1, 'knock1': 1, 'silence': .6, 'hb': 1, 'sting': 1, 'drop_after': 1}, gap=1.1, flash='white')
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a frozen lake cabin.", 'card', card=C(t='title', a='NEXT · THE FROZEN LAKE CABIN'), au={'tension': .5, 'mystery': 1})
V("Would you have opened the door for the lantern? And who do you think knocked on the helicopter? Tell me below, and subscribe for the next story.", 'card', card=C(t='chalk', msg=['WHO', 'KNOCKED?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
