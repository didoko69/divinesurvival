# S3E4 - Zombie Outbreak: My Dead Neighbour Still Shovels Snow Every Morning (Day 97)
# Each row: (background, overlay spec, camera, narration)

def O(**k):
    return k

# per-background floors
HB = lambda x=650, pose='crouch', expr='fear', face=1, s=1.0: (x, 880, s, pose, expr, face)
AB = lambda x=815, pose='crouch', face=1, s=0.9: (pose, x, 890, s, face)
TB = lambda x=955, pose='crouch', face=-1, s=0.7: (pose, x, 890, s, face)
HH = lambda x, pose='stand', expr='calm', face=1, s=1.0: (x, 850, s, pose, expr, face)      # hall
AH = lambda x, pose='stand', face=1, s=0.9: (pose, x, 850, s, face)
TH = lambda x, pose='stand', face=1, s=0.68: (pose, x, 850, s, face)
HK = lambda x, pose='stand', expr='calm', face=1, s=1.0: (x, 860, s, pose, expr, face)      # kitchen
AK = lambda x, pose='stand', face=1, s=0.9: (pose, x, 860, s, face)
TK = lambda x, pose='stand', face=1, s=0.68: (pose, x, 860, s, face)
HL = lambda x, pose='stand', expr='calm', face=1, s=1.0: (x, 870, s, pose, expr, face)      # lounge
AL = lambda x, pose='stand', face=1, s=0.9: (pose, x, 870, s, face)
TL = lambda x, pose='stand', face=1, s=0.68: (pose, x, 870, s, face)
HC = lambda x, pose='stand', expr='calm', face=1, s=1.0: (x, 860, s, pose, expr, face)      # cellar
AC = lambda x, pose='stand', face=1, s=0.9: (pose, x, 860, s, face)
HY = lambda x, pose='stand', expr='calm', face=1, s=1.0: (x, 840, s, pose, expr, face)      # back garden
AY = lambda x, pose='stand', face=1, s=0.9: (pose, x, 840, s, face)
TY = lambda x, pose='stand', face=1, s=0.68: (pose, x, 840, s, face)
HW = lambda x=330, pose='fold', expr='worry', face=1, s=1.5: (x, 850, s, pose, expr, face)  # at the window sill
TW = lambda x=620, pose='fold', face=1, s=1.05: (pose, x, 850, s, face)
AW = lambda x=1230, pose='fold', face=-1, s=1.25: (pose, x, 850, s, face)
HM = lambda x, pose='stand', expr='calm', face=1, s=1.0: (x, 840, s, pose, expr, face)      # mall yard

WALTER = lambda x=1040, y=655, s=0.62, face=-1, mode='dig': (x, y, s, face, mode)

