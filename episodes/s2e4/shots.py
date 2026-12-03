# S2E4 — "Zombie Outbreak: 30 Days Buried Under An Avalanche"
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

def foodrows(L, cal):
    return [['FOOD', cal, ' cal', 'can', max(1, min(10, int(cal / 9000)))], wat(L)]

# ---------- S2E4 locations ----------
SL, SLB, GUN, HUT, HUTT, CAV, CAVC, SHF, SRF = 'aslope', 'aslopeb', 'agun', 'ahut', 'ahutt', 'acave', 'acavec', 'ashaft', 'asurf'
LMP = ['lamp']
def YL(x, y=1000, s=1.2, f=0, e='fear', **k):  # you, holding the lantern
    return Y(x, y, s, 'hold', f, e, lamp=1, **k)
def trio(e='det', p='stand'):
    return [Y(620, 1000, 1.2, p, 0, e), R(900, 1000, 1.2, p, 0, e), F(1180, 1000, 1.2, p, 1, e)]
def huddle3(e='soft'):
    return [Y(520, 1010, 1.15, 'sit', 0, e), R(800, 1010, 1.15, 'sit', 0, e), F(1080, 1010, 1.15, 'sit', 1, e)]
HANDS1 = [[330, 520, -20, 1.0, 0, 0, 1.4]]
HANDS3 = [[330, 520, -20, 1.0, 0, 0, .8], [300, 720, 10, .95, 0, .6, 1.0], [360, 860, 25, .9, 1, 1.2, 1.2]]
HANDS4 = [[330, 520, -20, 1.0, 0, 0, .2], [300, 720, 10, .95, 0, 0, .2], [360, 860, 25, .9, 1, 0, .2], [250, 380, -35, .85, 0, .5, 1]]
FZS = [FZ(900, 700, .55, 1), FZ(1060, 640, .5, 2), FZ(1250, 560, .45, 3), FZ(760, 780, .6, 5)]
BEEP = {'beep': .6}

# ================= COLD OPEN — DAY 120, 02:00 =================
V("The snow wall beside your head just cracked. And a grey hand is pushing through it.", CAVC, 'snight', (520, 600, 1.5, 1.8, 0, 0, 2), [YL(760, 1000, 1.25, 1)], fx=['hands', 'chunks'] + LMP, hands=HANDS1, cx0=180, cw=200, cy0=380, au={'tension': 1, 'hb': .9, 'hit': .6, 'groan': .5})
V("Thirty days buried under an avalanche. And the dead are in the snow with you.", CAV, 'snight', (960, 560, 1.1, 1.3, 0, 0), [YL(900, 1000, 1.2, 0)], fx=LMP, au={'tension': 1, 'wind': .3, 'mystery': .6})
V("Down here, only the cold kept you alive. They freeze solid below minus ten. Tonight, the wall reads minus nine.", 'card', card=C(t='therm', title='IN THE SNOW', from_=-11, temp=-9, note='THEY ARE WAKING'), au={'tension': 1, 'hb': .8, 'pops': 1, 'riser': .5})
V("A second hand. A third. Fingers twitching in the lantern light, one arm's length from your face.", CAVC, 'sred', (600, 640, 1.3, 1.5, 0, 0, 3), [YL(820, 1000, 1.25, 1)], fx=['hands', 'chunks'] + LMP, hands=HANDS3, cx0=180, cw=220, cy0=380, au={'tension': 1, 'hb': 1, 'groan': .8, 'riser': .6}, flash='red')
V("You lift the lantern. And your breath stops. Because the third sleeve is red. Ski patrol red.", CAVC, 'sred', (380, 820, 2.6, 3.0, 0, 0), [], fx=['hands'] + LMP, hands=HANDS3, lx=640, ly=700, au={'tension': 1, 'hb': 1, 'silence': .4, 'drop_after': 1}, gap=.6)
V("How did you end up buried alive with them? And whose arm is that?", CAV, 'sred', fc_=fc(YL(900, 1000, 1.25, 0), 2.3, 2.6), fx=LMP, au={'tension': 1, 'hb': 1, 'drop_after': 1}, gap=.6, flash='red')
CARD(C(t='title', a='30 DAYS EARLIER'), 1.4, {'hit': .8, 'drop': 1, 'rewind': 1}, flash='white')