SHOTS = [
 # ---------------- COLD OPEN: DAY 90, MAPLE CLOSE ----------------
 ('street_stop', O(path=True, doors=True, snow=0.7), 'static',
  "Day ninety. The bus doors fold open at Maple Close, and in front of you there is a path. Shovelled clean, right down to the tarmac."),
 ('street_stop', O(path=True, doors=True, snow=0.7), 'push',
  "Thirty one metres of it, to a pink front door. And at the end, a man in a flat cap leans on a shovel. He has been dead for eleven weeks."),
 ('bus_front', O(driver='turn', mirror=True), 'static',
  "Behind you, the driver turns his head. Two red lights in the mirror. The doors stay open for ninety seconds."),
 ('bus_in', O(hero=HB(650, 'crouch', 'fear'), ada=AB(815, 'stand'), temi=TB(), driver='still', hands=True), 'static',
  "Sixty seconds."),
 ('bus_in', O(hero=HB(), ada=AB(815, 'stand'), temi=TB(), driver='still'), 'push',
  "Rule nine says never get off before the Ring Road. Mrs. Okafor is already standing up."),
 ('street_stop', O(mob=True, doors=True, snow=1.0), 'pan_l',
  "Behind the man with the shovel, three more shapes lift their heads toward the open door."),
 ('street_stop', O(path=True, mob=True, doors=True, snow=1.0), 'push',
  "Thirty seconds."),
 ('bus_in', O(hero=HB(650, 'crouch', 'fear'), ada=AB(815, 'stand'), temi=TB(), driver='still'), 'close',
  "She says four words. Run on the path. Deep snow is slow, and slow is dead."),
 ('title', O(), 'static', "Who dug this?"),
 ('aerial_maple', O(crowd=0, walter_dot=True), 'aerial',
  "Ninety days ago, a laundromat alarm went off. Now you are three survivors on a stolen school bus, and one front door in the whole city has a key you can reach."),
 # ---------------- DAY 90: THE RUN ----------------
 ('maple_dusk', O(run=(1500, 800), snow=0.6), 'pan_l',
  "Thirty one metres. Mrs. Okafor, seventy four, outruns both of you. She measured this path once, for the bins. Nineteen paces."),
 ('maple_dusk', O(run=(1500, 800), walter=(1120, 790, 0.9, -1, 'aside'), snow=0.6), 'push',
  "The man with the shovel is Walter Pike, number seven. His shovel comes up, and you wait for the swing. It never comes. He steps aside like a doorman."),
 ('hall', O(hero=HH(1020, 'push', 'fear', 1), ada=AH(900, 'pull', 1), temi=TH(780, 'scared', 1)), 'shake',
  "The key is under the third flowerpot, where it has lived for thirty years. The lock turns on the second try."),
 ('hall', O(hero=HH(1060, 'push', 'fear', 1), ada=AH(900, 'stand', 1), temi=TH(760, 'crouch', 1)), 'static',
  "You slam the door, slide the chain, and lean on it. Outside, the bus hisses its doors shut, and drives on without you."),
 ('hall', O(hero=HH(900, 'stand', 'tired', 1), ada=AH(740, 'stand', 1), temi=TH(600, 'stand', 1), breath=True), 'static',
  "Temi asks the only question. Are we staying? Until the snow says otherwise, says Mrs. Okafor."),
 ('hall', O(hero=HH(900, 'stand', 'tired', 1), ada=AH(740, 'stand', 1), temi=TH(600, 'stand', 1), breath=True), 'close',
  "The hall is three degrees. Your breath hangs in front of you like a ghost that followed you inside."),
 ('hall', O(hero=HH(900, 'stand', 'calm', -1), ada=AH(700, 'stand', 1), breath=True), 'pan_l',
  "Coats on hooks. A photograph of a man in a flat cap. Arthur, says Mrs. Okafor. Gone three years, this March."),
 ('kitchen', O(hero=HK(820, 'stand', 'worry', 1), ada=AK(500, 'stand', 1), breath=True), 'push',
  "The kitchen is a freezer with a table in it. The pipes are solid, and the calendar still says March."),
 ('kitchen', O(ada=AK(960, 'stand', 1), hero=HK(760, 'stand', 'calm', 1), breath=True), 'close',
  "Mrs. Okafor straightens a tea towel that was already straight. Then she opens the pantry, and laughs for the first time in a week."),
 ('cellar', O(hero=HC(700, 'stand', 'relief', 1), ada=AC(900, 'stand', 1), torch=True), 'push',
  "Arthur prepared for every blackout since nineteen ninety eight. Down here: two hundred jars, a hundred tins, and a bunker of coal."),
 ('supplies90', O(), 'static',
  "Seventy one thousand six hundred calories in the cellar, plus six thousand four hundred from the pier. Seventy eight thousand in total."),
 ('supplies90', O(), 'push',
  "At thirty six hundred a day for three people, that is twenty one point seven days. Food runs out on day one eleven."),
 ('lounge', O(hero=HL(900, 'crouch', 'calm', 1), ada=AL(1060, 'stand', -1), fire=True), 'static',
  "The fire is the problem. A chimney is a signal flare. So you burn coal only after dark, behind curtains."),
 ('lounge', O(hero=HL(900, 'crouch', 'calm', 1), fire=True), 'push',
  "Two kilos an hour, six hours a night. A hundred and twenty kilos is ten nights."),
 ('lounge', O(temi=TL(330, 'sit', 1), ada=AL(500, 'stand', 1), fire=True), 'close',
  "Temi falls asleep on the sofa in her raincoat. Mrs. Okafor tucks Arthur's tweed coat around her, then turns away fast, and wipes her glasses."),
 # ---------------- DAY 91: THE SCRAPE ----------------
 ('daycard91', O(), 'static', "Day ninety one. Six in the morning."),
 ('window_dawn', O(), 'push',
  "You wake to a sound. Scrape. Scrape. Scrape. Slow, steady, patient. It is a rhythm, the one thing Rule three says you must never make."),
 ('window_dawn', O(hero=HW(), walter=WALTER(1060, 640, 0.8, -1, 'dig'), snow=0.3), 'static',
  "You crawl to the front bedroom and wipe a porthole in the frost. Down on the path, Walter Pike is shovelling. Short strokes, edge first, like it is his own drive."),
 ('window_dawn', O(hero=HW(), ada=AW(), walter=WALTER(1060, 640, 0.8, -1, 'dig'), snow=0.3), 'pan_r',
  "Mrs. Okafor kneels beside you. He did my path every winter morning at six, since Arthur died. Three winters, and he never once knocked."),
 ('log', O(), 'static',
  "So you keep a log, because you are a night worker. Six o'clock sharp. Forty one minutes. A path thirty one metres long and one point two wide."),
 ('log', O(), 'push',
  "On a fourteen centimetre morning, that is five cubic metres of snow. About a tonne. Every day, no days off."),
 ('window_dawn', O(hero=HW(), ada=AW(), walter=WALTER(1000, 650, 0.8, 1, 'stand'), snow=0.3), 'static',
  "When he finishes, he turns to the house, and stays there for ten seconds. Mrs. Okafor knows what he is waiting for. A wave."),
 ('window_dawn', O(hero=HW(), ada=AW(), walter=WALTER(1000, 650, 0.8, 1, 'stand'), raisehand=True, snow=0.3), 'close_w',
  "On day ninety two her hand begins to rise. It gets as far as her shoulder, and stops. She lowers it again."),
 # ---------------- DAY 93: THE CROWD ----------------
 ('daycard93', O(), 'static', "Day ninety three. Count the gate."),
 ('aerial_maple', O(crowd=3, walter_dot=True), 'aerial',
  "From the loft hatch, Maple Close is a grey street with a white ribbon down it. Three of them stand at your gate."),
 ('aerial_maple', O(crowd=9, walter_dot=True), 'aerial',
  "Day ninety five. Nine. They are not here for the house. Walter has paved them a road, and a road is easy."),
 ('aerial_maple', O(crowd=17, walter_dot=True), 'aerial',
  "Day ninety six. Seventeen."),
 ('gate', O(), 'static',
  "Zero. Three. Five. Nine. Seventeen, by day ninety six. That is not a crowd. That is a curve."),
 ('rule10', O(), 'static',
  "Rule ten. A clean path is a road. They walk where it is easy. Never step on it, never make it easier."),
 ('peephole', O(face=True), 'push',
  "On day ninety four you check the peephole. A little glass circle of street. And in it, a grey face looks straight back at you."),
 ('peephole', O(face=True), 'static',
  "A minute. Two. It does not blink."),
 ('window_dusk', O(hero=HW(), bucket='mid', walter=WALTER(1230, 600, 0.55, -1, 'stand'), snow=0.3), 'static',
  "That night, an experiment. You leave a bucket in the middle of the path, where he cannot miss it."),
 ('window_dawn', O(hero=HW(), walter=WALTER(1010, 645, 0.8, -1, 'dig'), bucket='mid2', snow=0.3), 'pan_r',
  "At six, Walter reaches the bucket. He lifts it, and sets it on the verge, exactly one metre to the left. Then he carries on. He did not sniff it, or chew it. He tidied."),
 ('kitchen', O(hero=HK(820, 'sit', 'tired', 1), ada=AK(560, 'sit', 1), breath=True), 'close',
  "It is not hunger, Mrs. Okafor whispers. It is manners. He is still a good neighbour. And that is the part I cannot stand."),
 ('kitchen', O(hero=HK(820, 'sit', 'calm', 1), ada=AK(560, 'sit', 1), breath=True), 'push',
  "The morning after Arthur's funeral, she says, I came downstairs, and my path was clear. I never knew who. Not until I saw the cap."),
 # ---------------- DAY 97: WHO DUG THIS ----------------
 ('daycard97', O(), 'static', "Day ninety seven."),
 ('window_dawn', O(hero=HW(), snow=0.3), 'static',
  "Ten to six. You are at the window before him, because sleep is a rumour when you work nights. Fourteen centimetres fell overnight."),
 ('window_dawn', O(hero=HW(), snow=0.3), 'push',
  "Everywhere except the path. The path is already clean. Cut to the tarmac, edges square, as if somebody used a ruler."),
 ('window_dawn', O(hero=HW(), walter=WALTER(1060, 640, 0.8, -1, 'stand'), snow=0.3), 'pan_r',
  "Walter stands at his gate, hands empty, waiting for six o'clock."),
 ('window_dawn', O(hero=HW(), walter=WALTER(1010, 645, 0.8, -1, 'dig'), snow=0.3), 'static',
  "At six sharp he lifts the shovel, and starts to clear a path that somebody has already cleared. Scrape. Scrape. Digging nothing."),
 ('window_dawn', O(hero=HW(300), temi=TW(560), walter=WALTER(1010, 645, 0.8, -1, 'dig'), snow=0.3), 'push',
  "Temi's face appears beside yours in the frost. She whispers the only question there is. Lighthouse. Who dug this?"),
 ('maple_dawn', O(prints=True, snow=0.3), 'pan_l',
  "In the thin new dusting on the tarmac, there are boot prints. Not his. Walter drags his left foot."),
 ('maple_dawn', O(prints=True, snow=0.3), 'push',
  "These are tidy, size forty two. They come down the whole path, and stop at your gate."),
 ('hall', O(hero=HH(960, 'stand', 'worry', 1), ada=AH(780, 'stand', 1), breath=True), 'close',
  "Somebody alive stood at your door last night, and did not knock. Rule five, says Mrs. Okafor. Three knocks, or nothing."),
 # ---------------- DAYS 98-101: THE STAKEOUT ----------------
 ('daycard98', O(), 'static', "Day ninety eight. Night watch."),
 ('kitchen', O(hero=HK(780, 'stand', 'calm', 1), temi=TK(1000, 'stand', -1), ada=AK(540, 'stand', 1), breath=True), 'pan_r',
  "It is the only job you were ever good at. Mrs. Okafor fills a flask."),
 ('window_night', O(hero=HW(), ada=AW(), snow=0.3), 'static',
  "Night one, nothing but wind. Night two, nothing at all. Night three, two forty in the morning, something comes out of the lane."),
 ('window_night', O(hero=HW(), ada=AW(), snow=0.3), 'push',
  "Mrs. Okafor sits up with you anyway, and says nothing. It is the kindest thing anyone has done in a month."),
 ('window_night', O(lens=True, digger=(1080, 650, 0.8), crowd=3), 'push',
  "Through the binoculars you see a hood. No torch. It digs in long, silent strokes. Nothing like a rhythm, and nothing like Walter."),
 ('window_night', O(lens=True, digger=(1000, 655, 0.8), crowd=3), 'static',
  "It digs for nineteen minutes. Sometimes it stops, and goes very still, the way you do when a hundred heads might turn."),
 ('window_night', O(lens=True, digger=(940, 665, 0.85), digger_up=True, crowd=3), 'pull',
  "Then it lifts its face to your window. One gloved hand rises. Not a wave. Something slower, like a person checking that somebody is home."),
 ('gatepost', O(), 'push',
  "In the morning there is chalk on the gatepost. An arrow, pointing east. A small music note. And three point four, kilometres."),
 ('gatepost', O(), 'pull',
  "Chalk. Not paint. Fresh."),
 ('route_map', O(route=0.0, noroute=True), 'static',
  "Temi finds it on her map in thirty seconds. Three point four kilometres east, through the back gardens, is Westgate Mall. Somebody wants you there. Or somebody wants you gone."),
 # ---------------- DAY 102: STAY OR GO ----------------
 ('daycard102', O(), 'static', "Day one hundred and two."),
 ('decision', O(), 'static',
  "The coal ran out on day one hundred, and the house is back to three degrees. Food left: thirty four thousand eight hundred calories."),
 ('aerial_maple', O(crowd=41, walter_dot=True), 'aerial',
  "And the gate? Forty one. Shoulder to shoulder on a path a dead postman clears for them every morning, leading to your door."),
 ('lounge', O(hero=HL(900, 'stand', 'worry', 1), ada=AL(1080, 'stand', -1), temi=TL(500, 'stand', 1), fire=False), 'close',
  "Mrs. Okafor makes the call, because somebody has to. She folds Arthur's coat into her pack."),
 ('lounge', O(hero=HL(900, 'stand', 'worry', 1), ada=AL(1080, 'stand', -1), temi=TL(500, 'stand', 1), fire=False), 'pan_l',
  "Three packs, eighteen thousand calories. Five days of food. The rest stays for whoever knocks next."),
 ('rule11', O(), 'static',
  "Rule eleven. Never be home at six. Walter's shovel is an alarm clock for the whole street."),
 ('routec', O(), 'static',
  "Three point four kilometres in five days. Six hundred and eighty metres a day, through back gardens, with a roof every night."),
 # ---------------- DAY 104: LEAVING ----------------
 ('daycard104', O(), 'static', "Day one hundred and four. Ten to five."),
 ('cellar', O(ada=AC(960, 'stand', -1), hero=HC(700, 'stand', 'calm', 1), torch=True, note=True), 'push',
  "Before she goes, Mrs. Okafor pins a note to the cellar door. Sixteen thousand eight hundred calories. Take what you need, and close the door behind you. Signed, A. Okafor, number four."),
 ('hall', O(ada=AH(1010, 'stand', 1), hero=HH(760, 'stand', 'calm', 1), breath=True), 'push',
  "She puts her palm flat on the pink door. Not for long. Then she walks through to the kitchen, and out into the dark, and does not look back."),
 ('backyard', O(hero=HY(560, 'walk', 'worry', 1), ada=AY(420, 'walk', 1), temi=TY(330, 'walk', 1), snow=0.4), 'pan_r',
  "You leave by the kitchen door, in the one hour when nobody is on that street. Over the back fence, under a washing line frozen as stiff as cardboard ghosts."),
 ('route_map', O(route=0.12), 'aerial',
  "From above, the route is a crooked line of back gardens. Five nights. A garage. A shed. A church hall. A caravan. A loading bay."),
 ('backyard', O(hero=HY(900, 'stand', 'worry', -1), ada=AY(1060, 'stand', -1), temi=TY(1180, 'stand', -1), snow=0.4), 'static',
  "At six o'clock exactly, you hear it. Faint, from three streets away. Scrape. Scrape. Scrape. Somebody is still clearing a path for a house nobody lives in."),
 ('backyard', O(hero=HY(900, 'stand', 'tired', -1), ada=AY(1060, 'stand', 1), temi=TY(1180, 'stand', -1), snow=0.4), 'close',
  "Mrs. Okafor stops. She does not turn round. She says, thank you, Walter, to the snow. And then, because she is Mrs. Okafor, she says, now go home."),
 ('route_map', O(route=0.5), 'aerial',
  "Day one hundred and five, a shed. Day one hundred and six, a church hall. Day one hundred and seven, a caravan, and nobody speaks."),
 ('route_map', O(route=0.85), 'aerial',
  "At every corner, the chalk is already there. An arrow, pointing east. A small music note. Whoever draws them is always one night ahead of you."),
 # ---------------- DAY 108: THE MALL ----------------
 ('daycard108', O(), 'static', "Day one hundred and eight. Westgate Mall."),
 ('mall_yard', O(hero=HM(520, 'stand', 'worry', 1), ada=AH(400, 'stand', 1), temi=TH(310, 'stand', 1), snow=0.5), 'pan_r',
  "A loading yard buried to the door handles. A sign wearing a coat of snow."),
 ('mall_yard', O(hero=HM(520, 'stand', 'worry', 1), ada=AH(400, 'stand', 1), temi=TH(310, 'stand', 1), snow=0.5), 'static',
  "Every arrow in every garden has led to this one door."),
 ('mall_yard', O(hero=HM(520, 'crouch', 'fear', 1), ada=AH(400, 'crouch', 1), temi=TH(310, 'crouch', 1), snow=0.5), 'shake',
  "Nobody moves."),
 ('mall_yard', O(hero=HM(520, 'stand', 'worry', 1), ada=AH(400, 'stand', 1), temi=TH(310, 'stand', 1), snow=0.5), 'push',
  "The service door stands open. Warm yellow light leaks out of it, in a city that has been dark for a hundred and eight days."),
 ('mall_yard', O(hero=HM(900, 'stand', 'fear', 1), notes=True, snow=0.5), 'close',
  "And from deep in the dark, very faintly, you hear a tune. Twelve slow notes, like a child's music box. Somebody has just wound it."),
 ('end', O(), 'static', "To be continued."),
]