# ================= DAY 91 — THE AVALANCHE =================
V("Day ninety-one of the outbreak. Six a.m. Minus twenty-two. You're walking down the mountain with two friends.", SL, 'sdawn', (700, 760, 1.2, 1.35, 0, 0), [Y(300, 1000, .8, 'walk', 0, 'det', mv=40), R(420, 1000, .8, 'walk', 0, 'det', mv=40), F(180, 1000, .8, 'walk', 0, 'soft', mv=40)], fx=['snow'], au={'tension': .4, 'wind': .7, 'stepssoft': .6}, day=91)
V("Ruth, ski patrol, two kids in the valley. Finn, a nineteen-year-old lift operator.", SL, 'sdawn', (400, 860, 1.9, 2.1, 0, 0), [R(380, 1000, 1.0, 'stand', 0, 'det'), F(200, 1000, 1.0, 'stand', 0, 'soft')], fx=['snow'], au={'tension': .3, 'wind': .6, 'warm': .3})
V("Up here, the infected freeze solid below minus ten. They stand on the slope like statues.", SL, 'sdawn', (1100, 620, 1.6, 1.9, 0, 0), [], fx=['snow'], au={'tension': .6, 'wind': .7, 'groan': .2})
V("Ruth stops. No wind. No fresh snow. Perfect conditions. Then a boom rolls across the valley.", SL, 'sdawn', fc_=fc(R(700, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.5), fx=['snow'], au={'tension': .8, 'silence': .5, 'hit': 1, 'thunder': .8}, gap=.4)
V("On the ridge, the avalanche gun has fired. Six o'clock sharp.", GUN, 'sdawn', (1000, 560, 1.1, 1.3, 0, 0, 4), [], fx=['snow', 'smoke'], au={'tension': .9, 'thunder': .6, 'riser': .6}, flash='white')
V("Above you, the whole slope cracks like a dinner plate.", SL, 'sdawn', (1200, 500, 1.2, 1.0, -200, 100, 6), [], fx=['snow', 'ava'], avaT=4, au={'tension': 1, 'thunder': 1, 'riser': 1, 'hb': 1})
V("Ruth grabs you both and throws you through the door of the patrol hut.", SL, 'sdawn', (560, 800, 1.8, 2.1, 0, 0, 6), [R(700, 1000, .9, 'push', 1, 'fear', mv=-120), Y(640, 1000, .9, 'run', 1, 'fear', mv=-120)], fx=['snow', 'ava'], avaT=5, au={'tension': 1, 'thunder': 1, 'run': .8, 'hb': 1})
V("Then the mountain lands on the roof.", HUT, 'snight', (960, 540, 1.0, 1.0, 0, 0, 12), [], fx=['dark'], dk=.96, au={'tension': 1, 'hit': 1, 'thunder': 1, 'drop_after': 1}, flash='white', gap=.9)
V("Silence. Total black. Then Finn starts laughing, the way people laugh when they can't believe they're alive.", HUT, 'snight', (960, 540, 1.0, 1.05, 0, 0), [], fx=['dark'], dk=.8, au={'tension': .5, 'silence': .8, 'warm': .2}, gap=.6)
V("Ruth clicks on an LED lantern. The window is a white wall. The door opens onto packed snow.", HUT, 'snight', (960, 540, 1.0, 1.1, 0, 0), trio('fear'), fx=LMP, lx=960, ly=360, au={'tension': .7, 'hum': .2})
V("She pushes a probe pole up through the ceiling. Four and a half meters of snow before it finds air.", HUT, 'snight', (960, 320, 1.6, 1.9, 0, -60), [R(1000, 1000, 1.2, 'lookup', 0, 'det')], fx=LMP, lx=1150, ly=380, au={'tension': .7, 'strain': .5, 'mystery': .3})
V("You're buried alive.", 'card', card=C(t='xsec', title='MIDWAY PATROL HUT · DAY 91', shaft=0), au={'tension': .9, 'hit': .8, 'hb': .6})
V("First problem: air.", 'card', card=C(t='prob', n=1, icon='air', a='AIR', b='Thirty cubic meters. Three people breathing.'), au={'tension': .7, 'hit': .8})
V("Thirty cubic meters of air. Without a hole to the surface, the carbon dioxide makes you sick in fifteen hours.", 'card', card=C(t='math', title='THE AIR', lines=['HUT: 30 m³ OF AIR', '3 PEOPLE · 0.06 m³ CO₂ AN HOUR', ['NO VENT = SICK IN ~15 H', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1, 'tick': .5})
V("Rule one. The air hole stays open. Every hour, somebody twists the pole to clear the ice.", 'card', card=C(t='rule', n=1, icon='air', a='KEEP THE HOLE OPEN', b='Twist the pole. Every hour. Every night.'), au={'tension': .6, 'hit': .8})
V("Second problem: the snow itself. Ruth pushes a dial thermometer into the wall. Minus eighteen. Good.", 'card', card=C(t='therm', title='IN THE SNOW', from_=-22, temp=-18, note='COLD = SAFE'), au={'tension': .6, 'pops': 1})
V("But snow is a blanket. Your three bodies give off three hundred watts, and the walls keep it. A third of a degree a day.", 'card', card=C(t='math', title='THE BLANKET', lines=['3 BODIES = 300 WATTS', '+0.3 °C A DAY IN THE WALLS', ['−18 → −10 IN ~26 DAYS', '#c33a2f', 100]]), au={'tension': .8, 'pops': 1, 'tick': .6})
V("And there were frozen people on that slope. The avalanche took them too. They're somewhere in this snow. With you.", SLB, 'sdawn', (1000, 760, 1.2, 1.45, 0, 0), [], fx=['snow'], au={'tension': 1, 'wind': .6, 'hb': .8, 'mystery': .6}, gap=.5)
V("Rule two. No flame. No stove. Nothing warm. Every degree you make, the snow keeps.", 'card', card=C(t='rule', n=2, icon='flame', a='NOTHING WARM', b='No fire. No stove. Not even a candle.'), au={'tension': .6, 'hit': .8})
V("Third problem: food. Ninety thousand calories in the patrol cache. A thousand each a day. In this cold, you burn twenty-eight hundred.", 'card', card=C(t='math', title='THE CACHE', lines=['90,000 CAL ÷ 30 DAYS ÷ 3', ['= 1,000 EACH A DAY', '#c33a2f', 110], 'YOU BURN 2,800 · LOSE ~7 KG']), au={'tension': .8, 'pops': 1})
V("Even water costs food. Melting one liter of snow inside your jacket burns a hundred calories of body heat.", 'card', card=SUP(91, foodrows(6, 90000), 'AIR HOLE: OPEN'), au={'tension': .5, 'pops': 1})
V("Then Ruth's avalanche beacon, still clipped to her chest, starts to beep.", HUT, 'snight', fc_=fc(R(960, 1000, 1.25, 'stand', 0, 'fear'), 2.3, 2.6), fx=LMP, lx=1250, ly=420, au={'tension': .9, 'beep': .8, 'silence': .3, 'hb': .5}, gap=.4)
V("It searches for other beacons buried under the snow. And it has found one. Fourteen point two meters away.", 'card', card=C(t='beacon', d0=14.2, d1=14.2, ang=-60, title='SIGNAL FOUND'), au={'tension': .9, 'beep': 1, 'mystery': .8})
V("Dev always kept his on. Eleven years we worked this slope. He went missing up here on day one.", HUT, 'snight', fc_=fc(R(960, 1000, 1.25, 'sit', 0, 'sad'), 2.4, 2.6), fx=LMP, lx=1250, ly=420, voice='ruth', au={'tension': .4, 'sad': .9, 'beep': .3}, gap=.5)
V("A beacon keeps beeping long after the person wearing it is gone.", HUT, 'snight', (960, 700, 1.3, 1.4, 0, 0), huddle3('sad'), fx=LMP, lx=960, ly=360, au={'tension': .5, 'sad': .7, 'beep': .3})
V("At three a.m., you check it again. Fourteen point one.", 'card', card=C(t='beacon', d0=14.2, d1=14.1, ang=-60, title='3 A.M.'), au={'tension': .9, 'beep': .8, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=95), 1.4)

# ================= DAY 95 — LIFE IN THE SNOW =================
V("Day ninety-five. Life shrinks to one room, one lantern, and one ski pole.", HUT, 'snight', (960, 560, 1.05, 1.15, 0, 0), huddle3('soft'), fx=LMP, lx=960, ly=360, au={'tension': .3, 'hum': .3, 'warm': .2}, day=95)
V("Three sets of batteries. Six hours of light a day. The other eighteen, total darkness.", HUT, 'snight', (960, 560, 1.05, 1.1, 0, 0), huddle3('soft'), fx=['dark'], dk=.78, au={'tension': .5, 'silence': .5})
V("Rule three. At five fifty-five, everyone lies under the roof beam. At six, the gun fires again.", 'card', card=C(t='rule', n=3, icon='beam', a='UNDER THE BEAM AT 5:55', b='The gun still fires every morning.'), au={'tension': .7, 'hit': .8, 'tick': .5})
V("Six o'clock. Boom. Snow hisses down the walls. The beam groans. And holds.", HUT, 'snight', (960, 740, 1.25, 1.35, 0, 0, 7), [Y(600, 1010, 1.15, 'sleep', 0, 'fear'), R(900, 1010, 1.15, 'sleep', 0, 'fear'), F(1200, 1010, 1.15, 'sleep', 0, 'fear')], fx=['chunks'] + LMP, cx0=600, cw=700, cy0=140, lx=1500, ly=420, au={'tension': 1, 'thunder': .9, 'strain': .8, 'hb': .8}, gap=.5)
V("Room service is late again.", HUT, 'snight', fc_=fc(F(1000, 1000, 1.25, 'sit', 0, 'soft'), 2.4, 2.6), fx=LMP, lx=1300, ly=420, voice='finn', au={'tension': .2, 'warm': .6}, gap=.5)
V("Finn splits a chocolate bar with his pocketknife. Four squares each. He makes the last one into a show.", HUT, 'snight', (960, 700, 1.3, 1.45, 0, 0), huddle3('soft'), fx=LMP, lx=960, ly=360, au={'tension': .1, 'warm': .8, 'hum': .2})
V("But the beacon keeps talking. Thirteen point eight. Thirteen point five. Thirteen point one.", 'card', card=C(t='beacon', d0=13.8, d1=13.1, ang=-55), au={'tension': .9, 'beep': 1, 'tick': .6})
V("Snow settles, Ruth says. Debris creeps downhill. It's nothing. Then she looks at the thermometer for a long time.", 'card', card=C(t='therm', title='DAY 95', from_=-18, temp=-16.5, note='+1.5 °C'), voice='nar', au={'tension': .8, 'pops': 1, 'mystery': .5})
V("That night, Finn shakes you awake. Listen, he whispers. From inside the wall, a slow scrape. Then nothing.", HUT, 'snight', fc_=fc(F(1000, 1000, 1.25, 'sit', 0, 'fear'), 2.4, 2.7), fx=['dark'], dk=.75, au={'tension': 1, 'drag': .5, 'silence': .6, 'hb': .8, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=100), 1.4)

# ================= DAY 100 — PLAN ONE =================
V("Day one hundred. Plan one: dig out. Downhill, the debris is thinnest. Ruth guesses nine meters sideways to daylight.", 'card', card=C(t='xsec', title='PLAN ONE · DIG SIDEWAYS', shaft=0, tun=9), au={'tension': .6, 'pops': 1})
V("Avalanche snow sets like concrete. Four hundred kilos a cubic meter. And every block you cut has to go into your room.", HUTT, 'snight', (1580, 700, 1.6, 1.8, 0, 0), [Y(1590, 1000, 1.1, 'push', 1, 'det'), R(1300, 1000, 1.1, 'lift', 1, 'det')], fx=LMP, lx=1250, ly=400, au={'tension': .6, 'strain': .8, 'drag': .6})
V("Digging is warm work. You sweat. The walls sweat back.", CAV, 'snight', (960, 640, 1.2, 1.35, 0, 0), [Y(800, 1000, 1.15, 'push', 0, 'det'), F(1100, 1000, 1.15, 'lift', 1, 'det')], fx=LMP + ['breath'], lx=1300, ly=420, bx=900, by=760, au={'tension': .6, 'strain': .8})
V("Day one-oh-six. Six meters in. The wall ahead turns blue. Daylight, glowing through the snow.", CAV, 'sday', (1400, 600, 1.4, 1.7, 0, 0), [Y(1100, 1000, 1.15, 'stand', 0, 'soft'), F(900, 1000, 1.15, 'stand', 0, 'soft')], fx=[], au={'tension': .2, 'warm': 1, 'riser': .3}, day=106)
V("Finn whoops. Ruth hugs him. Three more meters. Two days, maybe.", CAV, 'sday', (960, 700, 1.2, 1.3, 0, 0), [F(800, 1000, 1.2, 'stand', 0, 'soft'), R(1000, 1000, 1.2, 'stand', 1, 'soft'), Y(1250, 1000, 1.2, 'stand', 1, 'soft')], au={'tension': .1, 'warm': 1})
V("Then it's six o'clock.", CAV, 'sday', (960, 560, 1.4, 1.4, 0, 0), [], au={'tension': .8, 'silence': 1, 'tick': .8, 'drop_after': 1}, gap=.8)
V("The boom shakes the tunnel. The roof comes down in one piece, and Finn disappears to the chest.", CAV, 'sred', (960, 600, 1.2, 1.4, 0, 0, 10), [F(960, 1000, 1.2, 'scared', 0, 'fear')], fx=['chunks'], cx0=500, cw=900, cy0=100, au={'tension': 1, 'thunder': 1, 'hit': 1, 'hb': 1}, flash='white')
V("You dig with your bare hands. Ruth pulls. Forty seconds, and he's breathing, coughing up snow.", CAV, 'snight', (900, 760, 1.5, 1.7, 0, 0, 3), [F(960, 1060, 1.2, 'sleep', 0, 'fear'), Y(700, 1000, 1.2, 'crouch', 0, 'fear'), R(1220, 1000, 1.2, 'pull', 1, 'fear')], fx=LMP, lx=1400, ly=500, au={'tension': 1, 'strain': 1, 'hb': 1})
V("Plan one is gone. So is the shovel, and four ration packs. Ninety-six hundred calories.", 'card', card=SUP(106, foodrows(5, 29400), 'LOST: SHOVEL · 9,600 CAL'), au={'tension': .9, 'pops': 1, 'sad': .5})
CARD(C(t='day', n=108), 1.4)

# ================= DAY 108 — THE TWIST =================
V("Day one-oh-eight. Ruth checks the beacon. Nine point eight meters.", 'card', card=C(t='beacon', d0=10.5, d1=9.8, ang=-40, title='DAY 108'), au={'tension': .9, 'beep': 1, 'hb': .6}, day=108)
V("Snow doesn't creep four meters in seventeen days. Something down there is moving. Toward you.", 'card', card=C(t='xsec', title='DAY 108', shaft=0, beacon=14.2, beacon1=9.8), au={'tension': 1, 'beep': .6, 'riser': .7, 'hb': .8})
V("The thermometer reads minus thirteen. Cold enough to keep them frozen. But not hard, Ruth says. Not like stone. Like honey.", 'card', card=C(t='therm', title='DAY 108', from_=-16.5, temp=-13, note='NOT FROZEN ENOUGH'), au={'tension': 1, 'pops': 1, 'hb': .8})
V("They're thawing. Not enough to walk. Enough to crawl.", HUT, 'sred', fc_=fc(R(960, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), fx=LMP, lx=1250, ly=420, voice='ruth', au={'tension': 1, 'hb': 1, 'riser': .6}, gap=.4)
V("And in all this snow, there's only one warm thing for them to crawl toward. Three hundred watts of it. You.", 'card', card=C(t='xsec', title='THE ONLY WARM THING', shaft=0, beacon=9.8, crowd=14), au={'tension': 1, 'hb': 1, 'groan': .5, 'drop_after': 1}, gap=.6)
V("The goal changes. You can't wait for spring. You have to get out before they get in.", HUT, 'snight', (960, 600, 1.2, 1.35, 0, 0), trio('fear'), fx=LMP, lx=960, ly=360, au={'tension': .9, 'hb': .7})
V("Ruth does the math on her glove. Twenty centimeters a day at first. Now forty. They reach the wall around day one-twenty.", 'card', card=C(t='math', title='THE CRAWL', lines=['DAY 91–100: 20 cm A DAY', 'DAY 100–108: 40 cm A DAY', ['WALL REACHED ≈ DAY 120', '#c33a2f', 100]]), au={'tension': 1, 'pops': 1, 'tick': 1})
V("Plan two. The only way left is up. The air shaft. Four and a half meters, as wide as a ski pole.", 'card', card=C(t='xsec', title='PLAN TWO · STRAIGHT UP', shaft=1, grow=1, beacon=9.8), au={'tension': .8, 'pops': 1, 'riser': .4})
V("No shovel. You widen it with the soup pot, standing on the snow you scrape down.", SHF, 'snight', (960, 540, 1.0, 1.2, 0, 0), [], fx=['chunks'], cx0=700, cw=500, cy0=200, au={'tension': .7, 'strain': .8, 'drag': .5})
V("Shifts around the clock. Forty centimeters a day. Eleven days. Exactly as long as you've got.", 'card', card=C(t='math', title='THE SHAFT', lines=['4.5 m ÷ 0.4 m A DAY', ['= 11 DAYS · OUT ON DAY 120', '#c33a2f', 100], 'FOOD LEFT: 29,400 CAL']), au={'tension': .9, 'pops': 1, 'tick': .8})
CARD(C(t='day', n=112), 1.4)

# ================= DAY 112 — THE SCRATCHING =================
V("Day one-twelve. The shaft is at one point eight meters. And now you can hear them.", HUT, 'snight', (400, 600, 1.4, 1.6, 0, 0), [Y(700, 1000, 1.2, 'stand', 0, 'fear')], fx=LMP, lx=900, ly=360, au={'tension': .9, 'drag': .6, 'hb': .6}, day=112)
V("Not one. Many. Scratching, slow, like ice cubes in a glass. Beacon: six point one.", 'card', card=C(t='beacon', d0=6.8, d1=6.1, ang=-30, title='DAY 112'), au={'tension': 1, 'beep': 1, 'drag': .8, 'groan': .4})
V("Digging burns calories you don't have. Ruth slides her ration across to Finn. You're nineteen. You need it more.", HUT, 'snight', (960, 700, 1.4, 1.55, 0, 0), huddle3('sad'), fx=LMP, lx=960, ly=360, au={'tension': .3, 'sad': .8, 'warm': .5})
V("When we're out, I'm buying you the biggest pizza in the valley.", HUT, 'snight', fc_=fc(F(1000, 1000, 1.25, 'sit', 0, 'soft'), 2.4, 2.6), fx=LMP, lx=1300, ly=420, voice='finn', au={'tension': .2, 'warm': .9}, gap=.5)
V("With extra everything.", HUT, 'snight', fc_=fc(R(900, 1000, 1.25, 'sit', 0, 'soft'), 2.4, 2.6), fx=LMP, lx=1200, ly=420, voice='ruth', au={'tension': .2, 'warm': .9}, gap=.6)
V("In the dark, Ruth talks about Dev. He taught Finn to ski. He taught her to read snow. If that's him, he isn't Dev anymore.", HUT, 'snight', fc_=fc(R(900, 1000, 1.25, 'sit', 0, 'sad'), 2.6, 2.8), fx=['dark'], dk=.7, au={'tension': .4, 'sad': 1}, gap=.6)
CARD(C(t='day', n=116), 1.4)

# ================= DAY 116 =================
V("Day one-sixteen. Minus eleven in the wall. Three point six meters of shaft. Four thousand calories left for three people.", 'card', card=SUP(116, foodrows(4, 4000), 'SHAFT 3.6 m · BEACON 3.0 m'), au={'tension': .9, 'pops': 1, 'tick': .6}, day=116)
V("Near the shaft, the wall is two degrees colder. Surface air is sliding down the hole.", HUT, 'snight', (960, 300, 1.6, 1.8, 0, 0), [R(1000, 1000, 1.2, 'lookup', 0, 'det')], fx=LMP, lx=1150, ly=380, au={'tension': .5, 'wind': .4, 'mystery': .6})
V("She doesn't say anything. She just stares up at it, for a long time.", HUT, 'snight', fc_=fc(R(1000, 1000, 1.25, 'lookup', 0, 'det'), 2.4, 2.6), fx=LMP, lx=1250, ly=420, au={'tension': .5, 'wind': .3, 'mystery': .7}, gap=.6)
V("That night, a chunk of snow drops from the tunnel wall. Behind it, for one second, something grey. Then it's gone.", CAVC, 'snight', (300, 600, 2.2, 2.6, 0, 0), [], fx=['hands'] + LMP + ['chunks'], hands=[[300, 600, -10, .9, 0, .4, 2.5]], lx=700, ly=600, cx0=180, cw=200, cy0=400, au={'tension': 1, 'hit': .5, 'hb': 1, 'drop_after': 1}, gap=.7)
CARD(C(t='day', n=120), 1.4)

# ================= DAY 120 — THE CLIMAX =================
V("Day one-twenty. Two a.m. Minus twenty-eight on the surface. Minus nine in the wall. Food: zero.", 'card', card=C(t='xsec', title='DAY 120 · 02:00', shaft=.95, beacon=0.6), au={'tension': 1, 'tick': 1, 'hb': .8}, day=120)
V("Finn's pot punches through. A circle of stars. Air so cold it hurts your teeth.", SHF, 'snight', (960, 400, 1.2, 1.8, 0, -100), [], fx=['chunks'], cx0=800, cw=300, cy0=100, au={'tension': .5, 'wind': .8, 'riser': .6, 'warm': .4}, flash='white')
V("He's out. Finn's face in the hole, grinning, reaching down. Then, behind you, the tunnel wall cracks.", CAVC, 'snight', (700, 600, 1.2, 1.4, 0, 0, 3), [YL(900, 1000, 1.2, 1)], fx=['hands', 'chunks'] + LMP, hands=HANDS1, cx0=180, cw=200, cy0=380, au={'tension': 1, 'hit': 1, 'hb': 1, 'groan': .6}, flash='red')
V("One hand. Then three. Then four. Grey fingers clawing at the lantern light, one arm's length from you.", CAVC, 'sred', (560, 640, 1.3, 1.6, 0, 0, 3), [YL(820, 1000, 1.25, 1)], fx=['hands', 'chunks'] + LMP, hands=HANDS4, cx0=180, cw=240, cy0=360, au={'tension': 1, 'groan': 1, 'hb': 1, 'riser': .8})
V("The red sleeve. A beacon on its wrist strap, blinking in time with Ruth's. Zero point four meters.", 'card', card=C(t='beacon', d0=0.9, d1=0.4, ang=0, title='DEV'), au={'tension': 1, 'beep': 1, 'hb': 1, 'sad': .4})
V("Ruth doesn't move. Shaft's open, you shout. Climb! And Ruth says the strangest thing.", CAV, 'sred', (900, 640, 1.3, 1.5, 0, 0, 2), [YL(700, 1000, 1.2, 0), R(1100, 1000, 1.2, 'stand', 1, 'fear')], fx=LMP, au={'tension': 1, 'hb': 1})
V("Cold sinks. Open everything.", CAV, 'sred', fc_=fc(R(1100, 1000, 1.25, 'stand', 1, 'det'), 2.4, 2.7), fx=LMP, lx=700, ly=700, voice='ruth', au={'tension': 1, 'hb': 1}, gap=.3)
V("She kicks out the packed snow, opening every room to the shaft. And minus twenty-eight pours down like water into a bucket.", 'card', card=C(t='xsec', title='COLD SINKS', shaft=1, cold=1, beacon=0.4), au={'tension': 1, 'wind': 1, 'riser': .8})
V("Four minutes for the cold to reach them. Ruth takes the lantern and holds it in front of the red sleeve. Go.", CAV, 'sred', (700, 640, 1.4, 1.6, 0, 0, 2), [R(820, 1000, 1.25, 'hold', 1, 'det', lamp=1), Y(1250, 1000, 1.2, 'stand', 1, 'fear')], fx=['hands'] + LMP, hands=HANDS4, au={'tension': 1, 'hb': 1, 'wind': .7, 'tick': .8})
V("You climb. Halfway up, you look down. The red hand has closed around Ruth's sleeve.", CAVC, 'sred', (420, 700, 2.0, 2.4, 0, 0, 3), [], fx=['hands'] + LMP, hands=[[360, 760, 0, 1.1, 1, 0, .3]], lx=620, ly=720, au={'tension': 1, 'hb': 1, 'groan': .8, 'riser': .8}, flash='red')
V("But frost is already racing across the grey fingers. They slow. They stop. Frozen, mid-grab.", CAVC, 'acold', (420, 700, 2.4, 2.6, 0, 0), [], fx=['hands'] + LMP, hands=[[360, 760, 0, 1.1, 1, 0, .1]], frost=.8, lx=620, ly=720, au={'tension': .8, 'wind': .8, 'silence': .6, 'drop_after': 1}, gap=.6)
V("Ruth cuts her sleeve free with Finn's pocketknife. Then she reaches into the snow and switches Dev's beacon off.", CAVC, 'acold', (600, 700, 1.6, 1.8, 0, 0), [R(800, 1000, 1.25, 'crouch', 1, 'sad', lamp=1)], fx=['hands'] + LMP, hands=HANDS4, frost=.01, au={'tension': .3, 'sad': 1, 'silence': .5})
V("Go to sleep, partner.", CAVC, 'acold', fc_=fc(R(800, 1000, 1.25, 'crouch', 1, 'sad'), 2.5, 2.7), fx=LMP, lx=1000, ly=720, voice='ruth', au={'tension': .2, 'sad': 1}, gap=.8)

# ================= ENDING =================
V("You pull her out into the night. Minus twenty-eight. Stars. After thirty days, the most beautiful sky you've ever seen.", SRF, 'snight', (900, 700, 1.1, 1.25, 0, 0), [Y(640, 930, .7, 'stand', 0, 'soft'), R(800, 930, .7, 'stand', 0, 'soft'), F(960, 930, .7, 'stand', 1, 'soft')], fx=['snow'], au={'tension': .2, 'wind': .8, 'warm': 1}, gap=.5)
V("Then you see the field. Frozen hands, all over the slope, every one reaching for the hole.", SRF, 'snight', (900, 760, 1.2, 1.6, 0, 0), [], fx=['snow'], au={'tension': .9, 'wind': .7, 'hb': .7, 'mystery': .5})
V("At dawn, you climb to the avalanche gun on the ridge. Ruth needs to know why it fired at you that morning.", GUN, 'sdawn', (1100, 700, 1.1, 1.3, 0, 0), [Y(420, 1000, .9, 'walk', 0, 'det', mv=60), R(300, 1000, .9, 'walk', 0, 'det', mv=60), F(180, 1000, .9, 'walk', 0, 'soft', mv=60)], fx=['snow'], au={'tension': .5, 'wind': .8, 'stepssoft': .6}, gap=.4)
V("The control box still runs on solar power. The screen keeps a log.", 'card', card=C(t='lcd', lines=['AUTO SHOT 06:00 · DAILY', 'TARGET: GULLY 2 (EMPTY)', 'DAY 90 · 06:00 · AUTO · GULLY 2']), au={'tension': .7, 'beep': .5, 'mystery': .7})
V("Every morning, it fired into an empty gully. Every morning but one.", 'card', card=C(t='lcd', lines=['DAY 90 · 06:00 · AUTO · GULLY 2', ['DAY 91 · 06:00 · MANUAL', 0], ['TARGET: PATROL HUT', 0], ['REMOTE: SUMMIT STATION', 0]]), au={'tension': 1, 'beep': .6, 'riser': .9, 'hit': .6})
V("Someone up at the summit aimed this gun at the patrol hut. At six o'clock. The minute you walked past it.", GUN, 'sred', (1260, 620, 2.0, 2.4, 0, 0), [], fx=['snow'], au={'tension': 1, 'hb': 1, 'mystery': 1}, gap=.4)
V("On top of the box, a small camera turns with a soft whirr. Its red light comes on. And it follows you.", GUN, 'sred', (1380, 560, 3.0, 3.6, 0, 0), [], fx=['snow'], au={'tension': 1, 'hb': 1, 'silence': .5, 'drop_after': 1}, gap=.7)
V("Who wanted you buried? And why are they still watching?", GUN, 'sred', fc_=fc(Y(700, 1000, 1.25, 'stand', 0, 'fear'), 2.4, 2.7), fx=['snow'], au={'tension': 1, 'riser': 1, 'drop_after': 1}, gap=1.1)
CARD(C(t='blackend'), 1.4, {'silence': 1})
V("To be continued. Next: thirty days trapped in a snowed-in train.", 'card', card=C(t='title', a='NEXT · THE TRAIN'), au={'tension': .5, 'mystery': 1})
V("Would you have dug sideways, or straight up? Tell me below. And subscribe, so you're here for the next story.", 'card', card=C(t='chalk', msg=['SIDEWAYS', 'OR UP?']), au={'tension': .4, 'mystery': .8, 'endtail5': 1}, gap=1.4)
CARD(C(t='blackend'), 2.5, {'silence': 1, 'tension': .2})
