// ---------- S2E12: Zombie Outbreak — 30 Days Trapped In A Ski Patrol Hut (carries over all earlier locations) ----------
// Carries over all S1E2 locations (tower, river, Nora, cards) + new S1E3 harbor/ferry/raft/rope locations at the end.

// ===== NORA: radio engineer, yellow raincoat, glasses, dark bob =====
const _torsoN = torso, _hatN = hat;
torso = function (kind, v, ps) { if (kind === 'nora') { const n = ps.neck, h = ps.hip;
    return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 34} ${h[1] + 30} L${h[0] - 34} ${h[1] + 30}Z`, '#e8b62a', 5) +
      `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 26}" stroke="#b88a14" stroke-width="4"/>` + [0, 1, 2].map(k => `<circle cx="${n[0] + 7}" cy="${n[1] + 22 + k * ((h[1] - n[1]) / 3)}" r="4" fill="#5a4410"/>`).join('') +
      `<path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 18} ${n[0] + 30} ${n[1] + 2}" stroke="#d4a020" stroke-width="12" fill="none"/>`; }
  return _torsoN(kind, v, ps); };
hat = function (kind, v, e) { if (kind === 'nora') {
    const hair = `<path d="M-56 24 Q-62 -70 0 -70 Q62 -70 56 24 Q50 -10 40 -34 Q0 -50 -40 -34 Q-50 -10 -56 24Z" fill="#2a1c16" stroke="${INK}" stroke-width="5"/><path d="M-44 -40 Q-10 -26 30 -48" stroke="#2a1c16" stroke-width="14" fill="none"/>`;
    const gl = e === 'back' ? '' : `<circle cx="-13" cy="-8" r="14" fill="#cfe6ff" fill-opacity=".18" stroke="${INK}" stroke-width="4"/><circle cx="15" cy="-8" r="14" fill="#cfe6ff" fill-opacity=".18" stroke="${INK}" stroke-width="4"/><path d="M1 -8h0" stroke="${INK}" stroke-width="4"/><path d="M-27 -10 l-18 -4 M29 -10 l18 -4" stroke="${INK}" stroke-width="3"/>`;
    return hair + gl; }
  return _hatN(kind, v, e); };

// ===== drawing helpers =====
const isNw = L => L === 'brnight' || L === 'bred';
function wsky(L) { return brSky(L); }
function brokenBridge(y, sc, L) { const n = isNw(L), c = n ? '#3a3e46' : '#8a8f96'; let s = '';
  for (const x of [520, 1400]) s += `<rect x="${x - 26 * sc}" y="${y - 260 * sc}" width="${52 * sc}" height="${300 * sc}" fill="${c}" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M-40 ${y - 20 * sc} L${720} ${y - 20 * sc} L${760} ${y + 30 * sc}" stroke="${c}" stroke-width="${18 * sc}" fill="none"/><path d="M1960 ${y - 20 * sc} L${1220} ${y - 20 * sc} L${1170} ${y + 40 * sc}" stroke="${c}" stroke-width="${18 * sc}" fill="none"/>`;
  s += `<path d="M-40 ${y - 20 * sc} L720 ${y - 20 * sc} M1960 ${y - 20 * sc} L1220 ${y - 20 * sc}" stroke="${INK}" stroke-width="3"/>`;
  for (let k = 0; k < 3; k++) s += `<path d="M${800 + k * 130} ${y + 20} q-30 -${120 + k * 40} 30 -${220 + k * 50}" stroke="${n ? '#1a1a22' : '#5a5458'}" stroke-width="${40 + k * 10}" fill="none" opacity=".45" stroke-linecap="round"/>`;
  return s; }
function roofs(y0, y1, L, seed) { const n = isNw(L); let s = `<rect y="${y0}" width="1920" height="${y1 - y0}" fill="${n ? '#10141c' : '#5a6270'}"/>`;
  for (let i = 0; i < 30; i++) { const x = rnd(seed + i) * 1920, w = 80 + rnd(seed + i + 9) * 140, yy = y0 + rnd(seed + i + 20) * (y1 - y0 - 40);
    s += `<rect x="${x}" y="${yy}" width="${w}" height="${40 + rnd(i + seed) * 60}" fill="${n ? '#1a1e28' : '#7a808c'}" stroke="${INK}" stroke-width="3"/>`;
    if (n && rnd(seed * 7 + i) > .8) s += `<rect x="${x + 10}" y="${yy + 10}" width="14" height="10" fill="#d8a04a" opacity=".6"/>`; }
  return s; }
function bigTower(cx, base, top, sc, L) { // full water tower, ladder on front-left leg
  const n = isNw(L), leg = n ? '#2a2e36' : '#7a7e84', tank = n ? '#3a3e46' : '#a8a29a'; const w = 300 * sc; let s = '';
  for (const dx of [-1, 1]) s += `<path d="M${cx + dx * w * .55} ${base} L${cx + dx * w * .38} ${top}" stroke="${leg}" stroke-width="${22 * sc}"/><path d="M${cx + dx * w * .55} ${base} L${cx + dx * w * .38} ${top}" stroke="${INK}" stroke-width="3" fill="none"/>`;
  for (let k = 0; k < 4; k++) { const y = base - (base - top) * (k + .5) / 4.2; const hw = w * (.55 - .17 * (k + .5) / 4.2); s += `<path d="M${cx - hw} ${y} L${cx + hw} ${y - 60 * sc} M${cx + hw} ${y} L${cx - hw} ${y - 60 * sc}" stroke="${leg}" stroke-width="${8 * sc}"/>`; }
  // ladder on left leg
  const lx = cx - w * .2; s += `<path d="M${lx - 16 * sc} ${base} V${top} M${lx + 16 * sc} ${base} V${top}" stroke="${n ? '#5a5e66' : '#4a4e56'}" stroke-width="${5 * sc}"/>`;
  for (let y = base - 10; y > top; y -= 18 * sc) s += `<path d="M${lx - 16 * sc} ${y} h${32 * sc}" stroke="${n ? '#5a5e66' : '#4a4e56'}" stroke-width="${3 * sc}"/>`;
  // catwalk + tank + roof
  s += `<rect x="${cx - w * .62}" y="${top - 14 * sc}" width="${w * 1.24}" height="${14 * sc}" fill="${leg}" stroke="${INK}" stroke-width="4"/>`;
  for (let k = 0; k <= 10; k++) s += `<path d="M${cx - w * .62 + k * w * .124} ${top - 14 * sc} v-${34 * sc}" stroke="${leg}" stroke-width="${4 * sc}"/>`;
  s += `<path d="M${cx - w * .62} ${top - 48 * sc} H${cx + w * .62}" stroke="${leg}" stroke-width="${5 * sc}"/>`;
  s += `<path d="M${cx - w * .5} ${top - 14 * sc} V${top - 240 * sc} Q${cx} ${top - 262 * sc} ${cx + w * .5} ${top - 240 * sc} V${top - 14 * sc}Z" fill="${tank}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M${cx - w * .56} ${top - 236 * sc} L${cx} ${top - 330 * sc} L${cx + w * .56} ${top - 236 * sc}Z" fill="${n ? '#2a2e36' : '#8a847a'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<text x="${cx}" y="${top - 120 * sc}" font-size="${44 * sc}" font-weight="900" fill="${n ? '#5a5e66' : '#6a645a'}" text-anchor="middle" font-family="DejaVu Sans">HARBOR CITY</text>`;
  s += `<rect x="${cx + w * .25}" y="${top - 100 * sc}" width="${60 * sc}" height="${70 * sc}" fill="${n ? '#4a3a2a' : '#8a6a4a'}" stroke="${INK}" stroke-width="4"/>`; // nora's shack door
  return s; }
function fence(y, L) { const n = isNw(L); let s = `<path d="M0 ${y - 110} H1920" stroke="${n ? '#4a4e56' : '#8a8f96'}" stroke-width="6"/><path d="M0 ${y} H1920" stroke="${n ? '#4a4e56' : '#8a8f96'}" stroke-width="6"/>`;
  for (let x = 0; x < 1920; x += 26) s += `<path d="M${x} ${y} l26 -110 M${x + 26} ${y} l-26 -110" stroke="${n ? '#3a3e46' : '#9a9fa6'}" stroke-width="2" opacity=".7"/>`;
  for (let x = 0; x < 1920; x += 240) s += `<path d="M${x} ${y + 4} V${y - 120}" stroke="${n ? '#4a4e56' : '#8a8f96'}" stroke-width="9"/>`;
  return s; }

// ===== ENVIRONMENTS =====
// catwalk on top of the tower, looking out at the river and the broken bridge
ENV.wtop = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 520, .8, 31) + `<rect y="520" width="1920" height="150" fill="${n ? '#0a1220' : '#4a6a80'}"/>` + brokenBridge(560, 1, L);
  s += Array.from({ length: 16 }, (_, i) => `<path d="M${rnd(i + 2) * 1900} ${590 + rnd(i + 5) * 70} h${40 + rnd(i + 3) * 60}" stroke="${n ? '#22324e' : '#8ab0c8'}" stroke-width="3"/>`).join('');
  s += roofs(670, 900, L, 5);
  // tank wall on the left
  s += `<path d="M-40 -40 H560 Q640 400 600 1080 H-40Z" fill="${n ? '#3a3e46' : '#a8a29a'}" stroke="${INK}" stroke-width="8"/>` + Array.from({ length: 9 }, (_, k) => `<path d="M-40 ${60 + k * 110} Q300 ${80 + k * 110} ${560 + k * 6} ${70 + k * 110}" stroke="${INK}" stroke-width="3" opacity=".35" fill="none"/>`).join('') + Array.from({ length: 24 }, (_, k) => `<circle cx="${40 + (k % 6) * 100}" cy="${100 + Math.floor(k / 6) * 220}" r="6" fill="${INK}" opacity=".35"/>`).join('');
  // shack
  s += `<rect x="80" y="560" width="380" height="440" fill="${n ? '#3a2e24' : '#8a6a4a'}" stroke="${INK}" stroke-width="7"/><path d="M60 560 L270 470 L480 560Z" fill="${n ? '#2a2420' : '#6a5038'}" stroke="${INK}" stroke-width="7"/><rect x="290" y="700" width="130" height="300" fill="${n ? '#241c16' : '#5a4430'}" stroke="${INK}" stroke-width="6"/><rect x="120" y="620" width="120" height="90" fill="${n ? '#d8a04a' : '#9ab4c6'}" stroke="${INK}" stroke-width="5" opacity=".9"/>`;
  s += `<path d="M250 480 V380 M230 400 h40 M236 420 h28" stroke="${INK}" stroke-width="5"/>`; // antenna
  // signal lamp on a tripod
  s += `<path d="M640 1000 L680 860 L720 1000 M680 860 V840" stroke="${INK}" stroke-width="6"/><rect x="640" y="800" width="90" height="56" rx="12" fill="#5a5e52" stroke="${INK}" stroke-width="5"/><circle cx="728" cy="828" r="22" fill="#e9e2cc" stroke="${INK}" stroke-width="5"/><rect x="730" y="950" width="80" height="50" fill="#2a2c32" stroke="${INK}" stroke-width="4"/>`;
  // catwalk floor + far railing
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#2a2c32' : '#6a6e74'}" stroke="${INK}" stroke-width="6"/>` + Array.from({ length: 30 }, (_, k) => `<path d="M${k * 70} 1000 v80" stroke="${INK}" stroke-width="3" opacity=".4"/>`).join('');
  s += `<path d="M600 860 H1920 M600 930 H1920" stroke="${n ? '#5a5e66' : '#8a8f96'}" stroke-width="10"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M${640 + k * 120} 860 V1000" stroke="${n ? '#5a5e66' : '#8a8f96'}" stroke-width="9"/>`).join('');
  return s; };
// the tower from street level, fenced lot
ENV.wwide = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 760, .9, 44, 0);
  s += `<rect x="0" y="560" width="330" height="440" fill="${n ? '#1a1e26' : '#7a808a'}" stroke="${INK}" stroke-width="6"/><rect x="1600" y="520" width="320" height="480" fill="${n ? '#1a1e26' : '#7a808a'}" stroke="${INK}" stroke-width="6"/>`;
  for (let k = 0; k < 8; k++) s += `<rect x="${30 + (k % 3) * 100}" y="${600 + Math.floor(k / 3) * 120}" width="60" height="70" fill="${n ? '#0e1016' : '#9ab4c6'}" stroke="${INK}" stroke-width="3"/><rect x="${1640 + (k % 3) * 95}" y="${570 + Math.floor(k / 3) * 120}" width="60" height="70" fill="${n ? '#0e1016' : '#9ab4c6'}" stroke="${INK}" stroke-width="3"/>`;
  s += bigTower(960, 1000, 420, 1.25, L);
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#1c1e22' : '#5a5c60'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>` + fence(1000, L);
  return s; };
// side view on the ladder, mid-height, city below
ENV.wladder = L => { const n = isNw(L); let s = wsky(L) + roofs(640, 1080, L, 12) + skyline(L, 640, .7, 18, 0);
  s += `<rect x="1180" y="-40" width="110" height="1160" fill="${n ? '#2a2e36' : '#7a7e84'}" stroke="${INK}" stroke-width="7"/>` + Array.from({ length: 10 }, (_, k) => `<circle cx="1235" cy="${40 + k * 110}" r="7" fill="${INK}" opacity=".5"/>`).join('');
  s += `<path d="M1290 200 L1920 40 M1290 760 L1920 600" stroke="${n ? '#2a2e36' : '#7a7e84'}" stroke-width="22"/>`;
  s += `<path d="M880 -40 V1120 M1040 -40 V1120" stroke="${n ? '#6a6e76' : '#4a4e56'}" stroke-width="16"/><path d="M880 -40 V1120 M1040 -40 V1120" stroke="${INK}" stroke-width="3"/>`;
  for (let y = 20; y < 1080; y += 90) s += `<rect x="880" y="${y}" width="160" height="12" fill="${n ? '#6a6e76' : '#4a4e56'}" stroke="${INK}" stroke-width="3"/><path d="M1040 ${y + 6} H1180" stroke="${n ? '#4a4e56' : '#5a5e66'}" stroke-width="6"/>`;
  return s; };
// looking straight down the ladder (vertigo)
ENV.wdown = L => { const n = isNw(L); let s = `<rect width="1920" height="1080" fill="${n ? '#0a0c12' : '#5a5c60'}"/>`;
  s += `<ellipse cx="960" cy="900" rx="520" ry="150" fill="${n ? '#14161c' : '#6a6c70'}"/>` + crowd(560, 1360, 840, .5, 70, 51, L);
  s += `<path d="M560 -40 L900 880 M1360 -40 L1020 880" stroke="${n ? '#6a6e76' : '#4a4e56'}" stroke-width="26"/><path d="M560 -40 L900 880 M1360 -40 L1020 880" stroke="${INK}" stroke-width="4"/>`;
  for (let k = 0; k < 22; k++) { const u = Math.pow(k / 22, .55), y = -40 + u * 920, x0 = 560 + u * 340, x1 = 1360 - u * 340; s += `<path d="M${x0} ${y} H${x1}" stroke="${n ? '#6a6e76' : '#4a4e56'}" stroke-width="${22 - u * 18}"/>`; }
  s += `<path d="M0 0 L520 -40 L860 900 L0 1080Z M1920 0 L1400 -40 L1060 900 L1920 1080Z" fill="${n ? '#1a1c22' : '#6a6e74'}" opacity=".35"/>`;
  return s; };
// Nora's radio shack (inside)
ENV.wroom = L => { const n = isNw(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3a2e26' : '#7a6248'}"/>` + Array.from({ length: 16 }, (_, k) => `<path d="M${k * 130} 0 V880" stroke="${n ? '#2e241e' : '#6a5440'}" stroke-width="8"/>`).join('');
  s += `<rect x="1300" y="160" width="420" height="300" fill="${n ? '#0a1224' : '#9ab4c6'}" stroke="${INK}" stroke-width="10"/><path d="M1510 160 V460 M1300 310 H1720" stroke="${INK}" stroke-width="8"/>` + (n ? Array.from({ length: 14 }, (_, i) => `<circle cx="${1310 + rnd(i + 7) * 400}" cy="${170 + rnd(i + 70) * 280}" r="2" fill="#fff" opacity=".6"/>`).join('') : '');
  // wall map
  s += `<rect x="160" y="140" width="520" height="360" fill="#e9e2cc" stroke="${INK}" stroke-width="6"/><path d="M160 300 Q420 270 680 320 V380 Q420 330 160 360Z" fill="#7ab0d8" stroke="${INK}" stroke-width="3"/><circle cx="560" cy="250" r="16" fill="#c33a2f"/><path d="M260 300 v60" stroke="#8a8f96" stroke-width="10"/><path d="M620 400 l30 -10 l10 20 l-40 6Z" fill="#c33a2f"/>` + T(420, 470, 28, 'WEST BANK', '#222', 900);
  // desk + radio
  s += `<rect x="120" y="720" width="1100" height="40" fill="${n ? '#4a3a2a' : '#8a6a4a'}" stroke="${INK}" stroke-width="7"/><path d="M160 760 V1000 M1180 760 V1000" stroke="${INK}" stroke-width="12"/>`;
  s += `<rect x="200" y="560" width="420" height="160" rx="10" fill="#3a3e36" stroke="${INK}" stroke-width="6"/>` + [0, 1, 2].map(k => C(260 + k * 80, 650, 22, '#1d1d21', 4)).join('') + `<rect x="470" y="590" width="120" height="50" fill="#7dffb0" opacity=".7" stroke="${INK}" stroke-width="4"/><path d="M600 560 V420" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="680" y="660" width="220" height="60" fill="#e9e2cc" stroke="${INK}" stroke-width="5" transform="rotate(-4 790 690)"/><path d="M700 680 h160 M700 696 h140" stroke="#6a6a6a" stroke-width="3" transform="rotate(-4 790 690)"/>`; // log book
  s += `<rect x="960" y="620" width="70" height="100" rx="8" fill="#c9a03a" stroke="${INK}" stroke-width="5"/><circle cx="995" cy="650" r="18" fill="#fff4c0" opacity="${n ? .9 : .5}"/>`; // lantern
  if (n) s += `<circle cx="995" cy="650" r="260" fill="#ffcf7a" opacity=".12"/>`;
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#2a2018' : '#5a4430'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="7"/>`;
  return s; };
// night river after the jump
ENV.river = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 600, .9, 61) + brokenBridge(600, 1, L);
  for (let k = 0; k < 4; k++) s += `<circle cx="${700 + k * 160}" cy="${600}" r="${50 + k * 20}" fill="#ff7a2a" opacity=".25"/>`;
  s += `<rect y="600" width="1920" height="480" fill="${n ? '#06101c' : '#3e6078'}"/>` + Array.from({ length: 60 }, (_, i) => `<path d="M${rnd(i + 4) * 1900} ${620 + rnd(i + 40) * 460} q40 -8 80 0" stroke="${n ? '#1a2a44' : '#8ab0c8'}" stroke-width="4" fill="none" opacity=".7"/>`).join('');
  s += `<path d="M300 700 l120 -20 l30 30 l-140 10Z M1500 760 l160 -10 l10 40 l-170 0Z" fill="#3a3e46" stroke="${INK}" stroke-width="4"/>`;
  return s; };
// muddy west bank at dawn, tower in the distance
ENV.bank = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 560, .8, 71, 0) + `<g transform="translate(1500 560) scale(.55) translate(-960 -1000)">${bigTower(960, 1000, 420, 1, L)}</g>`;
  s += `<rect y="560" width="1920" height="200" fill="${n ? '#0a1220' : '#4a6a80'}"/>` + brokenBridge(600, .6, L).replace(/opacity=".45"/g, 'opacity=".25"');
  s += `<path d="M-20 760 Q600 700 1200 760 T1940 740 V1100 H-20Z" fill="${n ? '#2a2620' : '#6a5a44'}" stroke="${INK}" stroke-width="6"/>`;
  for (let k = 0; k < 40; k++) { const x = rnd(k + 3) * 1920, y = 760 + rnd(k + 9) * 60; s += `<path d="M${x} ${y} q-6 -60 4 -110 M${x + 10} ${y} q8 -50 -2 -90" stroke="${n ? '#3a4030' : '#6a7a4a'}" stroke-width="5" fill="none"/>`; }
  return s; };
// street at the foot of the tower: corner market
ENV.wstreet = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 520, .8, 81, 0);
  s += `<rect x="760" y="300" width="900" height="560" fill="${n ? '#2a2420' : '#9a7a5a'}" stroke="${INK}" stroke-width="7"/><rect x="760" y="300" width="900" height="80" fill="#2f6a4a" stroke="${INK}" stroke-width="6"/>` + T(1210, 356, 50, 'RIVERSIDE MARKET', '#f1ece2', 900);
  s += `<rect x="820" y="440" width="380" height="300" fill="${n ? '#0c0e12' : '#4a5a64'}" stroke="${INK}" stroke-width="6"/><path d="M840 460 l80 90 l-30 40 l120 60 M1100 460 l-60 120 l90 40" stroke="#cfe6ff" stroke-width="4" opacity=".6"/><rect x="1300" y="480" width="160" height="380" fill="${n ? '#14120e' : '#5a4430'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect y="860" width="1920" height="220" fill="${n ? '#1c1e22' : '#5a5c60'}"/><path d="M0 860 H1920" stroke="${INK}" stroke-width="6"/>` + Array.from({ length: 8 }, (_, i) => `<rect x="${i * 260}" y="960" width="130" height="12" fill="#d9c96a" opacity=".5"/>`).join('');
  s += `<rect x="120" y="-40" width="90" height="900" fill="${n ? '#2a2e36' : '#7a7e84'}" stroke="${INK}" stroke-width="6"/><path d="M230 -40 V860 M300 -40 V860" stroke="${n ? '#6a6e76' : '#4a4e56'}" stroke-width="10"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M230 ${k * 75} H300" stroke="${n ? '#6a6e76' : '#4a4e56'}" stroke-width="7"/>`).join('');
  s += fence(860, L).replace(/H1920/g, 'H560');
  return s; };

// ===== FX =====
const _fxN = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env; const has = k => f.includes(k); let s = _fxN(shot, lt, p, t, front);
  if (!front) {
    if (has('nlamp')) { const pos = { wwide: [1080, 160], wtop: [728, 828], bank: [1560, 330] }[E] || [960, 200]; const on = shot.steady || Math.floor(lt * 2.4) % 2 === 0; if (on) s += `<circle cx="${pos[0]}" cy="${pos[1]}" r="${E === 'wtop' ? 140 : 60}" fill="#fff4c0" opacity=".3"/><circle cx="${pos[0]}" cy="${pos[1]}" r="${E === 'wtop' ? 26 : 10}" fill="#fff"/>`; }
    if (has('gather') && (E === 'wwide' || E === 'wstreet')) { const g = shot.gn != null ? shot.gn : .3, k = Math.round(10 + g * 120); s += crowd(E === 'wwide' ? 560 : 160, E === 'wwide' ? 1360 : 640, E === 'wwide' ? 900 : 780, E === 'wwide' ? .9 : 1.1, k, 23, shot.light); }
    if (has('boom') && E === 'brwide') { const q = clamp(lt / 2.5, 0, 1);
      s += `<rect x="560" y="470" width="800" height="${100}" fill="#0a1220"/>`; // middle span gone
      for (let k = 0; k < 7; k++) { const x = 600 + k * 110, dy = q * (300 + k * 40), r = (k % 2 ? -1 : 1) * q * (30 + k * 6); s += `<rect x="${x}" y="${500 + dy}" width="100" height="40" fill="#3a3e46" stroke="${INK}" stroke-width="4" transform="rotate(${r} ${x + 50} ${520 + dy})"/>`; }
      for (const x of [480, 1440]) { const r = 60 + 150 * clamp(lt / .6, 0, 1); s += `<circle cx="${x}" cy="540" r="${r}" fill="#ff7a2a" opacity="${.65 * (1 - q * .8)}"/><circle cx="${x}" cy="560" r="${r * .5}" fill="#ffe08a" opacity="${.8 * (1 - q)}"/>`; }
      s += `<path d="M560 ${900 + Math.sin(t * 3) * 10} q400 -80 800 0" stroke="#e9f2ff" stroke-width="14" fill="none" opacity="${q * .6}"/>`; }
    if (has('gap') && E === 'wladder') { const gy = shot.gy || 380; s += `<svg x="860" y="-40" width="200" height="${gy + 40}" viewBox="860 -40 200 ${gy + 40}" preserveAspectRatio="none">${brSky(shot.light)}</svg><rect x="870" y="${gy - 14}" width="30" height="22" fill="#5a5e66" stroke="${INK}" stroke-width="3"/><rect x="1020" y="${gy - 14}" width="30" height="22" fill="#5a5e66" stroke="${INK}" stroke-width="3"/>`; }
    if (has('torch') && (E === 'river' || E === 'bank' || E === 'wwide')) { const x = { river: 1700, bank: 1560, wwide: 1080 }[E], y = { river: 300, bank: 300, wwide: 120 }[E]; s += `<path d="M${x} ${y} L${x - 500 + Math.sin(t * 2) * 80} ${1080} L${x - 260 + Math.sin(t * 2) * 80} 1080Z" fill="#fff4c0" opacity=".14"/><circle cx="${x}" cy="${y}" r="10" fill="#fff"/>`; }
  }
  if (front) {
    if (E === 'river') { const wl = shot.wlv || 860; let w = `<path d="M-300 ${wl} ` + Array.from({ length: 30 }, (_, k) => `q40 ${(k % 2 ? 1 : -1) * 10} 80 0`).join(' ') + ` V1400 H-300Z" fill="#06101c" opacity=".93" transform="translate(${Math.sin(t * 1.5) * 20} 0)"/>`; s += w + `<path d="M-300 ${wl} H2300" stroke="#2a4a6a" stroke-width="4" opacity=".7"/>`; }
    if (has('vign')) s += `<radialGradient id="vgN"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/></radialGradient><rect x="-300" y="-300" width="2520" height="1680" fill="url(#vgN)"/>`;
  }
  return s; };

// ===== CARDS =====
function hornCard(c, p, lt) { let s = `<rect width="1920" height="1080" fill="#0a1020"/>` + Array.from({ length: 60 }, (_, i) => `<circle cx="${rnd(i + 3) * 1920}" cy="${rnd(i + 90) * 500}" r="${1 + rnd(i + 7) * 2}" fill="#fff" opacity="${.3 + rnd(i) * .5}"/>`).join('');
  s += `<rect y="700" width="1920" height="380" fill="#06101c"/>` + skyline('brnight', 700, .6, 91, 0);
  s += `<g transform="translate(1250 760)"><path d="M-260 0 L260 0 L220 70 L-230 70Z" fill="#1a1e26" stroke="${INK}" stroke-width="5"/><rect x="-170" y="-90" width="300" height="90" fill="#22262e" stroke="${INK}" stroke-width="5"/><rect x="-80" y="-150" width="150" height="60" fill="#22262e" stroke="${INK}" stroke-width="5"/><rect x="0" y="-210" width="40" height="60" fill="#2a2e36" stroke="${INK}" stroke-width="5"/></g>`;
  const NN = c.n != null ? c.n : 3; const per = 2.3, k = Math.min(NN, Math.floor(Math.max(0, lt - .4) / per) + 1), on = ((lt - .4) % per) < 1.6 && lt > .4 && lt < .4 + NN * per;
  if (on) for (let r = 0; r < 4; r++) { const rr = 80 + ((lt * 260 + r * 90) % 360); s += `<path d="M${1270 - rr} ${560 - rr * .4} A${rr} ${rr} 0 0 1 ${1270 + rr} ${560 - rr * .4}" stroke="#ffd56a" stroke-width="8" fill="none" opacity="${1 - rr / 440}"/>`; }
  if (c.count !== false && lt > .4) s += `<text x="300" y="420" font-size="260" font-weight="900" fill="#ffd56a" font-family="DejaVu Sans" stroke="#000" stroke-width="10" paint-order="stroke">${k}</text>`;
  if (c.label) s += TM(960, 120, 40, c.label, '#e9e2cc', 900, 'middle');
  return s; }
function logCard(c, p) { let s = `<rect width="1920" height="1080" fill="#3a2e26"/><g transform="rotate(-2 960 540)"><rect x="300" y="80" width="1320" height="920" fill="#efe8d4" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 0; k < 14; k++) s += `<path d="M330 ${200 + k * 58} H1590" stroke="#9ab4c6" stroke-width="2"/>`; s += `<path d="M420 90 V990" stroke="#d89a9a" stroke-width="3"/>` + T(960, 160, 46, c.title || 'RADIO LOG · N. PARK', '#2a2a2a', 900);
  c.lines.forEach((ln, i) => { const q = clamp(p * (c.lines.length + .5) - i, 0, 1); if (q <= 0) return; const red = (c.red || []).includes(i);
    s += `<text x="450" y="${250 + i * 116}" font-size="42" font-weight="700" fill="${red ? '#b02a1f' : '#2a3a5a'}" font-family="DejaVu Sans" font-style="italic" opacity="${q}">${ln}</text>`;
    if (red && q >= 1) s += `<path d="M440 ${266 + i * 116} H${450 + ln.length * 22}" stroke="#b02a1f" stroke-width="5"/>`; });
  return s + `</g>`; }
function mathCard(c, p) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 160, 62, c.title, '#222', 900, 'middle', 'letter-spacing="3"');
  if (c.icon) s += `<g opacity="${clamp(p * 4, 0, 1)}">${icon(c.icon, 960, 300, 1.2)}</g>`;
  const y0 = c.icon ? 470 : 360; c.lines.forEach((ln, i) => { const q = clamp(p * (c.lines.length + .6) - i * 1.0, 0, 1); const [txt, col, sz] = typeof ln === 'string' ? [ln, '#222', 76] : ln;
    s += T(960, y0 + i * 150, sz || 76, txt, col || '#222', 900, 'middle', `opacity="${q}"`); });
  return s; }
function tankCard(c, p) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 140, 62, 'THE TANK', '#222', 900, 'middle', 'letter-spacing="4"');
  const lv = c.level == null ? .92 : c.level, q = ease(clamp(p * 2, 0, 1));
  s += `<path d="M300 280 V860 Q560 900 820 860 V280 Q560 240 300 280Z" fill="#d9d4c7" stroke="${INK}" stroke-width="8"/>`;
  const top = 860 - (580 * lv * q); s += `<path d="M308 ${top} Q560 ${top + 20} 812 ${top} V856 Q560 894 308 856Z" fill="#69b3ee" opacity=".85"/>`;
  s += T(560, 620, 64, Math.round(200000 * ease(clamp(p * 2, 0, 1))).toLocaleString('en-US') + ' L', '#1b3d66', 900);
  (c.lines || []).forEach((ln, i) => { const qq = clamp(p * 4 - 1 - i, 0, 1); s += T(1370, 420 + i * 150, i === c.lines.length - 1 ? 84 : 60, ln, i === c.lines.length - 1 ? '#c33a2f' : '#222', 900, 'middle', `opacity="${qq}"`); });
  return s; }
function countCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#14161c"/>` + T(960, 150, 52, c.title || 'UNDER THE LADDER', '#e9e2cc', 900, 'middle', 'letter-spacing="4"');
  const n = Math.round((c.n || 0) * ease(clamp(p * 1.8, 0, 1))); const shown = Math.min(160, Math.round(n / (c.per || 2)));
  for (let k = 0; k < shown; k++) { const x = 220 + (k % 20) * 75 + (Math.floor(k / 20) % 2) * 36, y = 360 + Math.floor(k / 20) * 66; s += `<circle cx="${x}" cy="${y}" r="24" fill="#b9beb6" stroke="${INK}" stroke-width="4"/><circle cx="${x - 8}" cy="${y - 2}" r="5" fill="#3b3f33"/><circle cx="${x + 8}" cy="${y - 4}" r="5" fill="#3b3f33"/>`; }
  s += `<text x="960" y="980" font-size="120" font-weight="900" fill="#ff5a4a" text-anchor="middle" font-family="DejaVu Sans" stroke="#000" stroke-width="8" paint-order="stroke">${n}</text>`;
  if (c.label) s += T(960, 1050, 34, c.label, '#9a9a9a', 800);
  return s; }
function wmapCard(c, p) { let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 100, 52, c.title || 'HARBOR CITY', '#222', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M0 380 Q700 330 1200 420 Q1500 470 1920 400 V640 Q1500 700 1200 650 Q700 580 0 620Z" fill="#7ab0d8" stroke="${INK}" stroke-width="6"/>` + T(300, 520, 40, 'RIVER', '#2f5a7a', 900, 'middle', 'font-style="italic"');
  s += `<rect x="560" y="340" width="40" height="110" fill="#8a8f96" stroke="${INK}" stroke-width="5"/><rect x="560" y="560" width="40" height="110" fill="#8a8f96" stroke="${INK}" stroke-width="5"/>` + T(680, 520, 30, 'BRIDGE (GONE)', '#c33a2f', 900);
  s += `<rect x="400" y="160" width="200" height="110" fill="#f1ece2" stroke="${INK}" stroke-width="5"/>` + T(500, 240, 56, '+', '#c33a2f', 900) + T(500, 300, 28, 'EAST BANK · HOSPITAL', '#222', 800);
  s += `<g transform="translate(760 880) scale(.5)">${waterTower(0, 0, 1, 'brday')}</g>` + T(760, 920, 32, 'WATER TOWER · YOU', '#222', 900);
  if (c.swim) { const q = clamp(p * 2, 0, 1); s += `<path d="M580 500 Q640 600 700 ${560 + 100 * q} L760 ${700 + 120 * q}" stroke="#c33a2f" stroke-width="8" fill="none" stroke-dasharray="20 14"/>` + T(820, 640, 30, '200 m SWIM · 400 m RUN', '#c33a2f', 900, 'start', `opacity="${q}"`); }
  if (c.harbor) { s += `<path d="M1500 680 L1760 680 L1740 720 L1520 720Z" fill="#3a3e46" stroke="${INK}" stroke-width="4"/><rect x="1560" y="640" width="120" height="40" fill="#5a5e66" stroke="${INK}" stroke-width="4"/>` + T(1630, 790, 32, 'HARBOR · FERRY', '#222', 900) + T(1200, 860, 34, '3.2 km', '#c33a2f', 900, 'middle', `opacity="${clamp((p - .3) * 3, 0, 1)}"`) + `<path d="M840 880 Q1200 830 1540 740" stroke="#c33a2f" stroke-width="6" fill="none" stroke-dasharray="16 12" opacity="${clamp((p - .3) * 3, 0, 1)}"/>`; }
  return s; }
const _cardN = cardSVG;
cardSVG = function (c, p, t, dur) { const lt = p * dur;
  if (c.t === 'horn') return hornCard(c, p, lt);
  if (c.t === 'log') return logCard(c, p);
  if (c.t === 'math') return mathCard(c, p);
  if (c.t === 'tank') return tankCard(c, p);
  if (c.t === 'count') return countCard(c, p, t);
  if (c.t === 'wmap') return wmapCard(c, p);
  return _cardN(c, p, t, dur); };

// ===== thumbnail helper env (chroma key layer for tools/thumb.py v2) =====
ENV.tgreen = L => `<rect width="1920" height="1080" fill="#00ff00"/>`;

// =====================================================================
// ===== S1E3 additions: rope descent, raft, harbor, the Harbor Queen ferry
// =====================================================================
const RIV = L => isNw(L) ? '#06101c' : (L === 'brdusk' ? '#3a3448' : '#3e6078');
function ripples(y0, y1, L, seed, n = 50) { let s = ''; for (let i = 0; i < n; i++) s += `<path d="M${rnd(i + seed) * 1900} ${y0 + 10 + rnd(i + seed + 40) * (y1 - y0 - 10)} q40 -8 80 0" stroke="${isNw(L) ? '#1a2a44' : (L === 'brdusk' ? '#6a5a70' : '#8ab0c8')}" stroke-width="4" fill="none" opacity=".7"/>`; return s; }
function crane(x, y, sc, L) { const c = isNw(L) ? '#1a1e26' : (L === 'brdusk' ? '#3a2e36' : '#c9a03a');
  return `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M-60 0 L-40 -420 M60 0 L40 -420 M-50 -100 L50 -200 M50 -100 L-50 -200 M-46 -260 L46 -360 M46 -260 L-46 -360" stroke="${c}" stroke-width="14"/><rect x="-200" y="-470" width="520" height="50" fill="${c}" stroke="${INK}" stroke-width="5"/><rect x="-60" y="-520" width="120" height="50" fill="${c}" stroke="${INK}" stroke-width="5"/><path d="M240 -420 V-300" stroke="${INK}" stroke-width="4"/><rect x="225" y="-300" width="30" height="24" fill="${INK}"/></g>`; }
function ferry(x, y, sc, L, o = {}) { const n = isNw(L), hull = n ? '#c8ccd0' : '#eceae4', sup = n ? '#b4b8bc' : '#f4f2ec', win = n ? '#141a24' : '#6a8aa4';
  let g = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  g += P('M-620 -170 L640 -170 L580 0 L-560 0 Q-600 -70 -620 -170Z', hull, 7) + `<path d="M-612 -120 L626 -120 L620 -100 L-606 -100Z" fill="#1f3c6a"/><path d="M-590 -40 L606 -40" stroke="#b0302a" stroke-width="10"/>`;
  g += `<text x="-200" y="-60" font-size="44" font-weight="900" fill="#1f3c6a" font-family="DejaVu Sans" letter-spacing="4">HARBOR QUEEN</text>`;
  for (let i = 0; i < 22; i++) g += C(-520 + i * 50, -144, 9, win, 2);
  g += R(-500, -300, 900, 130, sup, 6); for (let i = 0; i < 14; i++) g += `<rect x="${-480 + i * 62}" y="-270" width="44" height="40" rx="6" fill="${win}" stroke="${INK}" stroke-width="3"/>`;
  g += R(-380, -400, 620, 100, sup, 6); for (let i = 0; i < 9; i++) g += `<rect x="${-360 + i * 66}" y="-380" width="46" height="36" rx="6" fill="${win}" stroke="${INK}" stroke-width="3"/>`;
  g += R(100, -490, 260, 90, sup, 6) + `<path d="M116 -470 H344 V-430 H116Z" fill="${win}" stroke="${INK}" stroke-width="3"/>`; // wheelhouse
  g += `<path d="M300 -490 v-26 M286 -516 h40" stroke="${INK}" stroke-width="6"/><path d="M290 -530 l40 -8 v24 l-40 -8z" fill="#c9a03a" stroke="${INK}" stroke-width="3"/>`; // air horn
  g += R(-260, -520, 90, 120, '#1f3c6a', 6) + `<rect x="-260" y="-520" width="90" height="26" fill="#b0302a" stroke="${INK}" stroke-width="5"/>`; // funnel
  g += `<rect x="-300" y="-338" width="150" height="40" rx="18" fill="#e0702a" stroke="${INK}" stroke-width="4"/><path d="M-300 -336 v-30 h150 v30" stroke="#8a9094" stroke-width="5" fill="none"/><path d="M-110 -336 v-30 h150 v30" stroke="#8a9094" stroke-width="5" fill="none"/>`; // one lifeboat + one empty davit
  g += `<path d="M-600 -170 L-600 40" stroke="#c9a77a" stroke-width="6"/>` + Array.from({ length: 9 }, (_, k) => `<path d="M-612 ${-150 + k * 22} h24" stroke="#c9a77a" stroke-width="5"/>`).join('') + `<path d="M-588 -170 L-588 40" stroke="#c9a77a" stroke-width="6"/>`; // rope ladder at stern
  g += `<path d="M600 -60 Q680 40 720 160" stroke="${INK}" stroke-width="8" stroke-dasharray="14 8" fill="none"/>`; // anchor chain
  if (o.lit) g += `<rect x="116" y="-470" width="228" height="40" fill="#ffd98a" opacity=".7"/>`;
  return g + `</g>`; }

// rope down the river side of the tower (side view, mid-height)
ENV.wrope = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 820, .7, 52, 0) + `<rect y="820" width="1920" height="260" fill="${RIV(L)}"/>` + ripples(830, 1080, L, 7, 30);
  s += `<path d="M-40 -40 H1500 V60 Q760 140 -40 60Z" fill="${n ? '#3a3e46' : '#a8a29a'}" stroke="${INK}" stroke-width="8"/><rect x="-40" y="40" width="1600" height="40" fill="${n ? '#2a2c32' : '#6a6e74'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M380 60 L560 1140" stroke="${n ? '#2a2e36' : '#7a7e84'}" stroke-width="70"/><path d="M380 60 L560 1140" stroke="${INK}" stroke-width="4" opacity=".6"/><path d="M1620 60 L1440 1140" stroke="${n ? '#2a2e36' : '#7a7e84'}" stroke-width="70"/>`;
  s += `<path d="M420 300 L1580 520 M1580 300 L420 520" stroke="${n ? '#2a2e36' : '#7a7e84'}" stroke-width="20" opacity=".9"/>`;
  const cols = ['#e0a020', '#3a6ab0', '#d9d4c7']; for (let y = 80; y < 1100; y += 34) s += `<path d="M${958 + ((y / 34) % 2 ? 4 : -4)} ${y} L${962 - ((y / 34) % 2 ? 4 : -4)} ${y + 34}" stroke="${cols[Math.floor(y / 340) % 3]}" stroke-width="14" stroke-linecap="round"/>`;
  s += `<path d="M952 80 V1100 M968 80 V1100" stroke="${INK}" stroke-width="2" opacity=".5"/>`;
  return s; };
// raft on the river (pallets on blue drums). Raft deck top = y 1000
ENV.raft = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 640, .8, 63, 0) + `<rect y="640" width="1920" height="440" fill="${RIV(L)}"/>` + ripples(650, 1080, L, 11, 60);
  for (let k = 0; k < 6; k++) s += `<rect x="${600 + k * 125}" y="1000" width="110" height="74" rx="30" fill="#2f6fb5" stroke="${INK}" stroke-width="5"/><path d="M${612 + k * 125} 1036 h86" stroke="#1b3d66" stroke-width="5"/>`;
  s += `<rect x="560" y="984" width="820" height="22" fill="${n ? '#5a4632' : '#a07a4a'}" stroke="${INK}" stroke-width="5"/>` + Array.from({ length: 9 }, (_, k) => `<path d="M${560 + k * 102} 984 v22" stroke="${INK}" stroke-width="3"/>`).join('');
  s += `<rect x="1180" y="940" width="70" height="46" rx="8" fill="#e9e2cc" stroke="${INK}" stroke-width="4"/><rect x="1260" y="944" width="60" height="42" rx="8" fill="#e9e2cc" stroke="${INK}" stroke-width="4"/>`; // water jugs
  return s; };
// the harbor from the water: pier + cranes (left), ferry at anchor (right)
ENV.harbor = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 700, .8, 77, 0);
  s += crane(260, 760, .9, L) + crane(600, 760, .75, L);
  s += `<rect y="700" width="1920" height="380" fill="${RIV(L)}"/>` + ripples(710, 1080, L, 21, 50);
  s += `<rect x="-20" y="740" width="820" height="50" fill="${n ? '#2a2620' : '#7a6a54'}" stroke="${INK}" stroke-width="6"/>` + Array.from({ length: 9 }, (_, k) => `<rect x="${20 + k * 90}" y="790" width="22" height="120" fill="${n ? '#1e1a16' : '#5a4a38'}" stroke="${INK}" stroke-width="4"/>`).join('');
  s += ferry(1380, 900, .72, L);
  return s; };
// ferry wheelhouse
ENV.fwheel = L => { const n = isNw(L); let s = `<rect width="1920" height="1080" fill="${n ? '#2a2e36' : '#c9c4b8'}"/>`;
  s += `<svg x="120" y="110" width="1680" height="400" viewBox="0 340 1920 460" preserveAspectRatio="none">${wsky(L)}${skyline(L, 700, .8, 77, 0)}<rect y="700" width="1920" height="200" fill="${RIV(L)}"/>${crane(300, 760, .7, L)}<rect x="0" y="730" width="900" height="30" fill="${n ? '#2a2620' : '#7a6a54'}"/></svg>`;
  for (const x of [120, 680, 1240, 1800]) s += `<rect x="${x - 14}" y="100" width="28" height="420" fill="${n ? '#3a3e46' : '#e9e6de'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="106" y="96" width="1708" height="428" fill="none" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="200" y="660" width="1520" height="140" fill="${n ? '#3a3e46' : '#8a8f96'}" stroke="${INK}" stroke-width="7"/><rect x="200" y="640" width="1520" height="30" fill="${n ? '#4a4e56' : '#a8adb4'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<g transform="translate(960 600)"><circle r="120" fill="none" stroke="#6a4a2a" stroke-width="22"/><circle r="120" fill="none" stroke="${INK}" stroke-width="3"/>` + Array.from({ length: 8 }, (_, k) => `<path d="M0 0 L${Math.cos(k * Math.PI / 4) * 150} ${Math.sin(k * Math.PI / 4) * 150}" stroke="#6a4a2a" stroke-width="12" stroke-linecap="round"/>`).join('') + `<circle r="24" fill="#4a3a2a" stroke="${INK}" stroke-width="5"/></g>`;
  s += `<rect x="380" y="560" width="160" height="90" rx="10" fill="#2a2c32" stroke="${INK}" stroke-width="5"/><path d="M460 600 L500 530" stroke="#c9a03a" stroke-width="12" stroke-linecap="round"/>` + T(460, 640, 22, 'ENGINE', '#e9e2cc', 800);
  s += `<rect x="1300" y="560" width="300" height="90" rx="8" fill="#20242a" stroke="${INK}" stroke-width="5"/>` + C(1360, 605, 22, '#b02a1f', 4) + T(1490, 595, 24, 'HORN', '#e9e2cc', 900) + T(1490, 630, 18, 'AUTO SIGNAL', '#9aa', 700);
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#1e2026' : '#6a6458'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  if (n) s += `<circle cx="1360" cy="605" r="160" fill="#ff4a3a" opacity=".08"/>`;
  return s; };
// passenger saloon + cafe counter
ENV.fsaloon = L => { const n = isNw(L); let s = `<rect width="1920" height="1080" fill="${n ? '#2e3038' : '#d8d2c4'}"/><rect y="0" width="1920" height="70" fill="${n ? '#24262c' : '#ece6da'}" stroke="${INK}" stroke-width="5"/>`;
  for (let i = 0; i < 6; i++) s += `<rect x="${60 + i * 200}" y="200" width="150" height="190" rx="22" fill="${n ? '#0a1020' : '#8ab0c8'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="1280" y="380" width="640" height="40" fill="${n ? '#3a2e24' : '#8a6a4a'}" stroke="${INK}" stroke-width="5"/>` + T(1600, 300, 70, 'CAFÉ', n ? '#c9a03a' : '#b0302a', 900);
  for (let r = 0; r < 2; r++) for (let k = 0; k < 6; k++) s += `<rect x="${1320 + k * 95}" y="${440 + r * 80}" width="70" height="60" rx="6" fill="${['#c33a2f', '#e9c47a', '#3a6ab0'][(k + r) % 3]}" stroke="${INK}" stroke-width="3" opacity="${n ? .6 : .9}"/>`;
  s += `<rect x="1260" y="640" width="680" height="360" fill="${n ? '#4a3a2a' : '#9a7a5a'}" stroke="${INK}" stroke-width="7"/><rect x="1240" y="620" width="720" height="34" fill="${n ? '#5a4a3a' : '#b89a72'}" stroke="${INK}" stroke-width="6"/>`;
  for (let row = 0; row < 3; row++) for (let k = 0; k < 5; k++) { const x = 60 + k * 230, y = 700 + row * 110; s += `<path d="M${x} ${y} q0 -80 20 -90 h120 q20 10 20 90z" fill="${n ? '#8a4a24' : '#e07a2a'}" stroke="${INK}" stroke-width="5"/><path d="M${x + 10} ${y} v${40}" stroke="${INK}" stroke-width="5"/>`; }
  s += `<path d="M300 610 l30 -6 l4 14 l-30 6z M780 720 l40 0 l0 10 l-40 0z" fill="#e9e2cc" stroke="${INK}" stroke-width="3"/>`; // plates / coat
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#262a34' : '#6a7a8a'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  if (n) s += `<rect width="1920" height="1080" fill="#0a1020" opacity=".2"/>`;
  return s; };
// open top deck: awning, railing, harbor + distant water tower, wheelhouse with air horn (right)
ENV.fdeck = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 640, .75, 91, 0) + `<g transform="translate(330 640) scale(.55)">${waterTower(0, 0, 1, L)}</g>` + `<rect y="640" width="1920" height="440" fill="${RIV(L)}"/>` + ripples(650, 900, L, 31, 30);
  s += `<rect x="1380" y="260" width="600" height="760" fill="${n ? '#9a9ea4' : '#f4f2ec'}" stroke="${INK}" stroke-width="7"/><rect x="1420" y="320" width="460" height="130" fill="${n ? '#141a24' : '#6a8aa4'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M1620 260 v-60 M1590 200 h70" stroke="${INK}" stroke-width="8"/><path d="M1600 186 l90 -18 v52 l-90 -18z" fill="#c9a03a" stroke="${INK}" stroke-width="5"/><path d="M1650 180 Q1640 ${400} 1660 620" stroke="#d9d4c7" stroke-width="5" fill="none"/>`; // air horn + pull cord
  s += `<path d="M-40 60 L1380 140 L1380 180 L-40 110Z" fill="#2f6a4a" stroke="${INK}" stroke-width="6"/>` + Array.from({ length: 6 }, (_, k) => `<path d="M${k * 270} ${66 + k * 15} v${60}" stroke="${INK}" stroke-width="3" opacity=".5"/>`).join('') + `<path d="M100 110 V1000 M1300 180 V1000" stroke="${n ? '#4a4e56' : '#8a8f96'}" stroke-width="12"/>`;
  s += `<path d="M0 860 H1380 M0 920 H1380" stroke="${n ? '#6a6e76' : '#e9e6de'}" stroke-width="10"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M${k * 120} 860 V1000" stroke="${n ? '#6a6e76' : '#e9e6de'}" stroke-width="9"/>`).join('');
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#2a2c32' : '#7a8088'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  return s; };
// stairwell landing in front of the car-deck door (chain drawn in fx)
ENV.fcar = L => { const n = isNw(L); let s = `<rect width="1920" height="1080" fill="${n ? '#2a2c30' : '#6a6e70'}"/>` + Array.from({ length: 60 }, (_, k) => `<circle cx="${40 + (k % 15) * 130}" cy="${60 + Math.floor(k / 15) * 260}" r="6" fill="${INK}" opacity=".4"/>`).join('');
  for (let k = 0; k < 9; k++) s += `<rect x="${0}" y="${280 + k * 80}" width="${560 - k * 60}" height="80" fill="${n ? '#3a3c42' : '#80848a'}" stroke="${INK}" stroke-width="4"/>`; s += `<path d="M40 260 L560 1000" stroke="#c9a03a" stroke-width="10"/>`;
  s += `<rect x="740" y="260" width="440" height="740" rx="30" fill="${n ? '#4a4e44' : '#7a8270'}" stroke="${INK}" stroke-width="10"/><rect x="740" y="260" width="440" height="740" rx="30" fill="none" stroke="#c9a03a" stroke-width="4" stroke-dasharray="30 30" opacity=".5"/>`;
  s += C(960, 440, 70, n ? '#06080a' : '#141618', 10) + `<rect x="1110" y="560" width="30" height="120" rx="10" fill="#8a8f96" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="760" y="180" width="400" height="60" fill="#e0b020" stroke="${INK}" stroke-width="5"/>` + T(960, 228, 44, 'CAR DECK', '#1d1d21', 900);
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#1a1c20' : '#4a4e54'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  return s; };
// crew cabin nine: bunk, porthole, blanket nest, taped drawings, air vent
ENV.fcabin = L => { const n = isNw(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3a3630' : '#cfc4ae'}"/>`;
  s += C(1500, 380, 110, n ? '#0a1020' : '#8ab0c8', 14) + C(1500, 380, 124, 'none', 6);
  s += `<rect x="80" y="300" width="640" height="50" fill="${n ? '#4a3a2a' : '#8a6a4a'}" stroke="${INK}" stroke-width="6"/><rect x="80" y="640" width="640" height="60" fill="${n ? '#4a3a2a' : '#8a6a4a'}" stroke="${INK}" stroke-width="6"/><path d="M90 300 V1000 M710 300 V1000" stroke="${INK}" stroke-width="12"/><rect x="100" y="600" width="600" height="40" fill="#3a5a8a" stroke="${INK}" stroke-width="4"/>`;
  s += Array.from({ length: 7 }, (_, k) => `<rect x="${1630 + k * 26}" y="${236 - (k % 2) * 4}" width="18" height="12" fill="#e9c47a" stroke="${INK}" stroke-width="2"/>`).join('') + `<rect x="1600" y="248" width="240" height="10" fill="#5a5a5a"/><rect x="1620" y="120" width="200" height="110" fill="#8a8f96" stroke="${INK}" stroke-width="6" transform="rotate(-8 1620 230)"/>` + Array.from({ length: 5 }, (_, k) => `<path d="M1640 ${140 + k * 18} h160" stroke="${INK}" stroke-width="5"/>`).join('');
  const pics = [[880, 250, -4], [1080, 300, 5], [900, 470, 3]]; for (const [x, y, r] of pics) s += `<g transform="rotate(${r} ${x + 80} ${y + 60})"><rect x="${x}" y="${y}" width="160" height="120" fill="#f4f0e4" stroke="${INK}" stroke-width="4"/><path d="M${x + 20} ${y + 100} q40 -60 80 -10 q20 20 40 -30" stroke="#3a6ab0" stroke-width="5" fill="none"/><circle cx="${x + 120}" cy="${y + 30}" r="14" fill="#e0b020"/><rect x="${x + 60}" y="${y - 8}" width="40" height="16" fill="#e9e2cc" opacity=".8"/></g>`;
  s += `<path d="M780 1000 q60 -110 200 -90 q140 -40 220 40 q60 30 40 50z" fill="#8a5a6a" stroke="${INK}" stroke-width="6"/><path d="M840 990 q80 -60 180 -40" stroke="#5a3a4a" stroke-width="5" fill="none"/>`;
  s += Array.from({ length: 6 }, (_, k) => `<rect x="${1280 + k * 34}" y="${980 - (k % 2) * 6}" width="22" height="14" fill="#e9c47a" stroke="${INK}" stroke-width="2"/>`).join('');
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#2a2620' : '#6a5a44'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  if (n) s += `<rect width="1920" height="1080" fill="#0a1020" opacity=".2"/>`;
  return s; };

// ===== S1E3 FX =====
const _fxS13 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env, L = shot.light; const has = k => f.includes(k); let s = _fxS13(shot, lt, p, t, front);
  if (!front) {
    if (has('pier') && E === 'harbor') { const g = shot.gn != null ? shot.gn : .6; s += crowd(10, 790, 690, 1.0, Math.round(20 + g * 110), 41, L); }
    if (has('wade') && E === 'harbor') { const q = clamp(p * 1.4, 0, 1); s += crowd(780, 1000, 720 + q * 30, .9, 22, 57, L) + `<rect x="760" y="${770 + 0}" width="300" height="200" fill="${RIV(L)}" opacity=".92"/>`; }
    if (has('heli') && (E === 'harbor' || E === 'fdeck')) { const hx = (shot.hx0 != null ? shot.hx0 : 300) + (shot.hdx != null ? shot.hdx : 500) * p, hy = 180;
      s += `<path d="M${hx} ${hy} L${hx - 220} 1080 L${hx + 220} 1080Z" fill="#fff4c0" opacity=".16"/><ellipse cx="${hx}" cy="${hy}" rx="60" ry="24" fill="#14161c"/><path d="M${hx + 50} ${hy} h80" stroke="#14161c" stroke-width="10"/><path d="M${hx - 90 + Math.sin(t * 40) * 30} ${hy - 30} h${180}" stroke="#14161c" stroke-width="5"/><circle cx="${hx}" cy="${hy + 20}" r="10" fill="#fff"/><circle cx="${hx + 120}" cy="${hy - 6}" r="5" fill="#ff3a2a" opacity="${Math.floor(t * 2) % 2}"/>`; }
    if (has('farlight') && (E === 'harbor' || E === 'fdeck')) s += `<circle cx="160" cy="260" r="8" fill="#fff"/><path d="M160 260 L${60 + Math.sin(t) * 60} 700 L${260 + Math.sin(t) * 60} 700Z" fill="#fff4c0" opacity=".12"/>`;
    if (has('debris') && E === 'raft') s += `<path d="M-40 0 H1960 V140 H-40Z" fill="${isNw(L) ? '#1a1c22' : '#5a5e66'}" stroke="${INK}" stroke-width="6"/><path d="M200 140 L240 700 M1700 140 L1660 700" stroke="${isNw(L) ? '#1a1c22' : '#5a5e66'}" stroke-width="60"/><path d="M120 760 l220 -40 l40 50 l-250 20z M1420 740 l200 -30 l30 60 l-240 0z" fill="#3a3e46" stroke="${INK}" stroke-width="5"/><path d="M1500 800 q60 -70 140 -6 l0 20 h-150z" fill="#a83a2f" stroke="${INK}" stroke-width="5"/><path d="M300 400 L760 940" stroke="#5a5e66" stroke-width="6"/>`;
    if (has('hornpull') && E === 'fdeck') {} // cord swing handled in front
    if (has('blankets') && E === 'fcabin') {}
  }
  if (front) {
    if (E === 'raft') { const wl = shot.wlv || 1046; s += `<path d="M-300 ${wl} ` + Array.from({ length: 30 }, (_, k) => `q40 ${(k % 2 ? 1 : -1) * 8} 80 0`).join(' ') + ` V1400 H-300Z" fill="${RIV(L)}" opacity=".9" transform="translate(${Math.sin(t * 1.5) * 20} 0)"/>`; }
    if (has('chain') && E === 'fcar') { const a = shot.rattle ? Math.sin(t * 38) * 6 : 0; s += `<path d="M770 ${470 + a} Q960 ${560 + a} 1150 ${470 - a} M770 ${640 - a} Q960 ${540 - a} 1150 ${650 + a}" stroke="#9aa0a6" stroke-width="18" stroke-dasharray="26 8" fill="none"/><path d="M770 ${470 + a} Q960 ${560 + a} 1150 ${470 - a} M770 ${640 - a} Q960 ${540 - a} 1150 ${650 + a}" stroke="${INK}" stroke-width="3" stroke-dasharray="26 8" fill="none"/><rect x="930" y="${560 + a}" width="60" height="70" rx="8" fill="#c9a03a" stroke="${INK}" stroke-width="5"/><path d="M940 ${560 + a} q20 -40 40 0" stroke="#8a8f96" stroke-width="8" fill="none"/>`; }
    if (has('porthole') && E === 'fcar') { for (const [dx, dy] of [[-22, 10], [26, 22]]) s += `<circle cx="${960 + dx + Math.sin(t * 2 + dx) * 6}" cy="${440 + dy}" r="26" fill="#8a9284" stroke="${INK}" stroke-width="4"/><circle cx="${952 + dx + Math.sin(t * 2 + dx) * 6}" cy="${436 + dy}" r="5" fill="#ff3a1a"/><circle cx="${968 + dx + Math.sin(t * 2 + dx) * 6}" cy="${434 + dy}" r="5" fill="#ff3a1a"/>`; s += `<circle cx="960" cy="440" r="66" fill="none" stroke="${INK}" stroke-width="10"/>`; }
    if (has('chainopen') && E === 'fcar') { s += `<path d="M700 1000 q60 -30 120 -4 q60 26 120 -6 q60 -20 100 10 q40 -24 90 0" stroke="#9aa0a6" stroke-width="18" stroke-dasharray="26 8" fill="none"/><rect x="1060" y="960" width="60" height="70" rx="8" fill="#c9a03a" stroke="${INK}" stroke-width="5"/><path d="M1070 960 q30 -60 54 -40" stroke="#8a8f96" stroke-width="8" fill="none"/>`; }
    if (has('ajar') && E === 'fcar') { const w = 18 + 30 * ease(clamp(p * 1.5, 0, 1)) * (shot.wide || 1); s += `<path d="M${1180 - w} 290 L1180 280 L1180 1000 L${1180 - w} 1000Z" fill="#020203"/>`;
      if (shot.grab) { const hx = 1180 - w, hy = shot.grab; s += [0, 1, 2, 3].map(k => `<path d="M${hx + 6} ${hy + k * 26} q-34 -6 -40 14 q0 8 10 8 q16 -6 30 0" fill="#9aa092" stroke="${INK}" stroke-width="4"/>`).join(''); }
      if (shot.eyes) { const ex = 1180 - w / 2; for (const ey of (shot.eyey || [520, 700])) s += `<circle cx="${ex - 13}" cy="${ey}" r="7" fill="#ff3a1a"/><circle cx="${ex + 13}" cy="${ey - 2}" r="7" fill="#ff3a1a"/><circle cx="${ex}" cy="${ey}" r="22" fill="#ff3a1a" opacity=".25"/>`; } }
    if (has('swing') && E === 'fdeck') { const a = Math.sin(t * 4) * 40 * Math.exp(-lt * .3); s += `<path d="M1650 180 Q${1640 + a} 400 ${1660 + a * 1.6} 620" stroke="#f4f0e4" stroke-width="7" fill="none"/>`; }
  }
  return s; };

// ===== S1E3 CARDS =====
function hpanelCard(c, p, lt) { let s = `<rect width="1920" height="1080" fill="#1a1c20"/><rect x="260" y="140" width="1400" height="800" rx="30" fill="#2a2e34" stroke="${INK}" stroke-width="10"/>` + T(960, 240, 56, 'HORN · SIGNAL PANEL', '#e9e2cc', 900, 'middle', 'letter-spacing="4"');
  s += `<rect x="360" y="330" width="420" height="220" rx="16" fill="#1d1f22" stroke="${INK}" stroke-width="6"/>` + T(570, 400, 36, 'AUTO SIGNAL', '#9aa', 900) + `<rect x="520" y="430" width="100" height="90" rx="12" fill="#3a3e46" stroke="${INK}" stroke-width="5"/><path d="M570 475 L${c.off ? 540 : 600} 440" stroke="#c9a03a" stroke-width="16" stroke-linecap="round"/>`;
  s += TM(570, 610, 40, '21:00 · 3 SHORT', '#ffd56a', 900, 'middle');
  const lev = c.bat == null ? 0 : c.bat, q = ease(clamp(p * 1.6, 0, 1)), v = 1 - q * (1 - lev); const ang = -150 + 120 * v;
  s += `<circle cx="1260" cy="520" r="200" fill="#e9e2cc" stroke="${INK}" stroke-width="8"/><path d="M1100 520 A160 160 0 0 1 1420 520" stroke="#3a9a5a" stroke-width="20" fill="none"/><path d="M1100 520 A160 160 0 0 1 1150 400" stroke="#c33a2f" stroke-width="20" fill="none"/>`;
  s += `<path d="M1260 520 L${1260 + Math.cos(ang * Math.PI / 180) * 170} ${520 + Math.sin(ang * Math.PI / 180) * 170}" stroke="${INK}" stroke-width="10" stroke-linecap="round"/>` + C(1260, 520, 20, INK, 2) + T(1260, 640, 40, 'BATTERY', '#222', 900);
  s += T(1260, 820, 90, Math.round(v * 100) + '%', v < .05 ? '#ff5a4a' : '#e9e2cc', 900, 'middle', 'stroke="#000" stroke-width="4" paint-order="stroke"');
  return s; }
function drawingCard(c, p) { let s = `<rect width="1920" height="1080" fill="#3a3630"/><g transform="rotate(${c.back ? 2 : -2} 960 540)"><rect x="300" y="90" width="1320" height="900" fill="#f6f2e6" stroke="${INK}" stroke-width="6"/>`;
  const cr = (d, col, w = 10) => `<path d="${d}" stroke="${col}" stroke-width="${w}" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>`;
  if (!c.back) {
    s += cr('M720 880 L760 520 M900 880 L860 520 M740 700 L880 640 M740 640 L880 700', '#5a5a6a', 12) + cr('M700 520 H920 V400 Q810 360 700 400Z', '#5a5a6a', 12) + `<path d="M700 520 H920 V400 Q810 360 700 400Z" fill="#9aa0b0" opacity=".4"/>`;
    s += `<circle cx="500" cy="260" r="40" fill="#ffd400"/>` + Array.from({ length: 10 }, (_, k) => cr(`M${500 + Math.cos(k * .63) * 56} ${260 + Math.sin(k * .63) * 56} L${500 + Math.cos(k * .63) * 120} ${260 + Math.sin(k * .63) * 120}`, '#f0b400', 7)).join('') + cr('M560 300 L700 420', '#f0b400', 6);
    const fig = (x, col, hatd) => cr(`M${x} 360 v-60 M${x} 340 l-26 30 M${x} 340 l26 30 M${x} 360 l-20 40 M${x} 360 l20 40`, col, 9) + `<circle cx="${x}" cy="${282}" r="22" fill="none" stroke="${col}" stroke-width="8"/>` + hatd;
    s += `<g transform="translate(820 400) scale(1.8) translate(-820 -400)">` + fig(760, '#2a3a8a', cr('M736 270 h48 v-14 h-48z', '#1f3c6a', 9)) + fig(820, '#e0a020', cr('M800 262 q20 -24 40 0', '#2a1c16', 9)) + fig(880, '#2a2a2a', cr('M860 266 q20 -36 40 0', '#1f3c6a', 12) + `<circle cx="880" cy="232" r="8" fill="#9a9a9a"/>` + cr('M864 304 h34', '#c33a2f', 9)) + `</g>`;
    s += `<path d="M300 900 q80 -20 160 0 t160 0 t160 0 t160 0 t160 0 t160 0 t160 0 t160 0 V988 H300Z" fill="#3a6ab0" opacity=".55"/>` + cr('M1180 880 L1520 880 L1490 930 L1210 930Z', '#2a2a2a', 9) + cr('M1260 880 V830 H1420 V880 M1370 830 V790 H1410 V830', '#2a2a2a', 8);
    s += cr('M1330 790 v-40 M1330 770 l-14 14 M1330 770 l14 14', '#b0302a', 7) + `<circle cx="1330" cy="738" r="13" fill="none" stroke="#b0302a" stroke-width="6"/>` + cr('M1316 732 l-12 -10 M1344 732 l12 -10', '#b0302a', 6);
    s += cr('M1330 700 Q1200 560 940 420', '#b0302a', 5).replace('stroke-linecap="round"', 'stroke-linecap="round" stroke-dasharray="12 16"');
    s += `<text x="1520" y="210" font-size="76" font-weight="900" fill="#c33a2f" text-anchor="end" font-family="DejaVu Sans" font-style="italic" transform="rotate(-6 1400 190)">DAY 89</text>`;
    if (c.zoom) s += `<circle cx="1420" cy="190" r="${130 + Math.sin(p * 20) * 4}" fill="none" stroke="#ff2a1a" stroke-width="12" opacity="${clamp(p * 3, 0, 1)}"/>`;
  } else {
    const ln = c.lines || []; ln.forEach((l, i) => { const q = clamp(p * (ln.length + .6) - i, 0, 1); s += `<text x="${400 + (i % 2) * 30}" y="${300 + i * 170}" font-size="80" font-weight="700" fill="#2a2a5a" font-family="DejaVu Sans" font-style="italic" opacity="${q}" transform="rotate(${(i % 2 ? 1 : -1) * 1.5} 960 ${300 + i * 170})">${l}</text>`; });
  }
  return s + `</g>`; }
const _cardS13 = cardSVG;
cardSVG = function (c, p, t, dur) { const lt = p * dur;
  if (c.t === 'hpanel') return hpanelCard(c, p, lt);
  if (c.t === 'drawing') return drawingCard(c, p);
  return _cardS13(c, p, t, dur); };

// =====================================================================
// ===== S1E4 additions: lifeboat, Harbor Street station, flooded Harbor Line tunnel, pump room, Hospital station
// =====================================================================
const isSD = L => L === 'subdark' || L === 'subred' || L === 'brnight' || L === 'bred';
Object.assign(LIGHT, {
  sub: t => `<rect width="1920" height="1080" fill="#0a1a18" opacity=".22"/>`,
  subdark: t => `<rect width="1920" height="1080" fill="#040a0c" opacity=".3"/>`,
  subred: t => `<rect width="1920" height="1080" fill="#0a0406" opacity=".18"/><rect width="1920" height="1080" fill="#ff2010" opacity="${.06 + .06 * (Math.sin(t * 4) + 1) / 2}"/>`,
});
const WAT = '#0b1a1c';
function tiles(x, y, w, h, c1, c2, step = 46) { let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c1}"/>`;
  for (let yy = y; yy < y + h; yy += step) s += `<path d="M${x} ${yy} H${x + w}" stroke="${c2}" stroke-width="3"/>`;
  for (let xx = x; xx < x + w; xx += step * 1.6) s += `<path d="M${xx} ${y} V${y + h}" stroke="${c2}" stroke-width="2" opacity=".7"/>`;
  return s; }
function stains(x0, x1, y0, seed, n = 10) { let s = ''; for (let i = 0; i < n; i++) { const x = x0 + rnd(seed + i) * (x1 - x0), h = 80 + rnd(seed + i + 7) * 260; s += `<path d="M${x} ${y0} q${-8 + rnd(i) * 16} ${h * .5} ${4} ${h}" stroke="#4a3a22" stroke-width="${10 + rnd(i + 3) * 18}" opacity=".35" stroke-linecap="round" fill="none"/>`; } return s; }
function waterBand(y0, y1, seed, n = 30) { return `<rect x="-40" y="${y0}" width="2000" height="${y1 - y0}" fill="${WAT}"/>` + Array.from({ length: n }, (_, i) => `<path d="M${rnd(i + seed) * 1900} ${y0 + 8 + rnd(i + seed + 50) * (y1 - y0 - 12)} q30 -6 60 0" stroke="#2a4a4e" stroke-width="3" fill="none" opacity=".8"/>`).join(''); }
function vend(x, y, col, lab) { let s = `<rect x="${x}" y="${y}" width="180" height="380" rx="8" fill="${col}" stroke="${INK}" stroke-width="6"/><rect x="${x + 16}" y="${y + 50}" width="110" height="250" fill="#1a2024" stroke="${INK}" stroke-width="4"/>`;
  for (let r = 0; r < 5; r++) for (let k = 0; k < 3; k++) s += `<rect x="${x + 24 + k * 34}" y="${y + 62 + r * 48}" width="26" height="30" rx="4" fill="${['#c33a2f', '#e0a020', '#3a6ab0', '#e9e2cc'][(r + k) % 4]}" opacity=".85"/>`;
  return s + `<rect x="${x + 136}" y="${y + 80}" width="30" height="90" fill="#2a2e34" stroke="${INK}" stroke-width="3"/>` + T(x + 90, y + 36, 24, lab, '#fff', 900) + `<rect x="${x + 16}" y="${y + 316}" width="110" height="40" fill="#0e1012" stroke="${INK}" stroke-width="3"/>`; }

// street-level entrance to Harbor Street station, next to the harbor (night)
ENV.sentry = L => { const n = isNw(L); let s = wsky(L) + skyline(L, 700, .8, 77, 0) + crane(260, 760, .8, L) + `<rect y="700" width="1920" height="120" fill="${RIV(L)}"/>` + ripples(705, 815, L, 21, 20) + ferry(1550, 790, .32, L);
  s += `<rect y="820" width="1920" height="260" fill="${n ? '#1c1e22' : '#5a5c60'}"/><path d="M0 820 H1920" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M700 1080 L760 880 L1160 880 L1220 1080Z" fill="#06080a" stroke="${INK}" stroke-width="6"/>`;
  for (let k = 0; k < 7; k++) { const y = 900 + k * 26, w = 400 + k * 17; s += `<path d="M${960 - w / 2} ${y} H${960 + w / 2}" stroke="#2a2e34" stroke-width="${4 + k}" opacity="${.9 - k * .1}"/>`; }
  s += `<path d="M700 1080 L760 880 L760 820 M1220 1080 L1160 880 L1160 820" stroke="#6a6e76" stroke-width="10" fill="none"/><path d="M760 830 H1160" stroke="#6a6e76" stroke-width="8"/>`;
  s += `<path d="M1260 880 V620" stroke="#3a3e46" stroke-width="14"/><circle cx="1260" cy="590" r="44" fill="#3fae6a" stroke="${INK}" stroke-width="6"/>` + T(1260, 608, 50, 'M', '#fff', 900);
  s += `<rect x="760" y="720" width="400" height="70" fill="#1f3c6a" stroke="${INK}" stroke-width="5"/>` + T(960, 768, 38, 'HARBOR ST STATION', '#fff', 900);
  return s; };
// the station platform, side view. Platform floor y=1000, flooded track in front
ENV.splat = L => { const d = isSD(L); let s = `<rect width="1920" height="1080" fill="${d ? '#3a3a32' : '#8a8670'}"/>`;
  s += tiles(0, 130, 1640, 870, d ? '#5a5a4c' : '#c9c4a8', d ? '#4a4a3e' : '#aaa58a');
  s += `<rect x="0" y="0" width="1920" height="130" fill="${d ? '#1e2022' : '#4a4e50'}" stroke="${INK}" stroke-width="6"/>` + Array.from({ length: 5 }, (_, k) => `<rect x="${120 + k * 330}" y="96" width="200" height="18" rx="6" fill="${d ? '#2a2e30' : '#6a7070'}" stroke="${INK}" stroke-width="3"/>`).join('');
  s += stains(0, 1640, 130, 11, 14);
  s += `<rect x="0" y="300" width="1640" height="44" fill="#2f6a4a"/><rect x="520" y="200" width="760" height="110" fill="#1f3c6a" stroke="${INK}" stroke-width="6"/>` + T(900, 278, 66, 'HARBOR STREET', '#fff', 900, 'middle', 'letter-spacing="6"');
  s += `<rect x="900" y="470" width="300" height="190" fill="#efe8d4" stroke="${INK}" stroke-width="5"/><path d="M930 600 H1170" stroke="#c33a2f" stroke-width="8"/>` + [940, 1020, 1100, 1160].map((x, i) => C(x, 600, 10, i === 0 || i === 3 ? '#c33a2f' : '#fff', 4)).join('') + `<path d="M1010 520 q30 40 0 80 M1050 520 q30 40 0 80" stroke="#7ab0d8" stroke-width="16" fill="none" opacity=".8"/>` + T(1050, 500, 22, 'HARBOR LINE', '#222', 900) + T(1050, 640, 15, 'HARBOR ST · · · ST. MARY\'S HOSPITAL', '#222', 800);
  s += vend(80, 620, '#b0302a', 'SNACKS') + vend(290, 620, '#2a5a9a', 'SNACKS') + vend(500, 620, '#3a3e46', 'DRINKS');
  s += `<rect x="1300" y="640" width="280" height="360" fill="${d ? '#4a3a2a' : '#8a6a4a'}" stroke="${INK}" stroke-width="6"/><rect x="1280" y="600" width="320" height="50" fill="#c9a03a" stroke="${INK}" stroke-width="5"/>` + T(1440, 640, 34, 'NEWS', '#1d1d21', 900) + `<rect x="1320" y="680" width="240" height="140" fill="#1a1c20" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect x="760" y="900" width="420" height="22" fill="#6b4a2e" stroke="${INK}" stroke-width="5"/><path d="M790 922 v78 M1150 922 v78" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M1640 1080 V560 Q1780 420 1960 430 V1080Z" fill="#050708" stroke="${INK}" stroke-width="8"/><path d="M1640 560 Q1780 420 1960 430" stroke="${d ? '#6a6a5a' : '#c9c4a8'}" stroke-width="18" fill="none"/>`;
  s += `<rect y="1000" width="1920" height="40" fill="${d ? '#3a3c3a' : '#7a7c78'}" stroke="${INK}" stroke-width="5"/><rect y="1030" width="1920" height="12" fill="#d8b52a"/>` + waterBand(1042, 1080, 5, 14);
  return s; };
// inside the stalled subway car at the platform: the shelter
ENV.scar = L => { const d = isSD(L); let s = `<rect width="1920" height="1080" fill="${d ? '#4a5054' : '#b9c0c4'}"/><rect y="0" width="1920" height="120" fill="${d ? '#3a4044' : '#d9dee0'}" stroke="${INK}" stroke-width="5"/>`;
  for (let k = 0; k < 6; k++) s += `<rect x="${60 + k * 310}" y="140" width="250" height="70" fill="${['#c9a03a', '#3a6ab0', '#c33a2f'][k % 3]}" stroke="${INK}" stroke-width="4" opacity=".75"/>`;
  for (let k = 0; k < 4; k++) s += `<rect x="${80 + k * 470}" y="260" width="380" height="300" rx="30" fill="${d ? '#14181a' : '#5a6460'}" stroke="${INK}" stroke-width="8"/>` + tiles(96 + k * 470, 276, 348, 268, d ? '#2a2c26' : '#7a7860', d ? '#22241e' : '#6a6852', 40).replace('<rect', '<rect opacity=".6"');
  for (let k = 0; k < 4; k++) s += `<path d="M${60 + k * 470} 820 q0 -150 30 -170 h360 q30 20 30 170z" fill="#d0682a" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M520 120 V1000 M990 120 V1000 M1460 120 V1000" stroke="#c9ccd0" stroke-width="16"/><path d="M520 120 V1000 M990 120 V1000 M1460 120 V1000" stroke="${INK}" stroke-width="3" opacity=".6"/>`;
  s += `<rect y="1000" width="1920" height="80" fill="${d ? '#2a2c30' : '#5a5e64'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  if (d) s += `<circle cx="960" cy="900" r="320" fill="#ffcf7a" opacity=".1"/>`;
  return s; };
// the flooded tunnel, perspective. vanishing point 960,470. Water plane from y≈760 (edges) to 520 (far)
ENV.stunnel = L => { const d = isSD(L), red = L === 'subred'; const wall = d ? '#26302e' : '#3e4a48', ln = d ? '#1a2220' : '#2e3836';
  let s = `<rect width="1920" height="1080" fill="${wall}"/>`;
  for (let k = 0; k < 12; k++) { const f = Math.pow(.8, k), W = 1150 * f, H = 760 * f; s += `<path d="M${960 - W} ${470 + 420 * f} V${470 - H * .2} Q${960 - W} ${470 - H} 960 ${470 - H} Q${960 + W} ${470 - H} ${960 + W} ${470 - H * .2} V${470 + 420 * f}" stroke="${ln}" stroke-width="${2 + 9 * f}" fill="none"/>`; }
  for (let r = 0; r < 9; r++) { const y = 140 + r * 85; s += `<path d="M0 ${y} L${880} ${430 + (y - 470) * .12}" stroke="${ln}" stroke-width="2" opacity=".8"/><path d="M1920 ${y} L1040 ${430 + (y - 470) * .12}" stroke="${ln}" stroke-width="2" opacity=".8"/>`; }
  s += `<path d="M0 250 L900 445 M0 300 L900 452" stroke="#4a3a2a" stroke-width="22" opacity=".9"/><path d="M0 250 L900 445 M0 300 L900 452" stroke="${INK}" stroke-width="3"/><path d="M1920 210 L1020 440" stroke="#5a5e5a" stroke-width="26"/><path d="M1920 210 L1020 440" stroke="${INK}" stroke-width="3"/>`;
  for (let k = 0; k < 6; k++) { const f = Math.pow(.72, k); s += `<rect x="${960 - 60 * f}" y="${470 - 640 * f}" width="${120 * f}" height="${10 * f + 2}" fill="#3a4240" opacity=".8"/>`; }
  s += `<ellipse cx="960" cy="470" rx="95" ry="80" fill="#020304"/>`;
  s += `<path d="M0 760 L880 515 L1040 515 L1920 760 V1080 H0Z" fill="${WAT}"/>` + Array.from({ length: 40 }, (_, i) => { const u = rnd(i + 3), y = 520 + u * u * 520, w = 20 + u * 80; return `<path d="M${960 + (rnd(i + 40) - .5) * (200 + u * 1900)} ${y} q${w / 2} -${2 + u * 5} ${w} 0" stroke="#2a4a4e" stroke-width="${1 + u * 3}" fill="none" opacity=".8"/>`; }).join('');
  s += `<path d="M0 742 L880 510" stroke="#5a625e" stroke-width="14" opacity=".8"/>`; // submerged walkway edge (left benchwall)
  s += stains(0, 1920, 0, 31, 12);
  if (red) s += `<circle cx="1700" cy="200" r="30" fill="#ff3a1a"/><circle cx="1700" cy="200" r="200" fill="#ff3a1a" opacity=".12"/>`;
  return s; };
// pump station 2, mid-river cross-passage, knee/waist water
ENV.spump = L => { const d = isSD(L); let s = `<rect width="1920" height="1080" fill="${d ? '#2a2e2c' : '#5a605c'}"/>` + Array.from({ length: 30 }, (_, k) => `<path d="M${k * 70} 0 V1080" stroke="${d ? '#242826' : '#4e5450'}" stroke-width="4"/>`).join('');
  s += `<rect x="0" y="0" width="1920" height="90" fill="${d ? '#1a1c1c' : '#3a3e3c'}" stroke="${INK}" stroke-width="5"/>`;
  for (const x of [220, 620]) s += `<rect x="${x}" y="520" width="300" height="420" rx="30" fill="#2f5a7a" stroke="${INK}" stroke-width="7"/><rect x="${x + 40}" y="460" width="220" height="70" fill="#3a3e46" stroke="${INK}" stroke-width="6"/><path d="M${x + 150} 460 V90" stroke="#6a6e76" stroke-width="40"/><path d="M${x + 150} 460 V90" stroke="${INK}" stroke-width="4" fill="none"/>` + C(x + 150, 700, 50, '#1d2a36', 6);
  s += `<rect x="1060" y="200" width="300" height="200" fill="#e9e2cc" stroke="${INK}" stroke-width="5"/>` + T(1210, 250, 30, 'PUMP STATION 2', '#222', 900) + T(1210, 300, 22, 'MID-RIVER · 700 m', '#444', 800) + `<rect x="1100" y="330" width="90" height="40" fill="#c33a2f"/>` + T(1145, 360, 22, 'OFF', '#fff', 900);
  s += `<rect x="1460" y="320" width="320" height="640" fill="#e0702a" stroke="${INK}" stroke-width="7"/><path d="M1620 320 V960" stroke="${INK}" stroke-width="5"/>` + T(1620, 400, 30, 'EMERGENCY', '#fff', 900) + T(1620, 440, 24, 'SUPPLY', '#fff', 900) + `<rect x="1600" y="600" width="40" height="70" fill="#8a8f96" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect y="1000" width="1920" height="80" fill="#1a1c1c"/>` + waterBand(860, 1080, 9, 40).replace(`<rect x="-40" y="860"`, `<rect opacity=".55" x="-40" y="860"`);
  return s; };
// Hospital station (east bank): quarantine sheeting, red emergency light, stairs up on the right
ENV.shosp = L => { const d = isSD(L); let s = `<rect width="1920" height="1080" fill="${d ? '#2e3432' : '#6a706c'}"/>` + tiles(0, 120, 1500, 880, d ? '#4a524e' : '#d8dcd4', d ? '#3e4642' : '#b8beb6');
  s += `<rect x="0" y="0" width="1920" height="120" fill="#1c1e20" stroke="${INK}" stroke-width="6"/><rect x="0" y="300" width="1500" height="40" fill="#b0302a"/><rect x="300" y="190" width="900" height="110" fill="#1f3c6a" stroke="${INK}" stroke-width="6"/>` + T(750, 266, 56, "ST. MARY'S HOSPITAL", '#fff', 900, 'middle', 'letter-spacing="4"');
  s += stains(0, 1500, 120, 51, 10);
  for (let k = 0; k < 5; k++) s += `<path d="M${60 + k * 170} 360 V990 Q${110 + k * 170} 1010 ${160 + k * 170} 990 V360Z" fill="#dfe8e4" opacity=".28" stroke="#9aa6a2" stroke-width="3"/>`;
  s += `<path d="M40 420 L900 460" stroke="#e0c020" stroke-width="26"/><path d="M40 420 L900 460" stroke="${INK}" stroke-width="3" stroke-dasharray="40 40"/>` + T(470, 452, 22, 'QUARANTINE · NO ENTRY', '#1d1d21', 900, 'middle', 'transform="rotate(2.6 470 445)"');
  s += `<rect x="1500" y="120" width="420" height="880" fill="#0e1012"/>`; for (let k = 0; k < 12; k++) s += `<rect x="${1500 + k * 34}" y="${940 - k * 64}" width="${420 - k * 34}" height="60" fill="${d ? '#3a3e3c' : '#6a6e6a'}" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M1500 1000 L1920 230" stroke="#8a8f96" stroke-width="10"/>` + `<rect x="1540" y="130" width="340" height="70" fill="#fff4c0" opacity="${d ? .25 : .5}"/>`;
  s += `<circle cx="1380" cy="170" r="26" fill="#ff3a1a" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect y="1000" width="1920" height="40" fill="${d ? '#3a3c3a' : '#8a8c88'}" stroke="${INK}" stroke-width="5"/><rect y="1030" width="1500" height="12" fill="#d8b52a"/>` + waterBand(1042, 1080, 15, 14);
  return s; };
// the ferry's remaining lifeboat on the night harbor (hull drawn in front fx)
ENV.lboat = L => { let s = wsky(L) + skyline(L, 640, .8, 63, 0) + crane(300, 690, .7, L) + `<rect y="640" width="1920" height="440" fill="${RIV(L)}"/>` + ripples(650, 1080, L, 13, 50) + ferry(1500, 760, .45, L, { lit: 0 });
  return s; };

// ===== S1E4 FX =====
function fig_hand(x, y, s, q, t, k) { const L = 130 * s * q, sw = Math.sin(t * 2 + k) * 6 * s; if (q <= 0) return '';
  return `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="4" rx="${46 * s}" ry="${9 * s}" fill="none" stroke="#3a5a5e" stroke-width="${3 * s}" opacity=".8"/><path d="M0 0 L${sw} ${-L}" stroke="#a8ae9e" stroke-width="${20 * s}" stroke-linecap="round"/><path d="M0 0 L${sw} ${-L}" stroke="${INK}" stroke-width="${3 * s}" opacity=".5"/>` +
    (q > .6 ? [-16, -6, 5, 15].map((dx, i) => `<path d="M${sw + dx * s * .6} ${-L} l${dx * s * .5} ${-(26 + (i % 2) * 8) * s}" stroke="#a8ae9e" stroke-width="${8 * s}" stroke-linecap="round"/>`).join('') + `<path d="M${sw - 12 * s} ${-L + 6 * s} l${-22 * s} ${-10 * s}" stroke="#a8ae9e" stroke-width="${8 * s}" stroke-linecap="round"/>` : '') + `</g>`; }
function wHead(x, y, s, t, k, eyes = 1) { const bob = Math.sin(t * 1.3 + k) * 3 * s;
  return `<g transform="translate(${x} ${y + bob})"><circle cx="0" cy="${-18 * s}" r="${40 * s}" fill="#9aa092" stroke="${INK}" stroke-width="${5 * s}"/>` + (eyes ? `<circle cx="${-14 * s}" cy="${-26 * s}" r="${6 * s}" fill="#ff3a1a"/><circle cx="${14 * s}" cy="${-28 * s}" r="${6 * s}" fill="#ff3a1a"/>` : '') + `<path d="M${-30 * s} ${-60 * s} q20 ${10 * s} 30 0 q10 ${-8 * s} 26 ${4 * s}" stroke="#4a4e44" stroke-width="${8 * s}" fill="none"/><ellipse cx="0" cy="${8 * s}" rx="${62 * s}" ry="${20 * s}" fill="${WAT}"/><ellipse cx="0" cy="0" rx="${56 * s}" ry="${10 * s}" fill="none" stroke="#3a5a5e" stroke-width="${3 * s}"/></g>`; }
function kidSil(x, y, s, teddy = 1) { return `<g transform="translate(${x} ${y}) scale(${s})"><circle cx="0" cy="-150" r="34" fill="#050607"/><path d="M-24 -116 L24 -116 L30 -40 L-30 -40Z" fill="#050607"/><path d="M-14 -40 V0 M14 -40 V0" stroke="#050607" stroke-width="14"/><path d="M-24 -110 L-40 -60 M24 -110 L40 -70" stroke="#050607" stroke-width="12" stroke-linecap="round"/>` + (teddy ? `<circle cx="46" cy="-66" r="18" fill="#050607"/><circle cx="46" cy="-92" r="13" fill="#050607"/><circle cx="36" cy="-102" r="6" fill="#050607"/><circle cx="56" cy="-102" r="6" fill="#050607"/>` : '') + `</g>`; }
function teddyBear(x, y, s) { return `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="-34" rx="34" ry="38" fill="#9a6a3a" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="-92" r="28" fill="#9a6a3a" stroke="${INK}" stroke-width="5"/><circle cx="-22" cy="-114" r="11" fill="#9a6a3a" stroke="${INK}" stroke-width="4"/><circle cx="22" cy="-114" r="11" fill="#9a6a3a" stroke="${INK}" stroke-width="4"/><ellipse cx="0" cy="-82" rx="12" ry="9" fill="#d8b48a"/><circle cx="-10" cy="-98" r="4" fill="${INK}"/><circle cx="10" cy="-98" r="4" fill="${INK}"/><path d="M-30 -40 l-20 20 M30 -40 l20 20" stroke="#9a6a3a" stroke-width="16" stroke-linecap="round"/><path d="M-18 -30 h36" stroke="#c33a2f" stroke-width="7"/></g>`; }
function chalkArrow(x, y, s, num, dir = 1) { return `<g transform="translate(${x} ${y}) scale(${s * dir} ${s})" opacity=".9"><path d="M-70 0 H60 M30 -30 L64 0 L30 30" stroke="#f4f4ee" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>` + (num != null ? `<text x="${x}" y="${y + 70 * s}" font-size="${56 * s}" font-weight="700" fill="#f4f4ee" text-anchor="middle" font-family="DejaVu Sans" font-style="italic" opacity=".9">${num}</text>` : ''); }
const _fxS14 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env, L = shot.light; const has = k => f.includes(k); let s = _fxS14(shot, lt, p, t, front);
  if (!front) {
    if (has('chalk')) for (const c of (shot.ch || [])) s += chalkArrow(c[0], c[1], c[2] || 1, c[3], c[4] || 1);
    if (has('drips') && E === 'splat') { for (const [x, i] of [[220, 0], [640, 1], [1060, 2], [1480, 3]]) { const yy = 130 + ((t * 420 + i * 230) % 850); s += `<path d="M${x} ${yy} v18" stroke="#9ad0e0" stroke-width="6" stroke-linecap="round"/><path d="M${x - 40} 940 h80 l-8 60 h-64z" fill="#3a6ab0" stroke="${INK}" stroke-width="5"/>`; } }
    if (has('tcharge') && E === 'stunnel') { for (let k = 0; k < 5; k++) { const f = Math.pow(.8, k + 1), x = 960 - 260 * f + k * 0, y = 470 - 690 * f; s += `<rect x="${960 - 300 * f}" y="${y}" width="${600 * f}" height="${46 * f}" fill="#5a6a3a" stroke="${INK}" stroke-width="${3 + 3 * f}"/><path d="M${960 - 300 * f} ${y + 23 * f} Q${700 - 200 * f} ${y + 140 * f} 0 ${300 + k * 30}" stroke="#c33a2f" stroke-width="${2 + 4 * f}" fill="none"/>`; if (Math.floor(t * 2 + k) % 2) s += `<circle cx="${960 + 260 * f}" cy="${y + 23 * f}" r="${4 + 8 * f}" fill="#ff2a1a"/>`; } }
    if (has('kid')) { const kx = shot.kx || 1300, ky = shot.ky || 1000, ks = shot.ks || 1; s += kidSil(kx, ky, ks, shot.ted != null ? shot.ted : 1); }
    if (has('prints') && E === 'splat') { for (let k = 0; k < 9; k++) { const x = 1600 - k * 90, y = 1010 + (k % 2) * 12; s += `<ellipse cx="${x}" cy="${y}" rx="20" ry="8" fill="#1a2224" opacity=".8"/><ellipse cx="${x - 22}" cy="${y}" rx="8" ry="6" fill="#1a2224" opacity=".8"/>`; } }
    if (has('teddy')) s += teddyBear(shot.tx || 1640, shot.ty || 1000, shot.ts || 1);
    if (has('tlights') && E === 'sentry') { for (let k = 0; k < 2; k++) { const x = 1700 + k * 120 + Math.sin(t * 1.4 + k) * 80; s += `<path d="M${1880 - k * 60} 600 L${x - 300} 1080 L${x - 60} 1080Z" fill="#fff4c0" opacity=".13"/>`; } }
    if (has('farbeam') && E === 'stunnel') { const on = shot.steady || (Math.floor(lt * 1.8) % 3 !== 0); if (on) s += `<circle cx="${960 + (shot.bx || 40)}" cy="476" r="9" fill="#fff"/><circle cx="${960 + (shot.bx || 40)}" cy="476" r="46" fill="#fff4c0" opacity=".25"/><path d="M${960 + (shot.bx || 40)} 476 L${700} 560 L${1200} 560Z" fill="#fff4c0" opacity=".07"/>`; }
  }
  if (front) {
    if (E === 'stunnel' || E === 'spump') { const wl = shot.wl || (E === 'spump' ? 930 : 900); s += `<path d="M-300 ${wl} ` + Array.from({ length: 34 }, (_, k) => `q35 ${(k % 2 ? 1 : -1) * 6} 70 0`).join(' ') + ` V1500 H-300Z" fill="${WAT}" opacity=".9" transform="translate(${Math.sin(t * 1.2) * 14} 0)"/><path d="M-300 ${wl} H2300" stroke="#3a5a5e" stroke-width="4" opacity=".7"/>`;
      for (const a of (shot.actors || [])) if (a.k !== 'inf') s += `<ellipse cx="${a.x + (a.mv || 0) * lt}" cy="${wl + 2}" rx="${70 * a.s}" ry="${10 * a.s}" fill="none" stroke="#5a7a7e" stroke-width="3" opacity=".7"/>`; }
    if (E === 'lboat') { s += `<path d="M520 960 L1400 960 Q1380 1060 1300 1070 L620 1070 Q540 1060 520 960Z" fill="#e0702a" stroke="${INK}" stroke-width="7"/><path d="M540 990 H1385" stroke="#f4f0e4" stroke-width="10"/>` + T(960, 1050, 30, 'HARBOR QUEEN · 2', '#1d1d21', 900) + `<path d="M-300 1060 ` + Array.from({ length: 34 }, (_, k) => `q35 ${(k % 2 ? 1 : -1) * 6} 70 0`).join(' ') + ` V1500 H-300Z" fill="${RIV(L)}" opacity=".92"/>`;
      if (shot.oar) { const a = Math.sin(t * 2.4) * 30; s += `<path d="M600 900 L${420 + a} 1080 M1320 900 L${1500 - a} 1080" stroke="#a07a4a" stroke-width="12" stroke-linecap="round"/>`; } }
    if (has('heads')) for (let i = 0; i < (shot.hd || []).length; i++) { const h = shot.hd[i]; if (h[3] != null && lt < h[3]) continue; s += wHead(h[0], h[1], h[2], t, i); }
    if (has('hands')) for (let i = 0; i < (shot.hn || []).length; i++) { const h = shot.hn[i], d0 = h[3] || 0, sink = shot.sink ? clamp((lt - d0) / 2.2, 0, 1) : 0; const q = shot.sink ? 1 - ease(sink) : ease(clamp((lt - d0) / 1.0, 0, 1)); s += fig_hand(h[0], h[1], h[2], q, t, i); }
    if (has('splash')) { const q = clamp(lt / 1.8, 0, 1); if (q < 1) { const x = shot.sx || 960, y = shot.sy || 900; for (let k = 0; k < 9; k++) { const a = -Math.PI * (k + 1) / 10; s += `<circle cx="${x + Math.cos(a) * 120 * q}" cy="${y + Math.sin(a) * 160 * q + 200 * q * q}" r="${10 * (1 - q) + 3}" fill="#bfe0e8" opacity="${1 - q}"/>`; } s += `<ellipse cx="${x}" cy="${y}" rx="${40 + 220 * q}" ry="${10 + 40 * q}" fill="none" stroke="#bfe0e8" stroke-width="5" opacity="${1 - q}"/>`; } }
    if (has('torch')) for (const a of (shot.actors || [])) if (a.torch) { const fl = a.f ? -1 : 1, x = a.x + (a.mv || 0) * lt + fl * 92 * a.s, y = a.y - 150 * a.s, len = 1100, ang = (a.ta || 8) * Math.PI / 180, sp = .2;
      const x1 = x + fl * len * Math.cos(ang - sp), y1 = y + len * Math.sin(ang - sp), x2 = x + fl * len * Math.cos(ang + sp), y2 = y + len * Math.sin(ang + sp);
      s += `<path d="M${x} ${y} L${x1} ${y1} L${x2} ${y2}Z" fill="#fff4c0" opacity=".16"/><path d="M${x} ${y} L${x + fl * len * .5 * Math.cos(ang)} ${y + len * .5 * Math.sin(ang) - 30} L${x + fl * len * .5 * Math.cos(ang)} ${y + len * .5 * Math.sin(ang) + 30}Z" fill="#fff8d8" opacity=".14"/><rect x="${x - (fl > 0 ? 34 : 0) * a.s}" y="${y - 10 * a.s}" width="${34 * a.s}" height="${20 * a.s}" rx="5" fill="#4a4d55" stroke="${INK}" stroke-width="3"/><circle cx="${x}" cy="${y}" r="${12 * a.s}" fill="#fff8d8"/>`; }
    if (has('tblast')) { const q = clamp(lt / 2.5, 0, 1), wy = 1080 - 560 * ease(q); s += `<rect x="-300" y="-300" width="2520" height="1680" fill="#fff4d0" opacity="${Math.max(0, .8 - q * 2)}"/><path d="M-300 ${wy} q240 -70 480 0 t480 0 t480 0 t480 0 t480 0 V1500 H-300Z" fill="#2a5a62" opacity=".95"/>` + Array.from({ length: 14 }, (_, k) => `<path d="M${-200 + k * 170} ${wy + 10 + Math.sin(t * 6 + k) * 12} q40 -30 90 -6" stroke="#e8f4f4" stroke-width="10" fill="none" stroke-linecap="round"/>`).join('') + `<path d="M-300 ${wy + 40} H2300" stroke="#bfe0e8" stroke-width="6" opacity=".6"/>`; }
  }
  return s; };

// ===== S1E4 CARDS =====
function tprofCard(c, p) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 110, 54, c.title || 'THE HARBOR LINE · UNDER THE RIVER', '#222', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M120 300 H1800" stroke="#3a6ab0" stroke-width="6"/><path d="M380 300 Q960 360 1540 300 L1540 420 Q960 520 380 420Z" fill="#7ab0d8" stroke="${INK}" stroke-width="5"/>` + T(960, 360, 34, 'RIVER', '#2f5a7a', 900, 'middle', 'font-style="italic"');
  s += `<path d="M120 300 V560 L380 560 Q960 900 1540 560 L1800 560 V300" fill="none" stroke="${INK}" stroke-width="6"/>`;
  const tube = (y0) => `M200 ${y0} L400 ${y0} Q960 ${y0 + 260} 1520 ${y0} L1720 ${y0}`; s += `<path d="${tube(640)}" stroke="#8a8f96" stroke-width="90" fill="none"/><path d="${tube(640)}" stroke="${INK}" stroke-width="4" fill="none"/>`;
  const q = ease(clamp(p * 2, 0, 1)); s += `<path d="${tube(652)}" pathLength="100" stroke="#1b4a6a" stroke-width="${40 + 24 * q}" fill="none" stroke-dasharray="0 14 72 100" opacity=".9"/>`;
  s += `<rect x="150" y="560" width="160" height="60" fill="#1f3c6a"/>` + T(230, 600, 22, 'HARBOR ST', '#fff', 900) + `<rect x="1610" y="560" width="180" height="60" fill="#b0302a"/>` + T(1700, 600, 22, "ST. MARY'S", '#fff', 900);
  const lab = (x, y, a, b, col, k) => { const o = clamp(p * 5 - k, 0, 1); return `<g opacity="${o}"><path d="M${x} ${y} V${y + 80}" stroke="${col}" stroke-width="4" stroke-dasharray="10 8"/>` + T(x, y + 112, 30, a, col, 900) + T(x, y + 146, 24, b, '#444', 800) + `</g>`; };
  s += lab(470, 690, 'KNEE', '300 m', '#2f6a4a', 1) + lab(720, 740, 'WAIST · 1.1 m', '500 m', '#c9803a', 2) + lab(1010, 770, 'CHEST · 1.4 m', '700 m · PUMP ROOM', '#c33a2f', 3) + lab(1420, 700, 'KNEE', '1,100 m', '#2f6a4a', 4);
  s += T(960, 175, 34, c.note || '1.4 km · 12 °C WATER', '#c33a2f', 900, 'middle', `opacity="${clamp(p * 4 - 1.5, 0, 1)}"`);
  if (c.you != null) { const x = 200 + 1520 * c.you; s += `<circle cx="${x}" cy="${640 + 260 * 4 * (c.you) * (1 - c.you) * .9 - 10}" r="18" fill="#ffd400" stroke="${INK}" stroke-width="5"/>`; }
  return s; }
function chalkCard(c, p) { let s = tiles(0, 0, 1920, 1080, '#3a4440', '#2a3230', 90) + stains(0, 1920, 0, 61, 10);
  const q = clamp(p * 2.5, 0, 1); const ay = c.msg ? 300 + c.msg.length * 150 + 40 : 480; s += `<g opacity="${q}">` + chalkArrow(960, ay, c.msg ? 2.2 : 3.2, null, c.dir || 1) + `</g>`;
  if (c.n != null) s += `<text x="960" y="820" font-size="230" font-weight="700" fill="#f4f4ee" text-anchor="middle" font-family="DejaVu Sans" font-style="italic" opacity="${clamp(p * 3 - .6, 0, 1)}">${c.n}</text>`;
  if (c.msg) c.msg.forEach((m, i) => { s += `<text x="960" y="${300 + i * 150}" font-size="110" font-weight="700" fill="#f4f4ee" text-anchor="middle" font-family="DejaVu Sans" font-style="italic" opacity="${clamp(p * (c.msg.length + .6) - i, 0, 1)}" transform="rotate(-2 960 540)">${m}</text>`; });
  if (c.label) s += TM(960, 1020, 36, c.label, '#e9e2cc', 900, 'middle');
  return s; }
function timerCard(c, p, lt) { let s = `<rect width="1920" height="1080" fill="#0a0c10"/>` + T(960, 200, 52, c.title || 'FREEZE', '#e9e2cc', 900, 'middle', 'letter-spacing="6"');
  const v = Math.max(0, Math.round((c.from || 60) - (c.rate || 10) * lt)); s += `<text x="960" y="700" font-size="380" font-weight="900" fill="${v < 15 ? '#ff5a4a' : '#ffd56a'}" text-anchor="middle" font-family="DejaVu Sans" stroke="#000" stroke-width="10" paint-order="stroke">${c.fixed != null ? c.fixed : v}</text>`;
  if (c.label) s += T(960, 900, 44, c.label, '#9aa', 800);
  return s; }
const _cardS14 = cardSVG;
cardSVG = function (c, p, t, dur) { const lt = p * dur;
  if (c.t === 'tprof') return tprofCard(c, p);
  if (c.t === 'chalk') return chalkCard(c, p);
  if (c.t === 'timer') return timerCard(c, p, lt);
  return _cardS14(c, p, t, dur); };

// =====================================================================
// ===== S1E5 additions: St. Mary's Hospital — quarantine corridor, glass wing, Mia (the child)
// =====================================================================
const _tilesNewS5 = tiles;
function _tilesOldS5(y0, y1, col1, col2) {
  let s = `<rect x="0" y="${y0}" width="1920" height="${y1 - y0}" fill="${col1}"/>`;
  for (let i = -12; i <= 12; i++) s += `<path d="M${960 + i * 60} ${y0} L${960 + i * 260} ${y1}" stroke="${col2}" stroke-width="3"/>`;
  for (let k = 0; k < 8; k++) { const y = y0 + (y1 - y0) * Math.pow(k / 8, 1.6); s += `<path d="M0 ${y} H1920" stroke="${col2}" stroke-width="3"/>`; }
  return s;
}
tiles = function (a, b, c, d, e, f, g) { return typeof c === 'string' ? _tilesOldS5(a, b, c, d) : _tilesNewS5(a, b, c, d, e, f, g); };
Object.assign(LIGHT, {
  hosp: t => `<rect width="1920" height="1080" fill="#0a1c1a" opacity=".22"/>`,
  hospdim: t => `<rect width="1920" height="1080" fill="#040c0c" opacity=".45"/>`,
  hospred: t => `<rect width="1920" height="1080" fill="#0a0406" opacity=".25"/><rect width="1920" height="1080" fill="#ff2010" opacity="${.07 + .08 * (Math.sin(t * 5) + 1) / 2}"/>`,
  hospflick: t => { const k = Math.floor(t * 10); const o = rnd(k) > .72 ? .7 : (rnd(k + 5) > .7 ? .45 : .2); return `<rect width="1920" height="1080" fill="#030808" opacity="${o}"/>`; },
});
// Mia — 8 years old, hospital gown, yellow cardigan, dark bob, teddy
const _figS15 = figure;
figure = function (a, t, lt, light) {
  if (a.k !== 'mia') return _figS15(a, t, lt, light);
  const x = a.x + (a.mv || 0) * lt, fl = a.f ? -1 : 1, sc = (a.s || 1) * .8, p = a.p || 'stand', e = a.e || 'calm';
  const sw = p === 'walk' ? Math.sin((t + lt) * 5) * 16 : 0, sit = p === 'sit', hip = sit ? [0, -50] : [0, -78], neck = sit ? [0, -104] : [0, -132], head = [0, sit ? -150 : -180];
  let g = '';
  const legs = sit ? `M0 -50 L30 -50 L34 0 M0 -50 L-6 -26 L0 0` : `M0 -78 L${-12 + sw} -40 L${-14 + sw} 0 M0 -78 L${12 - sw} -40 L${14 - sw} 0`;
  g += `<path d="${legs}" stroke="${INK}" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="${legs}" stroke="#e9e6dc" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
  g += `<ellipse cx="${-14 + sw}" cy="0" rx="14" ry="6" fill="#c33a2f" stroke="${INK}" stroke-width="3"/><ellipse cx="${14 - sw}" cy="0" rx="14" ry="6" fill="#c33a2f" stroke="${INK}" stroke-width="3"/>`;
  g += P(`M${neck[0] - 26} ${neck[1]} L${neck[0] + 26} ${neck[1]} L${hip[0] + 34} ${hip[1] + 22} L${hip[0] - 34} ${hip[1] + 22}Z`, '#a9c7c0', 5);
  g += P(`M${neck[0] - 28} ${neck[1] + 2} L${neck[0] - 8} ${neck[1] + 2} L${hip[0] - 12} ${hip[1] + 6} L${hip[0] - 36} ${hip[1] + 6}Z`, '#e6b52a', 4) + P(`M${neck[0] + 28} ${neck[1] + 2} L${neck[0] + 8} ${neck[1] + 2} L${hip[0] + 12} ${hip[1] + 6} L${hip[0] + 36} ${hip[1] + 6}Z`, '#e6b52a', 4);
  // arms: left holds teddy to chest, right swings / points
  const armR = p === 'point' ? `M${neck[0] + 20} ${neck[1] + 8} L${neck[0] + 56} ${neck[1] + 2} L${neck[0] + 96} ${neck[1] - 6}` : `M${neck[0] + 20} ${neck[1] + 8} L${neck[0] + 30} ${neck[1] + 44} L${neck[0] + 28 + sw * .5} ${neck[1] + 76}`;
  g += `<path d="${armR}" stroke="${INK}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="${armR}" stroke="#e6b52a" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
  if (a.ted !== 0) g += teddyBear(neck[0] - 30, neck[1] + 62, .8);
  g += `<path d="M${neck[0] - 20} ${neck[1] + 8} L${neck[0] - 24} ${neck[1] + 44} L${neck[0] - 4} ${neck[1] + 50}" stroke="${INK}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M${neck[0] - 20} ${neck[1] + 8} L${neck[0] - 24} ${neck[1] + 44} L${neck[0] - 4} ${neck[1] + 50}" stroke="#e6b52a" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  const blink = ((t + a.x % 5) % 4.1) < .12;
  let eyes = blink ? `<path d="M-20 -4 q6 4 12 0 M8 -4 q6 4 12 0" stroke="${INK}" stroke-width="4" fill="none"/>` : `<circle cx="-14" cy="-4" r="8" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="14" cy="-4" r="8" fill="#fff" stroke="${INK}" stroke-width="3"/><circle cx="-13" cy="-3" r="4.5" fill="${INK}"/><circle cx="15" cy="-3" r="4.5" fill="${INK}"/>`;
  let mouth = `<path d="M-6 20 h12" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`, brows = '';
  if (e === 'soft') mouth = `<path d="M-9 17 q9 9 18 0" stroke="${INK}" stroke-width="4" fill="none" stroke-linecap="round"/>`;
  if (e === 'sad') { mouth = `<path d="M-8 24 q8 -8 16 0" stroke="${INK}" stroke-width="4" fill="none" stroke-linecap="round"/>`; brows = `<path d="M-24 -20 l14 -7 M8 -27 l14 7" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`; }
  if (e === 'fear') { mouth = `<ellipse cx="0" cy="22" rx="6" ry="8" fill="${INK}"/>`; brows = `<path d="M-24 -22 l14 -8 M8 -30 l14 8" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`; }
  g += `<g transform="translate(${head[0]},${head[1]})"><path d="M-34 -10 q-26 14 -22 60" stroke="${INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M34 -10 q26 14 22 60" stroke="${INK}" stroke-width="22" fill="none" stroke-linecap="round"/><circle r="44" fill="#e9cdb0" stroke="${INK}" stroke-width="6"/><path d="M-46 -6 Q-48 -52 0 -54 Q48 -52 46 -6 Q34 -30 0 -32 Q-34 -30 -46 -6Z" fill="#2a1a12" stroke="${INK}" stroke-width="5"/>${eyes}${brows}${mouth}<circle cx="-26" cy="14" r="7" fill="#e8907a" opacity=".5"/><circle cx="26" cy="14" r="7" fill="#e8907a" opacity=".5"/></g>`;
  return `<g transform="translate(${x},${a.y + (a.mvy || 0) * lt}) scale(${sc * fl},${sc})">${g}</g>`;
};

// ---------- quarantine corridor (perspective, glass cells on both walls, kid at the end) ----------
function qGlass(side, a, b, seed, L, inf) { // a,b = 0..1 along the wall from near to far
  const X = u => side < 0 ? 740 * u : 1920 - (1920 - 1180) * u, top = x => side < 0 ? x * 320 / 740 : (1920 - x) * 320 / 740, bot = x => side < 0 ? 1080 - x * 460 / 740 : 1080 - (1920 - x) * 460 / 740;
  const x0 = X(a), x1 = X(b), t0 = top(x0), t1 = top(x1), b0 = bot(x0), b1 = bot(x1), f = .14, g = .82;
  const yy = (tt, bb, k) => tt + (bb - tt) * k;
  const pts = [[x0, yy(t0, b0, f)], [x1, yy(t1, b1, f)], [x1, yy(t1, b1, g)], [x0, yy(t0, b0, g)]];
  let s = `<path d="M${pts.map(p => p.join(' ')).join(' L')}Z" fill="#050b0c" stroke="#8ea29c" stroke-width="${3 + 8 * (1 - b)}"/>`;
  s += `<path d="M${pts.map(p => p.join(' ')).join(' L')}Z" fill="#2f5a52" opacity=".3"/>`;
  if (inf) { const cx = (x0 + x1) / 2, H = (b0 - t0 + b1 - t1) / 2, sc = H / 760; for (let k = 0; k < inf; k++) { const px = x0 + (x1 - x0) * (.25 + .5 * rnd(seed + k)), py = yy((t0 + t1) / 2, (b0 + b1) / 2, g) - 6; s += figure({ k: 'inf', x: px, y: py, s: sc * (.9 + .2 * rnd(seed + k + 4)), p: k % 2 ? 'still' : 'lunge', f: side < 0 ? 1 : 0, v: seed + k }, 0, 0, L); } }
  s += `<path d="M${pts[0][0]} ${pts[0][1]} L${pts[1][0]} ${pts[1][1]} L${pts[1][0]} ${pts[1][1] + (pts[2][1] - pts[1][1]) * .5} L${pts[0][0]} ${pts[0][1] + (pts[3][1] - pts[0][1]) * .45}Z" fill="#cfeee6" opacity=".12"/>`;
  return s;
}
ENV.qcorr = L => { let s = hallway(L, { signL: ' ', signR: ' ', wall: '#8a9a92', wall2: '#74847c', floor: '#8d948b', door: '#5f716b', end: '#162220' });
  s += `<rect x="740" y="320" width="440" height="300" fill="#0c1614"/><circle cx="960" cy="470" r="150" fill="#bff0d8" opacity=".10"/><circle cx="960" cy="470" r="60" fill="#e8fff2" opacity=".16"/>`;
  const cells = [[.04, .30], [.34, .56], [.60, .76], [.80, .92]];
  cells.forEach((c, i) => { s += qGlass(-1, c[0], c[1], 10 + i * 3, L, i < 3 ? 3 - (i > 1 ? 1 : 0) : 2) + qGlass(1, c[0], c[1], 40 + i * 5, L, i < 3 ? 3 - (i > 1 ? 1 : 0) : 2); });
  // hanging plastic sheets + hazard tape
  for (const [x, w, y0, op] of [[170, 150, 0, .38], [1560, 150, 0, .38], [560, 70, 250, .3], [1300, 70, 250, .3]]) s += `<path d="M${x} ${y0} h${w} v${700 - y0 * .5} q-${w / 2} 30 -${w} 0Z" fill="#e8f4f0" opacity="${op}" stroke="#cfe3dc" stroke-width="3"/>`;
  s += `<path d="M0 120 L740 330" stroke="#e0b81a" stroke-width="16" stroke-dasharray="26 22"/><path d="M1920 120 L1180 330" stroke="#e0b81a" stroke-width="16" stroke-dasharray="26 22"/>`;
  s += `<rect x="780" y="268" width="360" height="62" rx="6" fill="#7a1612" stroke="${INK}" stroke-width="5"/>` + T(960, 314, 38, 'QUARANTINE', '#ffd8d0', 900, 'middle', 'letter-spacing="4"');
  s += `<path d="M0 1000 L740 640" stroke="#7a1612" stroke-width="8" opacity=".5"/>`;
  return s; };
// ---------- glass wall, side-on: infected stand behind glass on the left, corridor on the right ----------
ENV.qwin = L => { let s = `<rect width="1920" height="1080" fill="#a9b8af"/>` + tiles(880, 1080, '#aeb4aa', '#969c92') + `<rect y="872" width="1920" height="14" fill="#7fa49c"/><rect y="0" width="1920" height="90" fill="#dfe8e2"/>`;
  for (let k = 0; k < 4; k++) s += `<rect x="${200 + k * 460}" y="36" width="260" height="14" rx="7" fill="#f4faf2" stroke="#9aa59c" stroke-width="2"/>`;
  s += `<rect x="40" y="130" width="1180" height="780" fill="#050b0c" stroke="#8ea29c" stroke-width="12"/><path d="M430 130 V910 M820 130 V910" stroke="#8ea29c" stroke-width="12"/>`;
  s += `<path d="M60 560 h1140" stroke="#13201e" stroke-width="3"/><rect x="60" y="800" width="1140" height="90" fill="#0a1514"/>`;
  s += R(1300, 230, 360, 110, '#7a1612', 6, 'rx="8"') + T(1480, 303, 44, 'QUARANTINE', '#ffd8d0', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M1260 130 V870" stroke="#8ea29c" stroke-width="8"/>` + R(1500, 380, 220, 500, '#6f827b', 7) + R(1520, 400, 180, 150, '#0c1614', 5);
  return s; };
ENV.wardDoor = L => { let s = `<rect width="1920" height="1080" fill="#a9b8af"/>` + tiles(880, 1080, '#aeb4aa', '#969c92') + `<rect y="872" width="1920" height="14" fill="#7fa49c"/>`;
  s += R(700, 200, 520, 680, '#e6c86a', 8) + R(740, 240, 440, 600, '#f0d98a', 5) + R(760, 80, 400, 80, '#2f6a5a', 6) + T(960, 138, 44, 'WARD 4 · CHILDREN', '#fff', 900, 'middle');
  s += `<path d="M880 420 q0 -90 40 -90 q40 0 40 90 v140 h-80z" fill="#f2c418" stroke="${INK}" stroke-width="5"/><circle cx="940" cy="320" r="34" fill="#f2c418" stroke="${INK}" stroke-width="5"/><circle cx="930" cy="312" r="5" fill="${INK}"/><path d="M930 290 v-30 M956 292 v-28" stroke="${INK}" stroke-width="7"/><circle cx="905" cy="470" r="8" fill="#a8641c"/><circle cx="935" cy="520" r="9" fill="#a8641c"/><circle cx="960" cy="450" r="8" fill="#a8641c"/>`;
  s += R(1120, 520, 60, 36, '#c33a2f', 4); return s; };
// fx: panes over the glass (cracks / slaps), kid at the corridor's end, rising fuel gauge
const _fxS15 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env, L = shot.light; const has = k => f.includes(k); let s = _fxS15(shot, lt, p, t, front);
  if (!front) {
    if (has('valve') && E === 'generator') s += `<g transform="translate(1740 660)"><path d="M0 -300 V0" stroke="#5a6a6a" stroke-width="30"/><circle r="90" fill="none" stroke="#c33a2f" stroke-width="16"/><path d="M-90 0 H90 M0 -90 V90 M-64 -64 L64 64 M64 -64 L-64 64" stroke="#c33a2f" stroke-width="10"/><circle r="16" fill="#8a2a22"/></g>`;
    if (has('kidend') && E === 'qcorr') s += kidSil(960, shot.ky || 700, shot.ks || .62, shot.ted != null ? shot.ted : 1);
  }
  if (front) {
    if (E === 'qwin') { s += `<rect x="40" y="130" width="1180" height="780" fill="#7fd0c0" opacity=".09"/><path d="M70 150 L300 150 L120 880 L70 880Z" fill="#fff" opacity=".07"/><path d="M470 150 L560 150 L420 880 L370 880Z" fill="#fff" opacity=".05"/>`;
      const cr = shot.cr || 0; for (let k = 0; k < cr; k++) { const cx = 220 + rnd(k + 3) * 900, cy = 260 + rnd(k + 9) * 540; s += `<path d="M${cx} ${cy} l${40 + rnd(k) * 60} ${-30 + rnd(k + 1) * 60} l${30} ${-40 + rnd(k + 2) * 80} M${cx} ${cy} l${-60 - rnd(k + 5) * 50} ${20 + rnd(k + 6) * 40} l${-20} ${50} M${cx} ${cy} l${10} ${70 + rnd(k + 4) * 60}" stroke="#eafff8" stroke-width="3" fill="none" opacity=".85"/>`; }
      if (has('slap')) for (let k = 0; k < (shot.sl || 3); k++) { const cx = 200 + rnd(k + 20) * 900, cy = 340 + rnd(k + 30) * 380, on = Math.floor(t * 3 + k) % 2; s += `<g transform="translate(${cx} ${cy + on * 8}) scale(${.8 + rnd(k) * .5})"><ellipse rx="34" ry="42" fill="#b9beb6" stroke="${INK}" stroke-width="5"/><path d="M-26 -30 l-8 -34 M-8 -40 l-2 -38 M12 -40 l6 -36 M28 -26 l14 -30" stroke="#b9beb6" stroke-width="12" stroke-linecap="round"/></g>`; } }
    if (has('gauge')) { const lv = shot.lv != null ? shot.lv : 940, q = clamp(lv / 1000, 0, 1); s += `<g transform="translate(1260 120)"><rect width="300" height="760" rx="30" fill="#1a1e20" stroke="${INK}" stroke-width="8"/><rect x="30" y="${60 + 640 * (1 - q)}" width="240" height="${640 * q}" rx="14" fill="${q < .3 ? '#c33a2f' : '#d8b52a'}"/><text x="150" y="40" font-size="40" font-weight="900" fill="#e9e2cc" text-anchor="middle" font-family="DejaVu Sans">FUEL</text><text x="150" y="740" font-size="52" font-weight="900" fill="#fff" text-anchor="middle" font-family="DejaVu Sans">${lv} L</text></g>`; }
  }
  return s; };

// =====================================================================
// ===== S1E6: Zombie Outbreak — 30 Days To Catch The Last Boat Out =====
// =====================================================================
// navy patrol boat, side view, bow to the right. (x,y)= waterline centre. o.beam=1 draws two searchlight cones.
function navy(x, y, sc, L, o = {}) { const n = isNw(L), hull = n ? '#5a626c' : '#8a929c', sup = n ? '#6c747e' : '#a4acb6';
  let s = '';
  if (o.beam) { const sw = Math.sin((o.t || 0) * .9) * 80;
    s += `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M20 -250 L${-900 + sw} 120 L${-560 + sw} 260Z" fill="#fff4c0" opacity=".17"/><path d="M60 -250 L${900 - sw} 40 L${760 - sw} 230Z" fill="#fff4c0" opacity=".15"/></g>`; }
  s += `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<path d="M-470 -90 L380 -90 L540 -140 L410 40 L-440 40Z" fill="${hull}" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/><path d="M-460 -50 H430" stroke="#2a2e34" stroke-width="6"/>`;
  s += `<rect x="-230" y="-190" width="360" height="100" fill="${sup}" stroke="${INK}" stroke-width="8"/><rect x="-140" y="-262" width="200" height="74" fill="${sup}" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="-124" y="-244" width="168" height="34" fill="${n ? '#e8c46a' : '#6a8aa4'}" stroke="${INK}" stroke-width="5"/>`;
  for (let k = 0; k < 6; k++) s += `<rect x="${-210 + k * 54}" y="-170" width="30" height="22" fill="${n ? '#e8c46a' : '#6a8aa4'}" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M-40 -262 V-380 M-100 -350 H20" stroke="${INK}" stroke-width="10"/><circle cx="-40" cy="-390" r="9" fill="#ff3a2a"/><circle cx="-40" cy="-390" r="28" fill="#ff3a2a" opacity=".25"/>`;
  s += `<circle cx="30" cy="-262" r="16" fill="#fff8d0" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="250" y="-124" width="90" height="34" rx="8" fill="${sup}" stroke="${INK}" stroke-width="6"/><path d="M330 -110 H460" stroke="${INK}" stroke-width="14" stroke-linecap="round"/>`;
  s += `<rect x="-420" y="-130" width="170" height="40" fill="${sup}" stroke="${INK}" stroke-width="6"/><path d="M-470 -130 H-250 M-470 -130 V-90" stroke="${INK}" stroke-width="5"/>`;
  s += T(-30, -60, 30, 'P-114', '#e9e2cc', 900);
  s += `<path d="M-480 52 q80 18 160 0 q80 -18 160 0 q80 18 160 0 q80 -18 160 0 q80 18 160 0" stroke="#d9e6ee" stroke-width="6" fill="none" opacity=".6"/>`;
  if (o.foam) s += `<path d="M380 40 q80 -30 190 -30 q-60 20 -110 50 q-40 4 -80 -20z" fill="#e8f2f6" stroke="${INK}" stroke-width="4"/>`;
  return s + `</g>`; }
function pierDeck(L, y0 = 960) { const n = isNw(L); let s = `<rect x="-20" y="${y0}" width="1960" height="${1100 - y0}" fill="${n ? '#3a2e22' : '#8a6a4a'}"/><path d="M-20 ${y0} H1940" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 0; k < 20; k++) s += `<path d="M${k * 100 + (k % 3) * 8} ${y0} v${1100 - y0}" stroke="${INK}" stroke-width="4" opacity=".6"/>`;
  for (let k = 0; k < 40; k++) s += `<rect x="${(k * 83) % 1900}" y="${y0 + 10 + (k * 37) % 100}" width="${24 + (k % 4) * 8}" height="5" fill="${n ? '#4a3a2a' : '#a07a52'}" opacity=".7"/>`;
  return s; }
function lampPost(x, top, L, on = 1) { const n = isNw(L); return `<path d="M${x} ${top + 400} V${top}" stroke="${INK}" stroke-width="16"/><path d="M${x} ${top + 400} V${top}" stroke="${n ? '#4a4e56' : '#8a8f96'}" stroke-width="8"/><rect x="${x - 26}" y="${top - 16}" width="52" height="22" rx="6" fill="${on ? '#fff4c0' : '#5a5a5a'}" stroke="${INK}" stroke-width="5"/>` + (on && n ? `<circle cx="${x}" cy="${top}" r="150" fill="#fff4c0" opacity=".10"/><path d="M${x - 22} ${top + 6} L${x - 200} ${top + 400} H${x + 200} L${x + 22} ${top + 6}Z" fill="#fff4c0" opacity=".06"/>` : ''); }
function burnSky(L) { let s = wsky(L) + skyline(L, 640, .8, 83, 0);
  for (const [x, y, r] of [[240, 600, 1], [1180, 620, .7], [1760, 610, .9]]) s += `<ellipse cx="${x}" cy="${y - 30}" rx="${120 * r}" ry="${70 * r}" fill="#ff7a2a" opacity=".16"/><path d="M${x - 30 * r} ${y} q${10 * r} -${70 * r} ${30 * r} -${20 * r} q${20 * r} -${50 * r} ${40 * r} ${20 * r}z" fill="#ff9a2a" opacity=".85"/>`;
  s += `<path d="M180 600 q-40 -120 20 -260 q60 -100 0 -200" stroke="#1a1a20" stroke-width="60" fill="none" opacity=".25"/>`;
  return s; }
// the pier, side-on. Deck top = y 960 (stand at y=1000). Boat/horde/fire come from fx.
ENV.p9 = L => { const n = isNw(L); let s = burnSky(L) + `<rect y="640" width="1920" height="440" fill="${RIV(L)}"/>` + ripples(650, 960, L, 19, 60);
  s += lampPost(360, 560, L) + lampPost(1060, 560, L) + lampPost(1700, 560, L);
  for (let k = 0; k < 9; k++) s += `<rect x="${60 + k * 220}" y="880" width="30" height="86" rx="6" fill="${n ? '#2a2420' : '#6a5a46'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M40 900 H1920" stroke="${INK}" stroke-width="7"/><path d="M40 900 H1920" stroke="${n ? '#6a5a46' : '#a89070'}" stroke-width="3"/>` + pierDeck(L);
  s += T(160, 1050, 26, 'PIER 9', '#e0b020', 900, 'middle', 'opacity=".55"');
  return s; };
// land end of the pier: fence + gate, wooden trestle to the right
ENV.p9gate = L => { const n = isNw(L); let s = burnSky(L) + `<rect y="700" width="1920" height="380" fill="${n ? '#14161a' : '#5a5c60'}"/><path d="M0 700 H1920" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="1180" y="700" width="760" height="380" fill="${RIV(L)}"/>` + ripples(710, 1060, L, 23, 30);
  for (let k = 0; k < 18; k++) s += `<path d="M${200 + k * 36} 560 L${200 + k * 36 + 560} 860 M${200 + k * 36 + 560} 560 L${200 + k * 36} 860" stroke="#6a6e76" stroke-width="2" opacity=".5"/>`.replace(/L\d+ 860 M\d+ 560 L\d+ 860/, '');
  s += `<rect x="220" y="560" width="900" height="300" fill="none" stroke="#6a6e76" stroke-width="8"/>`;
  for (let k = 0; k < 26; k++) s += `<path d="M${220 + k * 36} 560 V860" stroke="#6a6e76" stroke-width="3" opacity=".7"/>`;
  for (let k = 0; k < 8; k++) s += `<path d="M220 ${560 + k * 40} H1120" stroke="#6a6e76" stroke-width="3" opacity=".7"/>`;
  s += `<path d="M640 560 V860 M700 560 V860" stroke="${INK}" stroke-width="10"/><path d="M640 700 H700" stroke="#c9a03a" stroke-width="14" stroke-dasharray="14 8"/><rect x="654" y="690" width="32" height="40" rx="5" fill="#c9a03a" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect x="1130" y="440" width="260" height="120" fill="#1f3c6a" stroke="${INK}" stroke-width="6"/>` + T(1260, 512, 56, 'PIER 9', '#fff', 900) + `<path d="M1180 560 V860" stroke="${INK}" stroke-width="14"/>`;
  s += lampPost(130, 520, L);
  // wooden trestle leading out (right)
  s += `<rect x="1180" y="900" width="800" height="40" fill="${n ? '#3a2e22' : '#8a6a4a'}" stroke="${INK}" stroke-width="7"/>` + Array.from({ length: 9 }, (_, k) => `<rect x="${1200 + k * 90}" y="940" width="22" height="140" fill="${n ? '#2a2018' : '#6a5238'}" stroke="${INK}" stroke-width="4"/>`).join('');
  s += `<path d="M1180 900 H1960" stroke="${INK}" stroke-width="3"/>`;
  return s; };
// Dr. Pham's sealed lab (sub-level 3)
ENV.lab = L => { let s = `<rect width="1920" height="1080" fill="#a6b4ae"/><rect y="0" width="1920" height="90" fill="#dfe8e2"/>` + tiles(860, 1080, '#aeb4aa', '#969c92') + `<rect y="852" width="1920" height="14" fill="#7fa49c"/>`;
  s += R(80, 220, 520, 340, '#f4f4ee', 6) + T(340, 270, 30, 'M-7 · TITER', '#1d3a6a', 900) + `<path d="M110 440 q40 -100 80 0 t80 0 t80 0 t80 0" stroke="#c33a2f" stroke-width="6" fill="none"/><path d="M110 500 H560" stroke="#1d3a6a" stroke-width="4"/>` + T(340, 540, 26, 'MIA R. · ONLY ONE', '#c33a2f', 900);
  s += R(700, 560, 520, 120, '#6a5a44', 7) + `<path d="M720 680 V1000 M1200 680 V1000" stroke="${INK}" stroke-width="12"/>`;
  s += R(860, 470, 130, 90, '#2a2c32', 5) + C(925, 515, 28, '#14161c', 6) + C(925, 515, 10, '#c33a2f', 3) + `<circle cx="970" cy="486" r="5" fill="#ff3a2a"/>`; // camcorder
  s += R(1280, 200, 520, 640, '#3a4a4a', 8) + R(1304, 224, 220, 590, '#0a1a1a', 5) + R(1560, 224, 220, 590, '#0a1a1a', 5);
  for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) s += `<rect x="${1320 + k * 48}" y="${260 + r * 130}" width="26" height="70" rx="8" fill="${r === 3 ? '#6aa0d8' : '#e8d070'}" stroke="${INK}" stroke-width="3" opacity=".85"/>`;
  s += R(1580, 280, 180, 120, '#162626', 4) + `<path d="M1590 360 q20 -60 40 0 t40 0 t40 0" stroke="#5aff9a" stroke-width="4" fill="none"/>` + T(1670, 440, 26, '-20 °C', '#6ab8ff', 900) + T(1670, 500, 22, 'ASSET COLD-TEST', '#9ad', 800);
  s += `<circle cx="1540" cy="520" r="400" fill="#5aff9a" opacity=".04"/><rect y="1000" width="1920" height="80" fill="#4a5a58"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  return s; };
// warship bridge (interior)
ENV.nbridge = L => { let s = `<rect width="1920" height="1080" fill="#20262c"/>`;
  s += `<rect x="140" y="100" width="1640" height="360" fill="#06101c" stroke="${INK}" stroke-width="10"/>` + Array.from({ length: 5 }, (_, k) => `<path d="M${140 + k * 410} 100 V460" stroke="${INK}" stroke-width="14"/>`).join('');
  s += `<rect x="140" y="330" width="1640" height="130" fill="#0a1a2c"/>` + Array.from({ length: 7 }, (_, k) => `<circle cx="${180 + k * 60}" cy="${300 - (k % 2) * 6}" r="7" fill="#fff4c0" opacity=".8"/>`).join('') + `<path d="M180 310 H600" stroke="#6a5a46" stroke-width="8"/>`;
  s += `<rect x="100" y="620" width="1720" height="160" fill="#2e353c" stroke="${INK}" stroke-width="8"/><rect x="100" y="600" width="1720" height="34" fill="#3a434b" stroke="${INK}" stroke-width="6"/>`;
  s += `<circle cx="420" cy="620" r="150" fill="#06180e" stroke="${INK}" stroke-width="10"/><circle cx="420" cy="620" r="100" fill="none" stroke="#2a8a50" stroke-width="3"/><circle cx="420" cy="620" r="50" fill="none" stroke="#2a8a50" stroke-width="3"/><path d="M420 620 L520 560" stroke="#5aff9a" stroke-width="5"/><circle cx="480" cy="580" r="8" fill="#5aff9a"/>`;
  s += `<rect x="760" y="520" width="360" height="200" fill="#e6dec6" stroke="${INK}" stroke-width="8"/><path d="M780 700 Q860 640 900 600 T1080 540" stroke="#c33a2f" stroke-width="8" fill="none" stroke-dasharray="18 10"/>` + T(1000, 560, 22, 'SUMMIT STN', '#222', 900) + T(1000, 700, 20, 'HARBOR CITY', '#222', 800);
  s += `<rect x="1300" y="540" width="420" height="170" rx="10" fill="#1a1e22" stroke="${INK}" stroke-width="7"/><rect x="1330" y="566" width="180" height="60" fill="#06180e" stroke="${INK}" stroke-width="4"/>` + T(1420, 610, 34, '0.0 kHz', '#5aff9a', 900) + C(1590, 600, 26, '#3a3e46', 5) + C(1660, 600, 26, '#3a3e46', 5);
  s += `<rect y="1000" width="1920" height="80" fill="#14181c"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  return s; };
// warship open deck, night, pier lights shrinking on the left
ENV.ndeck = L => { const n = isNw(L); let s = wsky(L) + `<rect y="600" width="1920" height="480" fill="${RIV(L)}"/>` + ripples(610, 900, L, 29, 60);
  for (let k = 0; k < 8; k++) s += `<circle cx="${160 + k * 36}" cy="${640}" r="${6 - k * .4}" fill="#fff4c0" opacity="${.9 - k * .08}"/>`;
  s += `<path d="M120 700 q100 -60 200 -10" stroke="#ff7a2a" stroke-width="30" opacity=".5" fill="none"/><ellipse cx="220" cy="650" rx="160" ry="40" fill="#ff7a2a" opacity=".14"/>`;
  s += `<rect y="940" width="1920" height="140" fill="${n ? '#3a424a' : '#7a828a'}"/><path d="M0 940 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M0 820 H1920" stroke="#9aa2aa" stroke-width="12"/><path d="M0 880 H1920" stroke="#9aa2aa" stroke-width="8"/>` + Array.from({ length: 16 }, (_, k) => `<path d="M${k * 130} 820 V940" stroke="#9aa2aa" stroke-width="10"/>`).join('') + `<path d="M0 820 H1920" stroke="${INK}" stroke-width="3"/>`;
  s += `<rect x="1500" y="320" width="420" height="620" fill="#6c747e" stroke="${INK}" stroke-width="8"/><rect x="1540" y="380" width="160" height="90" fill="#e8c46a" stroke="${INK}" stroke-width="5"/><circle cx="1800" cy="420" r="30" fill="#fff8d0" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect y="1000" width="1920" height="80" fill="#2a3036"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="6"/>`;
  return s; };

// ===== S1E6 cards: east-bank route map =====
const _cardS16 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'rmap') { const q = clamp(p * 1.6, 0, 1); let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 110, 54, c.title || 'EAST BANK · THE ROUTE', '#222', 900, 'middle', 'letter-spacing="3"');
    s += `<path d="M1500 180 Q1680 520 1560 960 L1920 960 V180Z" fill="#7ab0d8" stroke="${INK}" stroke-width="6"/>` + T(1760, 560, 40, 'RIVER', '#2f5a7a', 900);
    for (let i = 0; i < 70; i++) { const u = rnd(i * 3 + 1), x = 200 + u * 1100, y = 700 - u * 300 + (rnd(i + 8) - .5) * 80; s += `<circle cx="${x}" cy="${y}" r="9" fill="#8a9082" stroke="${INK}" stroke-width="2.5" opacity=".9"/>`; }
    s += `<rect x="130" y="660" width="150" height="110" fill="#f1ece2" stroke="${INK}" stroke-width="5"/>` + T(205, 735, 64, '+', '#c33a2f', 900) + T(205, 810, 28, "ST. MARY'S", '#222', 900);
    s += `<rect x="1230" y="340" width="190" height="90" fill="#1f3c6a" stroke="${INK}" stroke-width="5"/>` + T(1325, 398, 36, 'PIER 9', '#fff', 900);
    const x1 = 280 + 940 * q, y1 = 700 - 300 * q; s += `<path d="M280 700 Q640 640 ${x1} ${y1}" stroke="#c33a2f" stroke-width="10" fill="none" stroke-dasharray="22 14"/>`;
    s += T(760, 900, 56, '3.4 km · 68 INFECTED PER 100 m', '#222', 900) + T(760, 980, 52, '= 2,312 BETWEEN YOU AND THE BOAT', '#c33a2f', 900);
    return s; }
  return _cardS16(c, p, t, dur); };

// ===== S1E6 fx =====
const _fxS16 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env, L = shot.light; const has = k => f.includes(k); let s = _fxS16(shot, lt, p, t, front);
  if (!front) {
    if (has('navy')) { const bx = (shot.bx != null ? shot.bx : 1450) + (shot.bdx || 0) * p, by = shot.by != null ? shot.by : 880, bs = shot.bs || .55; s += navy(bx, by, bs, L, { beam: 1, t, foam: shot.foam }); }
    if (has('horde9')) { const hx0 = (shot.hx0 != null ? shot.hx0 : -400) + (shot.hdx || 0) * p, hx1 = shot.hx1 != null ? shot.hx1 : 620, hn = shot.hn || 70; s += crowd(hx0, hx1 + (shot.hdx || 0) * p, shot.hy || 960, shot.hs || 1.15, hn, 91, L); }
    if (has('chop')) { const hx = (shot.cx0 != null ? shot.cx0 : 300) + (shot.cdx != null ? shot.cdx : 700) * p, hy = shot.cy || 150, gx = shot.gx != null ? shot.gx : hx - 200;
      s += `<path d="M${hx} ${hy + 14} L${gx - 200} 1080 L${gx + 240} 1080Z" fill="#fff4c0" opacity=".2"/><ellipse cx="${hx}" cy="${hy}" rx="70" ry="26" fill="#14161c"/><path d="M${hx + 60} ${hy - 2} h110" stroke="#14161c" stroke-width="12"/><path d="M${hx - 110 + Math.sin(t * 40) * 40} ${hy - 32} h${220}" stroke="#14161c" stroke-width="5"/><circle cx="${hx}" cy="${hy + 22}" r="11" fill="#fff"/><circle cx="${hx + 160}" cy="${hy - 4}" r="5" fill="#ff3a2a" opacity="${Math.floor(t * 2) % 2}"/>`; }
    if (has('flames')) { const fx0 = shot.fx0 != null ? shot.fx0 : 900, fx1 = shot.fx1 != null ? shot.fx1 : 1900, fy = shot.fy || 960, k0 = Math.round((fx1 - fx0) / 55);
      s += `<rect x="${fx0}" y="${fy - 420}" width="${fx1 - fx0}" height="520" fill="#ff7a2a" opacity=".10"/>`;
      for (let k = 0; k < k0; k++) { const x = fx0 + k * 55 + rnd(k) * 20, h = (shot.fh || 190) * (.6 + .6 * Math.abs(Math.sin(t * 7 + k * 1.7))); s += `<path d="M${x - 34} ${fy} Q${x - 40} ${fy - h * .5} ${x} ${fy - h} Q${x + 10} ${fy - h * .4} ${x + 34} ${fy}Z" fill="#ff7a1a" stroke="#c2321a" stroke-width="4"/><path d="M${x - 16} ${fy} Q${x - 18} ${fy - h * .3} ${x} ${fy - h * .6} Q${x + 8} ${fy - h * .25} ${x + 16} ${fy}Z" fill="#ffd84a"/>`; } }
  }
  if (front && has('flamesF')) { const fx0 = shot.fx0 != null ? shot.fx0 : 900, fx1 = shot.fx1 != null ? shot.fx1 : 1900, fy = shot.fy || 1040, k0 = Math.round((fx1 - fx0) / 70);
    for (let k = 0; k < k0; k++) { const x = fx0 + k * 70 + rnd(k + 7) * 20, h = 150 * (.6 + .6 * Math.abs(Math.sin(t * 8 + k * 2.1))); s += `<path d="M${x - 40} ${fy} Q${x - 46} ${fy - h * .5} ${x} ${fy - h} Q${x + 12} ${fy - h * .4} ${x + 40} ${fy}Z" fill="#ff7a1a" stroke="#c2321a" stroke-width="4" opacity=".92"/>`; } }
  return s; };

// Mia running: reuse the walking figure with a fast, wide stride and a forward lean
const _figS16 = figure;
figure = function (a, t, lt, light) { if (a.k === 'mia' && a.p === 'run') { const b = Object.assign({}, a, { p: 'walk' }); const fl = a.f ? -1 : 1; return `<g transform="translate(${(a.x + (a.mv || 0) * lt)} ${a.y}) rotate(${8 * fl}) translate(${-(a.x + (a.mv || 0) * lt)} ${-a.y})">${_figS16(Object.assign(b, { mv: a.mv }), t * 2.2, lt, light)}</g>`; } return _figS16(a, t, lt, light); };
// east-bank street at night: burning skyline, wrecked cars, lamp posts. Ground y=1000.
ENV.estreet = L => { const n = isNw(L); let s = burnSky(L);
  s += `<rect y="760" width="1920" height="320" fill="${n ? '#15171b' : '#5a5c60'}"/><path d="M0 760 H1920" stroke="${INK}" stroke-width="7"/><rect y="760" width="1920" height="40" fill="${n ? '#23262c' : '#7a7c80'}"/><path d="M0 800 H1920" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M0 940 H1920" stroke="#8a7a2a" stroke-width="8" stroke-dasharray="70 50" opacity=".6"/>`;
  s += lampPost(300, 500, L, 0) + lampPost(1500, 500, L, 0);
  const car = (x, y, c) => `<path d="M${x} ${y} h260 v-60 q-30 -50 -80 -52 h-90 q-50 4 -70 52z" fill="${c}" stroke="${INK}" stroke-width="6"/><circle cx="${x + 60}" cy="${y + 4}" r="26" fill="#14161a" stroke="${INK}" stroke-width="5"/><circle cx="${x + 200}" cy="${y + 4}" r="26" fill="#14161a" stroke="${INK}" stroke-width="5"/><path d="M${x + 60} ${y - 54} h120" stroke="${INK}" stroke-width="4" opacity=".5"/>`;
  s += car(120, 880, n ? '#3a2a2a' : '#a84a3a') + car(1360, 872, n ? '#2a3a4a' : '#3a6ab0');
  s += `<path d="M880 780 q60 -60 140 -4z" fill="#14161a" stroke="${INK}" stroke-width="5" opacity=".7"/>`;
  return s; };

// =====================================================================
// ===== SEASON 2 · S2E1 — Silverpeak Lodge (snow world) ================
// =====================================================================
const sN = L => L === 'snight' || L === 'sred';
let _sb = 0;
function sSky(L) { const n = sN(L), d = L === 'sdusk'; const id = 'ssk' + (_sb++);
  const c0 = n ? '#070d1c' : d ? '#5a5a78' : '#aab8c6', c1 = n ? '#1a2a48' : d ? '#e0a894' : '#e6edf2';
  let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c0}"/><stop offset="1" stop-color="${c1}"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#${id})"/>`;
  const m1 = n ? '#10192e' : d ? '#7a6a86' : '#98a8b8', m2 = n ? '#17233c' : d ? '#9a8496' : '#b6c4d0';
  s += `<path d="M0 560 L180 380 L300 470 L520 250 L700 450 L860 360 L1100 520 L1320 300 L1540 470 L1700 340 L1920 520 V760 H0Z" fill="${m1}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M520 250 L610 330 L560 345 L520 320 L480 345 L450 330Z M1320 300 L1390 360 L1350 372 L1320 350 L1280 372 L1250 360Z" fill="${n ? '#5a6a86' : '#f4f8fb'}" opacity=".9"/>`;
  s += `<path d="M0 640 L240 520 L420 600 L700 470 L980 620 L1260 500 L1500 610 L1760 500 L1920 580 V780 H0Z" fill="${m2}" stroke="${INK}" stroke-width="5"/>`;
  return s; }
function pines(x0, x1, y, sc, n, seed, L) { const nn = sN(L); let s = '';
  for (let i = 0; i < n; i++) { const x = x0 + (x1 - x0) * (i + rnd(seed + i) * .8) / n, h = (150 + rnd(seed + i + 4) * 120) * sc, w = h * .42;
    s += `<path d="M${x} ${y} v${-h * .15}" stroke="${INK}" stroke-width="${6 * sc}"/>`;
    for (let k = 0; k < 4; k++) { const yy = y - h * .12 - k * h * .22, ww = w * (1 - k * .2); s += `<path d="M${x - ww} ${yy} L${x} ${yy - h * .3} L${x + ww} ${yy}Z" fill="${nn ? '#0e2a22' : '#2e5a46'}" stroke="${INK}" stroke-width="${4 * sc}"/><path d="M${x - ww * .8} ${yy - 2} Q${x} ${yy - h * .12} ${x + ww * .8} ${yy - 2} L${x + ww * .5} ${yy - h * .1} L${x} ${yy - h * .22} L${x - ww * .5} ${yy - h * .1}Z" fill="${nn ? '#6a7a96' : '#f6fafc'}" opacity=".95"/>`; } }
  return s; }
function snowGround(y0, L, seed = 3) { const n = sN(L); const base = n ? '#3a4e72' : '#e4edf4', sh = n ? '#2a3a5a' : '#c4d2de';
  let s = `<path d="M0 ${y0} Q320 ${y0 - 40} 640 ${y0 - 8} T1280 ${y0 - 24} T1920 ${y0 - 6} V1080 H0Z" fill="${base}" stroke="${INK}" stroke-width="6"/>`;
  for (let i = 0; i < 14; i++) { const x = rnd(seed + i) * 1900, y = y0 + 30 + rnd(seed + i + 7) * (1080 - y0 - 50); s += `<path d="M${x} ${y} q60 -16 130 0" stroke="${sh}" stroke-width="6" fill="none" stroke-linecap="round"/>`; }
  return s; }
function fwin(x, y, w, h, L, o = {}) { const n = sN(L); // frosted window
  let s = R(x - 16, y - 16, w + 32, h + 32, n ? '#2a1e16' : '#6a5038', 6) + `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${o.lit ? '#d8a860' : (n ? '#26405c' : '#cfe0ec')}" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="${x + 6}" y="${y + 6}" width="${w - 12}" height="${h - 12}" fill="#eaf4fa" opacity="${o.lit ? .35 : .5}"/>`;
  for (let k = 0; k < 14; k++) { const fx = k % 2 ? x + w : x, fy = k < 7 ? y + h : y, dx = (k % 2 ? -1 : 1) * (20 + rnd(k + (o.seed || 1)) * w * .3), dy = (k < 7 ? -1 : 1) * (20 + rnd(k + 9 + (o.seed || 1)) * h * .35);
    s += `<path d="M${fx} ${fy} l${dx} ${dy * .5} l${dx * .3} ${dy * .8} M${fx} ${fy} l${dx * .5} ${dy} M${fx} ${fy} l${dx * .9} ${dy * .15}" stroke="#f6fbff" stroke-width="4" fill="none" opacity=".85" stroke-linecap="round"/>`; }
  s += `<path d="M${x + w / 2} ${y} V${y + h} M${x} ${y + h / 2} H${x + w}" stroke="${n ? '#2a1e16' : '#6a5038'}" stroke-width="12"/>`;
  s += `<path d="M${x - 24} ${y - 16} h${w + 48} l-10 -16 h${-w - 28}Z" fill="#f6fafc" stroke="${INK}" stroke-width="5"/>`;
  for (let k = 0; k < 5; k++) { const ix = x + 10 + k * (w / 5) + rnd(k + 3) * 20, ih = 22 + rnd(k) * 36; s += `<path d="M${ix} ${y + h + 16} l9 ${ih} l9 ${-ih}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3" opacity=".95"/>`; }
  return s; }
function logWall(x, y, w, h, L) { const n = sN(L); let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${n ? '#3a2a20' : '#8a6a48'}"/>`;
  for (let yy = y; yy < y + h; yy += 56) s += `<rect x="${x}" y="${yy}" width="${w}" height="54" fill="${n ? '#4a362a' : '#9a7a54'}" stroke="${INK}" stroke-width="4" opacity="${.85 + rnd(yy) * .15}"/><path d="M${x + 20} ${yy + 18} q${60 + rnd(yy) * 100} -8 ${160} 2" stroke="${n ? '#33241a' : '#7a5c3c'}" stroke-width="3" fill="none"/>`;
  return s; }
function frozenCrowd(L, seed = 5) { // distant frozen silhouettes for window views
  let s = ''; const n = sN(L);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 14 - r * 2; i++) { const x = 40 + i * (1900 / (14 - r * 2)) + rnd(seed + i + r * 9) * 40, y = 700 + r * 60, sc = .5 + r * .12;
    s += `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M-14 0 L-10 -70 L10 -70 L14 0 M-12 -70 L0 -150 L12 -70Z" fill="${n ? '#4a5878' : '#7a8898'}" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="-166" r="22" fill="${n ? '#9aa8c0' : '#cfd8de'}" stroke="${INK}" stroke-width="5"/><ellipse cx="0" cy="-190" rx="20" ry="8" fill="#fff"/></g>`; }
  return s; }

// ----- exterior: lodge on the left, snow slope, frozen crowd comes from figures -----
ENV.sext = L => { const n = sN(L); let s = sSky(L) + pines(0, 1920, 800, .8, 18, 11, L) + snowGround(790, L);
  // lodge
  s += `<path d="M-60 340 L420 190 L860 340 V400 H-60Z" fill="${n ? '#2a1e18' : '#6a4a34'}" stroke="${INK}" stroke-width="7"/><path d="M-80 350 L420 170 L880 350 L880 330 L420 140 L-80 330Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="6"/>`;
  s += logWall(-40, 380, 880, 520, L) + `<rect x="-60" y="890" width="940" height="40" fill="${n ? '#5a6a86' : '#f0f6fa'}" stroke="${INK}" stroke-width="6"/>`;
  s += fwin(60, 470, 200, 220, L, { seed: 2, lit: 0 }) + fwin(330, 470, 200, 220, L, { seed: 5 }) + fwin(600, 470, 180, 220, L, { seed: 9 });
  s += `<rect x="30" y="300" width="0" height="0"/>` + R(690, 130, 110, 230, n ? '#4a4e5a' : '#8a8e96', 6) + `<rect x="680" y="118" width="130" height="26" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="5"/>`;
  for (let k = 0; k < 9; k++) s += `<path d="M${-40 + k * 100} 392 l9 ${30 + rnd(k) * 50} l9 ${-30 - rnd(k) * 50}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3"/>`;
  s += `<rect x="360" y="260" width="120" height="70" fill="${n ? '#3a2a20' : '#7a5a3a'}" stroke="${INK}" stroke-width="5"/>` + `<text x="420" y="312" font-size="34" font-weight="900" fill="${n ? '#b4c4de' : '#f4efe6'}" text-anchor="middle" font-family="DejaVu Sans">SILVERPEAK</text>`;
  s += pines(900, 1920, 810, 1.0, 10, 29, L);
  return s; };

// ----- window close-up: log wall left, big frosted window with the frozen crowd outside -----
ENV.swin = L => { const n = sN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3a2a20' : '#8a6a48'}"/>` + logWall(0, 0, 1920, 1080, L);
  const x = 780, y = 120, w = 940, h = 700;
  s += R(x - 44, y - 44, w + 88, h + 88, n ? '#2a1e16' : '#6a5038', 8);
  s += `<svg x="${x}" y="${y}" width="${w}" height="${h}" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">` + sSky(L) + pines(0, 1920, 700, 1.1, 12, 3, L) + snowGround(660, L, 8) + frozenCrowd(L) + `</svg>`;
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#eaf4fa" opacity=".22"/>`;
  // flakes in the air outside (static layer)
  for (let k = 0; k < 40; k++) s += `<circle cx="${x + rnd(k) * w}" cy="${y + rnd(k + 5) * h}" r="${2 + rnd(k + 2) * 4}" fill="#fff" opacity=".7"/>`;
  // frost along the edges
  for (let k = 0; k < 26; k++) { const side = k % 4, t0 = rnd(k + 20), fx = side === 0 ? x : side === 1 ? x + w : x + t0 * w, fy = side === 2 ? y : side === 3 ? y + h : y + t0 * h; const dx = (side === 0 ? 1 : side === 1 ? -1 : (rnd(k) - .5) * 1.4) * (60 + rnd(k + 3) * 170), dy = (side === 2 ? 1 : side === 3 ? -1 : (rnd(k + 1) - .5) * 1.4) * (60 + rnd(k + 4) * 150);
    s += `<path d="M${fx} ${fy} l${dx * .6} ${dy * .6} l${dx * .2} ${dy * .4} M${fx} ${fy} l${dx} ${dy * .5} M${fx} ${fy} l${dx * .5} ${dy}" stroke="#f6fbff" stroke-width="7" fill="none" opacity=".9" stroke-linecap="round"/>`; }
  s += `<path d="M${x} ${y} H${x + w} V${y + h} H${x} Z" fill="none" stroke="#f6fbff" stroke-width="40" opacity=".55"/>`;
  s += `<path d="M${x + w / 2} ${y} V${y + h} M${x} ${y + h / 2} H${x + w}" stroke="${n ? '#2a1e16' : '#6a5038'}" stroke-width="22"/>`;
  s += `<path d="M${x - 80} ${y + h + 44} h${w + 160} l-20 -26 h${-w - 120}Z" fill="#f6fafc" stroke="${INK}" stroke-width="6"/>`;
  for (let k = 0; k < 7; k++) { const ix = x + 40 + k * 130, ih = 60 + rnd(k) * 90; s += `<path d="M${ix} ${y + h + 44} l14 ${ih} l14 ${-ih}Z" fill="#dff1fb" stroke="${INK}" stroke-width="4"/>`; }
  s += `<path d="M${x - 44} ${y - 44} l-120 -20 h${w + 330} l-120 20Z" fill="#f6fafc" stroke="${INK}" stroke-width="6"/>`;
  return s; };

// ----- lodge great room -----
ENV.slobby = L => { const n = sN(L), red = L === 'sred';
  let s = logWall(0, 0, 1920, 900, L) + `<rect y="880" width="1920" height="200" fill="${n ? '#2a1c14' : '#6a4a32'}"/>`;
  for (let x = 0; x < 1920; x += 160) s += `<path d="M${x} 880 V1080" stroke="${INK}" stroke-width="4" opacity=".6"/>`;
  s += `<path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += fwin(180, 200, 300, 400, L, { seed: 3 }) + fwin(620, 200, 300, 400, L, { seed: 6 });
  // beams + antler chandelier
  s += `<rect x="0" y="0" width="1920" height="70" fill="${n ? '#24180f' : '#5a3e28'}" stroke="${INK}" stroke-width="6"/><path d="M960 70 V170" stroke="${INK}" stroke-width="6"/><path d="M880 190 q80 -50 160 0 M900 200 l-30 -40 M1020 200 l30 -40 M960 200 l0 -50" stroke="#d9c9a4" stroke-width="10" fill="none" stroke-linecap="round"/>`;
  // thermometer on the wall
  s += R(1090, 250, 44, 300, '#f4efe6', 5) + `<rect x="1100" y="${340}" width="24" height="200" fill="#4a86c8"/><circle cx="1112" cy="560" r="26" fill="#4a86c8" stroke="${INK}" stroke-width="5"/>` + T(1112, 220, 26, '°C', '#f1ece2', 900);
  // fireplace
  s += R(1480, 300, 400, 600, n ? '#4a4e58' : '#8a8f98', 8);
  for (let r = 0; r < 9; r++) for (let c = 0; c < 4; c++) s += `<rect x="${1488 + c * 98 + (r % 2) * 40}" y="${308 + r * 66}" width="90" height="58" rx="8" fill="${n ? '#3a3e48' : '#9a9fa8'}" stroke="${INK}" stroke-width="3" opacity=".85"/>`;
  s += `<rect x="1560" y="600" width="240" height="300" rx="10" fill="#0c0b0b" stroke="${INK}" stroke-width="8"/>` + R(1440, 280, 480, 40, n ? '#2a1e16' : '#5a3e28', 7);
  s += `<path d="M1600 900 h160" stroke="#3a3a3a" stroke-width="12"/><path d="M1580 880 l40 -40 M1760 880 l-40 -40" stroke="#2a2a2a" stroke-width="8"/>`;
  // sofa + table
  s += `<path d="M20 780 q0 -80 60 -80 h380 q60 0 60 80 v110 h-500Z" fill="${n ? '#5a2a2a' : '#a8483a'}" stroke="${INK}" stroke-width="7"/><rect x="0" y="840" width="560" height="60" rx="12" fill="${n ? '#4a2020' : '#8a3a2e'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M360 760 q60 20 120 0 l20 60 h-160Z" fill="#cfd4d8" stroke="${INK}" stroke-width="5" opacity=".9"/>`; // folded blankets
  s += `<rect x="760" y="760" width="260" height="30" fill="${n ? '#3a2a20' : '#7a5a3a'}" stroke="${INK}" stroke-width="6"/><path d="M790 790 v100 M990 790 v100" stroke="${INK}" stroke-width="12"/>`;
  s += `<rect x="0" y="0" width="1920" height="1080" fill="#9ad0ff" opacity=".04"/>`;
  if (red) s += `<rect width="1920" height="1080" fill="#ff3a20" opacity=".05"/>`;
  return s; };
// front layer for lobby: nothing (actors in front)

// ----- kitchen with the walk-in freezer -----
ENV.skit = L => { const n = sN(L);
  let s = `<rect width="1920" height="1080" fill="${n ? '#3a424a' : '#aab4bc'}"/>`;
  for (let y = 0; y < 880; y += 70) for (let x = (y / 70 % 2) * 40; x < 1920; x += 80) s += `<rect x="${x}" y="${y}" width="80" height="70" fill="${n ? '#445058' : '#bdc7ce'}" stroke="${n ? '#2a3238' : '#8a949c'}" stroke-width="3"/>`;
  s += `<rect y="880" width="1920" height="200" fill="${n ? '#2a2e32' : '#6a7076'}"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  // shelves with cans
  for (const yy of [330, 500]) { s += `<rect x="60" y="${yy}" width="640" height="16" fill="#8a949c" stroke="${INK}" stroke-width="5"/>`; for (let k = 0; k < 11; k++) s += `<rect x="${80 + k * 56}" y="${yy - 54}" width="40" height="54" rx="5" fill="${['#c8452f', '#d9a43a', '#4a8a5a', '#8a6a9a'][k % 4]}" stroke="${INK}" stroke-width="4"/>`; }
  s += `<rect x="60" y="680" width="700" height="200" fill="#c4ccd2" stroke="${INK}" stroke-width="7"/><rect x="40" y="660" width="740" height="30" fill="#e4eaee" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="330" y="560" width="160" height="100" rx="14" fill="#2a2e32" stroke="${INK}" stroke-width="6"/><circle cx="380" cy="610" r="22" fill="#4a4e52"/><circle cx="440" cy="610" r="22" fill="#4a4e52"/>`; // dead stove
  // freezer door
  s += R(1060, 190, 560, 700, '#d4dce2', 9) + R(1100, 230, 480, 620, '#e8eff4', 6) + `<rect x="1120" y="250" width="440" height="580" fill="#cfe4f0" opacity=".6"/>`;
  s += R(1560, 480, 24, 160, '#6a747c', 6) + `<rect x="1180" y="130" width="320" height="56" fill="#1a2a3a" stroke="${INK}" stroke-width="6"/>` + T(1340, 172, 36, 'WALK-IN  −25 °C', '#bfe6ff', 900);
  for (let k = 0; k < 24; k++) { const fx = 1100 + rnd(k) * 480, fy = 230 + rnd(k + 5) * 600; s += `<path d="M${fx} ${fy} l${(rnd(k + 1) - .5) * 80} ${(rnd(k + 2) - .5) * 80}" stroke="#fff" stroke-width="5" opacity=".8" stroke-linecap="round"/>`; }
  s += `<path d="M1640 880 q40 -60 100 -40 q40 20 60 40" fill="#e9f2f8" stroke="${INK}" stroke-width="5"/>`; // snow drift at the back door
  return s; };

// ----- new people: RUTH (ski patrol) and FINN (lift operator) -----
const _torsoS2 = torso, _hatS2 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'ruth') return P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 34} ${h[1] + 22} L${h[0] - 34} ${h[1] + 22}Z`, '#c8302a', 5) + `<rect x="${n[0] - 12}" y="${n[1] + 22}" width="24" height="24" rx="3" fill="#f4efe6" stroke="${INK}" stroke-width="3"/><path d="M${n[0]} ${n[1] + 26} v16 M${n[0] - 8} ${n[1] + 34} h16" stroke="#c8302a" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 16} ${n[0] + 30} ${n[1] + 2}" stroke="#9a1f1a" stroke-width="12" fill="none"/>`;
  if (kind === 'finn') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 32} ${h[1] + 18} L${h[0] - 32} ${h[1] + 18}Z`, '#e8782a', 5) + `<path d="M${n[0] - 26} ${(n[1] + h[1]) / 2} h52" stroke="#f4efe6" stroke-width="9"/><path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 14} ${n[0] + 30} ${n[1] + 2}" stroke="#b85a18" stroke-width="12" fill="none"/>`;
  return _torsoS2(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'ruth') return `<path d="M-54 -14 Q-56 -70 0 -72 Q56 -70 54 -14 Q40 -44 0 -48 Q-40 -44 -54 -14Z" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M-54 -14 Q0 -30 54 -14 L54 -2 Q0 -18 -54 -2Z" fill="#c8302a" stroke="${INK}" stroke-width="4"/><path d="M-50 -6 q-14 30 -4 52" stroke="#6a4a3a" stroke-width="12" fill="none" stroke-linecap="round"/>`;
  if (kind === 'finn') return `<path d="M-52 -16 Q-52 -76 0 -76 Q52 -76 52 -16Z" fill="#e8782a" stroke="${INK}" stroke-width="5"/><path d="M-54 -16 Q0 -30 54 -16 L54 -4 Q0 -18 -54 -4Z" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-84" r="12" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><path d="M-40 -20 q-6 14 0 24 M40 -20 q6 14 0 24" stroke="#c89a5a" stroke-width="10" fill="none" stroke-linecap="round"/>`;
  return _hatS2(kind, v, e); };

// frozen infected: white caps, icicles; Marc wears the patrol jacket
const _figS2 = figure;
figure = function (a, t, lt, light) { let g = _figS2(a, t, lt, light);
  if (a.k === 'inf' && (a.fz || a.marc)) { const x = a.x + (a.mv || 0) * lt, fl = a.f ? -1 : 1;
    let o = `<ellipse cx="0" cy="-262" rx="44" ry="15" fill="#fafdff" stroke="${INK}" stroke-width="3"/><ellipse cx="0" cy="-150" rx="42" ry="10" fill="#fafdff" opacity=".95"/><path d="M-20 -214 l5 22 l5 -22 M10 -214 l5 26 l5 -26" fill="#dff1fb" stroke="${INK}" stroke-width="2"/>`;
    if (a.marc) o += `<rect x="-26" y="-140" width="52" height="64" fill="#c8302a" stroke="${INK}" stroke-width="4"/><rect x="-14" y="-124" width="28" height="10" fill="#fff"/><path d="M-30 -80 h60" stroke="#fafdff" stroke-width="6"/>`;
    g += `<g transform="translate(${x},${a.y}) scale(${a.s * fl},${a.s})">${o}</g>`; }
  return g; };

// ----- icons / cards -----
const _iconS2 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'therm') return g(`<rect x="-18" y="-90" width="36" height="150" rx="18" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="62" r="30" fill="#4a86c8" stroke="${INK}" stroke-width="5"/><rect x="-8" y="-20" width="16" height="84" fill="#4a86c8"/><path d="M26 -60 h20 M26 -30 h20 M26 0 h20" stroke="${INK}" stroke-width="4"/>`);
  if (k === 'flame') return g(`<path d="M0 -70 Q50 -10 36 28 Q28 56 0 56 Q-30 56 -36 24 Q-40 -6 -12 -26 Q-10 -6 6 -4 Q-4 -40 0 -70Z" fill="#ff8a1a" stroke="${INK}" stroke-width="5"/><path d="M0 -10 Q24 14 14 38 Q0 52 -14 38 Q-20 20 0 -10Z" fill="#ffd45a"/><path d="M-60 60 L60 -70" stroke="#c33a2f" stroke-width="12" stroke-linecap="round"/>`);
  if (k === 'frost') return g(`<path d="M0 -60 V60 M-52 -30 L52 30 M-52 30 L52 -30" stroke="#6ab0e0" stroke-width="10" stroke-linecap="round"/><circle r="12" fill="#cfe9f8" stroke="${INK}" stroke-width="4"/>`);
  if (k === 'bed') return g(`<rect x="-70" y="0" width="140" height="40" rx="10" fill="#6a8a5a" stroke="${INK}" stroke-width="5"/><circle cx="-50" cy="-12" r="22" fill="#f4efe6" stroke="${INK}" stroke-width="5"/>`);
  return _iconS2(k, x, y, s); };
function thermCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="${c.dark ? '#0e1622' : CREAM}"/>`; const fg = c.dark ? '#f1ece2' : '#222';
  s += T(960, 130, 56, c.title || 'THE LINE', fg, 900, 'middle', 'letter-spacing="4"');
  const x0 = 520, top = 220, bot = 880, lo = -30, hi = 10, yy = v => bot - (v - lo) / (hi - lo) * (bot - top);
  s += `<rect x="${x0 - 40}" y="${top}" width="80" height="${bot - top}" rx="40" fill="#f4efe6" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="${x0 - 30}" y="${yy(-10)}" width="60" height="${bot - yy(-10)}" fill="#6aa8e0" opacity=".55"/><rect x="${x0 - 30}" y="${top + 10}" width="60" height="${yy(-10) - top - 10}" fill="#e05a3a" opacity=".45"/>`;
  for (let v = -30; v <= 10; v += 10) s += `<path d="M${x0 + 50} ${yy(v)} h26" stroke="${fg}" stroke-width="5"/>` + T(x0 + 90, yy(v) + 12, 34, v + '°', fg, 800, 'start');
  const q = clamp(p * 2.2, 0, 1), v = (c.from_ != null ? c.from_ : c.temp) + (c.temp - (c.from_ != null ? c.from_ : c.temp)) * ease(q);
  s += `<rect x="${x0 - 22}" y="${yy(v)}" width="44" height="${bot - yy(v)}" fill="${v > -10 ? '#e0402a' : '#2a6ab0'}"/><circle cx="${x0}" cy="${bot + 20}" r="52" fill="${v > -10 ? '#e0402a' : '#2a6ab0'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M${x0 - 120} ${yy(-10)} H${x0 + 640}" stroke="#c33a2f" stroke-width="7" stroke-dasharray="26 16"/>` + T(x0 + 330, yy(-10) - 18, 40, '−10 °C', '#c33a2f', 900, 'start');
  s += T(1260, 400, 56, 'BELOW: FROZEN', '#2a6ab0', 900, 'start') + T(1260, 700, 56, 'ABOVE: AWAKE', '#c33a2f', 900, 'start');
  s += T(1260, 560, 130, Math.round(v) + ' °C', v > -10 ? '#c33a2f' : '#2a6ab0', 900, 'start');
  if (c.note) s += T(960, 1030, 44, c.note, fg, 800, 'middle', `opacity="${clamp((p - .4) * 3, 0, 1)}"`);
  return s; }
function smapCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 110, 54, c.title || 'SILVERPEAK · THE MOUNTAIN', '#222', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M0 960 L300 700 L560 800 L900 420 L1200 600 L1500 300 L1920 640 V1080 H0Z" fill="#cfd8de" stroke="${INK}" stroke-width="6"/><path d="M1500 300 L1580 380 L1500 400 L1430 372Z" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect x="220" y="800" width="190" height="90" fill="#8a6a48" stroke="${INK}" stroke-width="5"/>` + T(315, 790, 30, 'LODGE · 1,900 m', '#222', 900);
  s += `<rect x="1470" y="240" width="60" height="100" fill="#c33a2f" stroke="${INK}" stroke-width="5"/>` + T(1500, 220, 30, 'SUMMIT TOWER · 2,800 m', '#222', 900);
  const q = clamp(p * 1.6, 0, 1); s += `<path d="M410 820 L${410 + 1060 * q} ${820 - 500 * q}" stroke="#222" stroke-width="7" stroke-dasharray="20 12"/>` + T(900, 640, 38, 'CABLE CAR', '#222', 900);
  s += `<g opacity="${clamp((p - .5) * 4, 0, 1)}">` + T(960, 960, 70, 'VALLEY THAW: DAY 45', '#c33a2f', 900) + `</g>`;
  return s; }
const _cardS2 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'therm') return thermCard(c, p, t);
  if (c.t === 'smap') return smapCard(c, p, t);
  return _cardS2(c, p, t, dur); };

// ----- fx: falling snow (front), fireplace flames, steam, ice -----
const _fxS2 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env; const has = k => f.includes(k); let s = _fxS2(shot, lt, p, t, front);
  if (front && (has('snow') || has('blizz'))) { const heavy = has('blizz'); let r = heavy ? `<rect x="-300" y="-300" width="2520" height="1680" fill="#dfeaf4" opacity=".10"/>` : '';
    for (let k = 0; k < (heavy ? 190 : 90); k++) { const x = (rnd(k) * 2100 + t * (heavy ? 340 : 60) + Math.sin(t + k) * 30) % 2100 - 100, y = (rnd(k + 9) * 1200 + t * (heavy ? 260 : 120) + k * 37) % 1200 - 100; r += `<circle cx="${x}" cy="${y}" r="${1.5 + rnd(k + 3) * (heavy ? 5 : 4)}" fill="#fff" opacity="${.5 + rnd(k + 6) * .45}"/>`; }
    s += r; }
  if (!front && has('hearth') && E === 'slobby') { const fx0 = 1580, fx1 = 1780, fy = 890; s += `<rect x="1560" y="600" width="240" height="300" fill="#ff8a2a" opacity=".5"/>`;
    for (let k = 0; k < 5; k++) { const x = fx0 + k * 42 + rnd(k) * 10, h = (shot.fh || 190) * (.6 + .6 * Math.abs(Math.sin(t * 7 + k * 1.9))); s += `<path d="M${x - 30} ${fy} Q${x - 36} ${fy - h * .5} ${x} ${fy - h} Q${x + 10} ${fy - h * .4} ${x + 30} ${fy}Z" fill="#ff7a1a" stroke="#c2321a" stroke-width="4"/><path d="M${x - 14} ${fy} Q${x - 16} ${fy - h * .3} ${x} ${fy - h * .6} Q${x + 8} ${fy - h * .3} ${x + 14} ${fy}Z" fill="#ffd45a"/>`; }
    s += `<circle cx="1680" cy="760" r="460" fill="url(#glow)" opacity=".55"/>`; }
  if (front && has('steam')) for (let k = 0; k < 7; k++) { const x = 1560 + k * 40 + Math.sin(t * 2 + k) * 30, y = 820 - ((t * 120 + k * 90) % 520); s += `<circle cx="${x}" cy="${y}" r="${50 + k * 8}" fill="#f4f6f8" opacity="${.32 * (1 - ((t * 120 + k * 90) % 520) / 520)}"/>`; }
  if (front && has('icefall') && E === 'swin') for (let k = 0; k < 4; k++) { const x = 860 + k * 230, y = 300 + ((t * 260 + k * 150) % 500); s += `<path d="M${x} ${y} l7 -26 l7 26Z" fill="#dff1fb" stroke="${INK}" stroke-width="2"/>`; }
  if (front && has('drip') && (E === 'slobby' || E === 'swin')) for (let k = 0; k < 4; k++) { const x = 860 + k * 200, y = 420 + ((t * 200 + k * 130) % 420); s += `<path d="M${x} ${y} q8 18 0 26 q-8 -8 0 -26Z" fill="#8ac4ee" stroke="${INK}" stroke-width="2"/>`; }
  return s; };
Object.assign(LIGHT, {
  sday: t => `<rect width="1920" height="1080" fill="#a8c6e0" opacity=".12"/>`,
  sdusk: t => `<rect width="1920" height="1080" fill="#ff9a6a" opacity=".08"/><rect width="1920" height="1080" fill="#1a2a5a" opacity=".16"/>`,
  snight: t => `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".36"/>`,
  sred: t => `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".24"/><rect width="1920" height="1080" fill="#ff3a1a" opacity="${.07 + .08 * (Math.sin(t * 6) + 1) / 2}"/>`,
  sfire: t => `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".22"/><rect width="1920" height="1080" fill="#ff8a3a" opacity="${.1 + .04 * Math.sin(t * 9)}"/>`,
});

// =====================================================================
// ===== S2E2: THE CABLE CAR (Silverpeak gondola, cabin 9) =====
// =====================================================================
const CW = { x: 130, y: 100, w: 1660, h: 660, sc: .8646, oy: -36.9 };
const cabY = x => 830 - .33 * x; // cable height at screen x (wide view)
function lattice(x, base, top, w, L) { const n = sN(L), c = n ? '#3a4252' : '#7a8494'; let s = '';
  s += `<path d="M${x - w} ${base} L${x - w * .35} ${top} M${x + w} ${base} L${x + w * .35} ${top}" stroke="${INK}" stroke-width="16" fill="none"/><path d="M${x - w} ${base} L${x - w * .35} ${top} M${x + w} ${base} L${x + w * .35} ${top}" stroke="${c}" stroke-width="8" fill="none"/>`;
  for (let k = 0; k < 5; k++) { const f0 = k / 5, f1 = (k + 1) / 5, y0 = base + (top - base) * f0, y1 = base + (top - base) * f1, w0 = w * (1 - .65 * f0), w1 = w * (1 - .65 * f1);
    s += `<path d="M${x - w0} ${y0} L${x + w1} ${y1} M${x + w0} ${y0} L${x - w1} ${y1} M${x - w0} ${y0} H${x + w0}" stroke="${c}" stroke-width="5" fill="none"/>`; }
  s += `<rect x="${x - w * 1.1}" y="${top - 14}" width="${w * 2.2}" height="22" rx="6" fill="${c}" stroke="${INK}" stroke-width="6"/>`;
  s += `<circle cx="${x - w * .55}" cy="${top - 22}" r="9" fill="#2a2e36" stroke="${INK}" stroke-width="4"/><circle cx="${x + w * .55}" cy="${top - 22}" r="9" fill="#2a2e36" stroke="${INK}" stroke-width="4"/>`;
  return s; }
function outView(L, o = {}) { const n = sN(L); let s = sSky(L);
  const sn = n ? '#3a4e72' : '#e4edf4', sh = n ? '#2a3a5a' : '#c4d2de', rk = n ? '#1e2840' : '#8a96a6';
  s += `<path d="M0 880 L330 862 Q560 900 760 960 Q1000 1020 1250 990 Q1500 900 1560 640 L1700 424 L1920 380 V1080 H0Z" fill="${sn}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M1560 640 L1700 424 L1920 380 V560 L1760 600 L1640 780Z" fill="${rk}" opacity=".5"/>`;
  for (let i = 0; i < 9; i++) { const x = 20 + rnd(i + 3) * 1800, y = 900 + rnd(i + 8) * 150; s += `<path d="M${x} ${y} q70 -14 150 0" stroke="${sh}" stroke-width="6" fill="none" stroke-linecap="round"/>`; }
  s += pines(0, 300, 880, .55, 5, 41, L);
  // frozen crowd at tower 4 base + in the gully
  const nc = o.crowd == null ? 14 : o.crowd;
  for (let i = 0; i < nc; i++) { const x = 230 + rnd(i + 5) * 330, y = 872 + rnd(i + 12) * 40, sc = .3 + rnd(i) * .06;
    s += `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M-14 0 L-10 -70 L10 -70 L14 0 M-12 -70 L0 -150 L12 -70Z" fill="${n ? '#4a5878' : '#7a8898'}" stroke="${INK}" stroke-width="7"/><circle cx="0" cy="-166" r="22" fill="${n ? '#9aa8c0' : '#cfd8de'}" stroke="${INK}" stroke-width="7"/><ellipse cx="0" cy="-190" rx="20" ry="8" fill="#fff"/></g>`; }
  s += lattice(330, 862, 721, 62, L) + lattice(1760, 424, 249, 50, L);
  // cable
  s += `<path d="M-20 837 L1940 190" stroke="${INK}" stroke-width="13"/><path d="M-20 837 L1940 190" stroke="${n ? '#8a94a8' : '#5a6070'}" stroke-width="6"/>`;
  s += `<path d="M-20 827 L1940 180" stroke="#f6fafc" stroke-width="3" opacity=".8"/>`;
  return s; }
function cabinExt(x, y, sc, L, o = {}) { const n = sN(L); const red = n ? '#8a2a24' : '#d8362c', dk = n ? '#5a1a16' : '#a8241c';
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<path d="M0 0 V74" stroke="${INK}" stroke-width="18"/><path d="M0 0 V74" stroke="#9aa0aa" stroke-width="8"/><rect x="-26" y="-14" width="52" height="30" rx="8" fill="#6a7080" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M-132 80 Q0 54 132 80 V100 H-132Z" fill="${red}" stroke="${INK}" stroke-width="7"/><path d="M-122 78 Q0 50 122 78 Q100 62 0 52 Q-100 62 -122 78Z" fill="#f6fafc" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M-132 100 H132 V250 Q132 264 118 264 H-118 Q-132 264 -132 250Z" fill="${red}" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="-112" y="110" width="224" height="98" rx="8" fill="${o.lit ? '#d8a860' : (n ? '#26405c' : '#cfe0ec')}" stroke="${INK}" stroke-width="6"/><rect x="-112" y="110" width="224" height="98" rx="8" fill="#eaf4fa" opacity=".4"/><path d="M-37 110 V208 M37 110 V208" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="-132" y="218" width="264" height="10" fill="${dk}"/>` + T(0, 256, 28, '9', '#fff', 900);
  for (let k = 0; k < 7; k++) s += `<path d="M${-110 + k * 36} 264 l7 ${16 + rnd(k) * 22} l7 ${-16 - rnd(k) * 22}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3"/>`;
  return s + `</g>`; }
ENV.cout = L => outView(L) + cabinExt(1130, cabY(1130), .55, L);
ENV.coutempty = L => outView(L, { crowd: 40 }) + cabinExt(1130, cabY(1130), .55, L);
// roof of the cabin: hanger + rope above, valley below
ENV.croof = L => { const n = sN(L); let s = `<svg x="0" y="0" width="1920" height="1080" viewBox="0 0 1920 1080">` + outView(L, { crowd: 20 }) + `</svg>`;
  s += `<rect width="1920" height="1080" fill="${n ? '#0a1a3a' : '#cfe0ec'}" opacity=".18"/>`;
  s += `<path d="M-20 250 L1940 110" stroke="${INK}" stroke-width="22"/><path d="M-20 250 L1940 110" stroke="${n ? '#8a94a8' : '#6a7080'}" stroke-width="12"/>`;
  s += `<path d="M960 180 V780" stroke="${INK}" stroke-width="34"/><path d="M960 180 V780" stroke="#9aa0aa" stroke-width="18"/><rect x="920" y="150" width="80" height="60" rx="12" fill="#6a7080" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-60 860 Q960 760 1980 860 V1100 H-60Z" fill="${n ? '#8a2a24' : '#d8362c'}" stroke="${INK}" stroke-width="9"/><path d="M-60 860 Q960 750 1980 860 Q1500 800 960 790 Q420 800 -60 860Z" fill="#f6fafc" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="740" y="830" width="440" height="60" rx="10" fill="#4a5058" stroke="${INK}" stroke-width="7" transform="translate(0 20)"/>`; // hatch
  return s; };
// inside the cabin
ENV.ccab = L => { const n = sN(L), red = L === 'sred'; const wall = n ? '#4a1a18' : '#9a2e28';
  let s = `<rect width="1920" height="1080" fill="${wall}"/>`;
  s += `<svg x="${CW.x}" y="${CW.y}" width="${CW.w}" height="${CW.h}" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice">` + outView(L, { crowd: 18 }) + cabinExt(-9999, 0, 1, L) + `</svg>`;
  s += `<rect x="${CW.x}" y="${CW.y}" width="${CW.w}" height="${CW.h}" fill="#eaf4fa" opacity=".16"/>`;
  for (let k = 0; k < 30; k++) { const side = k % 4, t0 = rnd(k + 20), fx = side === 0 ? CW.x : side === 1 ? CW.x + CW.w : CW.x + t0 * CW.w, fy = side === 2 ? CW.y : side === 3 ? CW.y + CW.h : CW.y + t0 * CW.h;
    const dx = (side === 0 ? 1 : side === 1 ? -1 : (rnd(k) - .5) * 1.4) * (50 + rnd(k + 3) * 140), dy = (side === 2 ? 1 : side === 3 ? -1 : (rnd(k + 1) - .5) * 1.4) * (50 + rnd(k + 4) * 120);
    s += `<path d="M${fx} ${fy} l${dx * .6} ${dy * .6} l${dx * .2} ${dy * .4} M${fx} ${fy} l${dx} ${dy * .5} M${fx} ${fy} l${dx * .5} ${dy}" stroke="#f6fbff" stroke-width="6" fill="none" opacity=".85" stroke-linecap="round"/>`; }
  s += `<path d="M${CW.x} ${CW.y} H${CW.x + CW.w} V${CW.y + CW.h} H${CW.x} Z" fill="none" stroke="#f6fbff" stroke-width="30" opacity=".35"/>`;
  s += R(CW.x - 30, CW.y - 30, CW.w + 60, 34, wall, 8) + R(CW.x - 30, CW.y + CW.h - 4, CW.w + 60, 40, '#6a7078', 8);
  s += R(600, CW.y, 44, CW.h, wall, 7) + R(1240, CW.y, 44, CW.h, wall, 7);
  s += `<rect y="900" width="1920" height="180" fill="${n ? '#1a1c20' : '#3a3e44'}"/><path d="M0 900 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += R(20, 790, 330, 110, '#5a6068', 7) + R(1570, 790, 330, 110, '#5a6068', 7); // benches
  s += `<path d="M60 770 q70 -40 150 -6 q60 20 110 6 l-30 40 h-230Z" fill="#c8d0d8" stroke="${INK}" stroke-width="5"/>`; // survival blanket pile
  s += `<rect x="1600" y="720" width="130" height="80" rx="8" fill="#6a7a5a" stroke="${INK}" stroke-width="6"/><rect x="1620" y="690" width="40" height="34" fill="#c8c0a0" stroke="${INK}" stroke-width="5"/>`; // crate hint
  s += `<rect x="900" y="20" width="120" height="40" rx="12" fill="#f4efe6" stroke="${INK}" stroke-width="6" opacity="${n ? .35 : .8}"/>`;
  if (red) s += `<rect width="1920" height="1080" fill="#ff3a20" opacity=".05"/>`;
  return s; };
// base station at night: platform, docked cabin, frozen crowd comes from actors
ENV.cstn = L => { const n = sN(L); let s = sSky(L) + pines(0, 1920, 820, .9, 14, 17, L) + snowGround(800, L, 5);
  s += `<path d="M900 330 L1380 220 L1860 330 V760 H900Z" fill="${n ? '#2a2e3a' : '#7a808a'}" stroke="${INK}" stroke-width="8"/><path d="M880 340 L1380 200 L1880 340 L1880 316 L1380 170 L880 316Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="960" y="420" width="840" height="340" fill="#0e1218" stroke="${INK}" stroke-width="8"/>`;
  s += cabinExt(1380, 420, .8, L, { lit: 1 }).replace('translate(1380 420)', 'translate(1380 400)');
  s += `<rect x="900" y="760" width="960" height="46" fill="${n ? '#5a6a86' : '#d8e2ea'}" stroke="${INK}" stroke-width="7"/>` + T(1380, 290, 40, 'SILVERPEAK GONDOLA', n ? '#b4c4de' : '#2a2e36', 900);
  s += `<path d="M1860 380 L1920 360" stroke="${INK}" stroke-width="12"/>`;
  s += frozenCrowd(L, 9);
  return s; };
// upper station: dark hall with the control room door
ENV.ctop = L => { const d = L === 'snight' || L === 'sred'; let s = `<rect width="1920" height="1080" fill="${d ? '#1a1e24' : '#5a6068'}"/>`;
  for (let x = 0; x < 1920; x += 240) s += `<path d="M${x} 0 V900" stroke="${INK}" stroke-width="6" opacity=".5"/>`;
  s += `<rect y="880" width="1920" height="200" fill="${d ? '#2a2e34' : '#7a8088'}"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += `<circle cx="300" cy="260" r="200" fill="#2a2e36" stroke="${INK}" stroke-width="10"/><circle cx="300" cy="260" r="150" fill="#3a3e46" stroke="${INK}" stroke-width="6"/><circle cx="300" cy="260" r="30" fill="#6a7080" stroke="${INK}" stroke-width="6"/>`; // bullwheel
  s += `<path d="M100 330 L0 360 M500 190 L1100 100" stroke="${INK}" stroke-width="14"/>`;
  s += cabinExt(760, 330, .9, L).replace('<path d="M0 0 V74"', '<path d="M0 -40 V74"');
  s += `<rect x="1080" y="400" width="260" height="480" fill="#aab8d0" stroke="${INK}" stroke-width="10"/><path d="M1080 880 L1340 880 L1340 700 Q1210 640 1080 760Z" fill="#e4edf4"/>` + Array.from({ length: 8 }, (_, k) => `<ellipse cx="${1120 + k * 22 + (k % 2) * 16}" cy="${860 - k * 22}" rx="${12 - k * .8}" ry="${6 - k * .4}" fill="#8aa0bc" stroke="${INK}" stroke-width="2"/>`).join('');
  s += R(1500, 380, 300, 500, '#3a4048', 8) + `<rect x="1540" y="420" width="220" height="400" fill="#f0c860" opacity=".55" stroke="${INK}" stroke-width="6"/><path d="M1520 876 h260" stroke="#ffd070" stroke-width="10"/>` + T(1650, 360, 34, 'CONTROL', '#cfd6de', 900);
  return s; };
ENV.cctrl = L => { let s = `<rect width="1920" height="1080" fill="#3a3a32"/>` + Array.from({ length: 16 }, (_, k) => `<rect x="${k * 130}" y="0" width="128" height="880" fill="${k % 2 ? '#40403a' : '#3a3a32'}"/>`).join('');
  s += `<rect y="880" width="1920" height="200" fill="#26241f"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += R(120, 120, 560, 420, '#5a5444', 8) + `<rect x="150" y="150" width="500" height="360" fill="#d9d2b8"/>`;
  for (let r = 0; r < 7; r++) s += `<path d="M175 ${200 + r * 44} H625" stroke="#8a826a" stroke-width="3"/>`;
  s += T(400, 188, 26, 'DAY  LOG', '#3a3424', 900) + T(250, 244, 22, 'D31 02:41  STOPPED', '#3a3424', 800, 'start') + T(250, 288, 22, 'BY HAND', '#b02a20', 900, 'start') + T(250, 332, 22, 'D60 12:40  STARTED', '#3a3424', 800, 'start') + T(250, 376, 22, 'BY HAND', '#b02a20', 900, 'start');
  s += R(1000, 640, 800, 240, '#2e3238', 8) + `<rect x="1040" y="660" width="720" height="60" fill="#1a1e22" stroke="${INK}" stroke-width="5"/>`;
  s += `<circle cx="1200" cy="760" r="44" fill="#c33a2f" stroke="${INK}" stroke-width="7"/><circle cx="1330" cy="760" r="44" fill="#4a9a5a" stroke="${INK}" stroke-width="7"/>` + `<path d="M1500 840 V720 l30 -50" stroke="${INK}" stroke-width="22"/><path d="M1500 840 V720 l30 -50" stroke="#aab" stroke-width="10"/>`;
  s += `<rect x="1620" y="650" width="70" height="80" rx="10" fill="#f4efe6" stroke="${INK}" stroke-width="6"/><path d="M1690 670 q40 0 40 30 q0 28 -40 28" stroke="${INK}" stroke-width="7" fill="none"/>`; // mug
  s += `<rect x="760" y="140" width="320" height="330" fill="#1a2438" stroke="${INK}" stroke-width="10"/>` + `<path d="M760 470 L860 330 L930 400 L1000 280 L1080 470Z" fill="#8ea0bc" opacity=".6"/>`;
  return s; };
// profile card of the gondola line
function clineCard(c, p) { let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 110, 54, c.title || 'THE GONDOLA · SILVERPEAK', '#222', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M120 900 L1800 340 V1000 H120Z" fill="#cfd8de" stroke="${INK}" stroke-width="6"/><path d="M120 900 L1800 340" stroke="#222" stroke-width="8"/>`;
  for (let k = 0; k < 8; k++) { const x = 220 + k * 220, y = 900 - (x - 120) * (560 / 1680); s += `<path d="M${x} ${y} v70" stroke="${INK}" stroke-width="8"/><circle cx="${x}" cy="${y}" r="9" fill="#c33a2f"/>` + T(x, y + 112, 26, 'T' + (k + 1), '#222', 900); }
  const q = clamp(p * 1.4, 0, 1), cx = 220 + 3 * 220 + 60, cy = 900 - (cx - 120) * (560 / 1680);
  s += `<g opacity="${q}"><rect x="${cx - 26}" y="${cy + 14}" width="52" height="40" fill="#d8362c" stroke="${INK}" stroke-width="5"/>` + T(cx, cy - 36, 40, 'YOU ARE HERE', '#c33a2f', 900) + `</g>`;
  s += T(130, 1018, 30, 'BASE  1,900 m', '#222', 900, 'start') + T(1800, 300, 34, 'TOP  2,650 m', '#222', 900, 'end');
  s += T(960, 1040, 40, '2.6 km · 8 TOWERS · 11 MINUTES', '#222', 900) + `<g opacity="${clamp((p - .5) * 3, 0, 1)}">` + T(960, 190, 46, 'STOPPED: 42 m ABOVE THE SNOW', '#c33a2f', 900) + `</g>`;
  return s; }
const _cardS22 = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'cline') return clineCard(c, p); return _cardS22(c, p, t, dur); };
// climbers on the rope
function climberFig(x, y, t, k, o = {}) { const awake = o.awake, fz = o.fz, sw = awake ? Math.sin(t * 3 + k) * 10 : 0, sc = o.sc || .62;
  const body = fz ? '#aebdc8' : '#7a8a78', skin = fz ? '#dfe9ef' : '#a8b4a0';
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<path d="M-14 6 L-6 52 M14 6 L6 52" stroke="${INK}" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-14 6 L-6 52 M14 6 L6 52" stroke="${body}" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  s += `<path d="M-18 50 L18 50 L14 130 L-14 130Z" fill="${body}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-10 130 L${-14 + sw} 205 M10 130 L${14 - sw} 205" stroke="${INK}" stroke-width="16" stroke-linecap="round"/><path d="M-10 130 L${-14 + sw} 205 M10 130 L${14 - sw} 205" stroke="${body}" stroke-width="8" stroke-linecap="round"/>`;
  s += `<circle cx="0" cy="26" r="25" fill="${skin}" stroke="${INK}" stroke-width="7"/>`;
  s += awake ? `<circle cx="-9" cy="22" r="5" fill="#ff2a1a"/><circle cx="9" cy="22" r="5" fill="#ff2a1a"/><path d="M-10 38 q10 8 20 0" stroke="${INK}" stroke-width="4" fill="none"/>` : `<path d="M-13 22 h8 M5 22 h8" stroke="${INK}" stroke-width="4"/>`;
  s += `<circle cx="-8" cy="3" r="8" fill="${skin}" stroke="${INK}" stroke-width="4"/><circle cx="8" cy="3" r="8" fill="${skin}" stroke="${INK}" stroke-width="4"/>`;
  if (fz) s += `<ellipse cx="0" cy="3" rx="30" ry="9" fill="#fafdff" opacity=".95" transform="translate(0 -4)"/><ellipse cx="0" cy="62" rx="22" ry="7" fill="#fafdff"/><path d="M-8 128 l3 24 l3 -24 M6 128 l3 20 l3 -20" fill="#dff1fb" stroke="${INK}" stroke-width="2"/>`;
  return s + `</g>`; }
const _fxS22 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { const f = shot.fx || [], E = shot.env, L = shot.light; const has = k => f.includes(k); let s = _fxS22(shot, lt, p, t, front);
  if (!front && has('climb') && (E === 'cout' || E === 'ccab')) { const cn = shot.cn == null ? 6 : shot.cn, cd = shot.cd == null ? 200 : shot.cd, aw = shot.cw == null ? 1 : shot.cw;
    let g = '';
    for (let i = cn - 1; i >= 0; i--) { const x = 1130 - cd - i * (shot.cs || 78) + (aw && i === 0 ? ((t * 14) % 30) : 0), y = cabY(x) + 4; g += climberFig(x, y, t, i, { awake: aw && i < (shot.ca == null ? 1 : shot.ca), fz: !(aw && i < (shot.ca == null ? 1 : shot.ca)), sc: shot.csc || .62 }); }
    if (E === 'ccab') s += `<clipPath id="ccwc"><rect x="${CW.x}" y="${CW.y}" width="${CW.w}" height="${CW.h}"/></clipPath><g clip-path="url(#ccwc)"><g transform="translate(${CW.x} ${CW.oy}) scale(${CW.sc})">${g}</g></g>`; else s += g; }
  if (!front && has('climbroof') && E === 'croof') { const cn = shot.cn == null ? 5 : shot.cn, cd = shot.cd == null ? 300 : shot.cd;
    for (let i = cn - 1; i >= 0; i--) { const x = 960 - cd - i * 110, y = 250 - (x / 1920) * 140 + 4; s += climberFig(x, y, t, i, { awake: i === 0 && shot.cw !== 0, fz: !(i === 0 && shot.cw !== 0), sc: 1.0 }); } }
  if (front && has('gust') ) { for (let k = 0; k < 14; k++) { const y = 100 + rnd(k) * 800, x = ((t * 1400 + k * 330) % 2600) - 300; s += `<path d="M${x} ${y} h${160 + rnd(k + 4) * 200}" stroke="#fff" stroke-width="4" opacity=".4" stroke-linecap="round"/>`; } }
  return s; };

const _fxS23 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS23(shot, lt, p, t, front); const f = shot.fx || [];
  if (front && f.includes('mugsteam') && shot.env === 'cctrl') for (let k = 0; k < 4; k++) { const q = ((t * .6 + k * .25) % 1), x = 1655 + Math.sin(t * 3 + k * 2) * 12, y = 640 - q * 150; s += `<path d="M${x} ${y} q12 -14 0 -28 q-12 -14 0 -28" stroke="#f4f6f8" stroke-width="7" fill="none" opacity="${.8 * (1 - q)}" stroke-linecap="round"/>`; }
  return s; };

// =====================================================================
// ===== S2E3: THE FROZEN RADIO STATION (Summit Relay, 2,650 m) =========
// =====================================================================
const PR_PTS = [[820, 915], [880, 880], [950, 850], [1020, 812], [1085, 768], [1150, 728], [1205, 678], [1262, 634], [1318, 584], [1372, 524], [1425, 458], [1470, 396]];
function slopePrints(L, count = 26, child = 0) { const n = sN(L), col = n ? '#22345a' : '#b3c4d6', lt = n ? '#4a6090' : '#f6fafc'; let s = '', segs = [], tot = 0;
  for (let i = 0; i < PR_PTS.length - 1; i++) { const a = PR_PTS[i], b = PR_PTS[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]); segs.push([a, b, l]); tot += l; }
  for (let k = 0; k < count; k++) { let d = (k + .5) / count * tot, i = 0; while (i < segs.length - 1 && d > segs[i][2]) { d -= segs[i][2]; i++; }
    const [a, b, l] = segs[i], u = d / l, f = (k + .5) / count, sc = 1.25 - .8 * f, side = k % 2 ? 1 : -1;
    const x = a[0] + (b[0] - a[0]) * u + (child ? -34 * sc : side * 11 * sc), y = a[1] + (b[1] - a[1]) * u + (child ? 14 * sc : -side * 4 * sc);
    const ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI + 90;
    if (child) { s += `<g transform="translate(${x} ${y}) rotate(${ang + 180}) scale(${sc * .8})"><ellipse cx="0" cy="0" rx="8" ry="12" fill="${col}"/><circle cx="-8" cy="-17" r="3" fill="${col}"/><circle cx="-3" cy="-20" r="3" fill="${col}"/><circle cx="3" cy="-20" r="3" fill="${col}"/><circle cx="8" cy="-17" r="3" fill="${col}"/></g>`; continue; }
    s += `<g transform="translate(${x} ${y}) rotate(${ang})"><ellipse cx="0" cy="-6" rx="${10 * sc}" ry="${15 * sc}" fill="${col}"/><ellipse cx="0" cy="${15 * sc}" rx="${7 * sc}" ry="${6 * sc}" fill="${col}"/><path d="M${-9 * sc} ${-10 * sc} q${9 * sc} ${-9 * sc} ${18 * sc} 0" stroke="${lt}" stroke-width="${2 * sc}" fill="none" opacity=".7"/></g>`; }
  return s; }
function crowdAt(x, y, sc, L, seed = 1) { const n = sN(L); const w = 1 + rnd(seed) * .2;
  return `<g transform="translate(${x} ${y}) scale(${sc * w} ${sc})"><path d="M-14 0 L-10 -70 L10 -70 L14 0 M-12 -70 L0 -150 L12 -70Z" fill="${n ? '#4a5878' : '#7a8898'}" stroke="${INK}" stroke-width="6"/><circle cx="0" cy="-166" r="22" fill="${n ? '#9aa8c0' : '#cfd8de'}" stroke="${INK}" stroke-width="6"/><ellipse cx="0" cy="-190" rx="21" ry="8" fill="#fff"/><path d="M-12 -120 l-26 -10 M12 -120 l26 -10" stroke="${INK}" stroke-width="7" stroke-linecap="round"/></g>`; }
function rextView(L, o = {}) { const n = sN(L); let s = sSky(L);
  const sn = n ? '#3a4e72' : '#e4edf4', sh = n ? '#2a3a5a' : '#c4d2de', rk = n ? '#1e2840' : '#8a96a6', cn = n ? '#2c323c' : '#8a929c', cn2 = n ? '#232830' : '#6e767f';
  s += `<path d="M0 930 Q260 880 560 800 Q880 690 1130 560 Q1330 450 1470 362 L1540 346 Q1700 420 1920 540 V1080 H0Z" fill="${sn}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M1380 520 L1470 380 L1560 360 L1640 470 L1560 560 L1470 540Z" fill="${rk}" opacity=".55"/><path d="M1620 640 l80 -60 l90 40 l-40 70Z" fill="${rk}" opacity=".5"/>`;
  for (let i = 0; i < 10; i++) { const x = 60 + rnd(i + 4) * 1800, y = 940 + rnd(i + 9) * 110; s += `<path d="M${x} ${y} q70 -16 150 0" stroke="${sh}" stroke-width="6" fill="none" stroke-linecap="round"/>`; }
  // tower
  s += `<path d="M1500 52 V-30" stroke="${INK}" stroke-width="8"/>` + lattice(1500, 360, 104, 44, L);
  s += `<rect x="1486" y="40" width="28" height="22" rx="4" fill="${cn}" stroke="${INK}" stroke-width="5"/><circle cx="1500" cy="30" r="9" fill="#ff2a1a" stroke="${INK}" stroke-width="3"/>`;
  // hut + shed
  s += `<path d="M20 912 Q300 896 840 918 Q1300 934 1930 922 V1080 H0Z" fill="${sn}" stroke="${INK}" stroke-width="6"/>`;
  s += R(70, 640, 480, 270, cn, 8) + `<path d="M50 640 H570 L540 600 H80Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="210" y="730" width="110" height="180" fill="${cn2}" stroke="${INK}" stroke-width="7"/><circle cx="300" cy="830" r="6" fill="#d8c070"/>` + T(265, 770, 20, 'RELAY', n ? '#9aa8c0' : '#cfd6de', 900);
  s += `<rect x="390" y="700" width="110" height="80" fill="${o.lit ? '#d8a860' : (n ? '#1a2840' : '#cfe0ec')}" stroke="${INK}" stroke-width="6"/><path d="M445 700 V780" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M120 600 V470 M120 500 H190 M120 530 H175" stroke="${INK}" stroke-width="8"/><path d="M470 600 V430" stroke="${INK}" stroke-width="8"/><path d="M450 440 H490" stroke="${INK}" stroke-width="7"/>`;
  s += R(550, 760, 250, 150, n ? '#4a3a2a' : '#8a6a48', 8) + `<path d="M530 760 H820 L790 726 H560Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="6"/>` + `<rect x="690" y="800" width="80" height="110" fill="${o.child ? '#07090c' : (n ? '#33261a' : '#6a5038')}" stroke="${INK}" stroke-width="6"/>` + (o.child ? `<path d="M770 800 L826 818 V920 L770 910Z" fill="${n ? '#33261a' : '#6a5038'}" stroke="${INK}" stroke-width="6"/>` : '');
  s += `<path d="M300 910 Q430 930 600 920" stroke="${sh}" stroke-width="6" fill="none"/>`;
  if (!o.noprints) s += slopePrints(L);
  if (o.child) s += slopePrints(L, 22, 1);
  for (let k = 0; k < 6; k++) s += `<path d="M${40 + k * 90} 640 l8 ${24 + rnd(k) * 40} l8 ${-24 - rnd(k) * 40}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3"/>`;
  return s; }
ENV.rext = L => rextView(L);
ENV.rext0 = L => rextView(L, { noprints: 1 });
ENV.rextw = L => rextView(L, { lit: 1 });
ENV.rextc = L => rextView(L, { child: 1 });
function rtowerView(L, o = {}) { const n = sN(L); let s = sSky(L);
  const sn = n ? '#3a4e72' : '#e4edf4', cn = n ? '#2c323c' : '#8a929c', cn2 = n ? '#232830' : '#6e767f';
  s += snowGround(800, L, 6);
  s += `<path d="M960 -40 V60" stroke="${INK}" stroke-width="10"/>` + lattice(960, 800, 80, 190, L) + `<rect x="946" y="62" width="28" height="22" rx="4" fill="${cn}" stroke="${INK}" stroke-width="5"/><circle cx="960" cy="52" r="10" fill="#ff2a1a" stroke="${INK}" stroke-width="3"/>`;
  s += R(660, 600, 600, 250, cn, 9) + `<path d="M640 600 H1280 L1250 560 H670Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="900" y="690" width="120" height="160" fill="${cn2}" stroke="${INK}" stroke-width="7"/><rect x="730" y="640" width="130" height="90" fill="${o.lit ? '#ffb050' : (n ? '#1a2840' : '#cfe0ec')}" stroke="${INK}" stroke-width="6"/><rect x="1060" y="640" width="130" height="90" fill="${o.lit ? '#ffb050' : (n ? '#1a2840' : '#cfe0ec')}" stroke="${INK}" stroke-width="6"/>`;
  if (o.lit) s += `<ellipse cx="960" cy="720" rx="520" ry="220" fill="#ff8a2a" opacity=".16"/>`;
  const pos = [[130, 905, .8], [260, 930, .95], [420, 900, .8], [560, 940, 1.0], [210, 860, .62], [350, 850, .6], [520, 855, .62], [1380, 900, .8], [1520, 930, .95], [1680, 905, .8], [1810, 945, 1.0], [1450, 856, .62], [1600, 850, .6], [1760, 858, .62], [60, 950, 1.1], [1890, 900, .85]];
  pos.forEach((p, i) => s += crowdAt(p[0], p[1], p[2], L, i + 3));
  return s; }
ENV.rtower = L => rtowerView(L);
ENV.rtowerw = L => rtowerView(L, { lit: 1 });
ENV.rroom = L => { const n = sN(L), red = L === 'sred'; const wall = n ? '#2a2e36' : '#6a7078';
  let s = `<rect width="1920" height="1080" fill="${wall}"/>`;
  for (let x = 0; x < 1920; x += 240) s += `<path d="M${x} 0 V900" stroke="${INK}" stroke-width="5" opacity=".45"/>`;
  s += `<rect y="880" width="1920" height="200" fill="${n ? '#1a1c22' : '#3a3e46'}"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  // frosted ceiling corners
  s += `<path d="M0 0 H1920 V70 Q1500 120 960 80 Q420 120 0 70Z" fill="#dfeaf2" opacity=".5"/>`;
  // door with chain and bell
  s += R(560, 250, 220, 630, n ? '#3a2e24' : '#7a5c42', 9) + `<circle cx="740" cy="590" r="9" fill="#d8c070" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M570 560 Q660 620 770 560" stroke="#9aa0aa" stroke-width="9" fill="none" stroke-dasharray="14 6"/><path d="M660 590 v20" stroke="${INK}" stroke-width="5"/><path d="M646 628 q14 -34 28 0Z" fill="#d8b44a" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect x="580" y="290" width="180" height="150" fill="#e9e2cc" stroke="${INK}" stroke-width="5" transform="rotate(-2 670 365)"/>` + T(670, 345, 34, 'DON\'T', '#c4261c', 900) + T(670, 395, 34, 'GO UP', '#c4261c', 900) + T(670, 430, 22, '- HAL', '#7a1a14', 800);
  // window with red tower light
  s += R(900, 170, 300, 220, '#2a2e36', 8) + `<rect x="912" y="182" width="276" height="196" fill="${n ? '#0e1830' : '#9ab0c6'}"/><path d="M1050 182 V378" stroke="#2a2e36" stroke-width="8"/>` + `<circle cx="1112" cy="252" r="9" fill="#ff2a1a"/><circle cx="1112" cy="252" r="22" fill="#ff2a1a" opacity=".3"/><path d="M1090 378 L1110 262 L1130 378" stroke="${INK}" stroke-width="5" fill="none"/>`;
  for (let k = 0; k < 8; k++) s += `<path d="M${912 + k * 36} 378 l5 ${14 + rnd(k) * 22} l5 ${-14 - rnd(k) * 22}Z" fill="#dff1fb" opacity=".9"/>`;
  // thermometer
  s += R(1290, 240, 44, 300, '#f4efe6', 5) + `<rect x="1300" y="${440}" width="24" height="100" fill="#4a86c8"/><circle cx="1312" cy="560" r="26" fill="#4a86c8" stroke="${INK}" stroke-width="5"/>` + T(1312, 215, 26, '°C', '#f1ece2', 900);
  // desk with radio
  s += R(1380, 730, 520, 40, n ? '#3a2e24' : '#7a5c42', 8) + `<path d="M1420 770 V890 M1860 770 V890" stroke="${INK}" stroke-width="14"/>`;
  s += R(1460, 590, 300, 140, '#3a424a', 8) + `<circle cx="1550" cy="660" r="44" fill="#1a1e22" stroke="${INK}" stroke-width="6"/><path d="M1550 660 L1575 640" stroke="#f4efe6" stroke-width="6"/><circle cx="1690" cy="640" r="12" fill="${red ? '#ff3a20' : '#4aff7a'}" stroke="${INK}" stroke-width="3"/><rect x="1640" y="670" width="90" height="26" fill="#1a1e22" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M1800 730 V650 q0 -26 -30 -26" stroke="${INK}" stroke-width="10" fill="none"/><rect x="1780" y="628" width="34" height="48" rx="12" fill="#2a2e32" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M1420 730 V680 l50 -20" stroke="${INK}" stroke-width="10" fill="none"/><path d="M1400 640 h90 l-20 30 h-50Z" fill="#d8c070" stroke="${INK}" stroke-width="5"/>`;
  // pegboard + log
  s += R(120, 220, 330, 300, '#8a7a5a', 8) + `<rect x="160" y="260" width="250" height="220" fill="#d9d2b8" stroke="${INK}" stroke-width="5"/>`;
  for (let r = 0; r < 5; r++) s += `<path d="M180 ${300 + r * 38} H390" stroke="#8a826a" stroke-width="3"/>`;
  // blanket pile
  s += `<path d="M40 840 q80 -70 200 -30 q90 20 160 -4 l-20 80 h-340Z" fill="#c8d0d8" stroke="${INK}" stroke-width="6"/><path d="M60 880 q100 -40 200 -10 q90 16 150 0" stroke="#8a96a4" stroke-width="5" fill="none"/>`;
  if (red) s += `<rect width="1920" height="1080" fill="#ff3a20" opacity=".06"/>`;
  return s; };
ENV.rshed = L => { const n = sN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#2e2218' : '#8a6a48'}"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" y="0" width="118" height="880" fill="${(x / 120) % 2 ? (n ? '#33261a' : '#94744e') : (n ? '#2a1e14' : '#8a6a48')}" stroke="${INK}" stroke-width="3" opacity=".9"/>`;
  s += `<rect y="880" width="1920" height="200" fill="${n ? '#1a1a1c' : '#4a4a4e'}"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  // generator on skid
  s += R(560, 860, 760, 40, '#5a5e66', 8) + R(600, 560, 680, 300, '#c8782a', 9) + R(640, 600, 260, 180, '#8a4a18', 6) + `<circle cx="1050" cy="690" r="64" fill="#2a2e36" stroke="${INK}" stroke-width="7"/><circle cx="1050" cy="690" r="30" fill="#4a4e58"/>`;
  s += `<path d="M1220 590 V400 H1400" stroke="${INK}" stroke-width="30" fill="none"/><path d="M1220 590 V400 H1400" stroke="#6a6e76" stroke-width="16" fill="none"/>` + `<ellipse cx="1330" cy="372" rx="60" ry="14" fill="#2a2e36" stroke="${INK}" stroke-width="6"/><path d="M1280 372 V320 q50 -24 100 0 V372Z" fill="#aab4bc" stroke="${INK}" stroke-width="6"/>`;
  // fuel gauge
  s += R(120, 280, 270, 420, '#9a2a22', 9) + `<circle cx="255" cy="400" r="70" fill="#f4efe6" stroke="${INK}" stroke-width="7"/><path d="M255 400 L215 440" stroke="#c33a2f" stroke-width="8"/>` + T(255, 520, 28, 'DIESEL', '#f4efe6', 900) + T(255, 560, 22, 'L', '#f4efe6', 900);
  // jerry cans
  s += R(1500, 720, 120, 160, '#8a2a22', 7) + R(1640, 720, 120, 160, '#8a2a22', 7) + R(1570, 560, 120, 160, '#8a2a22', 7);
  // steel plate under the skid: melted frost square
  if (o_hatch(L)) {}
  return s; };
function o_hatch() { return 0; }
ENV.rshed2 = L => { let s = ENV.rshed(L);
  s += `<rect x="560" y="900" width="760" height="130" fill="#0a0c10" stroke="${INK}" stroke-width="8"/><path d="M620 900 V1030 M700 900 V1030" stroke="#8a8e96" stroke-width="12"/><path d="M620 960 H700 M620 1000 H700" stroke="#8a8e96" stroke-width="9"/>`;
  return s; };
ENV.rshed1 = L => { let s = ENV.rshed(L);
  s += `<rect x="560" y="900" width="760" height="130" fill="${sN(L) ? '#2a2e36' : '#6a6e76'}" stroke="${INK}" stroke-width="8"/><path d="M570 910 H1310 M570 940 H1310" stroke="#cfe0ec" stroke-width="4" opacity=".7"/><rect x="590" y="918" width="700" height="100" fill="#8a96a4" opacity=".4"/>`;
  s += `<rect x="560" y="900" width="760" height="130" fill="none"/><path d="M780 1040 q220 -70 440 0" stroke="#ff9a4a" stroke-width="0"/>`;
  return s; };
ENV.rhut = L => { const n = sN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#262b2a' : '#5a625e'}"/>`;
  for (let x = 0; x < 1920; x += 160) s += `<path d="M${x} 0 V880" stroke="${INK}" stroke-width="5" opacity=".4"/>`;
  s += `<rect y="880" width="1920" height="200" fill="#1a1c1c"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  // window with frozen crowd outside
  const x = 700, y = 150, w = 520, h = 400;
  s += R(x - 20, y - 20, w + 40, h + 40, '#2a2e2e', 8) + `<svg x="${x}" y="${y}" width="${w}" height="${h}" viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice"><rect width="1920" height="1080" fill="#0a1228"/><circle cx="960" cy="140" r="260" fill="#ff2a1a" opacity=".18"/><circle cx="960" cy="140" r="20" fill="#ff2a1a"/>` + [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(i => crowdAt(120 + i * 150, 1010 - (i % 3) * 36, 1.6 - (i % 3) * .25, 'snight', i + 40)).join('') + `</svg>`;
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#eaf4fa" opacity=".16"/>` + `<path d="M${x + w / 2} ${y} V${y + h}" stroke="#2a2e2e" stroke-width="14"/>`;
  // racks
  s += R(60, 150, 440, 730, '#3a4046', 9);
  for (let r = 0; r < 7; r++) { s += R(80, 170 + r * 100, 400, 82, '#1e2226', 5); for (let k = 0; k < 7; k++) s += `<circle cx="${110 + k * 54}" cy="${200 + r * 100}" r="9" fill="${['#ff3a2a', '#4aff7a', '#ffd21f'][(r + k) % 3]}" stroke="${INK}" stroke-width="3"/>`; s += `<rect x="110" y="${222 + r * 100}" width="280" height="14" fill="#4a4e54"/>`; }
  // desk + mic + tape box
  s += R(780, 700, 700, 40, '#6a5038', 8) + `<path d="M820 740 V890 M1440 740 V890" stroke="${INK}" stroke-width="14"/>`;
  s += `<path d="M1000 700 V600 q0 -30 -30 -30" stroke="${INK}" stroke-width="10" fill="none"/><rect x="940" y="548" width="44" height="64" rx="16" fill="#2a2e32" stroke="${INK}" stroke-width="6"/>`;
  s += R(1100, 590, 300, 110, '#5a6068', 8) + `<circle cx="1180" cy="645" r="30" fill="#1a1e22" stroke="${INK}" stroke-width="5"/><circle cx="1300" cy="645" r="30" fill="#1a1e22" stroke="${INK}" stroke-width="5"/><rect x="1110" y="560" width="280" height="34" fill="#e9e2cc" stroke="${INK}" stroke-width="5"/>` + T(1250, 587, 22, 'PLAY AT -20', '#222', 900);
  // heater
  s += R(1560, 680, 250, 200, '#4a4e54', 9) + `<rect x="1590" y="710" width="190" height="130" fill="#ff7a1a" stroke="${INK}" stroke-width="6"/>` + [0, 1, 2, 3, 4].map(k => `<path d="M1600 ${722 + k * 24} H1770" stroke="#ffd070" stroke-width="8"/>`).join('') + `<ellipse cx="1680" cy="760" rx="380" ry="260" fill="#ff8a2a" opacity=".16"/>`;
  // floor hatch + cable
  s += `<rect x="220" y="930" width="360" height="110" fill="#06080c" stroke="${INK}" stroke-width="8"/><path d="M300 930 V1040 M380 930 V1040" stroke="#8a8e96" stroke-width="12"/><path d="M300 980 H380 M300 1020 H380" stroke="#8a8e96" stroke-width="9"/><path d="M600 880 q-40 100 -140 120" stroke="${INK}" stroke-width="14" fill="none"/><path d="M600 880 q-40 100 -140 120" stroke="#d8a830" stroke-width="7" fill="none"/>`;
  return s; };
ENV.rduct = L => { let s = `<rect width="1920" height="1080" fill="#05070b"/>`;
  for (let k = 0; k < 9; k++) { const sc = Math.pow(.74, k), rx = 1100 * sc, ry = 760 * sc; s += `<ellipse cx="960" cy="${520 - k * 6}" rx="${rx}" ry="${ry}" fill="${k % 2 ? '#10161e' : '#161e28'}" stroke="${INK}" stroke-width="${Math.max(3, 14 * sc)}"/>`; }
  s += `<ellipse cx="960" cy="470" rx="70" ry="44" fill="#cfe4f0" opacity=".85"/>`;
  s += `<path d="M120 700 Q560 520 940 480" stroke="${INK}" stroke-width="26" fill="none"/><path d="M120 700 Q560 520 940 480" stroke="#d8a830" stroke-width="12" fill="none"/>`;
  s += `<path d="M60 800 Q540 580 930 490" stroke="${INK}" stroke-width="20" fill="none"/><path d="M60 800 Q540 580 930 490" stroke="#c33a2f" stroke-width="9" fill="none"/>`;
  for (let k = 0; k < 40; k++) { const a = rnd(k) * 6.28, r = .2 + rnd(k + 5) * .8; s += `<path d="M${960 + Math.cos(a) * 1000 * r} ${520 + Math.sin(a) * 700 * r} l${(rnd(k + 1) - .5) * 80} ${(rnd(k + 2) - .5) * 60}" stroke="#dff1fb" stroke-width="4" opacity=".6" stroke-linecap="round"/>`; }
  s += `<path d="M0 1080 Q960 760 1920 1080Z" fill="#1a222c" stroke="${INK}" stroke-width="8"/>`;
  return s; };
const _fxS31 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS31(shot, lt, p, t, front); const f = shot.fx || [], E = shot.env;
  if (!front && f.includes('redblink')) { const b = (Math.sin(t * 3.2) + 1) / 2, pos = { rext: [1500, 30], rext0: [1500, 30], rextw: [1500, 30], rextc: [1500, 30], rtower: [960, 52], rtowerw: [960, 52] }[E];
    if (pos) s += `<circle cx="${pos[0]}" cy="${pos[1]}" r="${90 + 60 * b}" fill="#ff2a1a" opacity="${.12 + .22 * b}"/><circle cx="${pos[0]}" cy="${pos[1]}" r="${24 + 10 * b}" fill="#ff5a3a" opacity="${.5 + .5 * b}"/>`; }
  if (!front && f.includes('steady') && (E === 'rtower' || E === 'rtowerw')) s += `<circle cx="960" cy="52" r="130" fill="#ff2a1a" opacity=".3"/><circle cx="960" cy="52" r="30" fill="#ff5a3a"/>`;
  if (!front && f.includes('rack') && E === 'rhut') for (let r = 0; r < 7; r++) for (let k = 0; k < 7; k++) if (Math.sin(t * 5 + r * 3 + k * 7) > .5) s += `<circle cx="${110 + k * 54}" cy="${200 + r * 100}" r="14" fill="#fff" opacity=".6"/>`;
  if (front && f.includes('breath')) for (let k = 0; k < 5; k++) { const q = ((t * .5 + k * .2) % 1); s += `<circle cx="${(shot.bx || 900) + q * 120}" cy="${(shot.by || 600) - q * 60}" r="${14 + q * 36}" fill="#f4f8fb" opacity="${.35 * (1 - q)}"/>`; }
  return s; };
Object.assign(LIGHT, { sdawn: t => `<rect width="1920" height="1080" fill="#ff9a6a" opacity=".1"/><rect width="1920" height="1080" fill="#3a4a7a" opacity=".12"/>` });

// =====================================================================
// ===== S2E4: BURIED UNDER AN AVALANCHE (Midway patrol hut, 2,200 m) ===
// =====================================================================
function gazex(x, y, sc, L, o = {}) { const n = sN(L), st = n ? '#4a525e' : '#8a929c', cn = n ? '#3a3e46' : '#a4a8ae';
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<rect x="-60" y="-20" width="120" height="40" fill="${cn}" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M0 -20 V-240 Q0 -280 -40 -280 H-260" stroke="${INK}" stroke-width="58" fill="none"/><path d="M0 -20 V-240 Q0 -280 -40 -280 H-260" stroke="${st}" stroke-width="44" fill="none"/>`;
  s += `<ellipse cx="-262" cy="-280" rx="14" ry="26" fill="#0a0c10" stroke="${INK}" stroke-width="5"/>`;
  s += R(40, -150, 70, 90, n ? '#5a6068' : '#c8ccd0', 5) + `<rect x="52" y="-136" width="46" height="26" fill="#1a3a22"/>` + `<path d="M75 -150 V-200" stroke="${INK}" stroke-width="6"/><path d="M40 -230 L120 -200 L110 -180 L30 -210Z" fill="#2a3a5a" stroke="${INK}" stroke-width="5"/>`;
  s += `<circle cx="100" cy="-160" r="9" fill="#ff2a1a" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M-60 -6 Q-80 -60 0 -48 Q80 -60 60 -6" fill="#f6fafc" opacity=".9"/></g>`; return s; }
function patrolHut(x, y, sc, L) { const n = sN(L); let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += R(-150, -170, 300, 170, n ? '#4a3020' : '#8a5a38', 7) + `<path d="M-185 -160 L0 -270 L185 -160 L185 -140 L0 -250 L-185 -140Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="40" y="-120" width="70" height="120" fill="${n ? '#33261a' : '#6a4228'}" stroke="${INK}" stroke-width="6"/><rect x="-110" y="-130" width="90" height="70" fill="${n ? '#1a2840' : '#cfe0ec'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect x="-40" y="-220" width="80" height="50" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M0 -212 V-178 M-17 -195 H17" stroke="#c8302a" stroke-width="10"/></g>`; return s; }
function debris(y0, L, seed = 4) { const n = sN(L), base = n ? '#3e5276' : '#e8f0f6', sh = n ? '#2c3c5c' : '#c6d4e0'; let s = '';
  for (let i = 0; i < 70; i++) { const x = rnd(seed + i) * 2000 - 40, y = y0 + rnd(seed + i + 30) * (1080 - y0), r = 30 + rnd(seed + i + 60) * 70;
    s += `<ellipse cx="${x}" cy="${y}" rx="${r * 1.4}" ry="${r * .7}" fill="${base}" stroke="${INK}" stroke-width="4"/><path d="M${x - r} ${y + r * .3} q${r} ${r * .3} ${r * 2} 0" stroke="${sh}" stroke-width="5" fill="none"/>`; }
  return s; }
function snowHand(x, y, ang, sc, t, k, o = {}) { const tw = (o.still ? 0 : Math.sin(t * 5 + k * 2.3) * 6), q = o.q == null ? 1 : o.q;
  const arm = 170 * q; const skin = o.frost ? '#b9c6d0' : '#8f9a86', sl = o.red ? '#c8302a' : '#4e5560';
  let s = `<g transform="translate(${x} ${y}) rotate(${ang + tw * .3}) scale(${sc})">`;
  s += `<path d="M${-arm} -22 L-40 -24 L-40 24 L${-arm} 22Z" fill="${sl}" stroke="${INK}" stroke-width="6"/>`;
  if (o.red) s += `<path d="M${-arm + 20} -6 H-56" stroke="#f4efe6" stroke-width="8"/>`;
  s += `<path d="M-46 -26 l14 10 l-10 12 l14 8 l-12 12 l12 10 l-16 6Z" fill="${sl}" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M-44 -20 Q-10 -30 20 -20 Q34 -4 22 18 Q-8 30 -44 20Z" fill="${skin}" stroke="${INK}" stroke-width="6"/>`;
  const fing = [[-22, 74, -16], [-6, 86, -6], [8, 82, 6], [20, 66, 18]];
  fing.forEach(([fy, len, a], i) => { const b = a + Math.sin(t * 7 + i + k) * (o.still ? 0 : 10);
    s += `<g transform="translate(16 ${fy * .9}) rotate(${b})"><path d="M0 -12 L${len * .55} -12 L${len * .55 + 5} 0 L${len * .55} 12 L0 12Z" fill="${skin}" stroke="${INK}" stroke-width="5"/><g transform="translate(${len * .55} 0) rotate(${18 + (o.still ? 0 : Math.sin(t * 6 + i) * 12)})"><path d="M0 -11 L${len * .45} -8 Q${len * .45 + 8} 0 ${len * .45} 8 L0 11Z" fill="${skin}" stroke="${INK}" stroke-width="5"/></g></g>`; });
  s += `<path d="M-10 26 q-6 22 10 34 l18 -6" fill="${skin}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M-28 -6 q12 -4 26 2 M-20 8 q10 4 22 0" stroke="#5a6a4a" stroke-width="3" fill="none" opacity=".7"/>`;
  if (o.frost) s += `<path d="M-30 -18 l10 6 M0 -24 l4 10 M14 12 l10 4" stroke="#fff" stroke-width="5" stroke-linecap="round"/>`;
  return s + `</g>`; }
function snowTex(x0, y0, x1, y1, seed, n = 40, col = '#c2d6e6') { let s = '';
  for (let i = 0; i < n; i++) { const x = x0 + rnd(seed + i) * (x1 - x0), y = y0 + rnd(seed + i + 5) * (y1 - y0), w = 40 + rnd(seed + i + 9) * 90;
    s += `<path d="M${x} ${y} q${w / 2} ${-14 - rnd(i) * 14} ${w} 0" stroke="${col}" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>`; } return s; }

// ----- exterior slope: hut mid-slope, gun on the ridge, frozen infected on the snow -----
function aslopeView(L, o = {}) { const n = sN(L); let s = sSky(L);
  const sn = n ? '#3a4e72' : '#e4edf4', sh = n ? '#2a3a5a' : '#c4d2de';
  s += `<path d="M0 1080 L0 820 Q500 700 1000 520 Q1400 360 1920 250 V1080Z" fill="${sn}" stroke="${INK}" stroke-width="7"/>`;
  s += snowTex(200, 600, 1900, 1050, 11, 30, sh);
  s += pines(0, 380, 900, .7, 4, 41, L);
  if (o.buried) { s += `<path d="M0 1080 L0 760 Q420 640 900 560 Q1300 470 1920 400 V1080Z" fill="${sn}" stroke="${INK}" stroke-width="6" opacity=".95"/>` + debris(700, L, 9);
    s += `<path d="M560 800 V690" stroke="${INK}" stroke-width="10"/><path d="M560 800 V690" stroke="#c8c8c8" stroke-width="5"/><circle cx="560" cy="690" r="10" fill="#2a2a2a"/>`; }
  else s += patrolHut(560, 840, 1, L);
  s += gazex(1600, 300, .7, L);
  if (!o.empty) [[900, 700, .55, 1], [1060, 640, .5, 2], [1250, 560, .45, 3], [1380, 500, .42, 4], [760, 780, .6, 5], [1480, 470, .4, 6], [1150, 610, .48, 7]].forEach(([x, y, sc, k]) => { if (!o.buried) s += crowdAt(x, y, sc, L, k + 30); });
  return s; }
ENV.aslope = L => aslopeView(L);
ENV.aslopeb = L => aslopeView(L, { buried: 1 });
ENV.agun = L => { const n = sN(L); let s = sSky(L) + `<path d="M0 1080 V700 Q900 600 1920 640 V1080Z" fill="${n ? '#3a4e72' : '#e4edf4'}" stroke="${INK}" stroke-width="7"/>` + gazex(1180, 900, 2.0, L); return s; };

// ----- inside the buried hut -----
ENV.ahut = L => { const red = L === 'sred'; let s = `<rect width="1920" height="1080" fill="#5a3a26"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" y="0" width="118" height="880" fill="${(x / 120) % 2 ? '#6a4630' : '#5e3e28'}" stroke="${INK}" stroke-width="3"/>`;
  s += `<rect y="880" width="1920" height="200" fill="#3a2618"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  for (let x = 0; x < 1920; x += 200) s += `<path d="M${x} 880 V1080" stroke="${INK}" stroke-width="4" opacity=".5"/>`;
  // window packed with snow
  s += R(160, 220, 380, 300, '#3a2618', 10) + `<rect x="180" y="240" width="340" height="260" fill="#dfeaf2"/>` + snowTex(185, 250, 510, 490, 3, 14) + `<path d="M350 240 V500 M180 370 H520" stroke="#3a2618" stroke-width="14"/>`;
  // door open onto a snow wall
  s += R(1440, 230, 300, 650, '#2a1a10', 10) + `<rect x="1458" y="248" width="264" height="632" fill="#e6eff6"/>` + snowTex(1462, 260, 1716, 870, 21, 22, '#bcd0e0');
  for (let k = 0; k < 6; k++) s += `<path d="M${1480 + k * 40} ${300 + k * 80} q30 40 0 90" stroke="#a8bfd2" stroke-width="7" fill="none"/>`;
  s += `<path d="M1740 260 L1880 300 V880 L1740 880Z" fill="#4a2e1c" stroke="${INK}" stroke-width="7"/>`;
  // thermometer probe in the snow of the door
  s += `<path d="M1590 560 H1510" stroke="#8a8e96" stroke-width="8"/><circle cx="1500" cy="560" r="34" fill="#f4efe6" stroke="${INK}" stroke-width="6"/><path d="M1500 560 L1484 546" stroke="#c33a2f" stroke-width="5"/>` + T(1500, 620, 24, '°C', '#2a2a2a', 900);
  // roof beam + ceiling
  s += `<rect x="0" y="0" width="1920" height="100" fill="#3a2618" stroke="${INK}" stroke-width="6"/><rect x="0" y="100" width="1920" height="44" fill="#7a5034" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M300 144 L330 880 M1620 144 L1600 230" stroke="${INK}" stroke-width="22"/><path d="M300 144 L330 880" stroke="#7a5034" stroke-width="12"/>`;
  // ski pole vent
  s += `<circle cx="960" cy="100" r="20" fill="#0a0c12" stroke="${INK}" stroke-width="5"/><path d="M960 0 V300" stroke="${INK}" stroke-width="14"/><path d="M960 0 V300" stroke="#b8bcc4" stroke-width="7"/><circle cx="960" cy="300" r="16" fill="#2a2a2a" stroke="${INK}" stroke-width="4"/>`;
  // shelves with cache boxes
  s += `<rect x="620" y="300" width="560" height="16" fill="#8a6a48" stroke="${INK}" stroke-width="5"/><rect x="620" y="470" width="560" height="16" fill="#8a6a48" stroke="${INK}" stroke-width="5"/>`;
  for (let k = 0; k < 6; k++) s += `<rect x="${640 + k * 88}" y="226" width="74" height="74" fill="#c8a24a" stroke="${INK}" stroke-width="4"/><path d="M${648 + k * 88} 250 h58" stroke="#8a6a2a" stroke-width="5"/>`;
  s += `<rect x="650" y="384" width="140" height="86" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M720 398 V456 M690 427 H750" stroke="#c8302a" stroke-width="12"/>` + `<rect x="820" y="400" width="120" height="70" fill="#4a6a8a" stroke="${INK}" stroke-width="5"/><rect x="970" y="396" width="160" height="74" fill="#c8302a" stroke="${INK}" stroke-width="5"/>` + T(1050, 444, 22, 'PATROL', '#f4efe6', 900);
  // bench
  s += `<rect x="40" y="740" width="600" height="40" fill="#7a5034" stroke="${INK}" stroke-width="6"/><path d="M80 780 V880 M600 780 V880" stroke="${INK}" stroke-width="14"/>`;
  s += `<path d="M60 740 q80 -50 180 -20 q100 30 200 0 l40 20Z" fill="#3a6a4a" stroke="${INK}" stroke-width="5"/>`;
  if (red) s += `<rect width="1920" height="1080" fill="#ff3a20" opacity=".05"/>`;
  return s; };
ENV.ahutt = L => { let s = ENV.ahut(L); s += `<path d="M1500 880 Q1500 520 1590 500 Q1680 520 1680 880Z" fill="#0c1018" stroke="#a8bfd2" stroke-width="10"/>`; return s; };

// ----- snow cave / tunnel (the thumbnail look) -----
function caveView(L, o = {}) { const red = L === 'sred'; let s = `<rect width="1920" height="1080" fill="#9fb8cc"/>`;
  s += `<path d="M0 0 H1920 V1080 H0Z" fill="#b8cfe0"/>`;
  s += `<path d="M1180 330 Q1440 300 1560 470 Q1620 660 1560 820 Q1400 900 1180 860 Q1080 640 1180 330Z" fill="#1a2838" stroke="${INK}" stroke-width="8"/><path d="M1240 420 Q1420 400 1500 520 Q1530 660 1490 770 Q1380 820 1250 800 Q1190 640 1240 420Z" fill="#0a1018"/>`;
  s += `<path d="M0 0 Q400 260 420 560 Q420 880 0 1080Z" fill="#cfe0ec" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M1920 0 Q1640 220 1700 560 Q1720 880 1920 1080Z" fill="#c4d8e8" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M0 0 H1920 Q1500 160 960 140 Q420 160 0 0Z" fill="#dae8f2" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M0 1080 Q300 860 960 880 Q1600 860 1920 1080Z" fill="#e8f1f7" stroke="${INK}" stroke-width="7"/>`;
  for (let k = 0; k < 14; k++) s += `<path d="M${40 + rnd(k + 3) * 300} ${140 + k * 60} q${60 + rnd(k) * 60} 30 0 ${70 + rnd(k + 1) * 20}" stroke="#9fb6c8" stroke-width="7" fill="none"/>`;
  for (let k = 0; k < 12; k++) s += `<path d="M${1720 + rnd(k + 8) * 160} ${160 + k * 66} q${-50 - rnd(k) * 50} 30 0 ${70}" stroke="#9fb6c8" stroke-width="7" fill="none"/>`;
  s += snowTex(500, 200, 1150, 860, 61, 26, '#a6bed0');
  for (let k = 0; k < 16; k++) { const ix = 120 + k * 110 + rnd(k) * 40, ih = 30 + rnd(k + 2) * 70, iy = 120 + Math.abs(Math.sin(k)) * 30; s += `<path d="M${ix} ${iy} l10 ${ih} l10 ${-ih}Z" fill="#e6f4fc" stroke="${INK}" stroke-width="3"/>`; }
  for (let k = 0; k < 7; k++) s += `<path d="M${560 + k * 120} ${700 + rnd(k) * 120} l40 -60 l50 20 l20 60 l-60 40Z" fill="#cfe2f0" stroke="${INK}" stroke-width="4"/>`;
  if (o.crack) { s += `<path d="M120 300 L220 420 L170 520 L280 640 L200 760 L300 880" stroke="${INK}" stroke-width="7" fill="none"/><path d="M220 420 l90 -30 M280 640 l100 20 M170 520 l-80 30" stroke="${INK}" stroke-width="5" fill="none"/>`;
    s += `<path d="M70 360 Q240 330 330 470 Q380 650 300 860 Q160 900 60 820Z" fill="#7d93a6" opacity=".55"/>`; }
  if (red) s += `<rect width="1920" height="1080" fill="#ff3a20" opacity=".05"/>`;
  return s; }
ENV.acave = L => caveView(L);
ENV.acavec = L => caveView(L, { crack: 1 });

// ----- looking up the shaft -----
ENV.ashaft = L => { let s = `<rect width="1920" height="1080" fill="#8aa4bc"/>`;
  for (let k = 0; k < 8; k++) { const sc = Math.pow(.72, k), rx = 1250 * sc, ry = 820 * sc; s += `<ellipse cx="${960 + Math.sin(k) * 30 * sc}" cy="${560 - (1 - sc) * 220}" rx="${rx}" ry="${ry}" fill="${['#c8dcea', '#b4cadc', '#a2bad0', '#90aac2'][k % 4]}" stroke="${INK}" stroke-width="${Math.max(3, 12 * sc)}"/>`; }
  const cx = 960, cy = 560 - (1 - Math.pow(.72, 8)) * 220; s += `<ellipse cx="${cx}" cy="${cy}" rx="140" ry="92" fill="#070d1c" stroke="${INK}" stroke-width="6"/>`;
  for (let k = 0; k < 18; k++) s += `<circle cx="${cx - 110 + rnd(k) * 220}" cy="${cy - 70 + rnd(k + 4) * 140}" r="${1.5 + rnd(k + 7) * 3}" fill="#fff" opacity="${.5 + rnd(k) * .5}"/>`;
  return s; };

// ----- surface at night after the escape -----
ENV.asurf = L => { let s = sSky('snight') + `<circle cx="1500" cy="160" r="70" fill="#eef2f8" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M0 1080 V700 Q600 560 1200 520 Q1600 480 1920 430 V1080Z" fill="#3e5276" stroke="${INK}" stroke-width="7"/>` + debris(640, 'snight', 17);
  s += `<g transform="translate(1600 470) scale(.4)">${gazex(0, 0, 1, 'snight')}</g>`;
  s += `<ellipse cx="760" cy="900" rx="110" ry="40" fill="#05070c" stroke="${INK}" stroke-width="6"/>`;
  [[300, 820, -60, .45], [1100, 760, -100, .4], [1400, 700, -80, .32], [520, 960, -40, .55], [1250, 900, -120, .5], [180, 700, -70, .35], [980, 640, -90, .3]].forEach(([x, y, a, sc], k) => { s += snowHand(x, y, a, sc, 0, k, { still: 1, frost: 1 }); s += `<ellipse cx="${x - 40 * sc}" cy="${y + 20 * sc}" rx="${90 * sc}" ry="${26 * sc}" fill="#3e5276" stroke="${INK}" stroke-width="4"/>`; });
  return s; };

// ----- cards: beacon, cross-section, gun log -----
function beaconCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#14181e"/>`;
  s += `<g transform="rotate(-4 960 560)">` + R(620, 150, 680, 860, '#e8782a', 12) + `<rect x="620" y="150" width="680" height="860" rx="60" fill="#e8782a" stroke="${INK}" stroke-width="12"/>`;
  s += `<rect x="700" y="250" width="520" height="420" rx="24" fill="#a8c890" stroke="${INK}" stroke-width="10"/>`;
  const q = ease(clamp(p * 1.6, 0, 1)), d = c.d0 + (c.d1 - c.d0) * q, blink = Math.floor(t * 2) % 2;
  s += T(960, 520, 190, d.toFixed(1), '#1a2a14', 900) + T(1150, 610, 52, 'm', '#1a2a14', 900);
  s += `<g transform="translate(960 330) rotate(${c.ang || 0})"><path d="M0 -50 L44 6 H16 V50 H-16 V6 H-44Z" fill="#1a2a14"/></g>`;
  s += T(960, 760, 50, 'SEARCH · 457 kHz', '#2a1a10', 900) + `<circle cx="960" cy="880" r="44" fill="${blink ? '#ff2a1a' : '#5a1a14'}" stroke="${INK}" stroke-width="8"/></g>`;
  if (c.note) s += T(960, 1060, 46, c.note, '#f1ece2', 800, 'middle', `opacity="${clamp((p - .3) * 3, 0, 1)}"`);
  if (c.title) s += T(960, 90, 54, c.title, '#f1ece2', 900, 'middle', 'letter-spacing="4"');
  return s; }
function xsecCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 90, 52, c.title || 'UNDER THE AVALANCHE', '#222', 900, 'middle', 'letter-spacing="3"');
  const top = 240, gy = 900, hx = 700, hw = 360, hh = 230;
  s += `<rect x="80" y="${top}" width="1760" height="${gy - top}" fill="#dbe8f2" stroke="${INK}" stroke-width="6"/>` + snowTex(100, top + 20, 1820, gy - 20, 7, 40, '#b8cddd');
  s += `<rect x="80" y="${gy}" width="1760" height="60" fill="#8a7a66" stroke="${INK}" stroke-width="6"/>` + T(1700, top - 20, 34, 'SURFACE · −28 °C', '#2a4a7a', 900);
  s += `<rect x="${hx}" y="${gy - hh}" width="${hw}" height="${hh}" fill="#8a5a38" stroke="${INK}" stroke-width="7"/>` + T(hx + hw / 2, gy - hh / 2 + 14, 34, 'HUT', '#f4efe6', 900);
  const sh = c.shaft == null ? 0 : c.shaft; s += `<path d="M${hx + hw / 2} ${gy - hh} V${top}" stroke="#262326" stroke-width="6" stroke-dasharray="14 10"/>`;
  if (sh > 0) { const sq = sh * (c.grow ? ease(clamp(p * 1.5, 0, 1)) : 1); s += `<rect x="${hx + hw / 2 - 30}" y="${gy - hh - sq * (gy - hh - top)}" width="60" height="${sq * (gy - hh - top)}" fill="#2a3444"/>`; }
  s += `<path d="M${hx + hw / 2 + 60} ${gy - hh - 10} V${top + 10}" stroke="#c33a2f" stroke-width="5"/>` + T(hx + hw / 2 + 80, (top + gy - hh) / 2, 40, '4.5 m', '#c33a2f', 900, 'start');
  if (c.tun) s += `<path d="M${hx + hw} ${gy - 80} L${hx + hw + c.tun * 90} ${gy - 80 - c.tun * 10}" stroke="#2a3444" stroke-width="60"/>` + (c.collapse ? `<path d="M${hx + hw + 20} ${gy - 120} l${c.tun * 90} -30" stroke="#dbe8f2" stroke-width="64"/>` : '');
  if (c.beacon != null) { const q = ease(clamp(p * 1.5, 0, 1)), d = c.beacon + ((c.beacon1 == null ? c.beacon : c.beacon1) - c.beacon) * q, bx = hx - 20 - d * 42; const b = (Math.sin(t * 6) + 1) / 2;
    s += `<circle cx="${bx}" cy="${gy - 120}" r="${24 + 14 * b}" fill="#ff2a1a" opacity=".35"/><circle cx="${bx}" cy="${gy - 120}" r="16" fill="#ff2a1a" stroke="${INK}" stroke-width="4"/>` + T(bx, gy - 160, 34, d.toFixed(1) + ' m', '#c33a2f', 900); }
  if (c.crowd) for (let k = 0; k < c.crowd; k++) { const x = 140 + rnd(k + 3) * 420, y = top + 200 + rnd(k + 8) * (gy - top - 260); s += `<path d="M${x} ${y} l14 -30 l14 30 M${x + 14} ${y - 30} V${y - 62}" stroke="#5a6a7a" stroke-width="7" fill="none"/><circle cx="${x + 14}" cy="${y - 74}" r="12" fill="#7a8a9a"/>`; }
  if (c.cold) { const q = clamp(p * 1.8, 0, 1); s += `<path d="M${hx + hw / 2} ${top} V${top + q * (gy - top - 40)}" stroke="#2a6ab0" stroke-width="22" stroke-linecap="round" opacity=".7"/><path d="M${hx + hw / 2 - 30} ${top + q * (gy - top - 40) - 30} l30 30 l30 -30" stroke="#2a6ab0" stroke-width="14" fill="none"/>` + T(hx + hw / 2 + 120, top + 120, 40, '−28 °C SINKS', '#2a6ab0', 900, 'start'); }
  if (c.note) s += T(960, 1040, 44, c.note, '#222', 800, 'middle', `opacity="${clamp((p - .3) * 3, 0, 1)}"`);
  return s; }
function lcdCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#1a1c20"/>` + R(260, 160, 1400, 760, '#4a4e56', 12) + `<rect x="320" y="220" width="1280" height="640" fill="#1e3a22" stroke="${INK}" stroke-width="8"/>`;
  s += T(960, 140, 40, c.title || 'AVALANCHE CONTROL · GUN 3', '#e9e2cc', 900, 'middle', 'letter-spacing="4"');
  (c.lines || []).forEach((ln, i) => { const o = clamp((p * 1.3 - i * .14) * 4, 0, 1), red = Array.isArray(ln); const txt = red ? ln[0] : ln;
    s += T(380, 320 + i * 100, 54, txt, red ? '#ff5a4a' : '#9aff9a', 800, 'start', `font-family="DejaVu Sans Mono, monospace" opacity="${o}"`); });
  if (Math.floor(t * 2) % 2) s += `<rect x="${380}" y="${300 + (c.lines || []).length * 100}" width="34" height="50" fill="#9aff9a"/>`;
  return s; }
const _cardS4 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'beacon') return beaconCard(c, p, t);
  if (c.t === 'xsec') return xsecCard(c, p, t);
  if (c.t === 'lcd') return lcdCard(c, p, t);
  return _cardS4(c, p, t, dur); };
const _iconS4 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'air') return g(`<path d="M-70 -30 H30 Q70 -30 60 -64 Q50 -90 20 -76 M-70 10 H60 Q100 10 92 46 Q80 80 46 64 M-70 48 H0" stroke="#4a86c8" stroke-width="14" fill="none" stroke-linecap="round"/>`);
  if (k === 'snowf') return g(`<path d="M0 -70 V70 M-60 -35 L60 35 M-60 35 L60 -35" stroke="#4a86c8" stroke-width="12" stroke-linecap="round"/><path d="M-16 -54 L0 -38 L16 -54 M-16 54 L0 38 L16 54" stroke="#4a86c8" stroke-width="8" fill="none"/>`);
  if (k === 'beam') return g(`<rect x="-90" y="-20" width="180" height="40" fill="#7a5034" stroke="${INK}" stroke-width="6"/><path d="M-70 20 V70 M70 20 V70" stroke="${INK}" stroke-width="12"/><path d="M-40 -60 l20 30 M0 -70 l0 34 M40 -60 l-20 30" stroke="#c33a2f" stroke-width="8"/>`);
  return _iconS4(k, x, y, s); };

// ----- fx: lantern + dark, hands, falling snow chunks, avalanche wall, flash shake -----
function lampPos(shot, lt) { const a = (shot.actors || []).find(a => a.lamp); if (a) { const fl = a.f ? -1 : 1, x = a.x + (a.mv || 0) * lt; return [x + 96 * a.s * fl, a.y - 120 * a.s]; } return [shot.lx || 960, shot.ly || 300]; }
function lantern(x, y, s, t) { const fl = 1 + .03 * Math.sin(t * 13);
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-6 -50 Q0 -70 6 -50" stroke="${INK}" stroke-width="5" fill="none"/><rect x="-26" y="-48" width="52" height="12" rx="4" fill="#3a3e46" stroke="${INK}" stroke-width="4"/><rect x="-20" y="-36" width="40" height="58" rx="8" fill="#fff8d8" stroke="${INK}" stroke-width="5"/><rect x="-10" y="-26" width="20" height="38" rx="5" fill="#ffffff" opacity="${.8 * fl}"/><rect x="-26" y="22" width="52" height="12" rx="4" fill="#3a3e46" stroke="${INK}" stroke-width="4"/></g>`; }
const _fxS4 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS4(shot, lt, p, t, front); const f = shot.fx || [], E = shot.env; const has = k => f.includes(k);
  if (!front && has('hands')) (shot.hands || []).forEach((h, k) => { const q = clamp((lt - (h[5] || 0)) / (h[6] || 1.2), 0, 1); s += snowHand(h[0], h[1], h[2], h[3], t, k, { red: h[4], q: .35 + .65 * ease(q), frost: shot.frost && lt > (shot.frost || 0), still: shot.frost && lt > shot.frost + .6 });
    s += `<ellipse cx="${h[0] - 70 * h[3]}" cy="${h[1]}" rx="${70 * h[3]}" ry="${90 * h[3]}" fill="#7d93a6" opacity=".35"/>`; });
  if (front && has('chunks')) for (let k = 0; k < 14; k++) { const ph = ((t * .9 + rnd(k) * 3) % 1.6) / 1.6, x = (shot.cx0 || 200) + rnd(k + 2) * (shot.cw || 260), y = (shot.cy0 || 300) + ph * 700; s += `<path d="M${x} ${y} l${12 + rnd(k) * 16} ${-8} l${10} ${14} l${-14} ${12}Z" fill="#e6f1f8" stroke="${INK}" stroke-width="3" opacity="${1 - ph * .6}"/>`; }
  if (front && has('ava')) { const q = ease(clamp(lt / (shot.avaT || 3), 0, 1)), y = -80 + q * 1300; s += `<path d="M-100 ${y - 900} H2100 V${y} Q1700 ${y + 140} 1400 ${y + 40} Q1100 ${y + 180} 800 ${y + 60} Q500 ${y + 200} 200 ${y + 80} Q0 ${y + 140} -100 ${y + 40}Z" fill="#f4f8fb" stroke="${INK}" stroke-width="8"/>`;
    for (let k = 0; k < 24; k++) s += `<circle cx="${rnd(k) * 2000}" cy="${y + rnd(k + 3) * 120 - 40 + Math.sin(t * 6 + k) * 20}" r="${40 + rnd(k + 5) * 60}" fill="#ffffff" stroke="${INK}" stroke-width="4" opacity=".95"/>`; }
  if (front && has('lamp')) { const [x, y] = lampPos(shot, lt), r = shot.lr || 950, id = 'lg' + Math.floor(t * 1000);
    s += `<defs><radialGradient id="${id}" cx="${x}" cy="${y}" r="${r}" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ffe8a0" stop-opacity=".22"/><stop offset=".25" stop-color="#000814" stop-opacity="0"/><stop offset=".75" stop-color="#000814" stop-opacity="${shot.dk || .38}"/><stop offset="1" stop-color="#000814" stop-opacity="${(shot.dk || .38) + .2}"/></radialGradient></defs><rect x="-400" y="-400" width="2720" height="1880" fill="url(#${id})"/>`;
    s += lantern(x, y, (shot.ls || 1.2), t); }
  if (front && has('dark')) s += `<rect x="-400" y="-400" width="2720" height="1880" fill="#000308" opacity="${shot.dk || .9}"/>`;
  return s; };
Object.assign(LIGHT, { acold: t => `<rect width="1920" height="1080" fill="#2a5a9a" opacity=".12"/>` });

// =====================================================================
// ===== S2E5: THE SNOWED-IN TRAIN (train 714, Kessel cutting) =========
// =====================================================================
const tN = L => !(L === 'sday' || L === 'sdusk');
// ----- people: ANA (nurse), TOMÁS (16, conductor's son), LUIS (frozen conductor) -----
const _torsoS5 = torso, _hatS5 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'ana') return P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 36} ${h[1] + 26} L${h[0] - 36} ${h[1] + 26}Z`, '#5a6676', 5) + `<path d="M${n[0] - 16} ${n[1] + 4} L${n[0]} ${n[1] + 30} L${n[0] + 16} ${n[1] + 4}Z" fill="#2fa29a" stroke="${INK}" stroke-width="3"/><path d="M${n[0] - 4} ${n[1] + 10} L${h[0] - 4} ${h[1] + 24}" stroke="#3e4856" stroke-width="5"/><rect x="${n[0] + 8}" y="${n[1] + 38}" width="20" height="26" rx="3" fill="#f4efe6" stroke="${INK}" stroke-width="3"/><path d="M${n[0] + 18} ${n[1] + 42} v16 M${n[0] + 11} ${n[1] + 50} h14" stroke="#c8302a" stroke-width="4"/>`;
  if (kind === 'tomas') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 32} ${h[1] + 18} L${h[0] - 32} ${h[1] + 18}Z`, '#3f7a4a', 5) + `<path d="M${n[0] - 22} ${n[1] + 2} Q${n[0]} ${n[1] + 30} ${n[0] + 22} ${n[1] + 2}" stroke="#2e5a36" stroke-width="10" fill="none"/><path d="M${n[0] - 8} ${n[1] + 16} v22 M${n[0] + 8} ${n[1] + 16} v22" stroke="#f4efe6" stroke-width="3"/><path d="M${h[0] - 24} ${h[1] - 6} h48 v16 h-48z" fill="#356a40" stroke="${INK}" stroke-width="3"/>`;
  return _torsoS5(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'ana') return `<path d="M-54 -8 Q-58 -66 0 -70 Q58 -66 54 -8 Q44 -42 0 -46 Q-44 -42 -54 -8Z" fill="#2a1a14" stroke="${INK}" stroke-width="5"/><circle cx="34" cy="-70" r="22" fill="#2a1a14" stroke="${INK}" stroke-width="5"/><path d="M-52 -14 q-8 26 2 44" stroke="#2a1a14" stroke-width="10" fill="none" stroke-linecap="round"/>`;
  if (kind === 'tomas') return [[-44, -30], [-36, -52], [-18, -66], [2, -72], [22, -66], [40, -52], [48, -30]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="17" fill="#2a1c12" stroke="${INK}" stroke-width="4"/>`).join('') + `<path d="M-40 -40 Q0 -64 40 -40" stroke="#2a1c12" stroke-width="14" fill="none"/>`;
  return _hatS5(kind, v, e); };
const _figS5 = figure;
figure = function (a, t, lt, light) { let g = _figS5(a, t, lt, light);
  if (a.k === 'inf' && a.cond) { const x = a.x + (a.mv || 0) * lt, fl = a.f ? -1 : 1; const sit = a.p === 'sit';
    const cy = sit ? 38 : 0; let o = `<g transform="translate(0 ${cy})"><path d="M-50 -246 Q-50 -292 0 -294 Q50 -292 50 -246Z" fill="#7a1f2a" stroke="${INK}" stroke-width="5"/><path d="M-60 -244 H62 L54 -232 H-52Z" fill="#1a1a22" stroke="${INK}" stroke-width="4"/><rect x="-14" y="-282" width="28" height="12" fill="#e8c34a" stroke="${INK}" stroke-width="2"/></g>`;
    if (a.blk) o += `<path d="M-80 ${sit ? -120 : -150} Q0 ${sit ? -160 : -190} 80 ${sit ? -120 : -150} L96 ${sit ? 10 : -10} Q0 ${sit ? 30 : 10} -96 ${sit ? 10 : -10}Z" fill="#8a3a2a" stroke="${INK}" stroke-width="5"/><path d="M-70 ${sit ? -80 : -110} H70 M-80 ${sit ? -40 : -70} H84 M-30 ${sit ? -140 : -170} V${sit ? 10 : -10} M30 ${sit ? -140 : -170} V${sit ? 10 : -10}" stroke="#c8a24a" stroke-width="5" opacity=".7"/>`;
    g += `<g transform="translate(${x},${a.y}) scale(${a.s * fl},${a.s})">${o}</g>`; }
  return g; };
const NA = (x, y = 1000, s = 1.0, p = 'stand', f = 0, e = 'det') => ({ k: 'ana', x, y, s, p, f, e, mv: 0 });

// ----- the train, side-on, receding to the right toward the buried locomotive -----
const TCARS = (() => { let x = -80, out = []; for (let k = 0; k < 5; k++) { const s = Math.pow(.55, k), w = 900 * s; out.push({ x, s, base: 780 - (1 - s) * 200 }); x += w + 14 * s; } return out; })();
function tWin(x, y, w, h, n, o = {}) { let s = '';
  const glass = o.lit ? '#f0a040' : (n ? '#142032' : '#a8bccc');
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${w * .1}" fill="${glass}" stroke="${INK}" stroke-width="${Math.max(3, w * .04)}"/>`;
  if (o.lit) s += `<rect x="${x + w * .1}" y="${y + h * .1}" width="${w * .8}" height="${h * .8}" rx="${w * .08}" fill="#ffd27a" opacity=".55"/>`;
  if (o.heads && !o.hands && !o.lit) for (let k = 0; k < 2; k++) { const hx = x + w * (.3 + k * .42), hy = y + h * .62; s += `<circle cx="${hx}" cy="${hy}" r="${w * .15}" fill="${n ? '#3a4658' : '#7d8a98'}"/><ellipse cx="${hx}" cy="${hy - w * .13}" rx="${w * .15}" ry="${w * .05}" fill="#eef4f8" opacity=".8"/>`; }
  if (o.hands) { s += `<ellipse cx="${x + w / 2}" cy="${y + h * .62}" rx="${w * .3}" ry="${h * .36}" fill="#05070c" opacity=".85"/><circle cx="${x + w * .42}" cy="${y + h * .5}" r="${w * .035}" fill="#ff2a1a"/><circle cx="${x + w * .58}" cy="${y + h * .5}" r="${w * .035}" fill="#ff2a1a"/>`;
    [[.24, .36, -14], [.76, .34, 16]].forEach(([fx, fy, a]) => { const hx = x + w * fx, hy = y + h * fy, r = w * .15;
      s += `<g transform="translate(${hx} ${hy}) rotate(${a})"><rect x="${-r * .55}" y="${r * .2}" width="${r * 1.1}" height="${h}" fill="#9aa8a8" opacity=".6"/><ellipse cx="0" cy="${r * .4}" rx="${r * .75}" ry="${r * .7}" fill="#dfe6e2" stroke="${INK}" stroke-width="3"/>` + [-.6, -.2, .2, .6].map(q => `<rect x="${q * r - r * .15}" y="${-r * 1.3}" width="${r * .3}" height="${r * 1.4}" rx="${r * .15}" fill="#dfe6e2" stroke="${INK}" stroke-width="3"/>`).join('') + `</g>`; }); }
  // frost edges
  if (!o.lit) for (let k = 0; k < 8; k++) { const cx = k % 2 ? x + w : x, cy = k < 4 ? y + h : y, dx = (k % 2 ? -1 : 1) * w * (.12 + rnd(k + x) * .2), dy = (k < 4 ? -1 : 1) * h * (.12 + rnd(k + y) * .25);
    s += `<path d="M${cx} ${cy} l${dx} ${dy * .4} M${cx} ${cy} l${dx * .4} ${dy}" stroke="#eef6fb" stroke-width="${Math.max(2, w * .025)}" opacity="${o.hands ? .25 : .85}" stroke-linecap="round"/>`; }
  return s; }
function trainCar(i, L, o = {}) { const c = TCARS[i], n = tN(L), s = c.s; const body = n ? '#2c3646' : '#5a6878', stripe = '#a8302a';
  let g = `<g transform="translate(${c.x} ${c.base}) scale(${s})">`;
  g += `<rect x="0" y="-300" width="900" height="300" rx="22" fill="${body}" stroke="${INK}" stroke-width="7"/><rect x="0" y="-74" width="900" height="22" fill="${stripe}" stroke="${INK}" stroke-width="4"/>`;
  g += `<path d="M-6 -296 Q450 -380 906 -296 L906 -284 Q450 -350 -6 -284Z" fill="${n ? '#7c8ea8' : '#f4f8fb'}" stroke="${INK}" stroke-width="5"/>`;
  for (let k = 0; k < 9; k++) { const ix = 40 + k * 100, ih = 24 + rnd(k + i * 7) * 46; g += `<path d="M${ix} -288 l7 ${ih} l7 ${-ih}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3"/>`; }
  if (i === 1) { // baggage car: double door + small windows
    g += `<rect x="330" y="-250" width="240" height="250" fill="${n ? '#26303e' : '#4e5c6c'}" stroke="${INK}" stroke-width="6"/><path d="M450 -250 V0" stroke="${INK}" stroke-width="5"/>`;
    [90, 700].forEach(wx => g += tWin(wx, -240, 110, 90, n, { hands: o.hands, lit: o.baglit }));
  } else for (let k = 0; k < 4; k++) g += tWin(60 + k * 210, -250, 150, 140, n, { lit: i === 0 && o.lit === k, heads: i >= 2, hands: o.hands && i >= 2 });
  g += `<path d="M904 -40 h30 M904 -20 h30" stroke="${INK}" stroke-width="8"/>`;
  if (i === 0) g += `<text x="760" y="-100" font-size="30" font-weight="900" fill="#e8c34a" font-family="DejaVu Sans">DINING</text>`;
  if (i === 1) g += `<text x="380" y="-262" font-size="28" font-weight="900" fill="#e8c34a" font-family="DejaVu Sans">BAGGAGE</text>`;
  if (i >= 2) g += `<text x="400" y="-100" font-size="44" font-weight="900" fill="#e8c34a" font-family="DejaVu Sans">${8 - i}</text>`;
  return g + `</g>`; }
function txView(L, o = {}) { const n = tN(L); let s = sSky(L);
  // cutting walls behind
  s += `<path d="M0 700 Q500 520 1000 560 Q1500 520 1920 470 V1080 H0Z" fill="${n ? '#30425f' : '#d6e2ec'}" stroke="${INK}" stroke-width="6"/>` + snowTex(0, 560, 1920, 760, 33, 20, n ? '#283852' : '#b8cad8');
  s += pines(1100, 1920, 520, .45, 8, 51, L);
  // avalanche debris over the locomotive (far right)
  s += `<path d="M1830 640 Q1870 520 1940 480 V720 Q1880 700 1830 690Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="5"/>`;
  for (let i = 4; i >= 0; i--) s += trainCar(i, L, o);
  // drift in front
  s += `<path d="M-20 1080 V770 Q200 730 480 755 Q760 790 1000 720 Q1300 670 1600 650 Q1800 640 1940 610 V1080Z" fill="${n ? '#3a4e72' : '#e4edf4'}" stroke="${INK}" stroke-width="7"/>` + snowTex(40, 840, 1900, 1060, 71, 26, n ? '#2a3a5a' : '#c4d2de');
  if (o.trench) s += `<path d="M-20 1000 Q300 960 700 950 L700 990 Q300 1010 -20 1040Z" fill="${n ? '#22304a' : '#b6c6d4'}" stroke="${INK}" stroke-width="5"/><path d="M-20 1012 Q300 975 700 965 M-20 1030 Q300 995 700 982" stroke="#5a5a62" stroke-width="7"/>`;
  return s; }
ENV.tx = L => txView(L);
ENV.txl = L => txView(L, { lit: 1 });
ENV.txh = L => txView(L, { lit: 1, hands: 1 });
ENV.txt = L => txView(L, { trench: 1 });
ENV.txhd = L => txView(L, { hands: 1, trench: 1 });
const TWIN = [TCARS[0].x + (60 + 210) * 1, TCARS[0].base - 250, 150, 140]; // lit window (index 1) on the dining car

// ----- dining car interior -----
function tdinView(L, o = {}) { const n = tN(L);
  let s = `<rect width="1920" height="1080" fill="#cfc2a4"/><rect y="560" width="1920" height="340" fill="#6a2a26"/><path d="M0 560 H1920" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect width="1920" height="120" fill="#e4dac4" stroke="${INK}" stroke-width="6"/>` + [300, 760, 1220].map(x => `<ellipse cx="${x}" cy="120" rx="70" ry="22" fill="#f4efe6" stroke="${INK}" stroke-width="5"/>`).join('');
  [120, 560, 1000].forEach((wx, k) => { const wy = 180, ww = 360, wh = 290;
    s += R(wx - 14, wy - 14, ww + 28, wh + 28, '#5a4a3a', 6);
    if (o.tun) s += `<rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" fill="#040507" stroke="${INK}" stroke-width="5"/>`;
    else { s += `<rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" fill="${n ? '#14203a' : '#9fb4c6'}" stroke="${INK}" stroke-width="5"/>`;
      s += `<path d="M${wx} ${wy + wh * .55} Q${wx + ww * .4} ${wy + wh * .42} ${wx + ww} ${wy + wh * .5} V${wy + wh} H${wx}Z" fill="${n ? '#3a4e72' : '#eaf2f7'}"/>`;
      for (let q = 0; q < 10; q++) { const fx = q % 2 ? wx + ww : wx, fy = q < 5 ? wy + wh : wy, dx = (q % 2 ? -1 : 1) * (20 + rnd(q + k * 9) * 90), dy = (q < 5 ? -1 : 1) * (20 + rnd(q + 5 + k) * 80);
        s += `<path d="M${fx} ${fy} l${dx} ${dy * .5} l${dx * .3} ${dy * .8} M${fx} ${fy} l${dx * .5} ${dy}" stroke="#f6fbff" stroke-width="4" fill="none" opacity=".8" stroke-linecap="round"/>`; } }
    // table + lamp
    const tx = wx + ww / 2; s += `<rect x="${tx - 150}" y="690" width="300" height="20" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M${tx - 150} 710 h300 l-10 50 h-280Z" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><path d="M${tx} 760 V900" stroke="${INK}" stroke-width="14"/><path d="M${tx - 50} 900 h100" stroke="${INK}" stroke-width="10"/>`;
    s += `<path d="M${tx - 70} 690 v-40" stroke="#8a6a2a" stroke-width="6"/><path d="M${tx - 92} 652 L${tx - 48} 652 L${tx - 58} 620 L${tx - 82} 620Z" fill="#c8302a" stroke="${INK}" stroke-width="4"/>`; });
  // heater vent along the bottom of the wall
  s += `<rect x="0" y="850" width="1640" height="40" fill="#3a3a3a" stroke="${INK}" stroke-width="5"/>` + Array.from({ length: 40 }, (_, k) => `<path d="M${10 + k * 41} 856 v28" stroke="#1a1a1a" stroke-width="5"/>`).join('');
  // floor
  s += `<rect y="900" width="1920" height="180" fill="#5a4636"/><path d="M0 900 H1920" stroke="${INK}" stroke-width="8"/>` + Array.from({ length: 10 }, (_, k) => `<path d="M${k * 220 - 40} 1080 L${k * 200 + 20} 900" stroke="#4a382a" stroke-width="5"/>`).join('');
  // thermometer
  s += `<circle cx="1560" cy="350" r="46" fill="#f4efe6" stroke="${INK}" stroke-width="6"/><path d="M1560 350 L${1560 + 30 * Math.cos(-2.4)} ${350 + 30 * Math.sin(-2.4)}" stroke="#c33a2f" stroke-width="6"/>` + T(1560, 420, 24, '°C', '#2a2a2a', 900);
  // door to the baggage car
  s += R(1660, 180, 220, 720, '#4a3a2c', 8) + `<rect x="1700" y="260" width="140" height="260" rx="10" fill="${o.doorlit ? '#5a2a10' : '#0c1018'}" stroke="${INK}" stroke-width="6"/>` + `<rect x="1680" y="560" width="22" height="70" rx="6" fill="#c8a24a" stroke="${INK}" stroke-width="4"/>` + T(1770, 230, 22, 'BAGGAGE', '#e8c34a', 900);
  if (o.open) s += `<path d="M1660 180 L1600 200 V880 L1660 900Z" fill="#3a2c20" stroke="${INK}" stroke-width="6"/><rect x="1660" y="180" width="220" height="720" fill="#120c08" stroke="${INK}" stroke-width="8"/><rect x="1660" y="600" width="220" height="300" fill="#ff8a2a" opacity=".25"/>`;
  return s; }
ENV.tdin = L => tdinView(L);
ENV.tdino = L => tdinView(L, { open: 1 });
ENV.tdint = L => tdinView(L, { tun: 1 });

// ----- baggage car -----
ENV.tbag = L => { let s = `<rect width="1920" height="1080" fill="#4e5a52"/>` + Array.from({ length: 24 }, (_, k) => `<path d="M${k * 82} 120 V900" stroke="#3e4a42" stroke-width="6"/>`).join('');
  s += `<rect width="1920" height="120" fill="#3a4038" stroke="${INK}" stroke-width="6"/><rect x="60" y="150" width="140" height="90" rx="10" fill="#0c1220" stroke="${INK}" stroke-width="6"/><rect x="1720" y="150" width="140" height="90" rx="10" fill="#0c1220" stroke="${INK}" stroke-width="6"/>`;
  // racks + suitcases (left)
  s += `<path d="M60 420 H620 M60 640 H620" stroke="${INK}" stroke-width="12"/><path d="M60 420 H620 M60 640 H620" stroke="#8a8e96" stroke-width="6"/>`;
  [['#a8302a', 80, 300, 150, 120], ['#3a5a8a', 250, 320, 120, 100], ['#c89a3a', 390, 290, 200, 130], ['#2a6a4a', 90, 530, 180, 110], ['#6a3a7a', 290, 550, 140, 90], ['#8a6a4a', 450, 520, 150, 120]].forEach(([c, x, y, w, h]) => s += R(x, y, w, h, c, 5, 'rx="10"') + `<path d="M${x + w / 2 - 20} ${y} v-14 h40 v14" stroke="${INK}" stroke-width="5" fill="none"/>`);
  // mail bags
  s += `<path d="M120 900 Q100 780 170 760 Q260 750 270 900Z M260 900 Q250 800 320 790 Q400 790 400 900Z" fill="#b8a888" stroke="${INK}" stroke-width="5"/>`;
  // crate for Luis
  s += R(700, 820, 240, 80, '#8a6a48', 6) + `<path d="M700 860 h240" stroke="${INK}" stroke-width="4"/>`;
  // generator (right)
  s += R(1360, 560, 420, 340, '#e0b42a', 8, 'rx="14"') + `<rect x="1400" y="600" width="160" height="110" fill="#2a2a2a" stroke="${INK}" stroke-width="5"/>` + T(1640, 660, 44, 'GEN', '#2a2a2a', 900) + Array.from({ length: 6 }, (_, k) => `<path d="M1600 ${720 + k * 26} h150" stroke="#a8841a" stroke-width="6"/>`).join('');
  s += `<path d="M1700 560 V300 H1860 V120" stroke="${INK}" stroke-width="26" fill="none"/><path d="M1700 560 V300 H1860 V120" stroke="#7a7e86" stroke-width="16" fill="none"/>`;
  // fan heater
  s += R(1040, 790, 130, 110, '#c8ccd0', 6, 'rx="12"') + `<circle cx="1105" cy="845" r="40" fill="#2a2a2a" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect y="900" width="1920" height="180" fill="#4a3a2a"/><path d="M0 900 H1920" stroke="${INK}" stroke-width="8"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M${k * 170} 900 V1080" stroke="#3a2c20" stroke-width="5"/>`).join('');
  return s; };

// ----- passenger carriage (frozen) -----
function tcarView(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#2a3446"/><rect width="1920" height="110" fill="#1e2634" stroke="${INK}" stroke-width="6"/>`;
  for (let k = 0; k < 4; k++) { const wx = 60 + k * 480; s += `<rect x="${wx}" y="170" width="380" height="260" rx="30" fill="#0e1626" stroke="${INK}" stroke-width="6"/>`;
    for (let q = 0; q < 8; q++) { const fx = q % 2 ? wx + 380 : wx, fy = q < 4 ? 430 : 170, dx = (q % 2 ? -1 : 1) * (30 + rnd(q + k) * 100), dy = (q < 4 ? -1 : 1) * (30 + rnd(q + 3 + k) * 90); s += `<path d="M${fx} ${fy} l${dx} ${dy * .5} M${fx} ${fy} l${dx * .5} ${dy}" stroke="#eef6fb" stroke-width="5" opacity=".8"/>`; } }
  for (let k = 0; k < 8; k++) { const x = 30 + k * 250, hx = x + 110; const awake = o.awake;
    s += `<rect x="${hx - 70}" y="${640}" width="140" height="${60}" rx="16" fill="#3a3e58" stroke="${INK}" stroke-width="4"/>`;
    s += `<path d="M${hx - 60} 700 Q${hx} 650 ${hx + 60} 700 V900 H${hx - 60}Z" fill="${['#4a5a6a', '#5a4a5a', '#3a5a4a', '#6a5a3a'][k % 4]}" stroke="${INK}" stroke-width="5"/>`;
    s += `<circle cx="${hx}" cy="600" r="54" fill="#b9c4c8" stroke="${INK}" stroke-width="5"/><ellipse cx="${hx}" cy="556" rx="50" ry="16" fill="#fafdff" stroke="${INK}" stroke-width="3"/>`;
    if (awake) s += `<circle cx="${hx - 18}" cy="596" r="9" fill="#ff2a1a"/><circle cx="${hx + 18}" cy="596" r="9" fill="#ff2a1a"/><ellipse cx="${hx}" cy="630" rx="14" ry="10" fill="#1a1a1a"/>`;
    else s += `<path d="M${hx - 28} 596 h18 M${hx + 10} 596 h18 M${hx - 10} 628 h20" stroke="${INK}" stroke-width="5"/><path d="M${hx - 20} 612 l4 16 l4 -16" fill="#dff1fb" stroke="${INK}" stroke-width="2"/>`;
    s += `<rect x="${x}" y="660" width="240" height="250" rx="24" fill="#2a3a6a" stroke="${INK}" stroke-width="7"/><rect x="${x + 16}" y="676" width="208" height="40" rx="12" fill="#e4dac4" stroke="${INK}" stroke-width="4"/>`; }
  s += `<rect y="910" width="1920" height="170" fill="#3a3640"/><path d="M0 910 H1920" stroke="${INK}" stroke-width="8"/>`;
  return s; }
ENV.tcar = L => tcarView(L);
ENV.tcarw = L => tcarView(L, { awake: 1 });

// ----- under the car -----
ENV.tunder = L => { let s = `<rect width="1920" height="1080" fill="#1c2230"/><rect width="1920" height="300" fill="#3a404c" stroke="${INK}" stroke-width="6"/>`;
  s += Array.from({ length: 14 }, (_, k) => `<path d="M${k * 140} 300 V280" stroke="#1a1c22" stroke-width="8"/>`).join('');
  [[420, 560], [1180, 560]].forEach(([x, y]) => { s += `<circle cx="${x}" cy="${y}" r="190" fill="#4a5260" stroke="${INK}" stroke-width="10"/><circle cx="${x}" cy="${y}" r="120" fill="#6a7280" stroke="${INK}" stroke-width="6"/><circle cx="${x}" cy="${y}" r="30" fill="#1a1c22" stroke="${INK}" stroke-width="6"/>`; });
  s += R(560, 330, 480, 70, '#3a3e48', 6) + `<rect x="700" y="400" width="200" height="120" rx="40" fill="#4a5058" stroke="${INK}" stroke-width="6"/>` + T(800, 470, 22, 'BRAKE', '#c8ccd0', 900);
  s += `<path d="M1500 300 V520" stroke="${INK}" stroke-width="26"/><path d="M1500 300 V520" stroke="#6a6e76" stroke-width="16"/><rect x="1440" y="500" width="120" height="34" rx="10" fill="#d8302a" stroke="${INK}" stroke-width="6"/>` + T(1500, 590, 26, 'FUEL', '#d8302a', 900);
  s += `<path d="M0 860 Q400 800 960 830 Q1500 850 1920 800 V1080 H0Z" fill="#3a4e72" stroke="${INK}" stroke-width="7"/><path d="M0 760 H1920" stroke="#5a5e66" stroke-width="14"/>`;
  return s; };

// ----- tunnel portal -----
ENV.tportal = L => { const n = tN(L); let s = sSky(L);
  s += `<path d="M0 760 L300 300 L700 200 L1300 220 L1700 360 L1920 600 V1080 H0Z" fill="${n ? '#3a3e48' : '#7a7e86'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M0 520 Q400 200 900 190 Q1400 200 1920 420 V560 Q1400 330 900 320 Q400 330 0 640Z" fill="${n ? '#6a7a96' : '#f4f8fb'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M640 900 V560 Q640 380 960 380 Q1280 380 1280 560 V900Z" fill="#6a6e76" stroke="${INK}" stroke-width="8"/><path d="M690 900 V570 Q690 430 960 430 Q1230 430 1230 570 V900Z" fill="#020305" stroke="${INK}" stroke-width="6"/>`;
  s += T(960, 370, 34, 'KESSEL TUNNEL · 1,200 m', '#1a1a1a', 900);
  s += `<path d="M-20 1080 V900 Q960 860 1940 900 V1080Z" fill="${n ? '#3a4e72' : '#e4edf4'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M760 900 L300 1080 M1160 900 L1620 1080" stroke="#4a4e56" stroke-width="12"/>` + Array.from({ length: 6 }, (_, k) => { const y = 910 + k * 30, sp = 200 + k * 80; return `<path d="M${960 - sp} ${y} H${960 + sp}" stroke="#5a4a3a" stroke-width="${6 + k * 2}"/>`; }).join('');
  return s; };

// ----- valley station -----
ENV.tstn = L => { let s = sSky('snight') + `<circle cx="1650" cy="150" r="60" fill="#eef2f8" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect y="640" width="1920" height="440" fill="#2a3448"/>` + `<path d="M0 120 H1920 V170 H0Z" fill="#3a3e48" stroke="${INK}" stroke-width="6"/>` + [200, 760, 1320, 1880].map(x => `<path d="M${x} 170 V900" stroke="${INK}" stroke-width="22"/><path d="M${x} 170 V900" stroke="#5a5e66" stroke-width="12"/>`).join('');
  s += `<rect x="1150" y="230" width="640" height="210" rx="10" fill="#0e1424" stroke="${INK}" stroke-width="8"/><path d="M1300 170 V230 M1640 170 V230" stroke="${INK}" stroke-width="8"/>`;
  s += `<text x="1180" y="300" font-size="40" font-weight="900" fill="#ffc82a" font-family="DejaVu Sans Mono, monospace">04:13 714</text><text x="1180" y="355" font-size="40" font-weight="900" fill="#ffc82a" font-family="DejaVu Sans Mono, monospace">SILVERPEAK</text><text x="1180" y="410" font-size="40" font-weight="900" fill="#7aff7a" font-family="DejaVu Sans Mono, monospace">ON TIME</text>`;
  s += `<g transform="translate(-40 900) scale(.95)"><rect x="0" y="-380" width="800" height="380" rx="22" fill="#2c3646" stroke="${INK}" stroke-width="7"/><rect x="0" y="-90" width="800" height="22" fill="#a8302a" stroke="${INK}" stroke-width="4"/><path d="M-6 -376 Q400 -440 806 -376 L806 -362 Q400 -420 -6 -362Z" fill="#7c8ea8" stroke="${INK}" stroke-width="5"/>` + [60, 280, 500].map(x => `<rect x="${x}" y="-320" width="170" height="150" rx="16" fill="#142032" stroke="${INK}" stroke-width="5"/>`).join('') + `<text x="600" y="-120" font-size="34" font-weight="900" fill="#e8c34a" font-family="DejaVu Sans">DINING</text></g>`;
  s += `<rect y="900" width="1920" height="180" fill="#5a5e66" stroke="${INK}" stroke-width="7"/><path d="M0 912 H1920" stroke="#e8c34a" stroke-width="10" stroke-dasharray="40 20"/>` + '';
  s += `<rect x="300" y="460" width="160" height="80" rx="10" fill="#1a3a6a" stroke="${INK}" stroke-width="6"/>` + T(380, 520, 50, '1', '#f4efe6', 900);
  return s; };

// ----- cards -----
function tmapCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 120, 54, c.title || 'TRAIN 714 · STOPPED IN THE KESSEL CUTTING', '#222', 900, 'middle', 'letter-spacing="3"');
  const names = ['LOCO', '2', '3', '4', '5', '6', 'BAGGAGE', 'DINING'], q = ease(clamp(p * 1.6, 0, 1));
  const t0 = c.t0 || [-14, -14, -14, -14, -14, -14, -14, -12], t1 = c.t1 || t0;
  names.forEach((nm, k) => { const x = 110 + k * 216, y = 420, w = 196, h = 150; const tmp = t0[k] + (t1[k] - t0[k]) * q, warm = tmp >= -10 && k > 0;
    s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="16" fill="${k === 0 ? '#5a5e66' : warm ? '#e0563a' : (k === 7 ? '#d8a24a' : '#6a8ab0')}" stroke="${INK}" stroke-width="6"/>` + T(x + w / 2, y + h / 2 + 16, nm.length > 3 ? 32 : 52, nm, '#f4efe6', 900);
    if (k > 0) s += T(x + w / 2, y + h + 70, 40, (k === 0 ? '' : Math.round(tmp) + '°'), warm ? '#c33a2f' : '#2a5a9a', 900);
    if (k > 0 && k < 6) s += T(x + w / 2, y - 26, 28, '40 FROZEN', '#555', 800);
    if (k === 6 && c.gen) s += `<circle cx="${x + w / 2}" cy="${y - 40}" r="${18 + 6 * Math.sin(t * 8)}" fill="#ff8a1a" stroke="${INK}" stroke-width="4"/>` + T(x + w / 2, y - 76, 26, 'GENERATOR', '#c33a2f', 900);
    if (k === 7 && c.you) s += T(x + w / 2, y - 26, 30, 'YOU · 3', '#222', 900); });
  s += `<path d="M60 ${560} Q110 380 300 400 L300 600 L60 600Z" fill="#eef4f8" stroke="${INK}" stroke-width="5"/>` + T(170, 660, 28, 'AVALANCHE', '#555', 900);
  if (c.cut) { const d = 60 * ease(clamp((p - .3) * 2, 0, 1)); s += `<rect x="${1622 - 8}" y="400" width="${16 + d}" height="190" fill="${CREAM}"/><path d="M${1622 + d / 2} 640 l-40 40 M${1622 + d / 2} 640 l40 40" stroke="#c33a2f" stroke-width="8"/>`; }
  s += `<path d="M110 600 H1830" stroke="${INK}" stroke-width="6"/>` + T(110, 760, 34, '◄ UPHILL · THE RESORT', '#666', 800, 'start') + T(1830, 760, 34, 'DOWNHILL · THE VALLEY ►', '#666', 800, 'end');
  if (c.note) s += T(960, 960, 48, c.note, '#c33a2f', 900, 'middle', `opacity="${clamp((p - .35) * 3, 0, 1)}"`);
  return s; }
function gradeCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 110, 54, c.title || 'THE LINE DOWN · 6 km · 4 %', '#222', 900, 'middle', 'letter-spacing="3"');
  const X = k => 200 + k * 260, Y = k => 300 + k * 90; // k in km 0..6
  s += `<path d="M${X(0)} ${Y(0)} L${X(6)} ${Y(6)} L${X(6)} 960 L${X(0)} 960Z" fill="#cfd8de" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M${X(2)} ${Y(2)} L${X(3.2)} ${Y(3.2)}" stroke="#14161a" stroke-width="40"/>` + T(X(2.6), Y(2.6) + 90, 36, 'KESSEL TUNNEL · 1.2 km', c.tun ? '#c33a2f' : '#222', 900) + (c.tun ? T(X(2.6), Y(2.6) + 140, 34, '−2 °C · AWAKE', '#c33a2f', 900) : '');
  s += `<rect x="${X(0) - 50}" y="${Y(0) - 70}" width="110" height="60" rx="10" fill="#d8a24a" stroke="${INK}" stroke-width="5"/>` + T(X(0), Y(0) - 90, 30, 'TRAIN 714', '#222', 900);
  s += `<rect x="${X(6) - 70}" y="${Y(6) - 110}" width="140" height="100" fill="#8a6a48" stroke="${INK}" stroke-width="5"/>` + T(X(6), Y(6) - 130, 30, 'VALLEY STATION', '#222', 900);
  [1, 2, 3, 4, 5].forEach(k => s += `<circle cx="${X(k)}" cy="${Y(k)}" r="8" fill="#222"/>` + T(X(k) + 10, Y(k) - 20, 26, k + ' km', '#555', 800, 'start'));
  if (c.prog != null) { const q = c.prog0 != null ? c.prog0 + (c.prog - c.prog0) * ease(clamp(p * 1.4, 0, 1)) : c.prog * ease(clamp(p * 1.4, 0, 1)); const k = q * 6;
    s += `<circle cx="${X(k)}" cy="${Y(k) - 26}" r="22" fill="#c33a2f" stroke="${INK}" stroke-width="5"/>`; if (c.speed) s += T(X(k) + 40, Y(k) - 60, 40, c.speed, '#c33a2f', 900, 'start'); }
  if (c.note) s += T(960, 1030, 44, c.note, '#222', 800, 'middle', `opacity="${clamp((p - .3) * 3, 0, 1)}"`);
  return s; }
function boardCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0a0d14"/>` + R(160, 140, 1600, 800, '#10182a', 12, 'rx="16"');
  s += T(260, 230, 40, 'VALLEY STATION · DEPARTURES / ARRIVALS', '#8a9ab8', 800, 'start', 'font-family="DejaVu Sans Mono, monospace"');
  (c.lines || []).forEach((ln, i) => { const o = clamp((p * 1.4 - i * .2) * 4, 0, 1), arr = Array.isArray(ln), txt = arr ? ln[0] : ln, col = arr ? ln[1] : '#ffc82a';
    const blink = arr && ln[2] && Math.floor(t * 2) % 2 === 0 ? .35 : 1;
    s += T(260, 360 + i * 130, 76, txt, col, 900, 'start', `font-family="DejaVu Sans Mono, monospace" opacity="${o * blink}"`); });
  if (c.small) s += T(960, 900, 30, c.small, '#5a6a88', 800, 'middle', `font-family="DejaVu Sans Mono, monospace" opacity="${clamp((p - .5) * 3, 0, 1)}"`);
  return s; }
const _cardS5 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'tmap') return tmapCard(c, p, t);
  if (c.t === 'grade') return gradeCard(c, p, t);
  if (c.t === 'board') return boardCard(c, p, t);
  return _cardS5(c, p, t, dur); };
const _iconS5 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'eye') return g(`<path d="M-80 0 Q0 -70 80 0 Q0 70 -80 0Z" fill="#f4efe6" stroke="${INK}" stroke-width="7"/><circle r="26" fill="#2a4a7a" stroke="${INK}" stroke-width="5"/><circle r="10" fill="${INK}"/>`);
  if (k === 'train') return g(`<rect x="-90" y="-60" width="180" height="100" rx="18" fill="#5a6878" stroke="${INK}" stroke-width="7"/><rect x="-70" y="-44" width="50" height="40" rx="6" fill="#f0a040" stroke="${INK}" stroke-width="4"/><rect x="20" y="-44" width="50" height="40" rx="6" fill="#142032" stroke="${INK}" stroke-width="4"/><circle cx="-50" cy="48" r="16" fill="#2a2a2a" stroke="${INK}" stroke-width="5"/><circle cx="50" cy="48" r="16" fill="#2a2a2a" stroke="${INK}" stroke-width="5"/>`);
  return _iconS5(k, x, y, s); };

// ----- fx -----
const _fxS5 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS5(shot, lt, p, t, front); const f = shot.fx || [], E = shot.env; const has = k => f.includes(k);
  if (!front && has('heat') && E.startsWith('tdin')) { const a = .35 + .15 * Math.sin(t * 3); s += `<rect x="0" y="840" width="1640" height="60" fill="#ff8a2a" opacity="${a}"/>`;
    for (let k = 0; k < 9; k++) { const x = 90 + k * 180, ph = (t * .7 + k * .13) % 1; s += `<path d="M${x} ${840 - ph * 260} q20 -30 0 -60 q-20 -30 0 -60" stroke="#ffb46a" stroke-width="6" fill="none" opacity="${.5 * (1 - ph)}"/>`; }
    s += `<rect x="1700" y="260" width="140" height="260" rx="10" fill="#ff8a2a" opacity="${.25 + .1 * Math.sin(t * 5)}"/>`; }
  if (!front && has('heat') && E === 'tbag') { s += `<circle cx="1105" cy="845" r="40" fill="#ff7a1a" opacity="${.7 + .2 * Math.sin(t * 9)}"/><circle cx="1000" cy="800" r="420" fill="url(#glow)" opacity=".45"/>`;
    for (let k = 0; k < 6; k++) { const ph = (t * .8 + k / 6) % 1; s += `<path d="M${1000 - ph * 200} ${820 - k * 10} q-30 -10 -60 0" stroke="#ffb46a" stroke-width="7" fill="none" opacity="${.6 * (1 - ph)}"/>`; } }
  if (!front && has('gen') && E === 'tbag') { const j = Math.sin(t * 60) * 2; s += `<circle cx="1480" cy="640" r="12" fill="${Math.floor(t * 3) % 2 ? '#7aff7a' : '#2a5a2a'}" stroke="${INK}" stroke-width="3"/><path d="M${1350 + j} 560 l-30 -20 M${1790 - j} 560 l30 -20 M${1350 + j} 900 l-30 10" stroke="#f4efe6" stroke-width="5" opacity=".6"/>`; }
  if (front && has('doorface') && E.startsWith('tdin')) { const crack = shot.crack || 0, fr = shot.dfrost == null ? 0 : shot.dfrost + (shot.dfrost1 == null ? 0 : (shot.dfrost1 - shot.dfrost) * ease(clamp(p * 1.2, 0, 1)));
    s += `<g><clipPath id="dclip"><rect x="1700" y="260" width="140" height="260" rx="10"/></clipPath><g clip-path="url(#dclip)">`;
    s += `<rect x="1700" y="260" width="140" height="260" fill="#2a1408"/><g transform="translate(1770 ${600 + Math.sin(t * 4) * 4}) scale(1.0)">` + figure({ k: 'inf', x: 0, y: 0, s: 1, p: 'shamble', f: 0, v: 2, cond: 1 }, t, lt, shot.light) + `</g>`;
    s += snowHand(1820, 500, -110, .42, t, 1, { still: fr > .8 });
    if (fr > 0) s += `<rect x="1700" y="260" width="140" height="260" fill="#eaf4fa" opacity="${.85 * fr}"/>` + Array.from({ length: 10 }, (_, k) => `<path d="M${k % 2 ? 1840 : 1700} ${k < 5 ? 520 : 260} l${(k % 2 ? -1 : 1) * 70 * fr} ${(k < 5 ? -1 : 1) * 90 * fr}" stroke="#fff" stroke-width="5"/>`).join('');
    s += `</g></g>`;
    if (crack) s += `<path d="M1772 380 l-30 -40 M1772 380 l40 -30 M1772 380 l-20 60 l-30 30 M1772 380 l50 50 M1772 380 l10 -90" stroke="#f4f8fb" stroke-width="5" fill="none"/>`; }
  if (front && has('winyou')) { const [wx, wy, ww, wh] = TWIN, a = shot.wy || {}; s += `<clipPath id="wyc"><rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" rx="15"/></clipPath><g clip-path="url(#wyc)"><rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" fill="#f0a040"/><circle cx="${wx + ww / 2}" cy="${wy + wh * .4}" r="${ww * .7}" fill="#ffd88a" opacity=".6"/>` + figure({ k: 'you', x: wx + ww / 2, y: wy + wh * 1.3, s: .5, p: 'stand', f: a.f || 0, e: a.e || 'fear' }, t, lt, shot.light) + `</g><rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" rx="15" fill="none" stroke="${INK}" stroke-width="6"/>`; }
  if (front && has('slap')) { const wins = E === 'tdint' ? [[120, 180, 360, 290], [560, 180, 360, 290], [1000, 180, 360, 290]] : [];
    wins.forEach(([wx, wy, ww, wh], w) => { for (let k = 0; k < 3; k++) { const ph = (t * 1.6 + k * .37 + w * .21) % 1; if (ph > .55) continue; const hx = wx + 40 + rnd(Math.floor(t * 1.6 + k * .37 + w * .21) * 7 + k + w * 3) * (ww - 80), hy = wy + 60 + rnd(Math.floor(t * 1.6) + k * 5 + w) * (wh - 120);
      s += `<g transform="translate(${hx} ${hy}) scale(${.9 - ph * .4})" opacity="${1 - ph * 1.4}"><ellipse rx="44" ry="40" cy="30" fill="#c4ccc8" stroke="${INK}" stroke-width="4"/>` + [-30, -10, 10, 30].map(q => `<rect x="${q - 8}" y="-50" width="16" height="60" rx="8" fill="#c4ccc8" stroke="${INK}" stroke-width="4"/>`).join('') + `</g>`; } });
    for (let k = 0; k < 6; k++) { const x = ((t * 2600 + k * 420) % 2400) - 300; s += `<path d="M${x} ${210 + k * 45} h-240" stroke="#ffcc66" stroke-width="5" opacity=".35"/>`; } }
  if (!front && has('peyes') && E === 'tportal') for (let k = 0; k < (shot.ne || 3); k++) { const x = 820 + rnd(k + 3) * 280, y = 620 + rnd(k + 8) * 160, on = lt > (shot.e0 || 0) + k * .4; if (on) s += `<circle cx="${x}" cy="${y}" r="9" fill="#ff2a1a"/><circle cx="${x + 26}" cy="${y}" r="9" fill="#ff2a1a"/>`; }
  return s; };

// =====================================================================
// ===== S2E6: THE ICE CAVE (Grauhorn glacier) ==========================
// =====================================================================
const ICE = { deep: '#0c2a44', mid: '#1f5a86', lt: '#5fa8d6', hi: '#bfe8fa', wh: '#e8f8ff' };
// a frozen climber (infected, orange jacket, helmet) drawn with the engine figure, for use inside ENV
function iceBody(x, y, sc, k, o = {}) { const fl = o.f ? -1 : 1;
  let g = figure({ k: 'inf', x, y, s: sc, p: o.p || 'still', f: o.f || 0, v: k % 6, e: 'fear' }, 0, 0, 'snight');
  const jc = ['#d8692a', '#c8502a', '#d88a2a', '#b8482a', '#d87a3a', '#c8602a'][k % 6];
  g += `<g transform="translate(${x},${y}) scale(${sc * fl},${sc})"><path d="M-36 -150 L36 -150 L40 -92 L-40 -92Z" fill="${jc}" stroke="${INK}" stroke-width="5"/>`;
  g += `<path d="M-30 -96 h60 M-14 -150 l8 54 M14 -150 l-8 54" stroke="#2a2a2a" stroke-width="5"/>`;
  if (o.rack) for (let i = 0; i < 5; i++) g += `<rect x="${-38 + i * 9}" y="-92" width="6" height="26" fill="#c8ccd2" stroke="${INK}" stroke-width="2"/>`;
  g += `<path d="M-56 -222 Q-50 -282 0 -284 Q50 -282 56 -222Z" fill="${['#e8c22a', '#c8302a', '#e8e8e8', '#2a6ac8', '#e8c22a', '#c8302a'][k % 6]}" stroke="${INK}" stroke-width="5"/></g>`;
  return g; }
// ice veil over a body (depth 0..1: 1 = deep, hard to see)
function iceVeil(x0, y0, w, h, d, seed) { let s = `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" rx="40" fill="${ICE.lt}" opacity="${.25 + .5 * d}"/>`;
  for (let i = 0; i < 6; i++) { const x = x0 + rnd(seed + i) * w, y = y0 + rnd(seed + i + 7) * h; s += `<path d="M${x} ${y} l${30 + rnd(i + seed) * 60} ${-60 - rnd(i) * 60}" stroke="${ICE.wh}" stroke-width="5" opacity=".5"/>`; }
  for (let i = 0; i < 8; i++) s += `<circle cx="${x0 + rnd(seed + i * 3) * w}" cy="${y0 + rnd(seed + i * 5) * h}" r="${3 + rnd(i) * 5}" fill="none" stroke="${ICE.wh}" stroke-width="2" opacity=".6"/>`;
  return s; }
function iceTex(x0, y0, x1, y1, seed, n = 30) { let s = '';
  for (let i = 0; i < n; i++) { const x = x0 + rnd(seed + i) * (x1 - x0), y = y0 + rnd(seed + i + 3) * (y1 - y0), l = 40 + rnd(seed + i + 9) * 140;
    s += `<path d="M${x} ${y} q${l * .3} ${-l * .2} ${l * .2} ${-l}" stroke="${rnd(i + seed) > .5 ? ICE.hi : ICE.mid}" stroke-width="${3 + rnd(i) * 5}" fill="none" opacity=".55" stroke-linecap="round"/>`; } return s; }
function icicles(x0, x1, y, seed, n = 22, col = ICE.hi) { let s = '';
  for (let k = 0; k < n; k++) { const x = x0 + (k + rnd(seed + k) * .6) * (x1 - x0) / n, h = 30 + rnd(seed + k + 4) * 110, w = 10 + rnd(k) * 16;
    s += `<path d="M${x - w} ${y + Math.sin(k) * 10} L${x} ${y + h} L${x + w} ${y + Math.sin(k) * 10}Z" fill="${col}" stroke="${INK}" stroke-width="3"/>`; } return s; }

// ----- the glacier from outside: blue ice front, dark cave mouth -----
function icxView(L, o = {}) { const n = sN(L); let s = sSky(L);
  s += `<path d="M0 520 Q300 380 700 400 Q1100 300 1500 360 Q1760 380 1920 330 V1080 H0Z" fill="${n ? '#3a5a80' : '#cfe6f4'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M0 620 Q400 520 900 540 Q1400 500 1920 470 V1080 H0Z" fill="${n ? '#2a4a72' : '#9fd0ec'}" stroke="${INK}" stroke-width="7"/>`;
  for (let k = 0; k < 14; k++) { const x = 60 + k * 140 + rnd(k) * 40; s += `<path d="M${x} ${560 - Math.sin(k) * 30} l${20 - rnd(k + 2) * 40} 200" stroke="${n ? '#1a3050' : '#5fa8d6'}" stroke-width="8" opacity=".7"/>`; }
  // cave mouth
  if (!o.blocked) { s += `<path d="M720 960 Q720 640 960 610 Q1200 640 1200 960Z" fill="#06101c" stroke="${INK}" stroke-width="9"/><path d="M770 960 Q780 700 960 676 Q1140 700 1150 960Z" fill="#0a1a2c"/>` + icicles(740, 1180, 640, 5, 12); }
  else { s += `<path d="M700 960 Q720 640 960 610 Q1200 640 1220 960Z" fill="#06101c" stroke="${INK}" stroke-width="9"/>`;
    for (let k = 0; k < 16; k++) { const x = 620 + rnd(k + 5) * 680, y = 640 + rnd(k + 9) * 340, r = 50 + rnd(k) * 80; s += `<path d="M${x - r} ${y} l${r * .6} ${-r * .8} l${r} ${r * .2} l${r * .4} ${r * .7} l${-r} ${r * .4}Z" fill="${rnd(k) > .5 ? '#9fd0ec' : '#cfe6f4'}" stroke="${INK}" stroke-width="5"/>`; } }
  s += `<path d="M0 960 Q500 900 960 940 Q1500 900 1920 960 V1080 H0Z" fill="${n ? '#3e5276' : '#eef5fa'}" stroke="${INK}" stroke-width="7"/>` + snowTex(0, 970, 1920, 1070, 13, 18, n ? '#2a3a5a' : '#c4d2de');
  // the serac above the entrance
  if (!o.blocked) s += `<path d="M820 400 L900 250 L1040 230 L1100 330 L1060 420Z" fill="${n ? '#4a7aa8' : '#b4dcf2'}" stroke="${INK}" stroke-width="7"/>`;
  return s; }
ENV.icx = L => icxView(L);
ENV.icxb = L => icxView(L, { blocked: 1 });

// ----- the main chamber: blue walls, five climbers in the back wall + one empty hollow -----
const IBOD = [[250, 800, .82, 1, .75], [520, 790, .86, 2, .55], [1110, 800, .9, 0, .2], [1390, 790, .84, 3, .6], [1650, 800, .8, 4, .8]]; // x,y,sc,var,depth ; index 2 = JONAS (nearest)
function icaveView(L, o = {}) { const red = L === 'sred'; let s = `<rect width="1920" height="1080" fill="${ICE.mid}"/>`;
  s += `<rect x="0" y="180" width="1920" height="720" fill="${ICE.lt}" opacity=".35"/>` + iceTex(0, 180, 1920, 900, 3, 50);
  // bodies in the back wall
  IBOD.forEach(([x, y, sc, v, d], i) => { s += iceBody(x, y, sc, v, { p: i === 2 ? 'push' : 'still', f: i > 2 ? 1 : 0, rack: i === 2 }); s += iceVeil(x - 120, y - 300 * sc, 240, 300 * sc + 20, o.thin && i === 2 ? .02 : d, 10 + i * 9); });
  // the empty sixth hollow (person-shaped)
  const ex = 790, ey = 800; s += `<path d="M${ex - 40} ${ey} L${ex - 34} ${ey - 120} L${ex - 50} ${ey - 140} L${ex - 40} ${ey - 200} Q${ex - 50} ${ey - 270} ${ex} ${ey - 275} Q${ex + 50} ${ey - 270} ${ex + 40} ${ey - 200} L${ex + 50} ${ey - 140} L${ex + 34} ${ey - 120} L${ex + 40} ${ey}Z" fill="#0a2236" opacity=".75" stroke="${ICE.hi}" stroke-width="5"/>`;
  // ceiling + icicles
  s += `<path d="M0 0 H1920 V170 Q1500 250 960 220 Q420 250 0 170Z" fill="${ICE.deep}" stroke="${INK}" stroke-width="8"/>` + icicles(0, 1920, 200, 7, 26);
  // side walls
  s += `<path d="M0 160 Q170 500 120 1080 H0Z" fill="${ICE.deep}" stroke="${INK}" stroke-width="8"/><path d="M1920 160 Q1760 500 1800 1080 H1920Z" fill="${ICE.deep}" stroke="${INK}" stroke-width="8"/>`;
  // floor
  s += `<path d="M0 900 Q960 860 1920 900 V1080 H0Z" fill="#9cc8e2" stroke="${INK}" stroke-width="7"/>` + snowTex(40, 920, 1880, 1070, 21, 20, '#7aaccc');
  // gear: blue barrel, rope coil, foam mats, stove
  s += `<rect x="1740" y="880" width="110" height="140" rx="16" fill="#2a5ab0" stroke="${INK}" stroke-width="6"/><path d="M1740 920 h110 M1740 980 h110" stroke="#1a3a80" stroke-width="6"/>`;
  s += `<ellipse cx="160" cy="1000" rx="80" ry="34" fill="none" stroke="#c8302a" stroke-width="12"/><ellipse cx="160" cy="1000" rx="56" ry="22" fill="none" stroke="#a8282a" stroke-width="10"/>`;
  s += `<rect x="560" y="1015" width="760" height="22" rx="8" fill="#3a8a4a" stroke="${INK}" stroke-width="4"/>`;
  s += `<rect x="1480" y="985" width="60" height="30" rx="6" fill="#4a4e56" stroke="${INK}" stroke-width="4"/><rect x="1496" y="955" width="28" height="34" rx="6" fill="#e8742a" stroke="${INK}" stroke-width="4"/>`;
  if (o.hole) s += `<ellipse cx="1100" cy="725" rx="62" ry="40" fill="#0a2236" opacity=".35" stroke="${ICE.wh}" stroke-width="5"/>`;
  if (red) s += `<rect width="1920" height="1080" fill="#ff3a20" opacity=".06"/>`;
  return s; }
ENV.icave = L => icaveView(L);
ENV.icaveh = L => icaveView(L, { hole: 1 });
ENV.icavet = L => icaveView(L, { hole: 1, thin: 1 });

// ----- close-up of the nearest climber (JONAS): face + hand pressed to the inside of the ice -----
function iwallView(L, o = {}) { let s = `<rect width="1920" height="1080" fill="${ICE.mid}"/>` + iceTex(0, 0, 1920, 1080, 33, 40);
  s += `<g transform="translate(960 1260) scale(2.6)">${iceBody(0, 0, 1, 0, { rack: 1 })}</g>`;
  // the hand, palm flat against the ice (front view)
  const hx = 1360, hy = 620, sk = '#b9c6c0'; s += `<g transform="translate(${hx} ${hy}) scale(1.6)"><path d="M-70 120 L-40 30 L40 30 L60 120Z" fill="#c8502a" stroke="${INK}" stroke-width="5"/><ellipse cx="0" cy="0" rx="52" ry="58" fill="${sk}" stroke="${INK}" stroke-width="6"/>`;
  [[-46, -40, -20], [-20, -70, -6], [6, -76, 4], [30, -64, 14]].forEach(([x, y, a]) => s += `<rect x="${x - 10}" y="${y - 30}" width="22" height="64" rx="11" fill="${sk}" stroke="${INK}" stroke-width="5" transform="rotate(${a} ${x} ${y})"/>`);
  s += `<rect x="40" y="-10" width="20" height="56" rx="10" fill="${sk}" stroke="${INK}" stroke-width="5" transform="rotate(50 50 10)"/></g>`;
  const th = o.thin ? .08 : .45; s += `<rect width="1920" height="1080" fill="${ICE.lt}" opacity="${th}"/>`;
  for (let i = 0; i < 12; i++) { const x = rnd(i + 40) * 1920, y = rnd(i + 50) * 1080; s += `<path d="M${x} ${y} l${60 + rnd(i) * 120} ${-120 - rnd(i + 1) * 100}" stroke="${ICE.wh}" stroke-width="8" opacity=".45"/>`; }
  if (o.thin) { s += `<path d="M1360 620 l-120 -80 l-60 -120 M1360 620 l140 -60 l90 -110 M1360 620 l40 150 l-30 120 M1360 620 l-160 60" stroke="${ICE.wh}" stroke-width="7" fill="none"/>`;
    s += `<rect width="1920" height="1080" fill="#ffffff" opacity=".04"/>`; }
  return s; }
ENV.iwall = L => iwallView(L);
ENV.iwallt = L => iwallView(L, { thin: 1 });

// ----- the meltwater tunnel to the back + crevasse light -----
ENV.iback = L => { let s = `<rect width="1920" height="1080" fill="${ICE.deep}"/>`;
  for (let k = 0; k < 7; k++) { const sc = Math.pow(.74, k); s += `<ellipse cx="${960 + Math.sin(k * 1.3) * 60 * sc}" cy="${560 - (1 - sc) * 160}" rx="${1150 * sc}" ry="${700 * sc}" fill="${[ICE.mid, '#2a6a96', ICE.mid, '#185080'][k % 4]}" stroke="${INK}" stroke-width="${Math.max(3, 10 * sc)}"/>`; }
  s += `<path d="M930 360 L960 120 L990 360 Q975 420 960 440 Q945 420 930 360Z" fill="${ICE.wh}" stroke="${INK}" stroke-width="5"/><ellipse cx="960" cy="400" rx="160" ry="120" fill="${ICE.hi}" opacity=".35"/>`;
  s += `<path d="M0 1080 Q960 840 1920 1080Z" fill="#9cc8e2" stroke="${INK}" stroke-width="7"/>` + icicles(200, 1720, 60, 41, 14);
  return s; };

// ----- inside the crevasse, looking up: two ice walls, a slit of sky, the rope -----
function icrevView(L, o = {}) { const n = sN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#0c1a2e' : '#d8eef8'}"/>`;
  if (n) for (let k = 0; k < 30; k++) s += `<circle cx="${820 + rnd(k) * 280}" cy="${rnd(k + 3) * 600}" r="${1.5 + rnd(k + 5) * 2.5}" fill="#fff" opacity=".8"/>`;
  s += `<path d="M0 0 H800 Q760 300 820 520 Q760 800 700 1080 H0Z" fill="${ICE.mid}" stroke="${INK}" stroke-width="9"/>` + iceTex(0, 0, 760, 1080, 51, 26);
  s += `<path d="M1920 0 H1120 Q1160 300 1100 560 Q1180 820 1240 1080 H1920Z" fill="#185080" stroke="${INK}" stroke-width="9"/>` + iceTex(1160, 0, 1920, 1080, 61, 26);
  s += `<path d="M700 1080 Q960 1010 1240 1080Z" fill="${ICE.deep}"/>`;
  if (o.rope) { s += `<path d="M960 0 Q990 300 950 600 Q930 820 960 1080" stroke="#c8302a" stroke-width="12" fill="none"/>`;
    [[900, 820], [1010, 560], [890, 330], [1000, 110]].forEach(([x, y]) => s += `<path d="M${x < 960 ? 800 : 1120} ${y} L${x} ${y}" stroke="#c8ccd2" stroke-width="10"/><circle cx="${x}" cy="${y}" r="12" fill="#e8c22a" stroke="${INK}" stroke-width="4"/>`); }
  return s; }
ENV.icrev = L => icrevView(L);
ENV.icrevr = L => icrevView(L, { rope: 1 });

// ----- the glacier surface at dawn, the crevasse slit, the summit far away -----
ENV.itop = L => { let s = sSky('sdusk');
  s += `<path d="M1300 640 L1520 300 L1600 360 L1700 260 L1920 600 Z" fill="#cfd8e8" stroke="${INK}" stroke-width="6"/><path d="M1700 260 V210" stroke="${INK}" stroke-width="6"/><circle cx="1700" cy="206" r="9" fill="#ff2a1a"/>`;
  s += `<path d="M0 700 Q900 600 1920 640 V1080 H0Z" fill="#e8f1f8" stroke="${INK}" stroke-width="7"/>` + snowTex(0, 720, 1920, 1060, 71, 26, '#c4d2de');
  s += `<path d="M300 860 Q700 820 1100 880 Q1300 900 1500 870" stroke="#0c1a2e" stroke-width="40" fill="none" stroke-linecap="round"/><path d="M300 860 Q700 820 1100 880 Q1300 900 1500 870" stroke="${INK}" stroke-width="6" fill="none" transform="translate(0 -22)"/>`;
  return s; };

// ----- cards: logbook page, ice thickness cross-section -----
function logCard(c, p) { let s = `<rect width="1920" height="1080" fill="#1a1612"/>`;
  s += `<g transform="rotate(${c.rot || -2} 960 540)"><rect x="380" y="70" width="1160" height="960" fill="${c.old ? '#e6dcc0' : '#efe6cc'}" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 0; k < 15; k++) s += `<path d="M420 ${200 + k * 58} H1500" stroke="#9ab0c8" stroke-width="3"/>`;
  s += `<path d="M500 70 V1030" stroke="#d88a8a" stroke-width="4"/>`;
  if (c.title) s += T(960, 160, 52, c.title, '#2a2a2a', 900, 'middle', 'font-family="DejaVu Serif, serif" letter-spacing="3"');
  (c.lines || []).forEach((ln, i) => { const o = clamp((p * 1.4 - i * (c.step || .16)) * 4, 0, 1), arr = Array.isArray(ln), txt = arr ? ln[0] : ln;
    s += T(530, 250 + i * (c.lh || 116), c.fs || 50, txt, arr ? (ln[1] || '#a82a22') : '#1e2a4a', 700, 'start', `font-family="DejaVu Serif, serif" font-style="italic" opacity="${o}"`); });
  if (c.sign) s += T(1440, 980, 64, c.sign, '#1e2a4a', 900, 'end', `font-family="DejaVu Serif, serif" font-style="italic" opacity="${clamp((p - .55) * 4, 0, 1)}"`);
  if (c.stain) s += `<ellipse cx="1300" cy="300" rx="120" ry="80" fill="#8ab0d0" opacity=".25"/>`;
  return s + `</g>`; }
function icecutCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 120, 56, c.title || 'THE ICE OVER HIS HAND', '#222', 900, 'middle', 'letter-spacing="3"');
  const q = ease(clamp(p * 1.6, 0, 1)), mm = c.mm0 == null ? c.mm : c.mm0 + (c.mm - c.mm0) * q;
  const wx = 760, hx = wx + 40 + mm * 6; // ice surface at wx, hand deeper by mm*6 px
  s += `<rect x="${wx}" y="220" width="900" height="700" fill="#9fd0ec" stroke="${INK}" stroke-width="7"/>` + iceTex(wx + 20, 240, wx + 880, 900, 7, 18);
  s += `<rect x="260" y="220" width="${wx - 260}" height="700" fill="${c.warm ? '#f6e0cc' : '#e8f1f8'}" stroke="${INK}" stroke-width="7"/>` + T(510, 290, 38, c.air || 'CAVE AIR', '#2a4a7a', 900);
  s += `<g transform="translate(${hx} 570)"><ellipse cx="60" cy="0" rx="60" ry="70" fill="#b9c6c0" stroke="${INK}" stroke-width="6"/>` + [-50, -18, 14, 44].map(y => `<rect x="-60" y="${y - 12}" width="80" height="24" rx="12" fill="#b9c6c0" stroke="${INK}" stroke-width="5"/>`).join('') + `<rect x="110" y="-34" width="300" height="68" fill="#c8502a" stroke="${INK}" stroke-width="5"/></g>`;
  s += `<path d="M${wx} 470 H${hx - 60}" stroke="#c33a2f" stroke-width="7"/><path d="M${wx} 450 v40 M${hx - 60} 450 v40" stroke="#c33a2f" stroke-width="7"/>`;
  s += T((wx + hx - 60) / 2, 430, 64, (mm >= 10 ? (mm / 10).toFixed(1) + ' cm' : Math.round(mm) + ' mm'), '#c33a2f', 900);
  if (c.temp) s += T(1210, 880, 40, c.temp, '#2a4a7a', 900);
  if (c.note) s += T(960, 1010, 46, c.note, '#222', 800, 'middle', `opacity="${clamp((p - .3) * 3, 0, 1)}"`);
  return s; }
const _cardS6 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'log') return logCard(c, p);
  if (c.t === 'icecut') return icecutCard(c, p, t);
  return _cardS6(c, p, t, dur); };
const _iconS6 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'hand') return g(`<ellipse cx="0" cy="20" rx="44" ry="50" fill="#b9c6c0" stroke="${INK}" stroke-width="6"/>` + [-30, -10, 10, 30].map(x => `<rect x="${x - 9}" y="-60" width="18" height="60" rx="9" fill="#b9c6c0" stroke="${INK}" stroke-width="5"/>`).join('') + `<path d="M-90 -80 L90 100" stroke="#c33a2f" stroke-width="12" stroke-linecap="round"/>`);
  if (k === 'drop') return g(`<path d="M0 -70 Q50 0 40 30 Q30 66 0 66 Q-30 66 -40 30 Q-50 0 0 -70Z" fill="#6ab0e0" stroke="${INK}" stroke-width="6"/>`);
  if (k === 'mat') return g(`<rect x="-90" y="-30" width="180" height="60" rx="12" fill="#3a8a4a" stroke="${INK}" stroke-width="6"/><circle cx="-30" cy="-48" r="20" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><circle cx="30" cy="-48" r="20" fill="#f4efe6" stroke="${INK}" stroke-width="5"/>`);
  return _iconS6(k, x, y, s); };

// ----- fx: headlamp beam, stove flame, drips, finger twitch, Jonas breaking out -----
function headPos(a, lt) { const fl = a.f ? -1 : 1, x = a.x + (a.mv || 0) * lt; const crouch = ['crouch', 'crouchwalk', 'sit'].includes(a.p); return [x + 30 * a.s * fl, a.y - (crouch ? 175 : 228) * a.s, fl]; }
const _fxS6 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS6(shot, lt, p, t, front); const f = shot.fx || [], E = shot.env; const has = k => f.includes(k);
  if (!front && has('stove')) { const x = shot.sx || 1510, y = shot.sy || 952, fl = 1 + .15 * Math.sin(t * 17);
    s += `<circle cx="${x}" cy="${y - 20}" r="260" fill="url(#glow)" opacity=".5"/><path d="M${x - 16} ${y} Q${x} ${y - 60 * fl} ${x + 16} ${y}Z" fill="#4aa8ff" stroke="#1a4aa8" stroke-width="3"/><path d="M${x - 7} ${y} Q${x} ${y - 30 * fl} ${x + 7} ${y}Z" fill="#dff1ff"/>`;
    for (let k = 0; k < 5; k++) { const ph = (t * .5 + k / 5) % 1; s += `<circle cx="${x + Math.sin(t + k) * 20}" cy="${y - 80 - ph * 300}" r="${20 + ph * 40}" fill="#f4f6f8" opacity="${.3 * (1 - ph)}"/>`; } }
  if (front && has('drips')) for (let k = 0; k < (shot.nd || 6); k++) { const x = 160 + rnd(k + 11) * 1600, y = 220 + ((t * 260 + k * 170) % 700); s += `<path d="M${x} ${y} q8 18 0 26 q-8 -8 0 -26Z" fill="#8ac4ee" stroke="${INK}" stroke-width="2"/>`; }
  if (!front && has('twitch') && E.startsWith('iwall')) { const on = lt > (shot.tw0 || 1.0); const a = on ? Math.max(0, Math.sin((lt - (shot.tw0 || 1)) * 6)) * 14 : 0;
    s += `<g transform="translate(1360 620) scale(1.6)"><rect x="-30" y="-100" width="22" height="64" rx="11" fill="#c4d0ca" stroke="${INK}" stroke-width="5" transform="rotate(${-6 - a} -20 -40)"/></g>`; }
  if (!front && has('breakout')) { const q = ease(clamp((lt - (shot.b0 || .6)) / 1.2, 0, 1)), x = shot.hx || 1110, y = shot.hy || 640;
    s += `<g opacity="${q > 0 ? 1 : 0}">` + snowHand(x + 40 + q * 120, y, 0, .9, t, 3, { q: .3 + .7 * q, frost: 1 }) + `</g>`;
    if (q > 0) for (let k = 0; k < 8; k++) { const ph = clamp(q * 1.3 - rnd(k) * .3, 0, 1); s += `<path d="M${x + 60 + ph * (100 + rnd(k) * 200)} ${y - 60 + rnd(k + 3) * 120 + ph * ph * 300} l18 -10 l10 16 l-16 12Z" fill="${ICE.hi}" stroke="${INK}" stroke-width="3" opacity="${1 - ph * .5}"/>`; }
    if (q > 0) s += `<path d="M${x} ${y} l-80 -90 M${x} ${y} l60 -120 M${x} ${y} l90 80 M${x} ${y} l-60 110" stroke="${INK}" stroke-width="6"/>`; }
  if (front && has('whiteout')) { s += `<rect x="-400" y="-400" width="2720" height="1880" fill="#eef4f8" opacity="${.42 + .08 * Math.sin(t * 3)}"/>`;
    for (let k = 0; k < 40; k++) { const x = ((t * 1400 + k * 173) % 2400) - 300, y = (k * 97 + t * 200) % 1100; s += `<path d="M${x} ${y} l-120 30" stroke="#ffffff" stroke-width="${3 + (k % 3) * 2}" opacity=".7"/>`; } }
  if (front && has('hlamp')) { const a = (shot.actors || []).find(a => a.hl); let hx = shot.lx || 960, hy = shot.ly || 400, fl = 1;
    if (a) [hx, hy, fl] = headPos(a, lt);
    const tx = shot.bx != null ? shot.bx : hx + 700 * fl, ty = shot.by != null ? shot.by : hy + 60, id = 'hl' + Math.floor(t * 1000), r = shot.lr || 520;
    const hr = shot.hr || 300;
    s += `<defs><radialGradient id="${id}a"><stop offset=".35" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient><mask id="${id}m" maskUnits="userSpaceOnUse" x="-400" y="-400" width="2720" height="1880"><rect x="-400" y="-400" width="2720" height="1880" fill="#fff"/><circle cx="${tx}" cy="${ty}" r="${r}" fill="url(#${id}a)" style="mix-blend-mode:multiply"/><circle cx="${hx}" cy="${hy + 60}" r="${hr}" fill="url(#${id}a)" style="mix-blend-mode:multiply"/></mask></defs><rect x="-400" y="-400" width="2720" height="1880" fill="#000814" opacity="${shot.dk || .82}" mask="url(#${id}m)"/><circle cx="${tx}" cy="${ty}" r="${r * .5}" fill="#e8f8ff" opacity=".08"/>`;
    const dx = tx - hx, dy = ty - hy, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, w = r * .55;
    s += `<path d="M${hx} ${hy} L${tx + nx * w} ${ty + ny * w} L${tx - nx * w} ${ty - ny * w}Z" fill="#f4fbff" opacity=".13"/>`;
    if (a) s += `<rect x="${hx - 12 * a.s}" y="${hy - 14 * a.s}" width="${24 * a.s}" height="${20 * a.s}" rx="${5 * a.s}" fill="#3a3e46" stroke="${INK}" stroke-width="3"/><circle cx="${hx + 10 * a.s * fl}" cy="${hy - 4 * a.s}" r="${9 * a.s}" fill="#fffbe0" stroke="${INK}" stroke-width="3"/>`; }
  return s; };
Object.assign(LIGHT, { iblue: t => `<rect width="1920" height="1080" fill="#1a5aa0" opacity=".10"/>` });

// =====================================================================
// ===== S2E7: THE MOUNTAIN HUT (Hohe Alm, 2,050 m) ====================
// =====================================================================
const hN = L => L === 'snight' || L === 'sred';
const hW = L => L === 'hwarm';
const hc = (L, d, w, n) => hN(L) ? n : hW(L) ? w : d;
// ----- people: BRAN (71, shepherd), NINA (15, radio) -----
const _torsoS7 = torso, _hatS7 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'bran') return P(`M${n[0] - 34} ${n[1] + 4} L${n[0] + 34} ${n[1] + 4} L${h[0] + 38} ${h[1] + 22} L${h[0] - 38} ${h[1] + 22}Z`, '#8a6440', 5) + `<path d="M${n[0] - 18} ${n[1] + 4} V${h[1] + 20} M${n[0] + 18} ${n[1] + 4} V${h[1] + 20}" stroke="#3a5a3a" stroke-width="9"/><path d="M${n[0] - 30} ${n[1] + 6} Q${n[0]} ${n[1] + 26} ${n[0] + 30} ${n[1] + 6}" stroke="#5a4028" stroke-width="11" fill="none"/>`;
  if (kind === 'nina') return P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 36} ${h[1] + 22} L${h[0] - 36} ${h[1] + 22}Z`, '#e8c42a', 5) + `<path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 14} ${n[0] + 30} ${n[1] + 2}" stroke="#c8a010" stroke-width="12" fill="none"/><rect x="${n[0] - 12}" y="${n[1] + 22}" width="30" height="40" rx="5" fill="#3a3e46" stroke="${INK}" stroke-width="4"/><path d="M${n[0] + 10} ${n[1] + 22} l8 -34" stroke="${INK}" stroke-width="4"/><circle cx="${n[0] + 3}" cy="${n[1] + 36}" r="6" fill="#4fe07a"/>`;
  return _torsoS7(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'bran') return `<path d="M-64 -22 Q-30 -32 0 -32 Q30 -32 64 -22 L58 -10 Q0 -24 -58 -10Z" fill="#6e6e66" stroke="${INK}" stroke-width="5"/><path d="M-38 -26 Q-36 -78 0 -80 Q36 -78 38 -26Z" fill="#82827a" stroke="${INK}" stroke-width="5"/><path d="M-38 -34 H38" stroke="#3a3a36" stroke-width="9"/><path d="M26 -40 q22 -30 40 -34 q-14 24 -30 38Z" fill="#c8302a" stroke="${INK}" stroke-width="3"/><path d="M-50 -10 q-8 22 0 40 M50 -10 q8 22 0 40" stroke="#e8e8e4" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M-26 8 Q-12 -2 0 8 Q12 -2 26 8 Q14 20 0 13 Q-14 20 -26 8Z" fill="#ecece8" stroke="${INK}" stroke-width="4"/>`;
  if (kind === 'nina') return `<path d="M-54 -14 Q-56 -76 0 -78 Q56 -76 54 -14 Q40 -46 0 -50 Q-40 -46 -54 -14Z" fill="#d8508a" stroke="${INK}" stroke-width="5"/><path d="M-54 -14 Q0 -28 54 -14 L54 -2 Q0 -16 -54 -2Z" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-86" r="13" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><path d="M-50 0 q-14 34 -4 60 M50 0 q14 34 4 60" stroke="#5a3a24" stroke-width="13" fill="none" stroke-linecap="round"/>`;
  return _hatS7(kind, v, e); };

// ----- stone + hut drawing -----
function stoneWall(x, y, w, h, L) { let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${hc(L, '#6e665e', '#5a4e44', '#4a4858')}"/>`;
  for (let yy = y, r = 0; yy < y + h; yy += 72, r++) { let xx = x - rnd(r + 3) * 120;
    while (xx < x + w) { const bw = 120 + rnd(xx + yy) * 110, x0 = Math.max(xx, x), x1 = Math.min(xx + bw - 5, x + w), hh = Math.min(68, y + h - yy);
      if (x1 > x0) s += `<rect x="${x0}" y="${yy}" width="${x1 - x0}" height="${hh}" rx="9" fill="${hc(L, ['#7c746a', '#6a625a', '#867e72'][Math.floor(rnd(xx + 9) * 3)], ['#6a5a4c', '#5a4c40', '#74624e'][Math.floor(rnd(xx + 9) * 3)], ['#4e4c5c', '#444252', '#585666'][Math.floor(rnd(xx + 9) * 3)])}" stroke="${INK}" stroke-width="4"/>`;
      xx += bw; } }
  return s; }
let _hwid = 0;
function hutExt(x, y, sc, L, o = {}) { const n = hN(L) || L === 'sdusk' && o.dusk; const snow = n ? '#8ea0bc' : '#fafdff';
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<rect x="-330" y="-340" width="660" height="340" fill="${n ? '#3a3634' : '#8a8078'}" stroke="${INK}" stroke-width="8"/>`;
  for (let r = 1; r < 5; r++) s += `<path d="M-330 ${-68 * r} H330" stroke="${INK}" stroke-width="3" opacity=".45"/>`;
  for (let r = 0; r < 5; r++) for (let k = 0; k < 6; k++) s += `<path d="M${-300 + k * 110 + (r % 2) * 55} ${-68 * (r + 1)} v68" stroke="${INK}" stroke-width="3" opacity=".4"/>`;
  s += `<path d="M-390 -330 L0 -540 L390 -330Z" fill="${n ? '#2a2224' : '#6a4a3a'}" stroke="${INK}" stroke-width="8"/><path d="M-410 -322 L0 -560 L410 -322 L380 -300 Q330 -380 0 -420 Q-330 -380 -380 -300Z" fill="${snow}" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="150" y="-520" width="60" height="150" fill="${n ? '#3a3634' : '#8a8078'}" stroke="${INK}" stroke-width="6"/><rect x="140" y="-540" width="80" height="26" fill="${snow}" stroke="${INK}" stroke-width="5"/>`;
  if (o.smoke) for (let k = 0; k < 5; k++) { const ph = (k / 5 + (o.t || 0) * .12) % 1; s += `<circle cx="${180 + Math.sin(ph * 8 + k) * 30 + ph * 90}" cy="${-560 - ph * 260}" r="${24 + ph * 40}" fill="${n ? '#8a94a8' : '#d8dde4'}" opacity="${.65 * (1 - ph)}"/>`; }
  // window
  const wx = -250, wy = -250, ww = 170, wh = 140;
  if (o.lit) s += `<circle cx="${wx + ww / 2}" cy="${wy + wh / 2}" r="320" fill="#ffb048" opacity=".18"/>`;
  s += R(wx - 14, wy - 14, ww + 28, wh + 28, '#4a3222', 6) + `<rect x="${wx}" y="${wy}" width="${ww}" height="${wh}" fill="${o.lit ? '#f6b050' : (n ? '#26405c' : '#cfe0ec')}" stroke="${INK}" stroke-width="5"/>` + `<rect x="${wx + 6}" y="${wy + 6}" width="${ww - 12}" height="${wh - 12}" fill="#eaf4fa" opacity=".4"/>`;
  s += `<path d="M${wx + ww / 2} ${wy} V${wy + wh} M${wx} ${wy + wh / 2} H${wx + ww}" stroke="#4a3222" stroke-width="9"/>`;
  if (o.shut) s += `<rect x="${wx - 14}" y="${wy - 14}" width="${ww + 28}" height="${wh + 28}" fill="#5a3e28" stroke="${INK}" stroke-width="6"/>` + [0, 1, 2, 3].map(k => `<path d="M${wx - 14} ${wy + k * 40} h${ww + 28}" stroke="${INK}" stroke-width="3"/>`).join('');
  if (o.hand) s += snowHand(wx + ww * .6, wy + wh * .9 + 20, -90, .9, o.t || 0, 3, { still: 1 });
  s += `<path d="M${wx - 26} ${wy + wh + 14} h${ww + 52} l-8 -14 h${-ww - 36}Z" fill="${snow}" stroke="${INK}" stroke-width="4"/>`;
  // door
  s += R(110, -290, 150, 290, '#5a3e28', 7) + [0, 1, 2].map(k => `<path d="M${160 + k * 50} -290 V0" stroke="${INK}" stroke-width="3"/>`).join('') + C(236, -140, 9, '#2a2a2a', 3);
  if (o.sign) s += R(130, -400, 110, 52, '#7a5a3a', 5) + T(185, -378, 20, 'KNOCK', '#efe0b8', 900, 'middle') + T(185, -356, 20, 'TWICE', '#efe0b8', 900, 'middle');
  s += `<path d="M-340 -4 Q0 40 340 -4 L360 30 L-360 30Z" fill="${snow}" stroke="${INK}" stroke-width="6"/>`;
  return s + `</g>`; }
function hutHikers(L, seed = 7, n0 = 11) { let s = ''; for (let i = 0; i < n0; i++) { const x = 140 + (i % 6) * 120 + rnd(seed + i) * 40, y = 840 + Math.floor(i / 6) * 70 + rnd(seed + i + 4) * 20;
    s += crowdAt(x, y, .8 + Math.floor(i / 6) * .12, L, seed + i); } return s; }
ENV.hext = L => { const n = hN(L); let s = sSky(L) + pines(0, 1920, 760, .9, 20, 13, L) + snowGround(780, L);
  s += hutHikers(L) + hutExt(1330, 900, 1.15, L, { lit: n, smoke: 1, sign: 1 }) + pines(1650, 1920, 800, 1.3, 4, 41, L);
  return s; };
ENV.hextc = L => { const n = hN(L); let s = sSky(L) + pines(0, 1920, 760, .9, 20, 13, L) + snowGround(780, L);
  s += hutExt(960, 960, 1.9, L, { lit: n, smoke: 1, sign: 1, shut: 0 });
  return s; };
// ----- inside the hut -----
ENV.hin = L => { const n = hN(L); let s = stoneWall(0, 0, 1920, 900, L) + `<rect y="880" width="1920" height="200" fill="${hc(L, '#7a5a3c', '#5a4028', '#4a3826')}"/>`;
  for (let x = 0; x < 1920; x += 190) s += `<path d="M${x} 880 V1080" stroke="${INK}" stroke-width="4" opacity=".6"/>`;
  s += `<path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="0" y="0" width="1920" height="64" fill="${hc(L, '#5a3e28', '#4a3220', '#1e140c')}" stroke="${INK}" stroke-width="6"/>`;
  // door (left) with bar
  s += R(60, 300, 260, 580, hc(L, '#7a5434', '#5a3e28', '#5a4230'), 8) + [1, 2, 3].map(k => `<path d="M${60 + k * 65} 300 V880" stroke="${INK}" stroke-width="3"/>`).join('') + R(40, 560, 300, 40, hc(L, '#4a3020', '#3a2418', '#1a1008'), 6) + C(280, 700, 10, '#2a2a2a', 3);
  // window (center-left)
  s += fwin(620, 250, 300, 300, n ? 'snight' : 'sday', { seed: 4, lit: !n });
  // shelf with cheese wheels
  s += R(1000, 380, 300, 18, '#5a3e28', 6) + [0, 1, 2].map(k => `<ellipse cx="${1060 + k * 100}" cy="${358}" rx="46" ry="26" fill="#e8c862" stroke="${INK}" stroke-width="5"/><rect x="${1014 + k * 100}" y="${358}" width="92" height="22" fill="#d8b44a" stroke="${INK}" stroke-width="5"/>`).join('');
  s += R(1000, 500, 300, 18, '#5a3e28', 6) + `<rect x="1020" y="440" width="70" height="58" fill="#e8e0cc" stroke="${INK}" stroke-width="5"/><rect x="1110" y="450" width="70" height="48" fill="#e8e0cc" stroke="${INK}" stroke-width="5"/><circle cx="1230" cy="470" r="26" fill="#8a6a3a" stroke="${INK}" stroke-width="5"/>`;
  // table
  s += R(560, 760, 460, 28, '#8a6440', 7) + `<path d="M600 788 V880 M980 788 V880" stroke="${INK}" stroke-width="14"/>`;
  // stove + pipe
  s += `<path d="M1410 560 V80" stroke="${INK}" stroke-width="34"/><path d="M1410 560 V80" stroke="#4a4a4e" stroke-width="22"/>` + R(1320, 580, 180, 300, '#34363c', 8) + R(1350, 640, 120, 120, '#14110f', 6) + `<path d="M1350 700 h120" stroke="#5a5a5e" stroke-width="5"/>` + R(1300, 560, 220, 30, '#4a4a50', 6);
  // logs
  s += [0, 1, 2, 3, 4].map(k => `<ellipse cx="${1590 + (k % 3) * 70}" cy="${840 - Math.floor(k / 3) * 56}" rx="30" ry="30" fill="#9a6a3a" stroke="${INK}" stroke-width="5"/><circle cx="${1590 + (k % 3) * 70}" cy="${840 - Math.floor(k / 3) * 56}" r="12" fill="#c89a5a"/>`).join('');
  // bunk
  s += R(1640, 520, 280, 24, '#6a4a2e', 7) + R(1640, 360, 280, 24, '#6a4a2e', 7) + `<path d="M1660 360 V880 M1900 360 V880" stroke="${INK}" stroke-width="12"/><rect x="1670" y="470" width="220" height="50" rx="14" fill="${hc(L, '#8a3a2a', '#6a2a20', '#3a1a14')}" stroke="${INK}" stroke-width="5"/>`;
  s += R(1500, 240, 110, 50, '#7a5a3a', 4) + `<path d="M1520 270 h70" stroke="${INK}" stroke-width="3" opacity=".5"/>`;
  return s; };
ENV.hdoori = L => { let s = stoneWall(0, 0, 1920, 1080, L) + R(660, 60, 600, 1020, hc(L, '#7a5434', '#5a3e28', '#6a4a34'), 10);
  for (let k = 1; k < 5; k++) s += `<path d="M${660 + k * 120} 60 V1080" stroke="${INK}" stroke-width="4"/>`;
  s += R(600, 520, 720, 70, hc(L, '#4a3020', '#3a2418', '#1a1008'), 8) + R(570, 500, 70, 110, '#2a2a2e', 6) + R(1280, 500, 70, 110, '#2a2a2e', 6) + C(1170, 760, 18, '#2a2a2a', 5) + `<path d="M1170 760 v70" stroke="${INK}" stroke-width="8"/>`;
  return s; };
ENV.hdoor = L => { const n = hN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#10182c' : '#aab8c6'}"/>` + stoneWall(0, 0, 400, 1080, L) + stoneWall(1520, 0, 400, 1080, L);
  s += R(400, 40, 1120, 1040, '#5a3e28', 10); for (let k = 1; k < 6; k++) s += `<path d="M${400 + k * 187} 40 V1080" stroke="${INK}" stroke-width="4"/>`;
  s += R(660, 150, 600, 150, '#7a5a3a', 8) + T(960, 232, 74, 'KNOCK', '#efe0b8', 900) + T(960, 292, 60, 'TWICE', '#efe0b8', 900) + C(1330, 640, 22, '#2a2a2a', 5);
  for (let k = 0; k < 14; k++) s += `<path d="M${420 + rnd(k) * 1080} ${40 + rnd(k + 5) * 900} l${30 + rnd(k) * 60} ${-12 + rnd(k + 2) * 40}" stroke="#f6fbff" stroke-width="7" opacity=".85" stroke-linecap="round"/>`;
  s += `<path d="M360 1020 Q960 940 1560 1020 V1080 H360Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="7"/>`;
  return s; };
function hwinView(L, v) { const n = hN(L); const x = 640, y = 90, w = 1060, h = 760; const id = 'hwc' + (_hwid++);
  let s = stoneWall(0, 0, 1920, 1080, L) + R(x - 40, y - 40, w + 80, h + 80, '#3a2618', 8);
  s += `<clipPath id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#${id})"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#142850"/>`;
  s += `<circle cx="${x + 160}" cy="${y + 120}" r="46" fill="#dfe8f4" opacity=".55"/>` + pines(x, x + w, y + h - 60, 1.0, 7, 5, 'snight');
  for (let k = 0; k < 60; k++) s += `<path d="M${x + rnd(k) * w} ${y + rnd(k + 5) * h} l-${30 + rnd(k + 2) * 40} ${8 + rnd(k) * 10}" stroke="#fff" stroke-width="${2 + (k % 3)}" opacity=".6"/>`;
  s += `<path d="M${x} ${y + h - 100} Q${x + w / 2} ${y + h - 150} ${x + w} ${y + h - 90} V${y + h} H${x}Z" fill="#3a4e72" stroke="${INK}" stroke-width="5"/>`;
  let hr = 0;
  if (v === 1) { s += snowHand(x + 560, y + h + 40, -90, 2.7, 0, 3, { still: 1, frost: 1 }); hr = 250; }
  if (v === 2) { s += snowHand(x + 470, y + h + 30, -86, 2.5, 0, 3, { still: 1, frost: 1 }) + snowHand(x + 770, y + h + 70, -96, 2.1, 0, 5, { still: 1, frost: 1 }) + `<circle cx="${x + 900}" cy="${y + 260}" r="9" fill="#ff2a1a"/><circle cx="${x + 960}" cy="${y + 262}" r="9" fill="#ff2a1a"/>`; hr = 300; }
  if (v === 3) { [[160, 3.0, -84], [380, 2.4, -92], [600, 3.2, -88], [820, 2.6, -94], [960, 2.2, -86]].forEach(([dx, sc, a], i) => s += snowHand(x + dx, y + h + 80, a, sc, 0, i, { still: 1, frost: 1 })); hr = 460; }
  if (v === 4) { s += snowHand(x + 560, y + h + 40, -90, 2.7, 0, 3, { still: 1, frost: 1 }); hr = 250; s += `<path d="M${x + 420} ${y + 520} h300" stroke="#ff9a3a" stroke-width="0"/>`; }
  s += `</g>`;
  const cx = x + 560, cy = y + 460, r = v === 0 ? 70 : hr;
  s += `<defs><radialGradient id="${id}g" cx="${cx}" cy="${cy}" r="${r * 1.25}" gradientUnits="userSpaceOnUse"><stop offset=".55" stop-color="#eaf4fa" stop-opacity="0"/><stop offset="1" stop-color="#eaf4fa" stop-opacity=".62"/></radialGradient></defs><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="url(#${id}g)"/>`;
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#ff9a3a" opacity=".13"/>`;
  for (let k = 0; k < 24; k++) { const side = k % 4, t0 = rnd(k + 20), fx = side === 0 ? x : side === 1 ? x + w : x + t0 * w, fy = side === 2 ? y : side === 3 ? y + h : y + t0 * h; const dx = (side === 0 ? 1 : side === 1 ? -1 : (rnd(k) - .5) * 1.4) * (60 + rnd(k + 3) * 170), dy = (side === 2 ? 1 : side === 3 ? -1 : (rnd(k + 1) - .5) * 1.4) * (60 + rnd(k + 4) * 150);
    s += `<path d="M${fx} ${fy} l${dx * .6} ${dy * .6} l${dx * .2} ${dy * .4} M${fx} ${fy} l${dx} ${dy * .5}" stroke="#f6fbff" stroke-width="7" fill="none" opacity=".9" stroke-linecap="round"/>`; }
  s += `<path d="M${x + w / 2} ${y} V${y + h} M${x} ${y + h / 2} H${x + w}" stroke="#3a2618" stroke-width="20"/>`;
  s += `<path d="M${x - 70} ${y + h + 40} h${w + 140} l-20 -24 h${-w - 100}Z" fill="#6a4a30" stroke="${INK}" stroke-width="6"/>`;
  return s; }
ENV.hwin0 = L => hwinView(L, 0); ENV.hwin = L => hwinView(L, 1); ENV.hwin2 = L => hwinView(L, 2); ENV.hwin3 = L => hwinView(L, 3);
ENV.hcab = L => { let s = `<rect width="1920" height="1080" fill="#1c2430"/><path d="M0 0 H1920 V120 Q960 220 0 120Z" fill="#2a3442" stroke="${INK}" stroke-width="7"/>`;
  s += R(80, 220, 380, 520, '#0e1a2e', 10) + `<path d="M120 700 l120 -140 l90 80 l90 -190 l40 250Z" fill="#8ea0bc" opacity=".6"/>`;
  s += R(1000, 160, 680, 720, '#3a4658', 12) + R(1100, 230, 480, 240, L === 'hcabk' ? '#050810' : '#0e1a2e', 10) + R(1590, 520, 40, 160, '#1a1a1e', 6);
  if (L === 'hcabk' || true) s += `<g opacity="${L === 'hcabk' ? 1 : 0}"><path d="M1250 470 V380 Q1250 300 1340 300 Q1430 300 1430 380 V470Z" fill="#050608"/><circle cx="1340" cy="270" r="48" fill="#050608"/><path d="M1296 262 h88" stroke="#6a8aa4" stroke-width="10"/></g>`;
  s += R(0, 880, 1920, 200, '#232b38', 8) + R(520, 760, 400, 130, '#3a4658', 9) + R(560, 640, 320, 130, '#46546a', 9);
  return s; };
ENV.hcabk = ENV.hcab;
// ----- light + fx -----
Object.assign(LIGHT, { hwarm: t => `<rect width="1920" height="1080" fill="#ff9a3a" opacity=".16"/>`, hcabk: t => `<rect width="1920" height="1080" fill="#102a4a" opacity=".2"/>`, hcab: t => `<rect width="1920" height="1080" fill="#102a4a" opacity=".2"/>` });
const _fxS7 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS7(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('wstove')) { const x = shot.sx || 1410, y = shot.sy || 700, fl = 1 + .12 * Math.sin(t * 17) + .06 * Math.sin(t * 31);
    s += `<circle cx="${x}" cy="${y}" r="${430 * fl}" fill="#ff9a3a" opacity=".22"/><path d="M${x - 40} ${y + 50} Q${x - 20} ${y - 30 * fl} ${x} ${y - 70 * fl} Q${x + 20} ${y - 30 * fl} ${x + 40} ${y + 50}Z" fill="#ffb02a" stroke="#c8501a" stroke-width="4"/><path d="M${x - 18} ${y + 50} Q${x} ${y - 20 * fl} ${x + 18} ${y + 50}Z" fill="#fff0a0"/>`; }
  if (front && has('lflash')) { const k0 = shot.lf0 == null ? .6 : shot.lf0, x = shot.lfx || 960, y = shot.lfy || 540; let on = 0; for (let k = 0; k < (shot.lfn || 3); k++) { const a = k0 + k * .8; if (lt > a && lt < a + .35) on = 1; }
    if (on) s += `<circle cx="${x}" cy="${y}" r="260" fill="#fff2b0" opacity=".28"/><circle cx="${x}" cy="${y}" r="70" fill="#fff8d0" opacity=".85"/><circle cx="${x}" cy="${y}" r="22" fill="#fff"/>`; }
  if (!front && has('heli2')) { const hx = 1500 - 700 * p, hy = 200 + 520 * p;
    s += `<path d="M${hx} ${hy} L${hx - 260} 1080 L${hx + 260} 1080Z" fill="#fff4c0" opacity=".16"/><ellipse cx="${hx}" cy="${hy}" rx="90" ry="38" fill="#14161c" stroke="${INK}" stroke-width="5"/><path d="M${hx + 80} ${hy} h130" stroke="#14161c" stroke-width="14"/><path d="M${hx - 150 + Math.sin(t * 40) * 40} ${hy - 44} h${300}" stroke="#14161c" stroke-width="7"/><circle cx="${hx + 210}" cy="${hy - 6}" r="7" fill="#ff3a2a" opacity="${Math.floor(t * 2) % 2}"/>`; }
  return s; };

// =====================================================================
// ===== S2E8: THE FROZEN LAKE CABIN ===================================
// =====================================================================
const kN = L => L === 'snight' || L === 'sred';
// ----- people: GRETA (58, ice fisher), PIP (8, grandson), MUM (rescue medic) -----
const _torsoS8 = torso, _hatS8 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'greta') return P(`M${n[0] - 34} ${n[1] + 4} L${n[0] + 34} ${n[1] + 4} L${h[0] + 38} ${h[1] + 26} L${h[0] - 38} ${h[1] + 26}Z`, '#2f6a4a', 5) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 24}" stroke="#1e4a32" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 4} Q${n[0]} ${n[1] - 14} ${n[0] + 30} ${n[1] + 4}" stroke="#c9ab78" stroke-width="15" fill="none"/>`;
  if (kind === 'pip') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 34} ${h[1] + 20} L${h[0] - 34} ${h[1] + 20}Z`, '#7a4ab0', 5) + `<path d="M${n[0] - 28} ${n[1] + 2} Q${n[0]} ${n[1] - 12} ${n[0] + 28} ${n[1] + 2}" stroke="#f2c418" stroke-width="12" fill="none"/><path d="M${n[0] - 10} ${n[1] + 6} L${n[0]} ${n[1] + 38} L${n[0] + 10} ${n[1] + 6}" stroke="#1d1d21" stroke-width="4" fill="none"/><rect x="${n[0] - 12}" y="${n[1] + 36}" width="26" height="15" rx="5" fill="#e0402a" stroke="${INK}" stroke-width="3"/>`;
  if (kind === 'mum') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 30} ${h[1] + 18} L${h[0] - 30} ${h[1] + 18}Z`, '#e8602a', 5) + `<rect x="${n[0] - 13}" y="${n[1] + 22}" width="26" height="26" fill="#f4efe6" stroke="${INK}" stroke-width="3"/><path d="M${n[0]} ${n[1] + 26} v18 M${n[0] - 9} ${n[1] + 35} h18" stroke="#2f6a4a" stroke-width="6"/>`;
  return _torsoS8(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'greta') return `<path d="M-56 -14 Q-58 -78 0 -80 Q58 -78 56 -14 Q40 -46 0 -48 Q-40 -46 -56 -14Z" fill="#7a5434" stroke="${INK}" stroke-width="5"/><path d="M-56 -24 Q0 -44 56 -24 L56 -8 Q0 -28 -56 -8Z" fill="#c9ab78" stroke="${INK}" stroke-width="4"/><path d="M-54 -16 Q-74 10 -60 40 Q-44 34 -44 -8Z M54 -16 Q74 10 60 40 Q44 34 44 -8Z" fill="#7a5434" stroke="${INK}" stroke-width="5"/><path d="M-48 34 q-8 20 4 38 q-10 8 -2 22" stroke="#b9b9bd" stroke-width="15" fill="none" stroke-linecap="round"/>`;
  if (kind === 'pip') return `<path d="M-54 -14 Q-56 -78 0 -80 Q56 -78 54 -14Z" fill="#3a9a5a" stroke="${INK}" stroke-width="5"/><path d="M-55 -16 Q0 -32 55 -16 L55 -2 Q0 -18 -55 -2Z" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-90" r="18" fill="#f2c418" stroke="${INK}" stroke-width="5"/><path d="M-50 -4 q-8 14 2 26 M50 -4 q8 14 -2 26" stroke="#c8782a" stroke-width="9" fill="none" stroke-linecap="round"/>`;
  if (kind === 'mum') return `<path d="M-58 -8 Q-60 -80 0 -82 Q60 -80 58 -8 Q40 -42 0 -44 Q-40 -42 -58 -8Z" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M0 -82 V-46" stroke="#e8602a" stroke-width="12"/><path d="M-54 -4 q-12 30 -2 54 M54 -4 q12 30 2 54" stroke="#5a3a24" stroke-width="13" fill="none" stroke-linecap="round"/>`;
  return _hatS8(kind, v, e); };

// ----- drawing helpers -----
function lkIce(y0, L) { const n = kN(L), d = L === 'sdusk'; const id = 'lki' + (_sb++);
  const c0 = n ? '#2c4468' : d ? '#8a90b0' : '#a8c4d8', c1 = n ? '#0a1628' : d ? '#2a4466' : '#3a6a8a';
  let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c0}"/><stop offset="1" stop-color="${c1}"/></linearGradient></defs><rect x="0" y="${y0}" width="1920" height="${1080 - y0}" fill="url(#${id})"/><path d="M0 ${y0} H1920" stroke="${INK}" stroke-width="6"/>`;
  for (let i = 0; i < 26; i++) { const u = rnd(i + 11), y = y0 + 16 + u * u * (1060 - y0), x = rnd(i + 41) * 1900, w = 60 + (y - y0) * .5; s += `<path d="M${x} ${y} h${w}" stroke="#e8f4fb" stroke-width="${2 + (y - y0) / 120}" opacity="${n ? .16 : .38}" stroke-linecap="round"/>`; }
  for (let i = 0; i < 8; i++) { const u = rnd(i + 71), y = y0 + 20 + u * (1000 - y0), x = rnd(i + 5) * 1900, w = 40 + (y - y0) * .28; s += `<ellipse cx="${x}" cy="${y}" rx="${w * 1.6}" ry="${w * .22}" fill="${n ? '#6a7ea4' : '#f4f9fc'}" opacity=".75"/>`; }
  return s; }
function lkShores(y, L) { return pines(0, 640, y + 2, .45, 16, 61, L) + pines(1240, 1920, y + 2, .5, 16, 83, L) + pines(600, 1300, y - 4, .22, 20, 91, L); }
function lkHouses(y, L) { const n = kN(L); let s = ''; [[300, 1], [480, .8], [640, .9], [1180, .85], [1340, 1], [1520, .75]].forEach(([x, k], i) => { s += R(x - 60 * k, y - 80 * k, 120 * k, 80 * k, n ? '#3a2c24' : '#9a6a4a', 5) + `<path d="M${x - 76 * k} ${y - 76 * k} L${x} ${y - 140 * k} L${x + 76 * k} ${y - 76 * k}Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="5"/>` + R(x - 36 * k, y - 56 * k, 26 * k, 26 * k, i % 2 ? '#f6b050' : '#26405c', 3); }); return s; }
function lkCabin(x, y, sc, L, o = {}) { const n = kN(L), snow = n ? '#a8b8d4' : '#fafdff';
  let s = `<g transform="translate(${x} ${y}) rotate(${o.tilt || 0}) scale(${sc})">`;
  s += `<ellipse cx="0" cy="6" rx="270" ry="30" fill="${snow}" stroke="${INK}" stroke-width="5"/>`;
  s += R(-170, -210, 340, 210, n ? '#4a3426' : '#8a6444', 7); for (let k = 1; k < 5; k++) s += `<path d="M-170 ${-k * 42} H170" stroke="${INK}" stroke-width="3" opacity=".6"/>`;
  s += `<path d="M-205 -200 L0 -330 L205 -200Z" fill="${n ? '#2e2220' : '#6a4a38'}" stroke="${INK}" stroke-width="7"/><path d="M-218 -196 L0 -344 L218 -196 L196 -182 Q100 -250 0 -278 Q-100 -250 -196 -182Z" fill="${snow}" stroke="${INK}" stroke-width="6"/>`;
  s += R(82, -318, 34, 80, '#3a3c42', 5) + `<rect x="76" y="-330" width="46" height="16" fill="${snow}" stroke="${INK}" stroke-width="4"/>`;
  s += R(-112, -150, 76, 150, n ? '#2a1c14' : '#5a3a24', 6) + C(-50, -76, 6, '#d8c070', 2);
  if (o.lit) s += `<circle cx="80" cy="-110" r="170" fill="#ffb048" opacity=".2"/>`;
  s += R(40, -150, 82, 74, o.lit ? '#f6b050' : (n ? '#1a2c4a' : '#cfe0ec'), 6) + `<path d="M81 -150 V-76 M40 -113 H122" stroke="#3a2618" stroke-width="7"/>`;
  return s + `</g>`; }
function lkCrack(x0, y0, x1, y1, seed, w = 9) { let d = `M${x0} ${y0}`, br = ''; const N = 9;
  for (let i = 1; i <= N; i++) { const u = i / N, x = x0 + (x1 - x0) * u + (rnd(seed + i) - .5) * 110, y = y0 + (y1 - y0) * u + (rnd(seed + i + 30) - .5) * 50; d += ` L${x} ${y}`;
    if (i % 2 === 0) br += `M${x} ${y} l${(rnd(seed + i + 3) - .5) * 220} ${(rnd(seed + i + 8) - .3) * 90} l${(rnd(seed + i + 4) - .5) * 100} ${rnd(seed + i + 9) * 40} `; }
  return `<path d="${d}" fill="none" stroke="#bfe8fa" stroke-width="${w * 2.6}" opacity=".28" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#f6fdff" stroke-width="${w}" stroke-linejoin="round"/><path d="${br}" fill="none" stroke="#f6fdff" stroke-width="${w * .45}"/>`; }
function lkHead(x, y, sc, eyes, tilt = 0) { let s = `<g transform="translate(${x} ${y}) rotate(${tilt}) scale(${sc})">`;
  s += `<path d="M-60 150 Q-56 66 0 60 Q56 66 60 150Z" fill="#3a4450" stroke="${INK}" stroke-width="6"/><ellipse cx="0" cy="0" rx="58" ry="66" fill="#8f9c9a" stroke="${INK}" stroke-width="7"/>`;
  s += `<ellipse cx="-22" cy="-10" rx="15" ry="13" fill="#232a2c"/><ellipse cx="22" cy="-12" rx="15" ry="13" fill="#232a2c"/>`;
  s += eyes ? `<circle cx="-22" cy="-10" r="22" fill="#ff2a1a" opacity=".35"/><circle cx="22" cy="-12" r="22" fill="#ff2a1a" opacity=".35"/><circle cx="-22" cy="-10" r="8" fill="#ff3a2a"/><circle cx="22" cy="-12" r="8" fill="#ff3a2a"/>` : `<circle cx="-22" cy="-10" r="4" fill="#cfd8da"/><circle cx="22" cy="-12" r="4" fill="#cfd8da"/>`;
  s += `<path d="M-24 30 Q0 18 24 30 Q14 50 0 50 Q-14 50 -24 30Z" fill="#1a1e20" stroke="${INK}" stroke-width="4"/><path d="M-34 -46 l16 10 M30 -52 l-8 16 M-52 8 l14 4" stroke="#5a6a68" stroke-width="5"/>`;
  return s + `</g>`; }
function lkBuried(L, o = {}) { // dead locked in the ice, seen through the surface
  const spots = [[170, 940, 1.15], [520, 1030, 1.35], [900, 900, 1.0], [1290, 1015, 1.3], [1700, 920, 1.1], [330, 740, .6], [700, 710, .55], [1120, 750, .62], [1540, 720, .58], [980, 620, .38], [520, 610, .36], [1420, 600, .34]];
  let s = ''; spots.forEach(([x, y, k], i) => { s += `<g opacity="${o.wake ? .96 : .6}">` + lkHead(x, y, k, o.wake && i % 3 !== 2, (rnd(i + 3) - .5) * 40) + snowHand(x + (i % 2 ? -96 : 96) * k, y + 60 * k, -90 + (rnd(i) - .5) * 40, .62 * k, 0, i, { still: 1, frost: !o.wake }) + `</g>`; });
  s += `<rect x="0" y="560" width="1920" height="520" fill="#2a6a9a" opacity="${o.wake ? .14 : .3}"/>`;
  return s; }
// ----- environments -----
function lkxView(L, o = {}) { const n = kN(L); let s = sSky(L) + (n ? `<circle cx="300" cy="160" r="52" fill="#dfe8f4" opacity=".8"/>` : '') + lkIce(560, L) + lkShores(560, L);
  if (o.village) s += lkHouses(566, L);
  if (o.cracks) s += lkCrack(1200, 700, 200, 1070, 5, 10) + lkCrack(1260, 706, 900, 1080, 19, 8) + lkCrack(1340, 706, 1900, 940, 33, 8);
  if (o.dead) s += lkBuried(L, { wake: o.wake });
  if (o.broke) { for (let i = 0; i < 26; i++) { const x = rnd(i + 2) * 1900, y = 600 + rnd(i + 7) * 440, w = 60 + (y - 560) * .35; s += `<path d="M${x - w} ${y} L${x - w * .3} ${y - w * .25} L${x + w} ${y - w * .1} L${x + w * .6} ${y + w * .2} L${x - w * .5} ${y + w * .22}Z" fill="#06101e" stroke="#e8f6fd" stroke-width="5"/>`; } }
  if (o.cab !== 0) s += lkCabin(o.cx || 1300, 700, o.cs || .85, L, { lit: o.lit !== 0 && L !== 'sday', tilt: o.tilt || 0 });
  if (o.sink) s += `<path d="M1000 706 Q1300 660 1620 712 Q1300 760 1000 706Z" fill="#06101e" stroke="#e8f6fd" stroke-width="6" opacity=".92"/>`;
  return s; }
ENV.lkx = L => lkxView(L);
ENV.lkxd = L => lkxView(L, { dead: 1 });
ENV.lkxc = L => lkxView(L, { cracks: 1, dead: 1, wake: 1, tilt: -7 });
ENV.lkxs = L => lkxView(L, { broke: 1, tilt: -16, sink: 1 });
ENV.lkxfar = L => lkxView(L, { cs: .4, cx: 1150 });
ENV.lkvil = L => lkxView(L, { village: 1, cab: 0 });
ENV.lkbreak = L => { let s = lkxView(L, { village: 1, cab: 0 });
  [[420, 800, 1.1], [760, 740, .8], [1120, 830, 1.2], [1500, 760, .85], [900, 940, 1.5], [1620, 920, 1.3], [200, 930, 1.3]].forEach(([x, y, k], i) => {
    s += `<ellipse cx="${x}" cy="${y}" rx="${190 * k}" ry="${58 * k}" fill="#06101e" stroke="#e8f6fd" stroke-width="7"/>`;
    s += snowHand(x - 40 * k, y + 8, -96 + i * 3, .75 * k, 0, i, { still: 1, q: .55 }) + (i % 2 ? '' : snowHand(x + 70 * k, y + 12, -76, .6 * k, 0, i + 2, { still: 1, q: .5 }));
    s += `<path d="M${x - 180 * k} ${y + 6} Q${x} ${y + 70 * k} ${x + 180 * k} ${y + 6}" fill="none" stroke="#9fd0ee" stroke-width="9"/>`; });
  return s; };
function lkIceView(L, o = {}) { let s = sSky(L) + lkIce(520, L) + lkShores(520, L);
  if (o.village) s += lkHouses(526, L);
  if (o.cabin) s += lkCabin(o.cx || 1500, 590, .42, L, { lit: 1, tilt: o.tilt || 0 });
  if (o.dead) s += lkBuried(L, { wake: o.wake });
  if (o.crack) s += lkCrack(960, 1080, 780, 600, 3, 12) + lkCrack(960, 1000, 1760, 760, 27, 9) + lkCrack(880, 960, 90, 820, 49, 9);
  if (o.lead) s += `<path d="M-20 700 Q400 650 800 720 Q1300 790 1940 690 L1940 770 Q1300 880 760 800 Q380 740 -20 790Z" fill="#040c18" stroke="#e8f6fd" stroke-width="7"/><path d="M300 730 l90 10 M1100 800 l120 -4" stroke="#6aa8d0" stroke-width="6" opacity=".7"/>`;
  return s; }
ENV.lki = L => lkIceView(L, { cabin: 1 });
ENV.lkid = L => lkIceView(L, { cabin: 1, dead: 1 });
ENV.lkic = L => lkIceView(L, { dead: 1, wake: 1, crack: 1 });
ENV.lkics = L => lkIceView(L, { cabin: 1, dead: 1, wake: 1, crack: 1, tilt: -10, cx: 420 });
ENV.lkilead = L => lkIceView(L, { cabin: 1, lead: 1 });
ENV.lkiv = L => lkIceView(L, { village: 1 });
// looking straight down into the ice
function lkdView(L, v) { let s = `<rect width="1920" height="1080" fill="#0d2a44"/>`;
  s += `<circle cx="960" cy="560" r="760" fill="#1c4e72" opacity=".7"/><circle cx="960" cy="560" r="430" fill="#2a6a92" opacity=".5"/>`;
  for (let i = 0; i < 40; i++) s += `<circle cx="${rnd(i + 5) * 1920}" cy="${rnd(i + 55) * 1080}" r="${3 + rnd(i) * 9}" fill="none" stroke="#bfe8fa" stroke-width="3" opacity=".45"/>`;
  if (v === 'face') s += lkHead(960, 520, 3.1, 0) + snowHand(1420, 900, -100, 1.9, 0, 2, { still: 1, frost: 1 });
  if (v === 'hand') s += lkHead(1360, 560, 2.2, 0, 12) + snowHand(780, 760, -92, 3.2, 0, 3, { still: 1, frost: 1 });
  if (v === 'wake') s += lkHead(960, 520, 3.1, 1) + snowHand(1430, 900, -104, 2.0, 0, 2, { still: 1 });
  if (v === 'fist') s += lkHead(1380, 520, 2.3, 1, 14) + snowHand(760, 780, -88, 3.2, 0, 3, { still: 1 }) + lkCrack(760, 540, 60, 120, 7, 11) + lkCrack(760, 540, 1880, 300, 17, 10) + lkCrack(760, 540, 420, 1060, 27, 9);
  if (v === 'many') { [[300, 380, 1.5], [760, 700, 1.9], [1200, 330, 1.4], [1590, 720, 1.8], [1050, 920, 1.2]].forEach(([x, y, k], i) => s += lkHead(x, y, k, 1, (rnd(i) - .5) * 50) + snowHand(x + 130, y + 150, -100 + i * 8, k * .8, 0, i, { still: 1 })); s += lkCrack(0, 200, 1920, 900, 12, 10) + lkCrack(1920, 120, 300, 1080, 41, 8); }
  s += `<rect width="1920" height="1080" fill="#5fa8d6" opacity="${v === 'wake' || v === 'fist' || v === 'many' ? .1 : .26}"/>`;
  for (let i = 0; i < 16; i++) { const x = rnd(i + 90) * 1800, y = rnd(i + 120) * 1000; s += `<path d="M${x} ${y} l${60 + rnd(i) * 120} ${-20 + rnd(i + 2) * 40}" stroke="#f6fdff" stroke-width="5" opacity=".4" stroke-linecap="round"/>`; }
  s += `<path d="M-20 -20 H520 Q300 80 220 220 Q120 330 -20 380Z M1940 1100 H1380 Q1620 1000 1700 880 Q1820 760 1940 720Z" fill="#e8f2f8" stroke="${INK}" stroke-width="7"/>`;
  return s; }
ENV.lkdf = L => lkdView(L, 'face'); ENV.lkdh = L => lkdView(L, 'hand'); ENV.lkdw = L => lkdView(L, 'wake'); ENV.lkdk = L => lkdView(L, 'fist'); ENV.lkdm = L => lkdView(L, 'many');
// inside the cabin
function lkinView(L, o = {}) { const n = kN(L); let s = logWall(0, 0, 1920, 880, L) + `<rect y="880" width="1920" height="200" fill="${n ? '#4a3826' : '#7a5a3c'}"/>`;
  for (let x = 0; x < 1920; x += 190) s += `<path d="M${x} 880 V1080" stroke="${INK}" stroke-width="4" opacity=".6"/>`;
  s += `<path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/><rect width="1920" height="60" fill="${n ? '#2a1c12' : '#5a3e28'}" stroke="${INK}" stroke-width="6"/>`;
  s += R(60, 300, 240, 580, n ? '#4a3222' : '#6a4a2e', 8) + [1, 2, 3].map(k => `<path d="M${60 + k * 60} 300 V880" stroke="${INK}" stroke-width="3"/>`).join('') + C(264, 600, 10, '#2a2a2a', 3);
  s += fwin(560, 240, 320, 300, n ? 'snight' : 'sday', { seed: 8, lit: !n });
  s += R(1000, 360, 320, 18, '#5a3e28', 6) + [0, 1, 2, 3].map(k => R(1020 + k * 76, 292, 56, 68, ['#c33a2f', '#e8c862', '#6a8a5a', '#4a7aa8'][k], 5)).join('') + R(1000, 480, 320, 18, '#5a3e28', 6) + [0, 1, 2].map(k => R(1030 + k * 96, 428, 64, 52, '#c8ccd2', 5)).join('');
  // ice auger + rods
  s += `<path d="M1360 880 V380" stroke="${INK}" stroke-width="20"/><path d="M1360 880 V380" stroke="#8a929c" stroke-width="10"/><path d="M1320 380 H1400 M1336 880 q50 -30 24 -60 q-40 -26 0 -56" stroke="${INK}" stroke-width="10" fill="none"/>`;
  // stove
  s += `<path d="M1560 600 V60" stroke="${INK}" stroke-width="32"/><path d="M1560 600 V60" stroke="#4a4a4e" stroke-width="20"/>` + R(1480, 620, 170, 240, '#34363c', 8) + R(1508, 668, 114, 100, '#14110f', 6) + R(1462, 598, 206, 28, '#4a4a50', 6) + R(1470, 862, 190, 22, '#8a3a2a', 5);
  // bunk
  s += R(1700, 520, 240, 24, '#6a4a2e', 7) + `<path d="M1720 400 V880" stroke="${INK}" stroke-width="12"/><rect x="1730" y="470" width="200" height="52" rx="14" fill="#8a3a2a" stroke="${INK}" stroke-width="5"/>`;
  // fishing hole in the floor
  s += `<rect x="720" y="920" width="380" height="140" fill="#dfeef6" stroke="${INK}" stroke-width="7"/><ellipse cx="910" cy="990" rx="130" ry="46" fill="#06101e" stroke="${INK}" stroke-width="6"/><path d="M850 984 q40 -10 80 2" stroke="#6aa8d0" stroke-width="5" fill="none" opacity=".8"/>`;
  if (o.crack) s += lkCrack(910, 990, 100, 900, 4, 8) + lkCrack(910, 990, 1860, 920, 24, 8) + `<ellipse cx="910" cy="1000" rx="300" ry="70" fill="#06101e" opacity=".75"/>`;
  return s; }
ENV.lkin = L => lkinView(L); ENV.lkinc = L => lkinView(L, { crack: 1 });
// the outer fishing hole, from above
function lkholeView(L, v) { let s = `<rect width="1920" height="1080" fill="#7a9cb6"/>`;
  for (let i = 0; i < 22; i++) { const x = rnd(i + 5) * 1900, y = rnd(i + 15) * 1060; s += `<path d="M${x} ${y} q60 -14 150 4" stroke="#e8f4fb" stroke-width="8" fill="none" opacity=".6" stroke-linecap="round"/>`; }
  s += `<ellipse cx="960" cy="560" rx="470" ry="300" fill="#dbeaf4" stroke="${INK}" stroke-width="8"/><ellipse cx="960" cy="560" rx="360" ry="220" fill="${v === 'skin' ? '#4a7494' : '#030a14'}" stroke="${INK}" stroke-width="8"/>`;
  if (v === 'skin') s += `<path d="M700 520 l180 40 M900 440 l60 90 M1000 640 l190 -60" stroke="#dff1fb" stroke-width="5" opacity=".7"/>`;
  else s += `<path d="M720 560 q90 -26 180 0 M980 650 q90 24 180 -6" stroke="#4a86b0" stroke-width="9" fill="none" opacity=".8"/>`;
  if (v === 'broke') { [[420, 330, -20], [620, 200, 14], [1280, 210, -12], [1520, 420, 30], [1450, 790, -26], [900, 900, 8], [450, 760, 24]].forEach(([x, y, a], i) => s += `<path transform="translate(${x} ${y}) rotate(${a}) scale(${.8 + rnd(i) * .6})" d="M-90 -20 L-20 -55 L80 -30 L96 24 L0 50 L-70 34Z" fill="#eaf6fd" stroke="${INK}" stroke-width="7"/>`);
    s += [[1330, 620], [1430, 570]].map(([x, y]) => `<g transform="translate(${x} ${y}) rotate(-18)"><path d="M0 0 q70 -20 150 6" stroke="#2a4a66" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M4 22 q70 -14 140 10" stroke="#2a4a66" stroke-width="12" fill="none" stroke-linecap="round"/></g>`).join(''); }
  if (v === 'line') s += `<path d="M1500 0 L1010 540" stroke="#f4efe6" stroke-width="7"/><circle cx="1010" cy="540" r="34" fill="none" stroke="#bfe8fa" stroke-width="5" opacity=".8"/>`;
  if (v === 'glove') s += `<path d="M1500 0 L1000 330" stroke="#f4efe6" stroke-width="7"/><g transform="translate(980 440) rotate(24) scale(2.1)"><path d="M-40 -70 L40 -70 L46 10 Q90 -10 96 20 Q80 50 46 52 Q40 92 -6 90 Q-50 86 -48 40Z" fill="#8a2e22" stroke="${INK}" stroke-width="6"/><rect x="-44" y="-96" width="88" height="30" fill="#5a1e16" stroke="${INK}" stroke-width="5"/><path d="M-24 30 V84 M2 36 V88 M26 30 V80" stroke="${INK}" stroke-width="4"/></g>` + [0, 1, 2].map(k => `<path d="M${920 + k * 50} ${620 + k * 20} q10 22 0 32 q-10 -10 0 -32Z" fill="#8ac4ee" stroke="${INK}" stroke-width="3"/>`).join('');
  return s; }
ENV.lkhs = L => lkholeView(L, 'skin'); ENV.lkhb = L => lkholeView(L, 'broke'); ENV.lkhl = L => lkholeView(L, 'line'); ENV.lkhg = L => lkholeView(L, 'glove');
// cross-section under the lake (actors walk on the bed)
ENV.lku = L => { let s = sSky(L) + lkCabin(500, 250, .5, L, { lit: 1 });
  s += `<rect y="330" width="1920" height="750" fill="#0a2a48"/><rect y="560" width="1920" height="520" fill="#061a30"/><rect y="790" width="1920" height="290" fill="#041222"/>`;
  s += `<rect y="250" width="1920" height="130" fill="#bfe4f6" stroke="${INK}" stroke-width="7"/>`;
  [[240, 340], [900, 330], [1320, 350], [1700, 335]].forEach(([x, y], i) => s += `<g opacity=".8">` + lkHead(x, y, .42, 0, 80 + i * 6) + `</g>` + `<g opacity=".8">` + snowHand(x + 100, y - 6, -80, .42, 0, i, { still: 1, frost: 1 }) + `</g>`);
  for (let i = 0; i < 24; i++) s += `<circle cx="${rnd(i + 8) * 1900}" cy="${420 + rnd(i + 28) * 500}" r="${3 + rnd(i) * 6}" fill="none" stroke="#6aa8d0" stroke-width="3" opacity=".6"/>`;
  s += `<path d="M0 1000 Q300 960 620 1004 T1280 996 T1920 1006 V1080 H0Z" fill="#2a2c24" stroke="${INK}" stroke-width="7"/>`;
  return s; };
// north shore
function lkshoreView(L, o = {}) { const n = kN(L); let s = sSky(L) + lkIce(560, L) + pines(0, 640, 562, .4, 14, 7, L) + pines(1200, 1920, 562, .4, 14, 17, L);
  if (o.sunk) s += `<ellipse cx="520" cy="646" rx="170" ry="34" fill="#06101e" stroke="#e8f6fd" stroke-width="6"/>` + `<clipPath id="lksink${_sb}"><rect x="300" y="380" width="460" height="262"/></clipPath><g clip-path="url(#lksink${_sb++})">` + lkCabin(520, 676, .4, L, { lit: 1, tilt: -20 }) + `</g><path d="M350 646 Q520 690 690 646" fill="none" stroke="#e8f6fd" stroke-width="7"/>`;
  for (let i = 0; i < 18; i++) { const x = rnd(i + 2) * 1500, y = 580 + rnd(i + 7) * 220, w = 40 + (y - 560) * .5; s += `<path d="M${x - w} ${y} L${x - w * .3} ${y - w * .22} L${x + w} ${y - w * .08} L${x + w * .5} ${y + w * .2} L${x - w * .6} ${y + w * .18}Z" fill="#06101e" stroke="#e8f6fd" stroke-width="5"/>`; }
  s += `<path d="M0 900 Q300 850 620 884 Q900 910 1150 800 Q1450 660 1920 620 V1080 H0Z" fill="${n ? '#8ea0bc' : '#eef5fa'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M1500 770 Q1520 660 1630 650 Q1760 660 1770 780Z M1720 800 Q1740 730 1830 726 Q1920 736 1940 820Z" fill="${n ? '#3a4254' : '#7a828e'}" stroke="${INK}" stroke-width="7"/>` + pines(1500, 1920, 650, .9, 6, 37, L);
  if (o.prints) { for (let i = 0; i < 11; i++) { const u = i / 10, x = 460 + u * 1080 + (i % 2 ? 24 : -24), y = 920 + Math.sin(u * 3.1) * 40 - u * 160, k = 1.35 - u * .7;
      s += `<g transform="translate(${x} ${y + (i % 2 ? 22 : 0)}) rotate(${70}) scale(${k})"><ellipse cx="0" cy="12" rx="12" ry="14" fill="#1a3452"/><ellipse cx="2" cy="-10" rx="17" ry="17" fill="#1a3452"/>` + [[-17, -33, 7], [-5, -39, 6], [6, -38, 5.4], [16, -33, 4.8]].map(([dx, dy, r]) => `<circle cx="${dx}" cy="${dy}" r="${r}" fill="#1a3452"/>`).join('') + `</g>`; }
    s += `<ellipse cx="420" cy="892" rx="130" ry="30" fill="#06101e" stroke="#e8f6fd" stroke-width="6"/>`; }
  return s; }
ENV.lksh = L => lkshoreView(L, { sunk: 1 }); ENV.lkshp = L => lkshoreView(L, { prints: 1 }); ENV.lkshc = L => lkshoreView(L);
// from the helicopter
ENV.lkair = L => { let s = `<rect width="1920" height="1080" fill="#dfeaf2"/>`;
  s += `<path d="M-20 560 Q300 500 700 560 Q1100 620 1500 520 Q1720 480 1940 520 V1100 H-20Z" fill="#12304e" stroke="${INK}" stroke-width="8"/>`;
  for (let i = 0; i < 44; i++) { const x = rnd(i + 3) * 1920, y = 640 + rnd(i + 23) * 420, w = 30 + rnd(i) * 80; s += `<path d="M${x - w} ${y} L${x - w * .2} ${y - w * .5} L${x + w} ${y - w * .1} L${x + w * .3} ${y + w * .5}Z" fill="#8fb4cc" stroke="#eef8fd" stroke-width="5"/>`; }
  for (let t = 0; t < 7; t++) { const x0 = 150 + t * 270 + rnd(t) * 80, y0 = 540 + (t % 3) * 16, x1 = 900 + (t - 3) * 70, y1 = 180; for (let i = 1; i < 17; i++) { const u = i / 17, x = x0 + (x1 - x0) * u + Math.sin(u * 8 + t) * 30 + (i % 2 ? 9 : -9), y = y0 + (y1 - y0) * u; s += `<ellipse cx="${x}" cy="${y}" rx="${9 - u * 4}" ry="${13 - u * 6}" fill="#33577a"/>`; } }
  s += pines(0, 560, 400, .5, 16, 5, 'sday') + pines(1320, 1920, 400, .5, 16, 55, 'sday') + pines(0, 700, 250, .35, 18, 9, 'sday') + pines(1200, 1920, 250, .35, 18, 19, 'sday');
  [[800, 170], [880, 140], [960, 180], [1040, 145], [1110, 175]].forEach(([x, y], i) => s += R(x - 28, y - 40, 56, 40, '#7a4a36', 4) + `<path d="M${x - 36} ${y - 38} L${x} ${y - 70} L${x + 36} ${y - 38}Z" fill="#fff" stroke="${INK}" stroke-width="4"/>` + R(x - 10, y - 30, 18, 16, '#f6b050', 2));
  return s; };

// ----- cards: ice thickness + fish finder -----
function iceCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="${CREAM}"/>` + T(960, 120, 56, c.title || 'THE ICE', '#222', 900, 'middle', 'letter-spacing="4"');
  const top = 300, px = 15, from = c.from_ != null ? c.from_ : c.cm, v = from + (c.cm - from) * ease(clamp(p * 1.9, 0, 1));
  s += `<rect x="260" y="${top}" width="760" height="660" fill="#12304e" stroke="${INK}" stroke-width="7"/><rect x="260" y="${top}" width="760" height="${v * px}" fill="#bfe4f6" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M300 ${top + 40} l200 30 M640 ${top + 20} l240 40" stroke="#fff" stroke-width="7" opacity="${v > 6 ? .8 : 0}"/>`;
  s += `<circle cx="640" cy="${top - 66}" r="34" fill="#fbfaf6" stroke="${INK}" stroke-width="6"/><path d="M640 ${top - 32} V${top - 6}" stroke="${INK}" stroke-width="10"/>`;
  s += T(640, 920, 40, 'WATER · +4 °C', '#bfe4f6', 800);
  [[10, 'ONE PERSON WALKING'], [20, 'SLED + THREE PEOPLE'], [30, 'SAFE MARGIN']].forEach(([cm, lab]) => { s += `<path d="M230 ${top + cm * px} H1100" stroke="#c33a2f" stroke-width="6" stroke-dasharray="22 14"/>` + T(1130, top + cm * px + 12, 36, cm + ' cm · ' + lab, v >= cm - .5 ? '#222' : '#c33a2f', 900, 'start'); });
  s += T(1560, 240, 110, Math.round(v) + ' cm', v <= 10.5 ? '#c33a2f' : '#2a6ab0', 900);
  if (c.note) s += T(960, 1030, 44, c.note, '#222', 800, 'middle', `opacity="${clamp((p - .35) * 3, 0, 1)}"`);
  return s; }
function sonarCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#14181e"/>` + R(360, 90, 1200, 880, '#2c2f36', 10, 'rx="40"') + R(430, 160, 1060, 660, '#041a14', 8, 'rx="14"');
  s += T(470, 232, 44, 'DEPTH 9 m', '#7dffb0', 900, 'start') + T(1450, 232, 56, 'WATER 3.9 °C', '#ffd45a', 900, 'end');
  for (let y = 300; y < 800; y += 110) s += `<path d="M440 ${y} H1480" stroke="#1a5a40" stroke-width="3"/>`;
  s += `<path d="M430 740 Q700 700 960 738 T1490 726 V820 H430Z" fill="#2a7a52"/>`;
  const n = c.n || 5; for (let i = 0; i < n; i++) { const x = 1420 - i * (900 / n) - p * 190, y = 724 - (i % 2) * 10, a = Math.sin(t * 5 + i * 2) * 16, q = clamp(p * 4 - i * .25, 0, 1);
    s += `<g opacity="${q}" stroke="#d8ffe8" stroke-width="13" fill="none" stroke-linecap="round"><circle cx="${x}" cy="${y - 128}" r="22" fill="#d8ffe8"/><path d="M${x} ${y - 102} V${y - 52} M${x} ${y - 52} l${-14 - a} 50 M${x} ${y - 52} l${14 + a} 50 M${x} ${y - 90} l-48 8 M${x} ${y - 90} l-44 24"/></g>`; }
  s += T(960, 905, 52, c.note || 'THEY ARE NOT FLOATING', '#ff6a5a', 900, 'middle', `opacity="${clamp((p - .45) * 3, 0, 1)}"`);
  return s; }
const _cardS8 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'ice') return iceCard(c, p, t);
  if (c.t === 'sonar') return sonarCard(c, p, t);
  return _cardS8(c, p, t, dur); };
const _iconS8 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'fish') return g(`<path d="M-40 0 Q-10 -30 24 0 Q-10 30 -40 0Z M22 0 L44 -20 V20Z" fill="#7aa8c8" stroke="${INK}" stroke-width="5"/><circle cx="-24" cy="-4" r="4" fill="${INK}"/>`);
  if (k === 'boot') return g(`<path d="M-30 -70 H20 V10 Q70 14 70 44 V60 H-34Z" fill="#5a4028" stroke="${INK}" stroke-width="7"/><path d="M-34 60 H70" stroke="${INK}" stroke-width="14"/><path d="M-110 76 H110" stroke="#6ab0e0" stroke-width="10"/>`);
  if (k === 'spread') return g([-90, 0, 90].map(dx => `<circle cx="${dx}" cy="-34" r="22" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M${dx} -12 V30 l-16 34 M${dx} 30 l16 34" stroke="${INK}" stroke-width="9" fill="none"/>`).join('') + `<path d="M-140 84 H140" stroke="#6ab0e0" stroke-width="10"/><path d="M-80 0 H80" stroke="#c33a2f" stroke-width="7" stroke-dasharray="18 10"/>`);
  return _iconS8(k, x, y, s); };

// ----- fx: door sled, rope, growing crack, moving hand, fishing line, sinking water -----
const _fxS8 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS8(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('dsled')) { const x = (shot.dsx || 960) + (shot.dsmv || 0) * lt, y = shot.dsy || 990, k = shot.dss || 1;
    s += `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-170 -34 H170 L150 6 H-190Z" fill="#7a5434" stroke="${INK}" stroke-width="7"/><path d="M-170 -34 H170" stroke="#9a7a54" stroke-width="8"/><path d="M-190 14 H150" stroke="${INK}" stroke-width="8"/><circle cx="110" cy="-14" r="8" fill="#d8c070" stroke="${INK}" stroke-width="3"/></g>`; }
  if (!front && has('lrope') && shot.rope) { const [x1, y1, x2, y2, m1, m2] = shot.rope; const a = x1 + (m1 || 0) * lt, b = x2 + (m2 || 0) * lt;
    s += `<path d="M${a} ${y1} Q${(a + b) / 2} ${Math.max(y1, y2) + 46} ${b} ${y2}" stroke="${INK}" stroke-width="11" fill="none"/><path d="M${a} ${y1} Q${(a + b) / 2} ${Math.max(y1, y2) + 46} ${b} ${y2}" stroke="#d8b46a" stroke-width="6" fill="none"/>`; }
  if (!front && has('lkgrow')) { const [x, y] = shot.cr || [960, 940], q = ease(clamp((lt - (shot.c0 || .3)) / 1.1, 0, 1));
    if (q > 0) s += lkCrack(x, y, x - 620 * q, y + 120 * q, 13, 10) + lkCrack(x, y, x + 660 * q, y - 90 * q, 23, 10) + lkCrack(x, y, x - 140 * q, y - 260 * q, 43, 7) + lkCrack(x, y, x + 180 * q, y + 190 * q, 53, 7); }
  if (!front && has('lkmove')) { const [x, y, sc] = shot.hp || [960, 900, 2]; s += snowHand(x, y + 10 * Math.sin(t * 3), -90 + 7 * Math.sin(t * 4), sc, t, 3, {}); }
  if (!front && has('whistle')) { for (let k = 0; k < 3; k++) { const ph = (t * 1.4 + k / 3) % 1, [x, y] = shot.wp || [960, 800]; s += `<circle cx="${x}" cy="${y}" r="${30 + ph * 170}" fill="none" stroke="#e8602a" stroke-width="9" opacity="${1 - ph}"/>`; } }
  if (front && has('uwater')) { s += `<rect x="-300" y="380" width="2520" height="1000" fill="#1a6aa8" opacity=".18"/>`; for (let k = 0; k < 14; k++) { const x = rnd(k + 2) * 1900, y = 1040 - ((t * 70 + k * 53) % 640); s += `<circle cx="${x}" cy="${y}" r="${4 + (k % 4) * 2}" fill="none" stroke="#bfe8fa" stroke-width="2" opacity=".6"/>`; } }
  if (front && has('thawdrip')) for (let k = 0; k < 8; k++) { const x = 100 + rnd(k + 31) * 1700, y = 160 + ((t * 300 + k * 140) % 760); s += `<path d="M${x} ${y} q8 18 0 26 q-8 -8 0 -26Z" fill="#8ac4ee" stroke="${INK}" stroke-width="2"/>`; }
  return s; };

// keep card footnotes clear of the burned-in captions
const _cardS8b = cardSVG;
cardSVG = function (c, p, t, dur) { let s = _cardS8b(c, p, t, dur);
  if (c.t === 'therm') s = s.replace('x="960" y="1030" font-size="44"', 'x="1560" y="860" font-size="36"');
  if (c.t === 'ice') s = s.replace('x="960" y="1030" font-size="44"', 'x="1500" y="900" font-size="44"');
  if (c.t === 'sup') s = s.replace('y="1000" font-size="38"', 'y="900" font-size="38"');
  return s; };

// =====================================================================
// ===== S2E9: THE SNOWED-IN HIGHWAY ===================================
// =====================================================================
// ----- people: ROSA (trucker), BENNO (coach driver), JUNO (7), MEDIC -----
const _torsoS9 = torso, _hatS9 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'rosa') return P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 32} ${h[1] + 16} L${h[0] - 32} ${h[1] + 16}Z`, '#b8402e', 5) + `<path d="M${n[0] - 14} ${n[1] + 6} L${h[0] - 14} ${h[1] + 14} M${n[0] + 14} ${n[1] + 6} L${h[0] + 14} ${h[1] + 14} M${n[0] - 30} ${n[1] + 30} H${n[0] + 30} M${h[0] - 30} ${h[1] - 4} H${h[0] + 30}" stroke="#2a2024" stroke-width="5" opacity=".75"/>`;
  if (kind === 'benno') return P(`M${n[0] - 36} ${n[1] + 4} L${n[0] + 36} ${n[1] + 4} L${h[0] + 40} ${h[1] + 18} L${h[0] - 40} ${h[1] + 18}Z`, '#5a4a38', 5) + `<path d="M${n[0] - 16} ${n[1] + 6} L${n[0]} ${n[1] + 40} L${n[0] + 16} ${n[1] + 6}" fill="#8fb0c4" stroke="${INK}" stroke-width="3"/><path d="M${n[0]} ${n[1] + 20} v34" stroke="#7a2a2a" stroke-width="9"/><rect x="${n[0] + 10}" y="${n[1] + 34}" width="20" height="12" fill="#e3b43a" stroke="${INK}" stroke-width="2"/>`;
  if (kind === 'juno') return P(`M${n[0] - 34} ${n[1] + 4} L${n[0] + 34} ${n[1] + 4} L${h[0] + 38} ${h[1] + 22} L${h[0] - 38} ${h[1] + 22}Z`, '#1fa6a0', 5) + `<path d="M${n[0] - 34} ${n[1] + 34} H${n[0] + 34} M${h[0] - 36} ${h[1] - 4} H${h[0] + 36}" stroke="#12706c" stroke-width="5"/><path transform="translate(${n[0] + 12} ${n[1] + 22})" d="M0 -12 L3.5 -4 L12 -3 L6 3 L8 11 L0 7 L-8 11 L-6 3 L-12 -3 L-3.5 -4Z" fill="#ffd23a" stroke="${INK}" stroke-width="2"/>`;
  if (kind === 'medic') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 30} ${h[1] + 18} L${h[0] - 30} ${h[1] + 18}Z`, '#e8602a', 5) + `<rect x="${n[0] - 13}" y="${n[1] + 22}" width="26" height="26" fill="#f4efe6" stroke="${INK}" stroke-width="3"/><path d="M${n[0]} ${n[1] + 26} v18 M${n[0] - 9} ${n[1] + 35} h18" stroke="#c33a2f" stroke-width="6"/>`;
  return _torsoS9(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'rosa') return `<path d="M-52 -10 q-14 30 -4 56 M-58 20 q-22 24 -12 56" stroke="#3a2418" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-54 -24 Q-52 -80 0 -82 Q52 -80 54 -24Z" fill="#ef7a22" stroke="${INK}" stroke-width="5"/><path d="M-14 -26 Q30 -40 80 -22 Q40 -14 -14 -26Z" fill="#d2621a" stroke="${INK}" stroke-width="5"/><rect x="-18" y="-66" width="36" height="22" rx="4" fill="#f4efe6" stroke="${INK}" stroke-width="3"/>`;
  if (kind === 'benno') return `<path d="M-56 -22 Q-56 -78 0 -80 Q56 -78 56 -22Z" fill="#274a3a" stroke="${INK}" stroke-width="5"/><path d="M-58 -26 H58" stroke="${INK}" stroke-width="7"/><path d="M-8 -26 Q26 -10 66 -22" stroke="#16281f" stroke-width="11" fill="none" stroke-linecap="round"/><rect x="-10" y="-60" width="20" height="13" fill="#e3b43a" stroke="${INK}" stroke-width="2"/>` + (e === 'back' ? '' : `<path d="M-48 8 Q-52 66 0 76 Q52 66 48 8 Q36 40 14 28 Q0 22 -14 28 Q-36 40 -48 8Z" fill="#dcdce0" stroke="${INK}" stroke-width="5"/>`);
  if (kind === 'juno') return `<path d="M-52 -14 Q-54 -64 0 -66 Q54 -64 52 -14 Q36 -44 0 -46 Q-36 -44 -52 -14Z" fill="#6a3a1c" stroke="${INK}" stroke-width="5"/><path d="M-50 -20 q-38 6 -34 56 M50 -20 q38 6 34 56" stroke="#6a3a1c" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M-54 -8 Q-60 -82 0 -84 Q60 -82 54 -8" stroke="#e2507a" stroke-width="9" fill="none"/><circle cx="-54" cy="-4" r="17" fill="#f28aa8" stroke="${INK}" stroke-width="5"/><circle cx="54" cy="-4" r="17" fill="#f28aa8" stroke="${INK}" stroke-width="5"/>`;
  if (kind === 'medic') return `<path d="M-58 -8 Q-60 -80 0 -82 Q60 -80 58 -8 Q40 -42 0 -44 Q-40 -42 -58 -8Z" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M0 -76 v26 M-13 -63 h26" stroke="#c33a2f" stroke-width="9"/>`;
  return _hatS9(kind, v, e); };

// ----- vehicles -----
const HWC = ['#8a2f2a', '#2f4f7e', '#b9b4a8', '#34373f', '#4f6a48', '#a8843a', '#6a7078', '#58406a'];
// frozen / waking driver bust; (x,y) = head centre
function hwDrv(x, y, r, st, seed = 1) { const k = r / 34; const skin = st === 'wake' ? '#8f9c86' : '#aebcc4';
  let s = `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-44 72 Q-40 30 0 30 Q40 30 44 72Z" fill="${['#3a4450', '#5a3a3a', '#3a5a4a', '#4a4458'][seed % 4]}" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="0" r="34" fill="${skin}" stroke="${INK}" stroke-width="5"/>`;
  s += st === 'wake' ? `<circle cx="-12" cy="-5" r="15" fill="#ff2a1a" opacity=".4"/><circle cx="12" cy="-5" r="15" fill="#ff2a1a" opacity=".4"/><circle cx="-12" cy="-5" r="6" fill="#ff3a2a"/><circle cx="12" cy="-5" r="6" fill="#ff3a2a"/><ellipse cx="0" cy="17" rx="10" ry="8" fill="#1a1e20"/>`
    : `<circle cx="-12" cy="-5" r="8" fill="#2a343a"/><circle cx="12" cy="-5" r="8" fill="#2a343a"/><circle cx="-12" cy="-5" r="2.5" fill="#e8f0f4"/><circle cx="12" cy="-5" r="2.5" fill="#e8f0f4"/><path d="M-11 18 h22" stroke="${INK}" stroke-width="5"/><path d="M-26 -22 l12 6 M22 -24 l-8 12" stroke="#fff" stroke-width="4"/>`;
  s += (seed % 3 === 0 ? `<path d="M-34 -8 Q-36 -42 0 -42 Q36 -42 34 -8 Q20 -26 0 -28 Q-20 -26 -34 -8Z" fill="#3a2a22" stroke="${INK}" stroke-width="4"/>` : seed % 3 === 1 ? `<path d="M-35 -10 Q-36 -48 0 -48 Q36 -48 35 -10Z" fill="#6a3a4a" stroke="${INK}" stroke-width="4"/>` : `<path d="M-24 -28 l8 -10 l8 8 l8 -10 l8 10" fill="none" stroke="#4a4f40" stroke-width="5"/>`);
  return s + `</g>`; }
// side view SUV; (x, y) = centre, ground. roof top = y - w*.42
function hwCar(x, y, w, ci, L, o = {}) { const n = kN(L), h = w * .42, seed = o.seed || ci + 1, snow = n ? '#b4c2dc' : '#fbfdff'; let s = `<g transform="translate(${x} ${y})">`;
  s += `<ellipse cx="0" cy="0" rx="${w * .54}" ry="${h * .09}" fill="#000" opacity=".25"/>`;
  s += `<path d="M${-w * .49} ${-h * .17} L${-w * .49} ${-h * .52} Q${-w * .47} ${-h * .6} ${-w * .38} ${-h * .6} L${-w * .3} ${-h} L${w * .24} ${-h} L${w * .37} ${-h * .6} L${w * .46} ${-h * .55} Q${w * .5} ${-h * .5} ${w * .495} ${-h * .17}Z" fill="${HWC[ci % 8]}" stroke="${INK}" stroke-width="${Math.max(3, w / 90)}"/>`;
  const wy = -h * .93, wh = h * .34;
  const glass = n ? '#223654' : '#a8c4d6';
  const wins = [`M${-w * .29} ${wy} L${-w * .03} ${wy} L${-w * .03} ${wy + wh} L${-w * .345} ${wy + wh}Z`, `M${w * .01} ${wy} L${w * .22} ${wy} L${w * .325} ${wy + wh} L${w * .01} ${wy + wh}Z`];
  wins.forEach((d, i) => { s += `<path d="${d}" fill="${o.lit ? '#f6b858' : glass}" stroke="${INK}" stroke-width="${Math.max(2, w / 140)}"/>`; });
  if (o.drv !== 0) { s += hwDrv(w * .11, wy + wh * .52, wh * .34, o.wake ? 'wake' : 'frozen', seed); if (seed % 2) s += hwDrv(-w * .17, wy + wh * .55, wh * .3, o.wake ? 'wake' : 'frozen', seed + 1); }
  wins.forEach(d => { if (!o.wake && !o.lit) s += `<path d="${d}" fill="#e8f6fd" opacity=".26"/>`; });
  if (!o.wake) s += `<path d="M${w * .05} ${wy + wh} l${w * .05} ${-wh * .4} M${w * .08} ${wy + wh} l${w * .08} ${-wh * .2} M${-w * .3} ${wy + wh} l${w * .06} ${-wh * .35}" stroke="#f6fdff" stroke-width="${Math.max(2, w / 150)}" opacity=".8"/>`;
  s += `<path d="M${-w * .32} ${-h * .99} Q${-w * .2} ${-h * 1.12} ${-w * .02} ${-h * 1.05} Q${w * .14} ${-h * 1.13} ${w * .27} ${-h * .98} L${w * .24} ${-h * .95} L${-w * .3} ${-h * .95}Z" fill="${snow}" stroke="${INK}" stroke-width="${Math.max(2, w / 110)}"/>`;
  s += `<path d="M${w * .37} ${-h * .62} Q${w * .43} ${-h * .68} ${w * .47} ${-h * .55}Z M${-w * .48} ${-h * .57} Q${-w * .43} ${-h * .68} ${-w * .37} ${-h * .61}Z" fill="${snow}" stroke="${INK}" stroke-width="${Math.max(2, w / 160)}"/>`;
  s += `<rect x="${w * .455}" y="${-h * .48}" width="${w * .035}" height="${h * .12}" fill="${o.lights ? '#fff2a8' : '#cfd6da'}" stroke="${INK}" stroke-width="3"/><rect x="${-w * .492}" y="${-h * .48}" width="${w * .03}" height="${h * .12}" fill="#c33a2f" stroke="${INK}" stroke-width="3"/>`;
  [-w * .3, w * .3].forEach(wx => { s += `<circle cx="${wx}" cy="${-h * .17}" r="${h * .19}" fill="#17181c" stroke="${INK}" stroke-width="${Math.max(3, w / 100)}"/><circle cx="${wx}" cy="${-h * .17}" r="${h * .08}" fill="#8a9098" stroke="${INK}" stroke-width="2"/>`; });
  s += `<path d="M${-w * .54} 0 Q${-w * .3} ${-h * .12} ${-w * .06} 0 Q${w * .2} ${-h * .09} ${w * .54} 0Z" fill="${snow}" stroke="${INK}" stroke-width="3"/>`;
  return s + `</g>`; }
// front view (windshield facing us); (x,y) = bottom centre
function hwFront(x, y, w, ci, L, o = {}) { const n = kN(L), snow = n ? '#b4c2dc' : '#fbfdff', sw = Math.max(1.5, w / 80), seed = o.seed || 1; let s = `<g transform="translate(${x} ${y})">`;
  s += `<ellipse cx="0" cy="${-w * .03}" rx="${w * .56}" ry="${w * .07}" fill="#000" opacity=".25"/>`;
  s += `<rect x="${-w * .46}" y="${-w * .17}" width="${w * .14}" height="${w * .16}" rx="${w * .03}" fill="#17181c" stroke="${INK}" stroke-width="${sw}"/><rect x="${w * .32}" y="${-w * .17}" width="${w * .14}" height="${w * .16}" rx="${w * .03}" fill="#17181c" stroke="${INK}" stroke-width="${sw}"/>`;
  s += `<path d="M${-w * .37} ${-w * .44} L${-w * .28} ${-w * .75} Q0 ${-w * .8} ${w * .28} ${-w * .75} L${w * .37} ${-w * .44}Z" fill="${HWC[ci % 8]}" stroke="${INK}" stroke-width="${sw}"/>`;
  const glass = `M${-w * .31} ${-w * .46} L${-w * .24} ${-w * .7} L${w * .24} ${-w * .7} L${w * .31} ${-w * .46}Z`;
  s += `<path d="${glass}" fill="${o.lit ? '#f6b858' : n ? '#243a58' : '#a8c4d6'}" stroke="${INK}" stroke-width="${sw * .7}"/>`;
  if (o.drv !== 0) { s += hwDrv(-w * .12, -w * .57, w * .075, o.wake ? 'wake' : 'frozen', seed); if (seed % 3 === 0) s += hwDrv(w * .13, -w * .565, w * .065, o.wake ? 'wake' : 'frozen', seed + 1); }
  if (o.empty) s += `<path d="${glass}" fill="#101622" opacity=".72"/>`;
  else if (!o.wake && !o.lit) s += `<path d="${glass}" fill="#e8f6fd" opacity=".24"/>`;
  s += `<path d="M${-w * .5} ${-w * .12} L${-w * .49} ${-w * .36} Q${-w * .46} ${-w * .46} ${-w * .34} ${-w * .46} L${w * .34} ${-w * .46} Q${w * .46} ${-w * .46} ${w * .49} ${-w * .36} L${w * .5} ${-w * .12}Z" fill="${HWC[ci % 8]}" stroke="${INK}" stroke-width="${sw}"/>`;
  [-1, 1].forEach(d => { s += (o.lit ? `<circle cx="${d * w * .36}" cy="${-w * .29}" r="${w * .2}" fill="#fff2a8" opacity=".3"/>` : '') + `<ellipse cx="${d * w * .36}" cy="${-w * .29}" rx="${w * .085}" ry="${w * .05}" fill="${o.lit ? '#fff8c8' : '#cfd6da'}" stroke="${INK}" stroke-width="${sw * .6}"/>`; });
  s += `<rect x="${-w * .18}" y="${-w * .3}" width="${w * .36}" height="${w * .1}" rx="${w * .02}" fill="#2a2c30" stroke="${INK}" stroke-width="${sw * .6}"/>`;
  s += `<path d="M${-w * .29} ${-w * .74} Q${-w * .15} ${-w * .87} 0 ${-w * .81} Q${w * .16} ${-w * .88} ${w * .29} ${-w * .74} Q0 ${-w * .78} ${-w * .29} ${-w * .74}Z" fill="${snow}" stroke="${INK}" stroke-width="${sw * .8}"/><path d="M${-w * .44} ${-w * .43} Q0 ${-w * .52} ${w * .44} ${-w * .43} Q0 ${-w * .45} ${-w * .44} ${-w * .43}Z" fill="${snow}" stroke="${INK}" stroke-width="${sw * .5}"/>`;
  return s + `</g>`; }
// coach seen head-on, engine running, every window lit
function hwBusFront(x, y, w) { let s = `<g transform="translate(${x} ${y})"><ellipse cx="0" cy="${-w * .45}" rx="${w * 1.5}" ry="${w * 1.05}" fill="#ffb840" opacity=".2"/><ellipse cx="0" cy="${-w * .45}" rx="${w * .95}" ry="${w * .75}" fill="#ffd060" opacity=".28"/>`;
  s += `<rect x="${-w * .46}" y="${-w * 1.02}" width="${w * .92}" height="${w * .96}" rx="${w * .1}" fill="#f2b824" stroke="${INK}" stroke-width="${w / 40}"/><rect x="${-w * .38}" y="${-w * .88}" width="${w * .76}" height="${w * .38}" rx="${w * .04}" fill="#fff0b0" stroke="${INK}" stroke-width="${w / 55}"/><path d="M0 ${-w * .88} v${w * .38}" stroke="${INK}" stroke-width="${w / 60}"/>`;
  [-1, 1].forEach(d => s += `<circle cx="${d * w * .3}" cy="${-w * .24}" r="${w * .26}" fill="#fff4b0" opacity=".45"/><circle cx="${d * w * .3}" cy="${-w * .24}" r="${w * .085}" fill="#fffce0" stroke="${INK}" stroke-width="${w / 60}"/>`);
  s += `<rect x="${-w * .17}" y="${-w * .34}" width="${w * .34}" height="${w * .1}" fill="#20242a"/><path d="M${-w * .5} ${-w * 1.0} Q${-w * .2} ${-w * 1.16} 0 ${-w * 1.07} Q${w * .24} ${-w * 1.17} ${w * .5} ${-w * 1.0}Z" fill="#fbfdff" stroke="${INK}" stroke-width="${w / 55}"/>`;
  return s + `</g>`; }
// coach, side view; (x,y) = centre ground
function hwCoach(x, y, w, L, o = {}) { const n = kN(L), h = w * .36; let s = `<g transform="translate(${x} ${y})">`;
  if (o.lit) s += `<ellipse cx="0" cy="${-h * .6}" rx="${w * .62}" ry="${h * .8}" fill="#ffb048" opacity=".18"/>`;
  s += `<rect x="${-w / 2}" y="${-h}" width="${w}" height="${h * .86}" rx="${w * .03}" fill="#d9a326" stroke="${INK}" stroke-width="8"/><rect x="${-w / 2}" y="${-h * .46}" width="${w}" height="${h * .09}" fill="#20242a"/>`;
  for (let k = 0; k < 6; k++) s += `<rect x="${-w / 2 + w * .04 + k * w * .128}" y="${-h * .88}" width="${w * .11}" height="${h * .34}" rx="10" fill="${o.lit ? '#f8c470' : n ? '#223654' : '#a8c4d6'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="${w * .29}" y="${-h * .88}" width="${w * .17}" height="${h * .72}" rx="10" fill="${o.lit ? '#f8c470' : '#2a3a50'}" stroke="${INK}" stroke-width="6"/><path d="M${w * .375} ${-h * .88} v${h * .72}" stroke="${INK}" stroke-width="5"/>`;
  s += TM(-w * .12, -h * .23, h * .1, 'SCHOOL SERVICE 26', '#20242a', 900, 'middle');
  s += `<path d="M${-w / 2 - 6} ${-h} Q${-w * .3} ${-h * 1.14} 0 ${-h * 1.04} Q${w * .3} ${-h * 1.13} ${w / 2 + 6} ${-h} L${w / 2} ${-h * .97} L${-w / 2} ${-h * .97}Z" fill="${n ? '#b4c2dc' : '#fbfdff'}" stroke="${INK}" stroke-width="6"/>`;
  [-w * .32, w * .17].forEach(wx => s += `<circle cx="${wx}" cy="${-h * .13}" r="${h * .15}" fill="#17181c" stroke="${INK}" stroke-width="7"/><circle cx="${wx}" cy="${-h * .13}" r="${h * .06}" fill="#8a9098" stroke="${INK}" stroke-width="3"/>`);
  s += `<rect x="${-w / 2 - 26}" y="${-h * .22}" width="30" height="16" fill="#4a4a50" stroke="${INK}" stroke-width="4"/>`;
  return s + `</g>`; }
function hwRock(L) { const n = kN(L); return `<path d="M1500 1080 L1560 620 L1660 500 L1720 300 L1920 160 V1080Z" fill="${n ? '#1c2232' : '#5a6272'}" stroke="${INK}" stroke-width="7"/><path d="M1660 500 l60 -40 l30 60 M1720 300 l80 20 M1600 760 l100 -40" stroke="${n ? '#8ea0bc' : '#f4f8fb'}" stroke-width="16" fill="none" stroke-linecap="round"/>`; }
function hwRail(y, L) { let s = `<path d="M0 ${y} H1920" stroke="${INK}" stroke-width="20"/><path d="M0 ${y} H1920" stroke="${kN(L) ? '#6a7690' : '#aab4bc'}" stroke-width="11"/>`; for (let x = 40; x < 1920; x += 150) s += `<path d="M${x} ${y} v44" stroke="${INK}" stroke-width="12"/>`; return s; }

// ----- looking down the highway: windshields toward us -----
function hwRoad(L, o = {}) { const n = kN(L); let s = sSky(L) + (n ? `<circle cx="1560" cy="130" r="50" fill="#dfe8f4" opacity=".85"/>` : '');
  s += pines(0, 760, 520, .45, 16, 21, L) + pines(1240, 1920, 520, .45, 14, 51, L);
  s += snowGround(480, L, 9);
  s += `<path d="M940 478 L1060 478 L2160 1080 L-160 1080Z" fill="${n ? '#2a3142' : '#7a828c'}" stroke="${INK}" stroke-width="7"/><path d="M980 480 L560 1080 M1020 480 L1400 1080" stroke="#e8d890" stroke-width="6" stroke-dasharray="40 34" opacity=".55"/>`;
  s += pines(-60, 330, 680, .95, 4, 71, L) + pines(1640, 1980, 690, 1, 4, 91, L);
  const Z0 = o.near || 1.2;
  for (let i = 15; i >= 0; i--) { const z = Z0 + i * .42 + i * i * .035, k = 1 / z, y = 470 + 720 * k;
    [-1, 1, 0].forEach(l => { const x = 1000 + l * 650 * k + (rnd(i * 3 + l + 5) - .5) * 40 * k, idx = i * 3 + l + 4;
      const lit = o.lit && i === 3 && l === 0;
      if (lit) { s += hwBusFront(x, y, 560 * k); return; }
      if (o.open) { const w = 470 * k, d = (idx % 2 ? 1 : -1); s += `<path d="M${x + d * w * .44} ${y - w * .72} L${x + d * w * .8} ${y - w * .66} L${x + d * w * .82} ${y - w * .16} L${x + d * w * .46} ${y - w * .1}Z" fill="${HWC[idx % 8]}" stroke="${INK}" stroke-width="${Math.max(2, w / 55)}"/><path d="M${x + d * w * .5} ${y - w * .64} L${x + d * w * .74} ${y - w * .6} L${x + d * w * .75} ${y - w * .44} L${x + d * w * .5} ${y - w * .46}Z" fill="#dfeef8" stroke="${INK}" stroke-width="${Math.max(1.5, w / 90)}"/>`; }
      s += hwFront(x, y + (l === 0 ? 0 : 6 * k), 470 * k, idx % 8, L, { seed: idx + 1, wake: (o.wake && (i + l + 9) % 3 !== 0) || false, drv: o.open ? 0 : 1, empty: o.open }); }); }
  if (o.open) for (let j = 0; j < 46; j++) { const u = rnd(j + 4), k = 1 / (1.15 + u * u * 5), y = 470 + 760 * k, x = 1000 + (j % 2 ? 1 : -1) * 325 * k + (rnd(j + 14) - .5) * 90 * k; s += `<ellipse cx="${x}" cy="${y}" rx="${17 * k}" ry="${27 * k}" fill="#1d2b44"/><ellipse cx="${x + 46 * k}" cy="${y - 40 * k}" rx="${17 * k}" ry="${27 * k}" fill="#1d2b44"/>`; }
  return s; }
ENV.hwx = L => hwRoad(L); ENV.hwxl = L => hwRoad(L, { lit: 1 }); ENV.hwxw = L => hwRoad(L, { wake: 1 }); ENV.hwxo = L => hwRoad(L, { open: 1 });
// foreground car roof under the hero (the thumbnail look)
ENV.hwxc = L => hwRoad(L, { lit: 1 }) + hwCar(360, 1230, 880, 2, L, { drv: 0, seed: 3 });

// ----- side-on roof stage: actors stand at y = 800 -----
function hwSide(L, o = {}) { let s = sSky(L) + (kN(L) ? `<circle cx="300" cy="150" r="48" fill="#dfe8f4" opacity=".85"/>` : '') + pines(0, 1920, 600, .55, 26, 13, L) + snowGround(590, L, 5) + hwRail(600, L);
  for (let r = 0; r < 2; r++) { const y = 690 + r * 90, w = 210 + r * 80; for (let i = 0; i < 11 - r * 3; i++) s += hwCar(60 + i * (w * 1.08) + r * 90, y, w, i * 3 + r * 5, L, { seed: i + r * 7 + 1, wake: o.wake && (i + r) % 2 === 0 }); s += `<rect x="0" y="${y - 120}" width="1920" height="130" fill="${kN(L) ? '#1a2a48' : '#e6edf2'}" opacity="${.18 - r * .06}"/>`; }
  s += `<rect y="900" width="1920" height="180" fill="${kN(L) ? '#2c3a5a' : '#d4e0ea'}"/>`;
  if (o.coach) s += hwCoach(1360, 900, 900, L, { lit: o.coach === 2 });
  [[300, 1, 2], [960, 6, 5], [1620, 4, 8]].forEach(([x, c, sd], i) => s += hwCar(x, 1052, 600, c, L, { seed: sd, wake: o.wake }));
  return s; }
ENV.hwr = L => hwSide(L); ENV.hwrw = L => hwSide(L, { wake: 1 }); ENV.hwrb = L => hwSide(L, { coach: 2 }); ENV.hwrbd = L => hwSide(L, { coach: 1 });
// ----- the coach with its engine on, frozen cars crowded around it; ground y=1000 -----
function hwBusView(L, o = {}) { let s = sSky(L) + pines(0, 1920, 600, .55, 26, 33, L) + snowGround(590, L, 7) + hwRail(600, L);
  for (let i = 0; i < 9; i++) s += hwCar(100 + i * 230, 730, 220, i * 3, L, { seed: i + 2, wake: o.wake && i % 2 === 0 });
  s += hwCoach(960, 930, 1180, L, { lit: o.lit });
  s += hwCar(170, 1075, 520, 3, L, { seed: 5, wake: o.wake }) + hwCar(1790, 1075, 520, 0, L, { seed: 8, wake: o.wake });
  return s; }
ENV.hwb = L => hwBusView(L, { lit: 1 }); ENV.hwbw = L => hwBusView(L, { lit: 1, wake: 1 }); ENV.hwbd = L => hwBusView(L);

// ----- one windshield, very close -----
function hwWin(L, o = {}) { const n = kN(L); let s = `<rect width="1920" height="1080" fill="${HWC[o.ci || 1]}"/>`;
  const g = 'M300 190 Q960 110 1620 190 L1820 860 Q960 930 100 860Z';
  s += `<path d="${g}" fill="${n ? '#1c3050' : '#8fb2c8'}" stroke="${INK}" stroke-width="22"/>`;
  s += `<rect x="1180" y="200" width="300" height="420" rx="60" fill="#2a2c34" stroke="${INK}" stroke-width="8"/>`;
  s += lkHead(800, 480, 2.5, o.wake ? 1 : 0, o.wake ? 8 : -3);
  s += `<path d="M430 900 Q800 600 1180 900" fill="none" stroke="${INK}" stroke-width="64"/><path d="M430 900 Q800 600 1180 900" fill="none" stroke="#33353c" stroke-width="44"/>`;
  s += snowHand(560, 800, -62, 1.25, 0, 1, { still: 1, frost: !o.wake }) + snowHand(1070, 800, -118, 1.25, 0, 2, { still: 1, frost: !o.wake });
  s += `<path d="${g}" fill="#cfe8f8" opacity="${o.wake ? .06 : .22}"/>`;
  for (let k = 0; k < 30; k++) { const left = k % 2, fx = left ? 130 + rnd(k) * 80 : 1790 - rnd(k) * 80, fy = 220 + rnd(k + 3) * 620, dx = (left ? 1 : -1) * (60 + rnd(k + 7) * (o.wake ? 80 : 230)), dy = (rnd(k + 11) - .5) * 160;
    s += `<path d="M${fx} ${fy} l${dx} ${dy} M${fx} ${fy} l${dx * .7} ${dy - 50} M${fx} ${fy} l${dx * .5} ${dy + 60}" stroke="#f6fdff" stroke-width="7" fill="none" opacity=".75" stroke-linecap="round"/>`; }
  s += `<path d="M300 190 Q960 110 1620 190 Q960 190 300 190Z M200 90 Q960 -10 1720 90 Q1750 170 1620 180 Q960 100 300 180 Q170 170 200 90Z" fill="${n ? '#b4c2dc' : '#fbfdff'}" stroke="${INK}" stroke-width="9"/>`;
  s += `<path d="M0 930 Q960 990 1920 930 V1080 H0Z" fill="${HWC[o.ci || 1]}" stroke="${INK}" stroke-width="10"/><path d="M560 900 L1180 800 M1300 900 L1700 760" stroke="${INK}" stroke-width="14"/>`;
  return s; }
ENV.hww = L => hwWin(L); ENV.hwww = L => hwWin(L, { wake: 1, ci: 0 }); ENV.hww2 = L => hwWin(L, { ci: 4 });
// ----- a frosted window with a star drawn by a small finger -----
function hwStarView(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#2a3446"/><rect x="180" y="90" width="1560" height="880" rx="90" fill="#cfe2f0" stroke="${INK}" stroke-width="22"/>`;
  for (let k = 0; k < 240; k++) s += `<circle cx="${220 + rnd(k) * 1480}" cy="${130 + rnd(k + 5) * 800}" r="${3 + rnd(k + 9) * 12}" fill="#fff" opacity="${.35 + rnd(k + 2) * .4}"/>`;
  const star = (x, y, r, sw) => { let d = ''; for (let i = 0; i <= 5; i++) { const a = -Math.PI / 2 + i * Math.PI * 4 / 5; d += (i ? 'L' : 'M') + (x + r * Math.cos(a)) + ' ' + (y + r * Math.sin(a)); } return `<path d="${d}" fill="none" stroke="#2a4260" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"/>`; };
  s += star(900, 530, 250, 40);
  [[1420, 740, 1], [1510, 660, .8]].forEach(([x, y, k]) => { s += `<g transform="translate(${x} ${y}) scale(${k})" fill="#3a5474" opacity=".85"><ellipse cx="0" cy="20" rx="38" ry="46"/>` + [[-36, -34], [-12, -48], [14, -48], [38, -32]].map(([a, b]) => `<ellipse cx="${a}" cy="${b}" rx="11" ry="22"/>`).join('') + `</g>`; });
  if (o.many) s += star(420, 300, 90, 22) + star(1380, 320, 120, 26) + star(500, 760, 70, 18);
  return s; }
ENV.hwstar = L => hwStarView(L); ENV.hwstars = L => hwStarView(L, { many: 1 });
// ----- trunks -----
function hwTrunk(L, o = {}) { let s = `<rect width="1920" height="1080" fill="${kN(L) ? '#26324e' : '#c4d2de'}"/>`;
  s += `<path d="M300 170 L1620 170 L1700 400 L220 400Z" fill="${HWC[o.ci || 3]}" stroke="${INK}" stroke-width="12"/><path d="M360 215 L1560 215 L1610 365 L310 365Z" fill="#2a2c34" stroke="${INK}" stroke-width="7"/><path d="M280 170 Q960 90 1640 170 Z" fill="#fbfdff" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M220 400 L1700 400 L1780 1000 L140 1000Z" fill="${HWC[o.ci || 3]}" stroke="${INK}" stroke-width="12"/><path d="M320 450 L1600 450 L1660 900 L260 900Z" fill="#14161c" stroke="${INK}" stroke-width="8"/>`;
  if (o.food) { s += R(380, 600, 300, 240, '#c9a46a', 8) + TM(530, 740, 40, 'SNACKS', '#4a3018', 900, 'middle');
    for (let i = 0; i < 5; i++) s += `<g transform="translate(${770 + i * 120} 760)">${icon('can', 0, 0, 1.3)}</g>`;
    for (let i = 0; i < 4; i++) s += R(1320 + (i % 2) * 20, 560 + i * 66, 220, 48, ['#6a3a22', '#8a2f2a', '#6a3a22', '#2f4f7e'][i], 6);
    for (let i = 0; i < 4; i++) s += `<g transform="translate(${800 + i * 110} 590)">${icon('bottle', 0, 0, 1.2)}</g>`; }
  else { [[480, 780, -12], [760, 640, 24], [1100, 800, 8], [1380, 700, -30], [940, 740, 48], [620, 860, 60]].forEach(([x, y, a], i) => s += `<g transform="translate(${x} ${y}) rotate(${a})"><path d="M-70 -24 l40 -8 l20 18 l50 -12 l24 30 l-60 14 l-30 -10 l-40 8Z" fill="${['#c33a2f', '#c8ccd2', '#e8c862'][i % 3]}" stroke="${INK}" stroke-width="5"/></g>`);
    s += `<path d="M1250 520 l190 36 l-14 40 l-180 -40Z" fill="#8a6a4a" stroke="${INK}" stroke-width="6"/>`; }
  return s; }
ENV.hwtf = L => hwTrunk(L, { food: 1 }); ENV.hwte = L => hwTrunk(L, { ci: 1 });
// ----- between two cars, down on the road -----
ENV.hwf = L => { const n = kN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#1a2640' : '#aebfce'}"/>` + hwCar(60, 860, 900, 0, L, { seed: 2 }) + hwCar(1880, 860, 900, 4, L, { seed: 5 }) + snowGround(790, L, 13);
  [[760, 900], [1080, 950], [900, 1000]].forEach(([x, y]) => s += `<ellipse cx="${x}" cy="${y}" rx="120" ry="34" fill="${n ? '#2a3a5a' : '#c4d2de'}"/>`);
  s += `<g transform="translate(1300 900) rotate(-10)"><circle cx="0" cy="0" r="66" fill="#aebcc4" stroke="${INK}" stroke-width="7"/><circle cx="-22" cy="-10" r="13" fill="#2a343a"/><circle cx="22" cy="-10" r="13" fill="#2a343a"/><circle cx="-22" cy="-10" r="4" fill="#e8f0f4"/><circle cx="22" cy="-10" r="4" fill="#e8f0f4"/><path d="M-40 -44 l16 10 M34 -48 l-12 16" stroke="#fff" stroke-width="7"/></g>`;
  s += `<path d="M1150 990 Q1190 900 1260 922 Q1320 890 1370 924 Q1450 910 1480 992 Q1320 1030 1150 990Z" fill="${n ? '#3a4e72' : '#e4edf4'}" stroke="${INK}" stroke-width="6"/>`;
  return s; };
// ----- inside Rosa's sleeper cab -----
function hwCabView(L) { const n = kN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3a2e34' : '#6a5660'}"/>`;
  s += `<clipPath id="hwcw${_sb}"><rect x="520" y="150" width="880" height="420" rx="60"/></clipPath><g clip-path="url(#hwcw${_sb++})">` + sSky(L) + snowGround(420, L, 3);
  for (let r = 0; r < 3; r++) for (let i = 0; i < 7 - r; i++) s += hwFront(560 + i * (140 + r * 30) + r * 30, 440 + r * 66, 100 + r * 40, i + r * 3, L, { seed: i + r + 1 });
  s += `</g><rect x="520" y="150" width="880" height="420" rx="60" fill="none" stroke="${INK}" stroke-width="26"/>`;
  for (let k = 0; k < 16; k++) { const left = k % 2, fx = left ? 540 : 1380, fy = 180 + rnd(k) * 360; s += `<path d="M${fx} ${fy} l${(left ? 1 : -1) * (30 + rnd(k + 4) * 90)} ${(rnd(k + 8) - .5) * 70}" stroke="#f6fdff" stroke-width="7" opacity=".85"/>`; }
  s += R(40, 280, 380, 40, '#2a2028', 8) + R(60, 190, 130, 90, '#8a6a48', 6) + R(210, 210, 90, 70, '#4a7aa8', 6) + `<rect x="1520" y="180" width="300" height="220" fill="#f4efe6" stroke="${INK}" stroke-width="8"/><circle cx="1670" cy="260" r="46" fill="#fbfaf6" stroke="${INK}" stroke-width="6"/><path d="M1600 380 q70 -90 140 0" fill="#2f5a7a" stroke="${INK}" stroke-width="6"/>`;
  s += R(0, 880, 1920, 200, '#4a3a42', 8) + R(60, 820, 700, 80, '#2f4f7e', 8, 'rx="30"') + R(1180, 830, 680, 70, '#8a2f2a', 8, 'rx="30"');
  return s; }
ENV.hwcab = L => hwCabView(L);
// ----- inside the coach -----
function hwBusIn(L, o = {}) { const n = kN(L); let s = `<rect width="1920" height="1080" fill="${o.warm ? '#8a6a44' : '#34405c'}"/><rect width="1920" height="110" fill="${o.warm ? '#5a4430' : '#222a3e'}" stroke="${INK}" stroke-width="6"/>`;
  for (let i = 0; i < 4; i++) { const x = 80 + i * 470; s += `<rect x="${x}" y="190" width="390" height="330" rx="40" fill="${o.warm ? '#5a7490' : '#22385a'}" stroke="${INK}" stroke-width="14"/>`; for (let k = 0; k < 30; k++) s += `<circle cx="${x + 30 + rnd(k + i * 40) * 330}" cy="${220 + rnd(k + i * 40 + 7) * 270}" r="${3 + rnd(k) * 8}" fill="#eaf6fd" opacity="${o.warm ? .25 : .6}"/>`; }
  s += `<path d="M0 150 H1920" stroke="#c8ccd2" stroke-width="12"/>`;
  for (let i = 0; i < 6; i++) { const x = 20 + i * 330; s += R(x, 650, 260, 260, '#2f5f86', 8, 'rx="46"') + R(x + 24, 676, 212, 90, '#c33a2f', 5, 'rx="26"') + `<path d="M${x + 60} 790 V900 M${x + 130} 790 V900 M${x + 200} 790 V900" stroke="#e3b43a" stroke-width="12" stroke-dasharray="22 18"/><path d="M${x + 40} 650 q90 -46 180 0" fill="none" stroke="${INK}" stroke-width="16"/>`; }
  s += R(0, 900, 1920, 180, '#3a3c44', 8) + `<path d="M0 990 H1920" stroke="#5a5e66" stroke-width="60"/>`;
  if (o.warm) s += `<circle cx="960" cy="800" r="700" fill="#ffb048" opacity=".16"/>`;
  return s; }
ENV.hwbi = L => hwBusIn(L, { warm: 1 }); ENV.hwbic = L => hwBusIn(L);
// ----- tunnel gate at the top of the road; ground y=940 -----
function hwPortal(L) { const n = kN(L); let s = sSky(L) + `<path d="M0 1080 V420 L200 300 L430 330 L620 150 L960 90 L1300 170 L1480 330 L1720 280 L1920 430 V1080Z" fill="${n ? '#222a3c' : '#6a7282'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M200 300 l150 60 M620 150 l120 90 M960 90 l-80 100 M1300 170 l-110 80 M1480 330 l140 20" stroke="${n ? '#8ea0bc' : '#f4f8fb'}" stroke-width="26" fill="none" stroke-linecap="round"/>`;
  s += `<path d="M520 940 V520 Q520 300 960 300 Q1400 300 1400 520 V940Z" fill="${n ? '#5a606c' : '#9aa0aa'}" stroke="${INK}" stroke-width="10"/><path d="M590 940 V540 Q590 370 960 370 Q1330 370 1330 540 V940Z" fill="#14161c" stroke="${INK}" stroke-width="9"/>`;
  s += TM(960, 354, 40, 'KARNER TUNNEL · 4.1 km', '#14161c', 900, 'middle') + C(1450, 560, 22, '#c33a2f', 5) + pines(0, 380, 940, .8, 4, 27, L) + pines(1560, 1920, 940, .8, 4, 47, L);
  s += snowGround(940, L, 15);
  return s; }
ENV.hwg = L => hwPortal(L);
// ----- inside the tunnel, looking back out -----
ENV.hwtun = L => { let s = `<rect width="1920" height="1080" fill="#2a241e"/>`;
  s += `<path d="M120 1080 V420 Q160 40 960 40 Q1760 40 1800 420 V1080Z" fill="#3e352a" stroke="${INK}" stroke-width="10"/><path d="M330 1000 V460 Q370 170 960 170 Q1550 170 1590 460 V1000Z" fill="#4e4234" stroke="${INK}" stroke-width="8"/>`;
  [[200, 330], [1720, 330], [420, 140], [1500, 140]].forEach(([x, y]) => s += `<circle cx="${x}" cy="${y}" r="70" fill="#ffb048" opacity=".25"/><circle cx="${x}" cy="${y}" r="22" fill="#ffd88a" stroke="${INK}" stroke-width="5"/>`);
  s += `<path d="M330 1000 H1590 L1920 1080 H0Z" fill="#3a3630" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 1; k < 8; k++) s += `<path d="M${330 + k * 157} 1000 V${k < 2 || k > 6 ? 330 : 190}" stroke="#3a3126" stroke-width="7"/>`;
  s += `<path d="M345 560 H1575" stroke="#2a241e" stroke-width="34"/><path d="M345 560 H1575" stroke="#8a7a5a" stroke-width="18"/><path d="M345 610 H1575" stroke="#8a3a2a" stroke-width="12"/>`;
  s += R(800, 240, 320, 70, '#1f7a46', 7, 'rx="10"') + TM(960, 290, 40, 'NORTH · 4 km', '#f4efe6', 900, 'middle');
  s += `<path d="M760 1060 L1100 1060" stroke="#c8a83a" stroke-width="10" stroke-dasharray="60 40"/>`;
  s += R(1350, 840, 360, 110, '#d9a326', 8, 'rx="20"') + R(1560, 750, 130, 100, '#8fb0c4', 7, 'rx="14"') + `<path d="M1370 840 V720 H1560" fill="none" stroke="${INK}" stroke-width="12"/><circle cx="1690" cy="890" r="22" fill="#fff2a8" stroke="${INK}" stroke-width="5"/>` + C(1420, 955, 42, '#17181c', 7) + C(1630, 955, 42, '#17181c', 7);
  return s; };

// ----- cards -----
function hwMapCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 100, 54, c.title || 'THE KARNER PASS', '#222', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M1920 1080 L1920 300 L1640 230 L1500 150 L1300 330 L1150 280 L900 520 L700 480 L0 930 V1080Z" fill="#cfd8de" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M120 900 Q500 760 700 700 T1500 300" fill="none" stroke="${INK}" stroke-width="40" stroke-linecap="round"/><path d="M120 900 Q500 760 700 700 T1500 300" fill="none" stroke="#8a929c" stroke-width="28" stroke-linecap="round"/>`;
  const q = clamp(p * 2, 0, 1); for (let i = 0; i < Math.floor(34 * q); i++) { const u = i / 34, x = 150 + u * 1300, y = 892 - u * 580 + Math.sin(u * 6.3) * 24; s += `<rect x="${x - 12}" y="${y - 8}" width="24" height="16" rx="4" fill="${HWC[i % 8]}" stroke="${INK}" stroke-width="3"/>`; }
  s += `<path d="M1480 330 V270 Q1530 230 1580 270 V330Z" fill="#14161c" stroke="${INK}" stroke-width="7"/>` + T(1530, 380, 36, 'TUNNEL GATE', '#c33a2f', 900) + T(250, 970, 36, 'VALLEY · −2 °C · AWAKE', '#c33a2f', 900, 'start');
  if (c.you) s += `<circle cx="980" cy="520" r="26" fill="#2a8a4a" stroke="${INK}" stroke-width="6"/>` + T(950, 470, 36, "ROSA'S TRUCK", '#1a5a30', 900, 'end') + T(1130, 560, 34, '2 km TO THE GATE', '#222', 900, 'start');
  if (c.bus) s += `<circle cx="720" cy="690" r="26" fill="#d9a326" stroke="${INK}" stroke-width="6"/>` + T(690, 640, 36, 'THE ENGINE', '#8a6200', 900, 'end') + T(800, 760, 34, '600 m BELOW YOU', '#222', 900, 'start');
  s += T(480, 260, 62, '3 LANES × 6 km', '#222', 900) + T(480, 340, 62, '≈ 3,000 CARS', '#c33a2f', 900, 'middle', `opacity="${clamp((p - .35) * 3, 0, 1)}"`);
  return s; }
function steelCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>` + T(960, 140, 58, 'SOMETHING IS WRONG', '#f1ece2', 900, 'middle', 'letter-spacing="4"');
  const q = clamp((p - .3) * 2.5, 0, 1);
  s += R(180, 260, 700, 540, '#1e3252', 8, 'rx="30"') + T(530, 370, 50, 'THE AIR', '#cfe0ec', 900) + T(530, 610, 170, '−22°', '#6ab0f0', 900);
  s += `<g opacity="${q}">` + R(1040, 260, 700, 540, '#4a2a22', 8, 'rx="30"') + T(1390, 370, 50, 'THE STEEL GATE', '#f6d8c8', 900) + T(1390, 610, 170, '−6°', '#ff9a5a', 900) + `</g>`;
  s += T(960, 920, 52, 'WHAT IS WARMING IT FROM THE OTHER SIDE?', '#ffd23a', 900, 'middle', `opacity="${clamp((p - .55) * 3, 0, 1)}"`);
  return s; }
const _cardS9 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'hwmap') return hwMapCard(c, p, t);
  if (c.t === 'steel') return steelCard(c, p, t);
  let s = _cardS9(c, p, t, dur);
  if (c.t === 'sup') s = s.replace('y="1000" font-size="38"', 'y="900" font-size="38"');
  if (c.t === 'therm') s = s.replace('x="960" y="1030" font-size="44"', 'x="1560" y="860" font-size="36"');
  return s; };
const _iconS9 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'hwkey') return g(`<circle cx="-40" cy="0" r="34" fill="none" stroke="${INK}" stroke-width="30"/><circle cx="-40" cy="0" r="34" fill="none" stroke="#c8a83a" stroke-width="18"/><path d="M-6 0 H90 M60 0 v26 M84 0 v20" stroke="${INK}" stroke-width="18" fill="none"/><path d="M-90 -70 L100 70" stroke="#c33a2f" stroke-width="16"/>`);
  if (k === 'hwroof') return g(`<path d="M-110 70 L-110 20 L-70 -20 L50 -20 L90 20 L110 26 V70Z" fill="#2f4f7e" stroke="${INK}" stroke-width="7"/><circle cx="-60" cy="70" r="22" fill="#17181c"/><circle cx="60" cy="70" r="22" fill="#17181c"/><circle cx="-10" cy="-86" r="22" fill="#f4efe6" stroke="${INK}" stroke-width="6"/><path d="M-10 -64 V-44 l-16 22 M-10 -44 l16 22" stroke="${INK}" stroke-width="9" fill="none"/>`);
  if (k === 'hwdoor') return g(`<path d="M-90 -60 L30 -80 L80 -20 V80 H-90Z" fill="#8a2f2a" stroke="${INK}" stroke-width="8"/><path d="M-70 -42 L22 -58 L56 -16 H-70Z" fill="#a8c4d6" stroke="${INK}" stroke-width="6"/><circle cx="-10" cy="-32" r="14" fill="#aebcc4" stroke="${INK}" stroke-width="4"/><rect x="30" y="8" width="30" height="12" fill="#cfd6da" stroke="${INK}" stroke-width="3"/><path d="M-110 -90 L100 96" stroke="#c33a2f" stroke-width="16"/>`);
  if (k === 'crowbar') return g(`<path d="M-40 50 L34 -40 q14 -18 30 -2" stroke="${INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-40 50 L34 -40 q14 -18 30 -2" stroke="#a8402a" stroke-width="12" fill="none" stroke-linecap="round"/>`);
  if (k === 'bar') return g(`<rect x="-44" y="-20" width="88" height="40" rx="6" fill="#6a3a22" stroke="${INK}" stroke-width="5"/><path d="M-22 -20 v40 M0 -20 v40 M22 -20 v40" stroke="#8a5a32" stroke-width="4"/>`);
  return _iconS9(k, x, y, s); };

// ----- fx: exhaust, drips, tunnel gate, warm air, crawling hands -----
function gateSVG(x, y, w, h, open) { const lift = h * open; let s = `<clipPath id="hwgc${_sb}"><path d="M${x} ${y + h} V${y + 170} Q${x} ${y} ${x + w / 2} ${y} Q${x + w} ${y} ${x + w} ${y + 170} V${y + h}Z"/></clipPath><g clip-path="url(#hwgc${_sb++})">`;
  if (open > 0) s += `<rect x="${x}" y="${y + h - lift}" width="${w}" height="${lift}" fill="#ffb860"/><rect x="${x}" y="${y + h - lift}" width="${w}" height="${lift}" fill="#fff2c8" opacity=".35"/>`;
  s += `<rect x="${x}" y="${y - lift}" width="${w}" height="${h}" fill="#7a808a" stroke="${INK}" stroke-width="10"/>`;
  for (let yy = y - lift + 56; yy < y - lift + h; yy += 56) s += `<path d="M${x} ${yy} H${x + w}" stroke="#4a5058" stroke-width="8"/>`;
  s += `<path d="M${x} ${y + h - lift - 22} H${x + w}" stroke="#e3b43a" stroke-width="30" stroke-dasharray="40 40"/><path d="M${x} ${y + h - lift} H${x + w}" stroke="${INK}" stroke-width="10"/>`;
  return s + `</g>`; }
const _fxS9 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS9(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('hwgate')) { const [a, b] = shot.g || [0, 0]; s = gateSVG(590, 370, 740, 570, a + (b - a) * ease(clamp(p, 0, 1))) + s; }
  if (!front && has('hwgin')) { const [a, b] = shot.g || [0, 0], q = a + (b - a) * ease(clamp(p, 0, 1)); // gate seen from inside: snow world below it
    let o = `<clipPath id="hwin${_sb}"><rect x="500" y="330" width="920" height="670"/></clipPath><g clip-path="url(#hwin${_sb++})">`;
    const top = 1000 - 670 * q; o += `<rect x="500" y="330" width="920" height="670" fill="#10161e"/><clipPath id="hwin2${_sb}"><rect x="500" y="${top}" width="920" height="${1000 - top}"/></clipPath><g clip-path="url(#hwin2${_sb++})"><g transform="translate(500 330) scale(.48 .62)">${shot.gview === 'open' ? hwRoad('sdusk', { open: 1, near: 1.15 }) : hwRoad('sdusk', { wake: 1, near: 1.15 })}</g></g>`;
    o += `<rect x="500" y="${330 - 670 * q}" width="920" height="670" fill="#6a707a" stroke="${INK}" stroke-width="10"/>`; for (let yy = 330 - 670 * q + 60; yy < top; yy += 60) o += `<path d="M500 ${yy} H1420" stroke="#4a5058" stroke-width="8"/>`;
    o += `<path d="M500 ${top - 20} H1420" stroke="#e3b43a" stroke-width="28" stroke-dasharray="40 40"/></g><rect x="500" y="330" width="920" height="670" fill="none" stroke="${INK}" stroke-width="16"/>`; s = o + s; }
  if (has('hwexh')) { const [x, y] = shot.ex || [960, 800], k0 = shot.ek || 1; if (front) for (let k = 0; k < 9; k++) { const ph = (t * .55 + k / 9) % 1; s += `<circle cx="${x - ph * 170 * k0 + Math.sin(k * 3 + t) * 22 * k0}" cy="${y - ph * 220 * k0}" r="${(16 + ph * 60) * k0}" fill="#e4e8ee" opacity="${.6 * (1 - ph)}"/>`; } }
  if (front && has('warmair')) { for (let k = 0; k < 16; k++) { const ph = (t * .4 + k / 16) % 1, x = 960 + (rnd(k + 3) - .5) * (500 + ph * 1500), y = 900 + ph * 170 - rnd(k + 9) * 120; s += `<circle cx="${x}" cy="${y}" r="${40 + ph * 150}" fill="#fff0da" opacity="${.38 * (1 - ph)}"/>`; } }
  if (!front && has('hwhand')) { const [x, y, sc, ang] = shot.hp || [960, 900, 1.6, -90]; const q = ease(clamp(lt / .7, 0, 1)); s += snowHand(x, y + 120 * (1 - q), ang == null ? -90 : ang, sc, t, 3, {}); }
  if (front && has('lamp')) s += `<circle cx="${(shot.lp || [960, 800])[0]}" cy="${(shot.lp || [960, 800])[1]}" r="420" fill="#ffb048" opacity="${.09 + .02 * Math.sin(t * 7)}"/>`;
  return s; };

// =====================================================================
// ===== S2E10: THE GREENHOUSE (Hochmoos alpine research station) ======
// =====================================================================
// ----- people: LIA (plant scientist), MATTEO (heat-pump engineer) -----
const _torsoS10 = torso, _hatS10 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'lia') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 40} ${h[1] + 40} L${h[0] - 40} ${h[1] + 40}Z`, '#e9efe6', 5) + `<path d="M${n[0] - 18} ${n[1] + 6} L${n[0]} ${n[1] + 46} L${n[0] + 18} ${n[1] + 6}" fill="#3f8a5a" stroke="${INK}" stroke-width="3"/><path d="M${n[0]} ${n[1] + 46} L${h[0]} ${h[1] + 38}" stroke="${INK}" stroke-width="3"/><rect x="${n[0] + 8}" y="${n[1] + 30}" width="16" height="20" fill="#3f8a5a" stroke="${INK}" stroke-width="2"/><path d="M${n[0] + 12} ${n[1] + 26} v8" stroke="#2a5aa0" stroke-width="4"/>`;
  if (kind === 'mat') return P(`M${n[0] - 36} ${n[1] + 4} L${n[0] + 36} ${n[1] + 4} L${h[0] + 38} ${h[1] + 18} L${h[0] - 38} ${h[1] + 18}Z`, '#3a4250', 5) + P(`M${n[0] - 30} ${n[1] + 8} L${n[0] - 10} ${n[1] + 8} L${h[0] - 12} ${h[1] + 16} L${h[0] - 34} ${h[1] + 16}Z M${n[0] + 30} ${n[1] + 8} L${n[0] + 10} ${n[1] + 8} L${h[0] + 12} ${h[1] + 16} L${h[0] + 34} ${h[1] + 16}Z`, '#ff8a1a', 4) + `<path d="M${n[0] - 32} ${(n[1] + h[1]) / 2 + 8} H${n[0] - 10} M${n[0] + 10} ${(n[1] + h[1]) / 2 + 8} H${n[0] + 32}" stroke="#e8f0f0" stroke-width="7"/>`;
  return _torsoS10(kind, v, ps); };
hat = function (kind, v, e) {
  const glasses = `<circle cx="-13" cy="-8" r="15" fill="none" stroke="${INK}" stroke-width="4"/><circle cx="15" cy="-8" r="15" fill="none" stroke="${INK}" stroke-width="4"/><path d="M2 -9 h0" stroke="${INK}" stroke-width="4"/>`;
  if (kind === 'lia') return `<path d="M-54 -6 Q-58 -78 0 -78 Q58 -78 54 -6 Q44 -48 0 -50 Q-44 -48 -54 -6Z" fill="#b8501e" stroke="${INK}" stroke-width="5"/><path d="M48 -18 q30 30 18 70 q-6 22 -20 34" stroke="#b8501e" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M52 20 l12 6 M56 40 l12 4 M52 60 l12 2" stroke="${INK}" stroke-width="3"/>` + (e === 'back' ? '' : glasses);
  if (kind === 'mat') return `<path d="M-52 -18 Q-52 -78 0 -78 Q52 -78 52 -18Z" fill="#5a606a" stroke="${INK}" stroke-width="5"/><path d="M-54 -18 Q0 -32 54 -18 L54 -4 Q0 -18 -54 -4Z" fill="#454a54" stroke="${INK}" stroke-width="4"/>` + (e === 'back' ? '' : `<path d="M-46 10 Q-50 62 0 70 Q50 62 46 10 Q34 36 14 26 Q0 32 -14 26 Q-34 36 -46 10Z" fill="#2a2220" stroke="${INK}" stroke-width="4"/>`);
  return _hatS10(kind, v, e); };

const gN = L => L === 'snight' || L === 'sred' || L === 'gnight';
// tomato vine / bean pole / potato mound (x = base centre, y = soil line)
function ghVine(x, y, h, seed, o = {}) { const dead = o.dead, frost = o.frost; let s = `<path d="M${x} ${y} V${y - h}" stroke="#8a6a42" stroke-width="7"/>`;
  let d = `M${x} ${y}`; for (let k = 1; k <= 8; k++) d += ` L${x + (k % 2 ? 18 : -18)} ${y - h * k / 8}`;
  s += `<path d="${d}" stroke="${dead ? '#2a2622' : '#2e7a3a'}" stroke-width="9" fill="none" stroke-linejoin="round"/>`;
  for (let k = 0; k < 9; k++) { const lx = x + (rnd(seed + k) - .5) * 90, ly = y - h * (.08 + k * .1); s += `<ellipse cx="${lx}" cy="${ly}" rx="${26 + rnd(k + seed) * 10}" ry="13" transform="rotate(${(rnd(seed + k * 3) - .5) * 70} ${lx} ${ly})" fill="${dead ? '#2c2a24' : ['#3a9a4a', '#2e8a40', '#4aa84e'][k % 3]}" stroke="${INK}" stroke-width="3"/>`; }
  if (!o.bean) for (let k = 0; k < 4; k++) { const tx = x + (rnd(seed + k + 20) - .5) * 60, ty = y - h * (.25 + rnd(seed + k + 30) * .55); s += `<circle cx="${tx}" cy="${ty}" r="${13 + rnd(k) * 5}" fill="${dead ? '#3a1a16' : '#e0402a'}" stroke="${INK}" stroke-width="3"/>`; }
  else for (let k = 0; k < 5; k++) { const tx = x + (rnd(seed + k + 40) - .5) * 60, ty = y - h * (.2 + rnd(seed + k + 50) * .6); s += `<path d="M${tx} ${ty} q6 24 0 46" stroke="${dead ? '#2a2622' : '#7ac84a'}" stroke-width="8" fill="none" stroke-linecap="round"/>`; }
  if (frost) s += `<path d="M${x - 50} ${y - h * .5} l100 -20 M${x - 40} ${y - h * .2} l90 10" stroke="#eef8ff" stroke-width="5" opacity=".7"/>`;
  return s; }
function ghBed(x0, x1, y, o = {}) { let s = R(x0, y, x1 - x0, 90, '#7a5232', 6) + `<rect x="${x0 + 8}" y="${y + 8}" width="${x1 - x0 - 16}" height="22" fill="#4a3220"/>`;
  for (let x = x0 + 40; x < x1 - 20; x += 70) s += `<path d="M${x - 26} ${y + 4} Q${x} ${y - 30} ${x + 26} ${y + 4}" fill="${o.dead ? '#2c2a24' : '#5a9a48'}" stroke="${INK}" stroke-width="3"/>`;
  return s; }
// a frozen staff member standing in the cold store (bust/torso), seen through glass
function staffFig(x, y, sc, seed, st) { const wake = st === 'wake', coat = seed % 3 === 1 ? '#3f8a5a' : '#e9efe6'; let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<path d="M-70 180 Q-66 60 0 54 Q66 60 70 180Z" fill="${coat}" stroke="${INK}" stroke-width="6"/><path d="M-14 58 L0 100 L14 58" fill="#9ab0b8" stroke="${INK}" stroke-width="3"/>`;
  s += `<ellipse cx="0" cy="0" rx="50" ry="56" fill="${wake ? '#8f9c86' : '#b9c8d0'}" stroke="${INK}" stroke-width="6"/>`;
  s += wake ? `<circle cx="-18" cy="-6" r="20" fill="#ff2a1a" opacity=".35"/><circle cx="18" cy="-6" r="20" fill="#ff2a1a" opacity=".35"/><circle cx="-18" cy="-6" r="7" fill="#ff3a2a"/><circle cx="18" cy="-6" r="7" fill="#ff3a2a"/><ellipse cx="0" cy="26" rx="12" ry="9" fill="#1a1e20"/>`
    : `<circle cx="-18" cy="-6" r="9" fill="#2a343a"/><circle cx="18" cy="-6" r="9" fill="#2a343a"/><circle cx="-18" cy="-6" r="3" fill="#e8f0f4"/><circle cx="18" cy="-6" r="3" fill="#e8f0f4"/><path d="M-12 26 h24" stroke="${INK}" stroke-width="5"/>`;
  s += [`<path d="M-50 -14 Q-52 -60 0 -62 Q52 -60 50 -14 Q36 -40 0 -40 Q-36 -40 -50 -14Z" fill="#4a3a2e" stroke="${INK}" stroke-width="4"/>`, `<path d="M-48 -20 Q-40 -64 0 -64 Q40 -64 48 -20 Q20 -46 -48 -20Z" fill="#8a8478" stroke="${INK}" stroke-width="4"/>`, `<path d="M-50 -8 Q-56 -66 0 -66 Q56 -66 50 -8 Q46 30 38 50 Q40 -30 0 -42 Q-40 -30 -38 50 Q-46 30 -50 -8Z" fill="#c8a24a" stroke="${INK}" stroke-width="4"/>`][seed % 3];
  if (!wake) s += `<ellipse cx="0" cy="-58" rx="40" ry="10" fill="#fafdff" opacity=".9"/><path d="M-30 -30 l10 8 M24 -36 l-6 12" stroke="#fff" stroke-width="4"/>`;
  return s + `</g>`; }

// ----- the greenhouse from outside (gable end), cold store on the right -----
function ghExt(L, o = {}) { const n = gN(L); let s = o.bare ? '' : sSky(L) + (n ? `<circle cx="1660" cy="140" r="50" fill="#dfe8f4" opacity=".85"/>` : '') + pines(0, 1920, 760, .6, 22, 37, L) + snowGround(800, L, 21);
  const lit = !o.dark; const gx0 = 440, gx1 = 1300, ey = 520, py = 270, gy = 860;
  if (lit) s += `<ellipse cx="870" cy="640" rx="760" ry="420" fill="#ffb048" opacity=".18"/><ellipse cx="870" cy="640" rx="520" ry="300" fill="#ffd27a" opacity=".22"/><ellipse cx="870" cy="900" rx="700" ry="90" fill="#ffc870" opacity=".3"/>`;
  // cold store: frosted glass annex on the right, the frozen staff pressed behind it
  s += `<path d="M1300 860 V540 L1740 600 V860Z" fill="#101c30" stroke="${INK}" stroke-width="9"/>`;
  [[1370, 690, .62, 0], [1480, 700, .66, 2], [1590, 715, .6, 1], [1680, 730, .52, 3]].forEach(([x, y, sc, sd]) => s += staffFig(x, y, sc, sd, o.wake ? 'wake' : 'frozen'));
  for (let i = 0; i < 4; i++) { const x = 1300 + i * 110; s += `<path d="M${x} ${545 + i * 15} V860" stroke="#5a6470" stroke-width="9"/>`; }
  const fy2 = o.wake ? 760 : 600; s += `<path d="M1300 ${fy2} L1740 ${fy2 + 40} V860 H1300Z" fill="#eaf4fa" opacity=".72"/><path d="M1300 540 L1740 600 V640 L1300 590Z" fill="#eaf4fa" opacity=".8"/>`;
  for (let k = 0; k < 16; k++) { const x = 1310 + rnd(k + 90) * 420; s += `<path d="M${x} ${600} l7 ${16 + rnd(k) * 28} l7 ${-16 - rnd(k) * 28}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3"/>`; }
  if (o.wake || o.melt) for (let k = 0; k < 12; k++) { const x = 1320 + rnd(k + 95) * 400; s += `<path d="M${x} ${640} q6 60 0 ${110 + rnd(k) * 100}" stroke="#bfe0f6" stroke-width="7" fill="none" opacity=".85"/>`; }
  s += `<path d="M1290 540 L1750 602" stroke="${n ? '#b4c2dc' : '#fbfdff'}" stroke-width="20"/>` ;
  if (o.panelsnow != null) for (let i = 0; i < 3; i++) s += `<path d="M${40 + i * 130} 860 l90 -110 h34 l-90 110Z" fill="#20345a" stroke="${INK}" stroke-width="5"/>` + (o.panelsnow ? `<path d="M${44 + i * 130} 856 l88 -106 h30 l-88 106Z" fill="#f4f8fb"/>` : '');
  // greenhouse glass body
  const glass = lit ? '#f6c870' : (n ? '#1a2a44' : '#9ab4c8');
  s += `<path d="M${gx0} ${gy} V${ey} L870 ${py} L${gx1} ${ey} V${gy}Z" fill="${glass}" stroke="${INK}" stroke-width="10"/>`;
  if (lit) { s += `<path d="M${gx0} ${gy} V${ey} L870 ${py} L${gx1} ${ey} V${gy}Z" fill="#fff6d8" opacity=".25"/>`;
    for (let i = 0; i < 9; i++) { const x = gx0 + 60 + i * 95; s += `<path d="M${x} ${gy - 10} V${gy - 200 - (i % 3) * 40}" stroke="#3a7a3a" stroke-width="16" opacity=".55"/><circle cx="${x + 12}" cy="${gy - 120 - (i % 2) * 40}" r="12" fill="#d84a2a" opacity=".7"/>`; } }
  if (o.dead) for (let i = 0; i < 9; i++) { const x = gx0 + 60 + i * 95; s += `<path d="M${x} ${gy - 10} V${gy - 150 - (i % 3) * 30}" stroke="#1a1a18" stroke-width="14" opacity=".7"/>`; }
  for (let x = gx0 + 107; x < gx1; x += 107) { const top = x < 870 ? ey - (x - gx0) / (870 - gx0) * (ey - py) : ey - (gx1 - x) / (gx1 - 870) * (ey - py); s += `<path d="M${x} ${gy} V${top}" stroke="#e8ecee" stroke-width="7"/>`; }
  s += `<path d="M${gx0} 690 H${gx1} M${gx0} ${ey} H${gx1}" stroke="#e8ecee" stroke-width="7"/>`;
  // frost on the glass (edges), melting streaks when warm
  for (let k = 0; k < 26; k++) { const side = k % 2, fy = ey + rnd(k + 3) * 320, fx = side ? gx1 - 6 : gx0 + 6, dx = (side ? -1 : 1) * (40 + rnd(k) * 120); s += `<path d="M${fx} ${fy} l${dx} ${(rnd(k + 5) - .5) * 70} M${fx} ${fy} l${dx * .6} ${-30 - rnd(k + 2) * 40}" stroke="#f6fbff" stroke-width="5" opacity="${lit ? .35 : .7}" stroke-linecap="round"/>`; }
  if (o.melt) for (let k = 0; k < 18; k++) { const x = gx0 + 30 + rnd(k + 70) * (gx1 - gx0 - 60), y0 = ey + rnd(k + 80) * 140; s += `<path d="M${x} ${y0} q${(rnd(k) - .5) * 8} 60 0 ${120 + rnd(k + 9) * 120}" stroke="#bfe0f6" stroke-width="7" fill="none" opacity=".85"/>`; }
  s += `<path d="M${gx0 - 30} ${ey + 6} L870 ${py - 26} L${gx1 + 30} ${ey + 6} L${gx1 + 10} ${ey + 14} L870 ${py - 6} L${gx0 - 10} ${ey + 14}Z" fill="${n ? '#b4c2dc' : '#fbfdff'}" stroke="${INK}" stroke-width="6"/>`;
  s += R(810, 700, 120, 160, lit ? '#e8a850' : '#2a3448', 7) + `<path d="M870 700 V860" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M${gx0 - 40} ${gy} Q870 ${gy - 30} ${gx1 + 40} ${gy} L${gx1 + 40} ${gy + 30} H${gx0 - 40}Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="5"/>`;
  s += TM(870, 250, 28, 'HOCHMOOS ALPINE RESEARCH · 1,800 m', lit ? '#ffe8b0' : '#c8d4e6', 900, 'middle') + R(1450, 486, 320, 44, '#e8ecee', 5) + TM(1610, 518, 26, 'COLD STORE −18 °C', '#22262c', 900, 'middle');
  return s; }
ENV.gx = L => ghExt(L); ENV.gxm = L => ghExt(L, { melt: 1 }); ENV.gxw = L => ghExt(L, { melt: 1, wake: 1 }); ENV.gxd = L => ghExt(L, { dark: 1, dead: 1 }); ENV.gxs = L => ghExt(L, { panelsnow: 1 });

// ----- greenhouse interior, side-on; floor y = 1000 -----
function ghIn(L, o = {}) { const n = gN(L), cold = o.cold; let s = `<rect width="1920" height="1080" fill="${n ? '#14213a' : '#9ec0d8'}"/>`;
  // outside through the back glass: snow and pines
  s += `<g opacity=".8">` + pines(0, 1920, 640, .55, 20, 57, n ? 'snight' : 'sday') + `</g><path d="M0 640 Q500 610 960 630 T1920 620 V700 H0Z" fill="${n ? '#3a4e72' : '#e4edf4'}"/>`;
  // glass grid
  for (let x = 0; x <= 1920; x += 160) s += `<path d="M${x} 80 V880" stroke="#dfe6ea" stroke-width="9"/>`;
  s += `<path d="M0 300 H1920 M0 600 H1920" stroke="#dfe6ea" stroke-width="7"/><path d="M0 80 L960 -40 L1920 80" fill="none" stroke="#dfe6ea" stroke-width="14"/><rect y="0" width="1920" height="80" fill="#b8c4cc" opacity=".25"/>`;
  for (let k = 0; k < (cold ? 60 : 18); k++) { const x = rnd(k + 9) * 1920, y = 90 + rnd(k + 19) * 780; s += `<path d="M${x} ${y} l${(rnd(k) - .5) * 120} ${(rnd(k + 1) - .5) * 90}" stroke="#f4fbff" stroke-width="5" opacity="${cold ? .85 : .45}" stroke-linecap="round"/>`; }
  if (!cold && !o.dead) s += `<rect width="1920" height="1080" fill="#ffc870" opacity="${n ? .16 : .1}"/>`;
  // grow lamps
  for (let i = 0; i < 5; i++) { const x = 260 + i * 330; s += `<path d="M${x} 0 V120" stroke="${INK}" stroke-width="5"/>` + R(x - 70, 120, 140, 26, '#3a3e44', 5) + (o.dead || cold ? '' : `<path d="M${x - 64} 146 L${x - 150} 420 H${x + 150} L${x + 64} 146Z" fill="#ffe8a8" opacity=".14"/><rect x="${x - 62}" y="142" width="124" height="8" fill="#fff2c0"/>`); }
  // heat pump (left)
  s += R(40, 560, 300, 330, '#c8ccd0', 8, 'rx="16"') + `<circle cx="190" cy="700" r="100" fill="#3a3e44" stroke="${INK}" stroke-width="7"/>`;
  for (let k = 0; k < 6; k++) s += `<path d="M190 700 L${190 + 92 * Math.cos(k + (o.pump === 0 ? 0 : 0))} ${700 + 92 * Math.sin(k)}" stroke="#6a7078" stroke-width="12"/>`;
  s += R(80, 830, 220, 34, '#22262c', 4) + `<circle cx="280" cy="600" r="12" fill="${o.alarm ? '#ff3a2a' : o.pump === 0 ? '#3a3e44' : '#4ae07a'}" stroke="${INK}" stroke-width="3"/>` + TM(190, 852, 22, 'HEAT PUMP · 12 kW', '#e8f0f0', 900, 'middle');
  s += `<path d="M340 860 H1460" stroke="#c33a2f" stroke-width="16"/><path d="M340 884 H1460" stroke="#2a6ab0" stroke-width="16"/>`;
  // plant rows
  const ys = 880; for (let i = 0; i < 8; i++) { const x = 430 + i * 135; s += ghVine(x, ys, 430 + (i % 3) * 60, i * 7 + 3, { dead: o.dead || cold, frost: cold, bean: i % 4 === 3 }); }
  s += ghBed(380, 1460, 870, { dead: o.dead || cold });
  // cold-store door (right)
  const dx = 1500, dy = 300, dw = 340, dh = 600;
  s += R(dx - 30, dy - 70, dw + 60, dh + 70, '#8a929c', 8) + TM(dx + dw / 2, dy - 26, 30, 'COLD STORE  −18 °C', '#14161c', 900, 'middle');
  if (o.open) { s += `<rect x="${dx}" y="${dy}" width="${dw}" height="${dh}" fill="#060a12" stroke="${INK}" stroke-width="8"/>` + staffFig(dx + 120, dy + 260, .9, 2, 'wake') + staffFig(dx + 250, dy + 230, .7, 1, 'wake') + `<path d="M${dx} ${dy} L${dx - 150} ${dy + 40} V${dy + dh + 40} L${dx} ${dy + dh}Z" fill="#a9c8dc" stroke="${INK}" stroke-width="8" opacity=".95"/>`; }
  else { s += `<rect x="${dx}" y="${dy}" width="${dw}" height="${dh}" fill="#16243a" stroke="${INK}" stroke-width="8"/>`;
    for (let k = 0; k < 4; k++) s += staffFig(dx + 70 + k * 70, dy + 240 + (k % 2) * 30, .55 + (k % 2) * .1, k, o.wakeDoor && k === 1 ? 'wake' : 'frozen');
    const fr = o.fr == null ? 1 : o.fr, fy = dy + dh * (1 - fr);
    s += `<rect x="${dx}" y="${fy}" width="${dw}" height="${dy + dh - fy}" fill="#eef6fb" opacity=".78"/>`;
    for (let k = 0; k < 10; k++) s += `<path d="M${dx + rnd(k + 31) * dw} ${fy + rnd(k + 41) * (dy + dh - fy)} l${(rnd(k) - .5) * 80} ${-30 - rnd(k) * 50}" stroke="#fff" stroke-width="5" opacity=".9"/>`;
    if (o.tape) s += `<path d="M${dx - 10} ${dy + dh * (1 - o.tape)} H${dx + dw + 10}" stroke="#d83a2a" stroke-width="12"/>`;
    s += `<rect x="${dx}" y="${dy}" width="${dw}" height="${dh}" fill="none" stroke="${INK}" stroke-width="10"/>` + R(dx + dw - 40, dy + 280, 22, 90, '#5a6068', 5); }
  if (o.sacks) for (let r = 0; r < 3; r++) for (let i = 0; i < 4 - (r ? 1 : 0); i++) { const x = dx - 40 + i * 110 + r * 50, y = 900 - r * 70 - (o.sacks === 2 ? -r * 22 : 0); s += `<ellipse cx="${x + 50}" cy="${y - 34}" rx="62" ry="${o.sacks === 2 ? 26 : 38}" fill="#e4ebe8" stroke="${INK}" stroke-width="5"/>`; }
  // floor
  s += `<rect y="900" width="1920" height="180" fill="${cold ? '#c8d6e0' : '#6a5a4a'}"/><path d="M0 900 H1920" stroke="${INK}" stroke-width="8"/>`;
  if (o.water) s += `<path d="M1300 960 Q1500 930 1880 950 Q1900 1000 1700 1010 Q1400 1020 1300 960Z" fill="#6ab0e0" opacity=".55"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<path d="M${x} 900 V1080" stroke="${INK}" stroke-width="3" opacity=".3"/>`;
  return s; }
ENV.gin = L => ghIn(L); ENV.gint = L => ghIn(L, { tape: .9, fr: .9 }); ENV.gins = L => ghIn(L, { sacks: 1, dead: 1, fr: .8 });
ENV.ginw = L => ghIn(L, { sacks: 2, dead: 1, fr: .55, water: 1, alarm: 1 }); ENV.gina = L => ghIn(L, { dead: 1, fr: .3, alarm: 1, wakeDoor: 1 });
ENV.gino = L => ghIn(L, { dead: 1, open: 1, alarm: 1 }); ENV.ginc = L => ghIn(L, { cold: 1, open: 1, pump: 0 }); ENV.gind = L => ghIn(L, { dead: 1, fr: .8 });

// ----- the cold-store glass door, close; shot params: fr (frost 0..1), kern, eye, tape, sacks, seal -----
function ghDoor(L, shot, t, lt) { const fr = shot.fr == null ? 1 : shot.fr; let s = `<rect width="1920" height="1080" fill="#8a929c"/>`;
  for (let y = 0; y < 1080; y += 90) s += `<path d="M0 ${y} H1920" stroke="#7a828c" stroke-width="4"/>`;
  const x0 = 380, y0 = 70, w = 1160, h = 960;
  s += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="#0c1626" stroke="${INK}" stroke-width="18"/>`;
  s += `<clipPath id="gdc${_sb}"><rect x="${x0}" y="${y0}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#gdc${_sb++})">`;
  for (let k = 0; k < 4; k++) s += R(x0 + 40, y0 + 120 + k * 170, w - 80, 16, '#4a5a6e', 4) + Array.from({ length: 9 }, (_, i) => R(x0 + 60 + i * 118, y0 + 64 + k * 170, 90, 56, ['#6a7e92', '#5a6e82'][i % 2], 3)).join('');
  const wakeAll = shot.wall; [[560, 520, .9, 0], [1340, 500, .85, 2], [800, 430, .6, 1], [1100, 440, .62, 4], [960, 380, .45, 5], [680, 390, .45, 3]].forEach(([x, y, sc, sd]) => s += staffFig(x, y, sc, sd, wakeAll && sd < 3 ? 'wake' : 'frozen'));
  s += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="#1a3a6a" opacity=".25"/>`;
  if (shot.kern) { const ey = shot.eye || 'shut'; s += `<g transform="translate(960 700) scale(2.2)"><path d="M-90 180 Q-84 60 0 52 Q84 60 90 180Z" fill="#eef2ee" stroke="${INK}" stroke-width="5"/><path d="M-14 56 L0 110 L14 56" fill="#9ab0b8" stroke="${INK}" stroke-width="3"/><ellipse cx="0" cy="0" rx="58" ry="64" fill="${ey === 'red' ? '#8f9c86' : '#b4c4cc'}" stroke="${INK}" stroke-width="6"/>`;
    s += `<path d="M-50 18 Q-56 84 0 96 Q56 84 50 18 Q36 44 14 34 Q0 40 -14 34 Q-36 44 -50 18Z" fill="#d8dcdc" stroke="${INK}" stroke-width="4"/><path d="M-56 -20 Q-56 -66 0 -68 Q56 -66 56 -20 Q50 -46 30 -48 Q0 -40 -30 -48 Q-50 -46 -56 -20Z" fill="#c8ccd0" stroke="${INK}" stroke-width="4"/>`;
    s += `<circle cx="-20" cy="-8" r="17" fill="none" stroke="${INK}" stroke-width="4"/><circle cx="20" cy="-8" r="17" fill="none" stroke="${INK}" stroke-width="4"/>`;
    const blink = ey === 'blink' && (lt % 1.4) > .9;
    if (ey === 'shut' || blink) s += `<path d="M-30 -6 q10 6 20 0 M10 -6 q10 6 20 0" stroke="${INK}" stroke-width="4" fill="none"/>`;
    else if (ey === 'red') s += `<circle cx="-20" cy="-8" r="16" fill="#ff2a1a" opacity=".4"/><circle cx="20" cy="-8" r="16" fill="#ff2a1a" opacity=".4"/><circle cx="-20" cy="-8" r="6" fill="#ff3a2a"/><circle cx="20" cy="-8" r="6" fill="#ff3a2a"/>`;
    else s += `<circle cx="-20" cy="-8" r="8" fill="#2a343a"/><circle cx="20" cy="-8" r="8" fill="#2a343a"/><circle cx="-20" cy="-8" r="3" fill="#e8f0f4"/><circle cx="20" cy="-8" r="3" fill="#e8f0f4"/>`;
    s += `</g>`; }
  // frost layer from the bottom up to (1-fr)
  const fy = y0 + h * (1 - fr);
  s += `<rect x="${x0}" y="${fy}" width="${w}" height="${y0 + h - fy}" fill="#eef6fb" opacity="${shot.kern ? .5 : .74}"/>`;
  for (let k = 0; k < 34; k++) { const x = x0 + rnd(k + 3) * w, y = fy + rnd(k + 13) * (y0 + h - fy), l = 30 + rnd(k + 23) * 90, a = rnd(k + 33) * 6.28; s += `<path d="M${x} ${y} l${l * Math.cos(a)} ${l * Math.sin(a)} M${x} ${y} l${l * .6 * Math.cos(a + 1)} ${l * .6 * Math.sin(a + 1)}" stroke="#fff" stroke-width="4" opacity=".6" stroke-linecap="round"/>`; }
  s += `<path d="M${x0} ${fy} ` + Array.from({ length: 24 }, (_, i) => `L${x0 + (i + 1) * w / 24} ${fy + (rnd(i + 7) - .5) * 40}`).join(' ') + `" stroke="#fff" stroke-width="10" fill="none" opacity=".9"/>`;
  if (shot.melt) for (let k = 0; k < 14; k++) { const x = x0 + 40 + rnd(k + 51) * (w - 80), ph = (t * .35 + rnd(k + 61)) % 1, y = fy + 10 + ph * (h * .5); s += `<path d="M${x} ${fy} V${y}" stroke="#9fd0f2" stroke-width="7" opacity=".7"/><path d="M${x} ${y} q9 20 0 30 q-9 -10 0 -30Z" fill="#8ac4ee" stroke="${INK}" stroke-width="2"/>`; }
  if (shot.seal) { const q = Math.sin(t * 3) * 6; [0, 1, 2, 3].forEach(i => s += `<path d="M${x0 + 4} ${y0 + h - 300 + i * 34} q${46 + i * 6 + q} ${-6} ${70 + i * 8 + q} ${10}" stroke="${INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M${x0 + 4} ${y0 + h - 300 + i * 34} q${46 + i * 6 + q} ${-6} ${70 + i * 8 + q} ${10}" stroke="#8f9c86" stroke-width="13" fill="none" stroke-linecap="round"/>`); }
  s += `</g><rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="none" stroke="#5a6068" stroke-width="26"/><rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="none" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M${x0 - 6} ${y0} V${y0 + h}" stroke="#1a1a1a" stroke-width="16"/>` + (shot.seal ? `<path d="M${x0 - 6} ${y0 + h - 330} V${y0 + h - 160}" stroke="#2a2a2a" stroke-width="22" stroke-dasharray="14 10"/>` : '');
  if (shot.tape) s += `<path d="M${x0 - 20} ${y0 + h * (1 - shot.tape)} H${x0 + w + 20}" stroke="#d83a2a" stroke-width="18"/>`;
  s += R(x0 + w - 90, y0 + 420, 40, 160, '#4a5058', 6) + R(1600, 120, 230, 150, '#f4efe6', 6) + TM(1715, 175, 30, 'COLD STORE', '#22262c', 900, 'middle') + TM(1715, 235, 44, (shot.tc || '−18') + ' °C', '#2a6ab0', 900, 'middle');
  if (shot.sacks) for (let r = 0; r < 3; r++) for (let i = 0; i < 6 - r; i++) s += `<ellipse cx="${470 + i * 200 + r * 100}" cy="${1040 - r * 100}" rx="110" ry="60" fill="#e4ebe8" stroke="${INK}" stroke-width="6"/>`;
  return s; }
ENV.gdoor = L => '';

// ----- solar panels on the cold-store roof (roof surface y = 900) -----
function ghRoof(L, o = {}) { const n = gN(L); let s = sSky(L) + pines(0, 1920, 760, .5, 22, 77, L) + snowGround(780, L, 31);
  s += `<path d="M-40 900 V420 L520 120 L1080 420 V900Z" fill="#f6c870" stroke="${INK}" stroke-width="10" opacity=".95"/><path d="M-40 900 V420 L520 120 L1080 420" fill="none" stroke="#e8ecee" stroke-width="8"/>`;
  for (let x = 80; x < 1080; x += 120) s += `<path d="M${x} 900 V${x < 520 ? 420 - (x + 40) / 560 * 300 : 420 - (1080 - x) / 560 * 300}" stroke="#e8ecee" stroke-width="6"/>`;
  s += `<ellipse cx="520" cy="560" rx="560" ry="360" fill="#ffd27a" opacity=".16"/>`;
  s += R(1000, 900, 920, 180, n ? '#4a505a' : '#8a929c', 8) + `<path d="M990 900 H1930" stroke="${n ? '#8ea0bc' : '#fafdff'}" stroke-width="26"/>`;
  for (let i = 0; i < 3; i++) { const x = 1120 + i * 260; s += `<path d="M${x} 880 l170 -150 h60 l-170 150Z" fill="#20345a" stroke="${INK}" stroke-width="7"/><path d="M${x} 880 V900 M${x + 230} 730 V900" stroke="${INK}" stroke-width="8"/>`;
    const cover = o.snow ? (o.snow === 2 && i === 0 ? .2 : 1) : 0; if (cover) s += `<path d="M${x + 8} 872 l${162 * cover} ${-142 * cover} h50 l${-162 * cover} ${142 * cover}Z" fill="#f4f8fb" stroke="${INK}" stroke-width="4"/>`; }
  return s; }
ENV.groof = L => ghRoof(L, { snow: 1 }); ENV.groofc = L => ghRoof(L, { snow: 2 }); ENV.groof0 = L => ghRoof(L);

// ----- cold-store vents outside (ground y = 1000) -----
function ghVent(L, o = {}) { const n = gN(L); let s = sSky(L) + pines(1400, 1920, 760, .6, 6, 87, L);
  s += R(-20, 180, 1440, 840, n ? '#4a505a' : '#8a929c', 9);
  for (let y = 240; y < 1000; y += 110) s += `<path d="M-20 ${y} H1420" stroke="${n ? '#3e444e' : '#7a828c'}" stroke-width="5"/>`;
  s += R(420, 330, 560, 360, '#2a3038', 9); for (let k = 0; k < 9; k++) s += `<path d="M430 ${360 + k * 36} L970 ${376 + k * 36}" stroke="${o.open ? '#9aa4ae' : '#1a1e24'}" stroke-width="14"/>`;
  if (!o.open) { s += `<path d="M300 1000 Q340 520 700 470 Q1080 440 1200 1000Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="7"/><path d="M470 330 L960 340 L930 470 Q700 430 480 520Z" fill="#cfe8f6" stroke="${INK}" stroke-width="6" opacity=".95"/>`;
    for (let k = 0; k < 9; k++) s += `<path d="M${470 + k * 56} 336 l10 ${50 + rnd(k) * 80} l10 ${-50 - rnd(k) * 80}Z" fill="#dff1fb" stroke="${INK}" stroke-width="3"/>`; }
  else s += `<path d="M300 1000 Q500 860 700 840 Q1000 830 1200 1000Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-20 180 H1440 L1400 150 H20Z" fill="${n ? '#b4c2dc' : '#fbfdff'}" stroke="${INK}" stroke-width="6"/>` + TM(700, 280, 36, 'COLD STORE · AIR INTAKE', n ? '#c8d4e6' : '#22262c', 900, 'middle');
  s += snowGround(1000, L, 41).replace(/^<path/, '<path opacity=".98"');
  return s; }
ENV.gvent = L => ghVent(L); ENV.gvento = L => ghVent(L, { open: 1 });

// ----- the trail out, the greenhouse far behind (ground y = 980) -----
function ghTrail(L, o = {}) { const n = gN(L); let s = sSky(L) + `<g transform="translate(1180 520) scale(.34)">${ghExt(L, { dark: 1, dead: 1, bare: 1 })}</g>`;
  s += pines(0, 1100, 820, .7, 12, 97, L) + snowGround(840, L, 51) + `<path d="M0 1000 Q600 900 1100 870 T1920 800" stroke="${n ? '#2a3a5a' : '#c4d2de'}" stroke-width="60" fill="none"/>`;
  if (o.sled) s += `<g transform="translate(560 1010)"><path d="M-160 0 H160 Q190 0 196 -26" stroke="${INK}" stroke-width="10" fill="none"/>` + R(-150, -70, 290, 60, '#8a5a32', 6) + R(-130, -110, 110, 44, '#c9a46a', 5) + R(-10, -100, 130, 34, '#3f8a5a', 5) + TM(55, -76, 20, 'SEEDS', '#f4efe6', 900, 'middle') + `<path d="M196 -26 L380 -60" stroke="#8a6a42" stroke-width="6"/></g>`;
  return s; }
ENV.gtrail = L => ghTrail(L); ENV.gtrails = L => ghTrail(L, { sled: 1 });

// ----- handprints on the inside of the glass -----
ENV.ghands = L => { let s = `<rect width="1920" height="1080" fill="#0a1220"/>`;
  s += `<ellipse cx="1400" cy="700" rx="120" ry="60" fill="#4ae07a" opacity=".15"/><circle cx="1400" cy="700" r="16" fill="#4ae07a" stroke="${INK}" stroke-width="4"/>` + TM(1400, 760, 26, 'HEAT PUMP · ON', '#4ae07a', 900, 'middle');
  for (let i = 0; i < 6; i++) s += `<path d="M${300 + i * 260} 1080 V${640 - (i % 3) * 40}" stroke="#1a1a18" stroke-width="16"/>`;
  s += `<rect width="1920" height="1080" fill="#e8f2f8" opacity=".86"/>`;
  for (let k = 0; k < 120; k++) { const x = rnd(k + 3) * 1920, y = rnd(k + 13) * 1080, l = 40 + rnd(k + 23) * 140, a = rnd(k + 33) * 6.28; s += `<path d="M${x} ${y} l${l * Math.cos(a)} ${l * Math.sin(a)} M${x} ${y} l${l * .6 * Math.cos(a + 1)} ${l * .6 * Math.sin(a + 1)}" stroke="#fff" stroke-width="6" opacity=".9" stroke-linecap="round"/>`; }
  s += `<circle cx="1400" cy="700" r="90" fill="#4ae07a" opacity=".28"/><circle cx="1400" cy="700" r="40" fill="#7dffb0" opacity=".7"/>`;
  const hand = (x, y, sc, r) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${sc})" fill="#0e1a2c"><ellipse cx="0" cy="30" rx="58" ry="70"/>` + [[-52, -46, -18], [-20, -72, -6], [14, -74, 4], [46, -54, 16], [-78, 10, -60]].map(([a, b, rr]) => `<ellipse cx="${a}" cy="${b}" rx="15" ry="40" transform="rotate(${rr} ${a} ${b})"/>`).join('') + `<path d="M-30 100 q30 40 60 0" stroke="#0e1a2c" stroke-width="20" fill="none"/></g>`;
  s += hand(640, 520, 1.6, -8) + hand(1060, 430, 1.5, 10) + hand(860, 820, 1.2, -20);
  for (let k = 0; k < 8; k++) s += `<path d="M${600 + k * 70} ${620 + (k % 3) * 20} v${80 + rnd(k) * 120}" stroke="#bfe0f6" stroke-width="7" opacity=".8"/>`;
  s += `<path d="M0 0 H1920 V1080 H0Z M640 0 V1080 M1280 0 V1080" fill="none" stroke="#dfe6ea" stroke-width="30"/>`;
  return s; };

// ----- cards -----
function tstatCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#14171c"/>` + R(560, 160, 800, 640, '#d8dcd8', 12, 'rx="50"') + `<rect x="640" y="240" width="640" height="380" rx="20" fill="#0c1a12" stroke="${INK}" stroke-width="8"/>`;
  const q = clamp(p * 2, 0, 1), v = Math.round(c.a + (c.b - c.a) * ease(q)), hot = v > 10;
  s += `<text x="960" y="520" font-size="250" font-weight="900" fill="${hot ? '#ff6a4a' : '#7dffb0'}" text-anchor="middle" ${MONO}>${v}°</text>` + TM(680, 300, 34, 'SET POINT', '#7dffb0', 900, 'start') + TM(1240, 300, 34, c.mode || 'AUTO', c.mode && c.mode !== 'AUTO' ? '#ff6a4a' : '#7dffb0', 900, 'end');
  if (c.time) s += TM(960, 590, 40, c.time, '#9fe0b0', 900, 'middle');
  s += C(800, 710, 44, '#a8aca8', 6) + C(1120, 710, 44, '#a8aca8', 6) + T(800, 728, 50, '−', '#222', 900) + T(1120, 728, 50, '+', '#222', 900);
  if (c.note) s += T(960, 930, 52, c.note, '#ffd23a', 900, 'middle', `opacity="${clamp((p - .4) * 3, 0, 1)}"`);
  return s; }
function rosterCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#3a3430"/>` + R(560, 60, 800, 980, '#8a6a42', 10, 'rx="20"') + R(600, 130, 720, 880, '#f6f2e8', 5) + R(860, 40, 200, 70, '#9aa0a8', 7, 'rx="10"');
  s += T(960, 200, 38, 'HOCHMOOS STATION · STAFF', '#222', 900);
  const names = ['Dr. M. Kern', 'L. Brandt', 'S. Ortiz', 'T. Weber', 'P. Rossi', 'A. Haas', 'J. Novak', 'K. Lind', 'E. Moser', 'R. Fuchs', 'B. Gruber', 'N. Aydin', 'H. Steiner', 'D. Wolf', 'Andrej K. · night gardener'];
  names.forEach((nm, i) => { const y = 260 + i * 50, a = clamp(p * 18 - i * .9, 0, 1), last = i === 14;
    s += `<g opacity="${a}">` + T(650, y, 32, nm, last ? '#c33a2f' : '#333', last ? 900 : 700, 'start') + (last ? T(1260, y + 4, 44, '?', '#c33a2f', 900) : `<path d="M1240 ${y - 12} l12 12 l24 -26" stroke="#2a6ab0" stroke-width="6" fill="none"/>`) + `</g>`; });
  s += T(960, 1000, 34, '14 IN THE COLD STORE · 1 NEVER FOUND', '#c33a2f', 900, 'middle', `opacity="${clamp((p - .6) * 4, 0, 1)}"`);
  return s; }
function trendCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>` + T(960, 120, 56, c.title || 'INSIDE THE COLD STORE', '#f1ece2', 900, 'middle', 'letter-spacing="4"');
  const X = d => 260 + d * 46, Y = v => 860 - (v + 20) / 22 * 640;
  s += `<path d="M240 ${Y(-20)} H1680 M260 ${Y(-20)} V${Y(2)}" stroke="#8a96a8" stroke-width="5"/>`;
  for (let v = -20; v <= 0; v += 5) s += T(230, Y(v) + 12, 32, v + '°', '#cfd8e2', 800, 'end');
  for (let d = 1; d <= 30; d += 5) s += T(X(d), Y(-20) + 50, 30, 'D' + d, '#cfd8e2', 800);
  s += `<path d="M240 ${Y(-10)} H1680" stroke="#c33a2f" stroke-width="6" stroke-dasharray="24 14"/>` + T(1670, Y(-10) - 18, 34, 'THEY WAKE', '#ff6a4a', 900, 'end');
  const pts = c.pts || [[1, -18], [9, -15], [12, -13], [15, -11]], q = clamp(p * 1.8, 0, 1), n = Math.max(1, Math.ceil(q * pts.length));
  s += `<path d="M${pts.slice(0, n).map(([d, v]) => X(d) + ' ' + Y(v)).join(' L')}" stroke="#6ab0f0" stroke-width="12" fill="none" stroke-linejoin="round"/>`;
  pts.slice(0, n).forEach(([d, v]) => s += C(X(d), Y(v), 14, '#6ab0f0', 4));
  if (c.proj && p > .55) { const [d0, v0] = pts[pts.length - 1]; s += `<path d="M${X(d0)} ${Y(v0)} L${X(c.proj[0])} ${Y(c.proj[1])}" stroke="#ff6a4a" stroke-width="10" stroke-dasharray="20 14"/>` + C(X(c.proj[0]), Y(c.proj[1]), 18, '#ff6a4a', 5); }
  if (c.note) s += T(960, 1010, 48, c.note, '#ffd23a', 900, 'middle', `opacity="${clamp((p - .6) * 3, 0, 1)}"`);
  return s; }
const _cardS10 = cardSVG;
cardSVG = function (c, p, t, dur) {
  if (c.t === 'tstat') return tstatCard(c, p, t);
  if (c.t === 'roster') return rosterCard(c, p, t);
  if (c.t === 'trend') return trendCard(c, p, t);
  return _cardS10(c, p, t, dur); };
const _iconS10 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'gsun') return g(`<path d="M-90 70 V-10 L0 -80 L90 -10 V70Z" fill="#f6c870" stroke="${INK}" stroke-width="7"/><path d="M-50 70 V10 M0 70 V-20 M50 70 V10" stroke="#3a8a3a" stroke-width="12"/><circle cx="-10" cy="10" r="10" fill="#e0402a" stroke="${INK}" stroke-width="3"/><circle cx="40" cy="30" r="10" fill="#e0402a" stroke="${INK}" stroke-width="3"/>`);
  if (k === 'gdoor') return g(`<rect x="-60" y="-90" width="120" height="180" fill="#16243a" stroke="${INK}" stroke-width="8"/><rect x="-60" y="-10" width="120" height="100" fill="#eef6fb" opacity=".8"/><circle cx="-10" cy="-40" r="22" fill="#b9c8d0" stroke="${INK}" stroke-width="4"/><path d="M-100 -110 L100 110" stroke="#c33a2f" stroke-width="16"/>`);
  if (k === 'gline') return g(`<rect x="-70" y="-90" width="140" height="180" fill="#eef6fb" stroke="${INK}" stroke-width="8"/><rect x="-70" y="-90" width="140" height="60" fill="#16243a"/><path d="M-90 -30 H90" stroke="#d83a2a" stroke-width="14"/><path d="M0 -60 V-10" stroke="#c33a2f" stroke-width="8"/><path d="M-12 -22 L0 -8 L12 -22" stroke="#c33a2f" stroke-width="8" fill="none"/>`);
  if (k === 'potato') return g(`<ellipse cx="0" cy="0" rx="40" ry="28" fill="#c9a46a" stroke="${INK}" stroke-width="5"/><circle cx="-12" cy="-6" r="3" fill="#6a4a2a"/><circle cx="14" cy="6" r="3" fill="#6a4a2a"/>`);
  if (k === 'batt') return g(`<rect x="-60" y="-34" width="110" height="68" rx="8" fill="#e8ecee" stroke="${INK}" stroke-width="6"/><rect x="50" y="-14" width="14" height="28" fill="${INK}"/><rect x="-50" y="-24" width="60" height="48" fill="#4ae07a"/>`);
  return _iconS10(k, x, y, s); };

// ----- fx: door close-up layer, heat shimmer, frost creep -----
const _fxS10 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS10(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('gdoor')) s = ghDoor(shot.light, shot, t, lt) + s;
  if (front && has('shimmer')) for (let k = 0; k < 10; k++) { const ph = (t * .5 + k / 10) % 1; s += `<path d="M${120 + k * 180} ${1000 - ph * 700} q20 -30 0 -60 q-20 -30 0 -60" stroke="#ffe0a0" stroke-width="5" fill="none" opacity="${.35 * (1 - ph)}"/>`; }
  if (front && has('coldin')) { const q = clamp(lt / 3, 0, 1); s += `<rect width="1920" height="1080" fill="#cfe8f8" opacity="${.08 + .18 * q}"/>`; for (let k = 0; k < 30; k++) { const x = (rnd(k) * 2000 + t * 400) % 2000 - 40, y = (rnd(k + 5) * 400 + t * 260 + k * 30) % 1100; s += `<path d="M${x} ${y} l60 26" stroke="#fff" stroke-width="5" opacity=".7"/>`; } }
  return s; };
Object.assign(LIGHT, {
  gnight: t => `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".22"/><rect width="1920" height="1080" fill="#ffb048" opacity=".05"/>`,
  gday: t => `<rect width="1920" height="1080" fill="#fff0c8" opacity=".05"/>`,
});

// =====================================================================
// ===== S2E11: THE SNOWED-IN CHURCH (St. Lorenz, Larchwald) ===========
// =====================================================================
// ----- people: ODA (organist, 68), LUKA (11, her grandson; v=1 wears Anton's flat cap) -----
const _torsoS11 = torso, _hatS11 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'oda') return P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 44} ${h[1] + 46} L${h[0] - 44} ${h[1] + 46}Z`, '#5e4e6e', 5) + `<path d="M${n[0] - 40} ${n[1] + 6} Q${n[0]} ${n[1] + 60} ${n[0] + 40} ${n[1] + 6} L${n[0] + 30} ${n[1] - 4} Q${n[0]} ${n[1] + 30} ${n[0] - 30} ${n[1] - 4}Z" fill="#b8a0c8" stroke="${INK}" stroke-width="4"/>` + [0, 1, 2].map(k => `<circle cx="${n[0] + 4}" cy="${n[1] + 44 + k * ((h[1] - n[1]) / 3)}" r="4" fill="#3a2e44"/>`).join('');
  if (kind === 'luka') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 34} ${h[1] + 20} L${h[0] - 34} ${h[1] + 20}Z`, '#2a7a9a', 5) + `<path d="M${n[0] - 28} ${(n[1] + h[1]) / 2 + 4} h56" stroke="#ff8a2a" stroke-width="8"/><path d="M${n[0]} ${n[1] + 6} L${h[0]} ${h[1] + 18}" stroke="${INK}" stroke-width="3"/>`;
  return _torsoS11(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'oda') return `<path d="M-54 -4 Q-58 -74 0 -76 Q58 -74 54 -4 Q46 -44 0 -48 Q-46 -44 -54 -4Z" fill="#c9c9cf" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="-84" r="22" fill="#c9c9cf" stroke="${INK}" stroke-width="5"/>` + (e === 'back' ? '' : `<circle cx="-14" cy="-8" r="14" fill="#e8f0ff" fill-opacity=".15" stroke="${INK}" stroke-width="4"/><circle cx="16" cy="-8" r="14" fill="#e8f0ff" fill-opacity=".15" stroke="${INK}" stroke-width="4"/><path d="M0 -9 h2" stroke="${INK}" stroke-width="4"/>`);
  if (kind === 'luka') return v === 1 ? `<path d="M-56 -14 Q-54 -70 0 -72 Q54 -70 56 -14Z" fill="#5a4632" stroke="${INK}" stroke-width="5"/><path d="M-58 -14 Q0 -26 70 -8 L66 2 Q0 -14 -58 -2Z" fill="#4a3826" stroke="${INK}" stroke-width="4"/><path d="M-40 -50 l70 4" stroke="#3a2a1a" stroke-width="3"/>`
    : `<path d="M-54 -14 Q-54 -80 0 -80 Q54 -80 54 -14Z" fill="#f2c418" stroke="${INK}" stroke-width="5"/><path d="M-56 -16 Q0 -30 56 -16 L56 -4 Q0 -18 -56 -4Z" fill="#d8a810" stroke="${INK}" stroke-width="4"/><path d="M-54 -10 Q-66 20 -48 40 L-36 4Z M54 -10 Q66 20 48 40 L36 4Z" fill="#f2c418" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-88" r="12" fill="#ff8a2a" stroke="${INK}" stroke-width="4"/>`;
  return _hatS11(kind, v, e); };

const cN = L => L === 'cnight' || L === 'snight' || L === 'sred';
// a frozen church-goer, seen from the front (origin = head centre). st: frozen | wake | turn
function pewFig(x, y, sc, seed, st) { const wake = st === 'wake' || st === 'turn';
  const coats = ['#3a3f4a', '#5a3a2e', '#2e4a3a', '#4a3a5a', '#6a5a48', '#2a2a30', '#5a2e34'], coat = coats[seed % 7];
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<path d="M-74 190 Q-70 62 0 56 Q70 62 74 190Z" fill="${coat}" stroke="${INK}" stroke-width="6"/><path d="M-16 60 L0 96 L16 60" fill="#d8d4c8" stroke="${INK}" stroke-width="3"/>`;
  s += `<rect x="-34" y="118" width="68" height="46" rx="4" fill="#6a1e22" stroke="${INK}" stroke-width="4"/><path d="M-4 128 h8 M0 124 v20" stroke="#d8b04a" stroke-width="3"/><circle cx="-36" cy="150" r="12" fill="#b9c8d0" stroke="${INK}" stroke-width="3"/><circle cx="36" cy="150" r="12" fill="#b9c8d0" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M-60 96 q30 -10 60 0 q30 -10 60 0" stroke="#fafdff" stroke-width="7" fill="none" opacity=".85"/>`;
  s += `<g transform="rotate(${st === 'turn' ? (seed % 2 ? 16 : -16) : 0})">`;
  s += `<ellipse cx="0" cy="0" rx="50" ry="56" fill="${wake ? '#8f9c86' : '#b9c8d0'}" stroke="${INK}" stroke-width="6"/>`;
  s += wake ? `<circle cx="-18" cy="-4" r="20" fill="#ff2a1a" opacity=".35"/><circle cx="18" cy="-4" r="20" fill="#ff2a1a" opacity=".35"/><circle cx="-18" cy="-4" r="7" fill="#ff3a2a"/><circle cx="18" cy="-4" r="7" fill="#ff3a2a"/><ellipse cx="0" cy="28" rx="11" ry="8" fill="#1a1e20"/>`
    : `<circle cx="-18" cy="-4" r="9" fill="#2a343a"/><circle cx="18" cy="-4" r="9" fill="#2a343a"/><circle cx="-18" cy="-4" r="3" fill="#e8f0f4"/><circle cx="18" cy="-4" r="3" fill="#e8f0f4"/><path d="M-12 28 h24" stroke="${INK}" stroke-width="5"/>`;
  const hats = [`<path d="M-50 -16 Q-50 -62 0 -62 Q50 -62 50 -16Z" fill="#3a3430" stroke="${INK}" stroke-width="4"/><ellipse cx="0" cy="-18" rx="70" ry="12" fill="#3a3430" stroke="${INK}" stroke-width="4"/>`,
    `<path d="M-54 30 Q-60 -66 0 -66 Q60 -66 54 30 Q46 -30 0 -40 Q-46 -30 -54 30Z" fill="#8a3a3a" stroke="${INK}" stroke-width="4"/>`,
    `<path d="M-48 -20 Q-40 -60 0 -62 Q40 -60 48 -20 Q20 -44 -48 -20Z" fill="#8a8478" stroke="${INK}" stroke-width="4"/>`,
    `<path d="M-50 -12 Q-52 -62 0 -62 Q52 -62 50 -12 Q36 -38 0 -38 Q-36 -38 -50 -12Z" fill="#d8d8dc" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-66" r="16" fill="#d8d8dc" stroke="${INK}" stroke-width="4"/>`,
    `<path d="M-52 -14 Q-52 -64 0 -64 Q52 -64 52 -14Z" fill="#2a3a5a" stroke="${INK}" stroke-width="4"/><path d="M-54 -14 h108" stroke="${INK}" stroke-width="6"/>`,
    `<path d="M-50 -14 Q-52 -60 0 -62 Q52 -60 50 -14 Q30 -40 0 -40 Q-30 -40 -50 -14Z" fill="#4a3a2e" stroke="${INK}" stroke-width="4"/>`];
  s += hats[seed % 6] + `<ellipse cx="0" cy="${seed % 6 === 0 ? -64 : -58}" rx="36" ry="9" fill="#fafdff" opacity=".9"/>` + `</g></g>`;
  return s; }

// ----- the nave, seen from the altar: rows of pews facing us, aisle down the middle, organ loft at the back -----
const CH = { vy: 420, rows: 7, sc: i => .95 * Math.pow(.84, i) };
CH.yF = i => CH.vy + 640 * CH.sc(i);
function chNave(L, o = {}) { const n = cN(L), red = L === 'sred'; const sb = .27, yb = CH.vy + 640 * sb, bx0 = 960 - 1100 * sb, bx1 = 960 + 1100 * sb, yt = yb - 1500 * sb;
  const wall = n ? '#262e40' : '#7a8496', wall2 = n ? '#1e2434' : '#6a7486';
  let s = `<rect width="1920" height="1080" fill="${wall2}"/>`;
  // ceiling + beams
  s += `<path d="M${bx0} ${yt} H${bx1} L2500 -790 H-580Z" fill="${n ? '#1c1614' : '#4a3a30'}"/>`;
  [.32, .45, .62, .86, 1.2].forEach(k => { const y = CH.vy - 860 * k, w = 1100 * k; s += `<path d="M${960 - w} ${y} H${960 + w}" stroke="${n ? '#2e2420' : '#5e4a3c'}" stroke-width="${40 * k}"/><path d="M${960 - w} ${y + 20 * k} L960 ${y - 200 * k} L${960 + w} ${y + 20 * k}" stroke="${n ? '#2e2420' : '#5e4a3c'}" stroke-width="${22 * k}" fill="none"/>`; });
  // side walls
  s += `<path d="M${bx0} ${yt} V${yb} L-580 1316 V-790Z" fill="${wall}"/><path d="M${bx1} ${yt} V${yb} L2500 1316 V-790Z" fill="${wall}"/>`;
  for (const k of [.36, .5, .72, 1.05]) for (const side of [-1, 1]) { const cx = 960 + side * 1100 * k, yF = CH.vy + 640 * k, y0 = yF - 1150 * k, y1 = yF - 480 * k, w = 70 * k;
    s += `<path d="M${cx - w} ${y1} V${y0 + 60 * k} Q${cx - w} ${y0 - 20 * k} ${cx} ${y0 - 60 * k} Q${cx + w} ${y0 - 20 * k} ${cx + w} ${y0 + 60 * k} V${y1}Z" fill="${n ? '#2c4c80' : '#a8c4e0'}" stroke="${INK}" stroke-width="${8 * k}"/>`;
    s += `<rect x="${cx - w}" y="${y1 - (y1 - y0) * .34}" width="${2 * w}" height="${(y1 - y0) * .34}" fill="${n ? '#b8c8e4' : '#f4f8fb'}"/><path d="M${cx} ${y0 - 50 * k} V${y1} M${cx - w} ${(y0 + y1) / 2} H${cx + w}" stroke="${INK}" stroke-width="${5 * k}"/>`;
    for (let q = 0; q < 5; q++) s += `<path d="M${cx - w + 4} ${y0 + 40 * k + q * 60 * k} l${w * .8} ${10 * k}" stroke="#eef8ff" stroke-width="${5 * k}" opacity=".7"/>`; }
  // back wall: main door, organ loft + pipes, tower door
  s += `<rect x="${bx0}" y="${yt}" width="${bx1 - bx0}" height="${yb - yt}" fill="${n ? '#2a3244' : '#8a94a6'}"/>`;
  for (let i = 0; i < 16; i++) { const x = bx0 + 40 + i * 34, h = 60 + Math.abs(7.5 - i) * 9; s += `<rect x="${x}" y="${yt + 150 - h}" width="22" height="${h}" fill="${n ? '#7a8494' : '#c8ccd4'}" stroke="${INK}" stroke-width="3"/>`; }
  s += R(bx0, yt + 140, bx1 - bx0, 44, n ? '#3a2a22' : '#7a5a42', 5) + Array.from({ length: 18 }, (_, i) => `<path d="M${bx0 + 14 + i * 33} ${yt + 146} v32" stroke="${INK}" stroke-width="3"/>`).join('');
  s += `<path d="M910 ${yb} V${yb - 90} Q960 ${yb - 130} 1010 ${yb - 90} V${yb}Z" fill="${n ? '#3a2a1e' : '#6a4a30'}" stroke="${INK}" stroke-width="4"/><path d="M1160 ${yb} V${yb - 70} Q1185 ${yb - 96} 1210 ${yb - 70} V${yb}Z" fill="#3a2a1e" stroke="${INK}" stroke-width="4"/>`;
  // floor + aisle carpet
  s += `<path d="M${bx0} ${yb} H${bx1} L2500 1316 H-580Z" fill="${n ? '#2a2c34' : '#6a6c74'}"/><path d="M920 ${yb} H1000 L1170 1316 H750Z" fill="${n ? '#3a161a' : '#7a2a30'}"/>`;
  for (let k = 0; k < 8; k++) { const y = yb + (1080 - yb) * Math.pow(k / 8, 1.6); s += `<path d="M0 ${y} H1920" stroke="${INK}" stroke-width="2" opacity=".25"/>`; }
  // moonbeam from the left windows
  if (n && !red) s += `<path d="M${960 - 1100 * .72 + 60} ${CH.vy - 300} L${960 - 1100 * .5 + 40} ${CH.vy - 200} L1060 1080 L560 1080Z" fill="#cfe0ff" opacity=".07"/>`;
  // stone pillar beside the bell rope
  s += `<path d="M1236 -20 H1278 V812 H1236Z" fill="${n ? '#323a4e' : '#8a92a2'}" stroke="${INK}" stroke-width="5"/><ellipse cx="1150" cy="40" rx="34" ry="12" fill="#0a0a0e" stroke="${INK}" stroke-width="4"/>`;
  // pews, back to front
  const empty = o.empty || [], turn = o.turn || [];
  for (let i = CH.rows - 1; i >= 0; i--) { const sc = CH.sc(i), yF = CH.yF(i), yH = yF - 170 * sc, bt = yF - 110 * sc, bb = yF - 50 * sc;
    for (const side of [-1, 1]) { const xa = 960 + side * 170 * sc, xb = 960 + side * 1100 * sc;
      s += `<path d="M${xa} ${bt} L${xb} ${bt} L${xb} ${bb} L${xa} ${bb}Z" fill="${n ? '#3a2a20' : '#6a4a32'}" stroke="${INK}" stroke-width="${5 * sc}"/>`;
      for (let j = 0; j < 3; j++) { const seed = i * 12 + j + (side > 0 ? 6 : 0); if (o.allEmpty || empty.includes(seed) || seed === 74) continue;
        const x = 960 + side * (240 + j * 250) * sc; const st = o.wake ? 'wake' : turn.includes(seed) ? 'turn' : 'frozen';
        s += pewFig(x, yH, .8 * sc, seed, st); }
      s += `<path d="M${xa} ${bb} L${xb} ${bb}" stroke="${n ? '#2a1e16' : '#5a3a26'}" stroke-width="${18 * sc}"/>` + R(Math.min(xa, xa + side * 30 * sc), bt - 20 * sc, 30 * sc, (yF - bt) + 20 * sc, n ? '#4a3626' : '#7a5a3e', 4 * sc); } }
  if (o.box) { s += `<g transform="translate(1000 1000) rotate(-14)">${R(-80, -60, 160, 110, '#b89a68', 6)}<text x="0" y="0" font-size="26" font-weight="900" text-anchor="middle" fill="#4a3a22" font-family="DejaVu Sans">FOOD BANK</text></g>`;
    for (let k = 0; k < 9; k++) { const x = 780 + rnd(k + 70) * 420, y = 950 + rnd(k + 80) * 110; s += `<g transform="rotate(${rnd(k) * 180} ${x} ${y})"><rect x="${x - 20}" y="${y - 26}" width="40" height="52" rx="5" fill="#c8ccd0" stroke="${INK}" stroke-width="4"/><rect x="${x - 20}" y="${y - 12}" width="40" height="22" fill="#d84a2a"/></g>`; } }
  // drift of snow under the broken windows
  s += `<path d="M-40 1080 Q120 900 300 980 Q420 1040 520 1080Z" fill="${n ? '#8ea0bc' : '#eef4f8'}" opacity=".9"/>`;
  return s; }
ENV.chnave = L => chNave(L); ENV.chnavet = L => chNave(L, { turn: [1] }); ENV.chnavet2 = L => chNave(L, { turn: [24] }); ENV.chnavew = L => chNave(L, { wake: 1 });
const NINE = [2, 7, 13, 20, 26, 31, 38, 44, 50];
ENV.chnavee = L => chNave(L, { empty: NINE }); ENV.chnaveb = L => chNave(L, { empty: NINE, box: 1 }); ENV.chnaves = L => chNave(L, { allEmpty: 1 });

// ----- organ loft (floor y = 1000): organ left, balustrade right, the high window, stairs far right -----
function chLoft(L, o = {}) { const n = cN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#141a28' : '#4a5468'}"/>`;
  for (const x of [1120, 1380]) s += `<path d="M${x - 50} 600 V300 Q${x} 220 ${x + 50} 300 V600Z" fill="${n ? '#22406e' : '#9ab8d4'}" stroke="${INK}" stroke-width="6" opacity=".7"/>`;
  s += `<path d="M1300 -20 V880" stroke="#8a6a42" stroke-width="16"/><path d="M1300 -20 V880" stroke="${INK}" stroke-width="3" stroke-dasharray="10 14"/>` + Array.from({ length: 6 }, (_, k) => `<rect x="1290" y="${640 + k * 24}" width="20" height="12" fill="${k % 2 ? '#f4efe6' : '#c8302a'}"/>`).join('');
  // the high window (they came in here), snow piled outside on the lower part
  s += `<path d="M1560 560 V160 Q1560 60 1680 20 Q1800 60 1800 160 V560Z" fill="${o.open ? '#0a1426' : (n ? '#2c4c80' : '#a8c4e0')}" stroke="${INK}" stroke-width="10"/>`;
  s += `<path d="M1560 560 V420 Q1680 380 1800 430 V560Z" fill="${n ? '#b8c8e4' : '#f4f8fb'}" stroke="${INK}" stroke-width="5"/><path d="M1680 30 V560 M1560 300 H1800" stroke="${INK}" stroke-width="7"/>`;
  // organ case + pipes
  s += R(60, 150, 820, 860, n ? '#3a2a20' : '#6a4a32', 9) + `<path d="M40 160 L470 60 L900 160Z" fill="${n ? '#2e2018' : '#5a3e2a'}" stroke="${INK}" stroke-width="8"/>`;
  for (let i = 0; i < 15; i++) { const x = 110 + i * 48, top = 200 + Math.abs(7 - i) * 26; s += `<rect x="${x}" y="${top}" width="36" height="${560 - top}" rx="6" fill="${n ? '#8a94a4' : '#d0d4dc'}" stroke="${INK}" stroke-width="5"/><path d="M${x + 6} ${top + 40} l12 -16 l12 16" fill="${INK}" opacity=".5"/>`; }
  s += R(140, 600, 660, 80, n ? '#2a1e16' : '#4a3424', 7) + Array.from({ length: 22 }, (_, i) => `<rect x="${160 + i * 28}" y="680" width="24" height="44" fill="#efe8da" stroke="${INK}" stroke-width="2"/>`).join('');
  s += R(400, 500, 70, 100, '#f4efe6', 5) + `<path d="M435 512 V575" stroke="#c33a2f" stroke-width="8"/><circle cx="435" cy="580" r="11" fill="#c33a2f" stroke="${INK}" stroke-width="3"/>`;
  // Luka's hatch in the organ case
  s += R(640, 850, 130, 150, o.hatch ? '#050608' : (n ? '#2a1e16' : '#4a3424'), 6) + C(750, 925, 7, '#8a8478', 3);
  // choir robes heaped as a bed
  s += `<path d="M880 1000 Q920 950 1000 960 Q1100 940 1160 970 Q1220 960 1240 1000Z" fill="#7a2430" stroke="${INK}" stroke-width="5"/><path d="M940 980 q60 -20 120 0" stroke="#f4efe6" stroke-width="6" fill="none"/>`;
  // balustrade + stairwell gap
  s += `<path d="M880 860 H1760" stroke="${n ? '#4a3626' : '#7a5a3e'}" stroke-width="26"/><path d="M880 860 H1760" stroke="${INK}" stroke-width="4"/>` + Array.from({ length: 22 }, (_, k) => R(900 + k * 40, 872, 16, 128, n ? '#3a2a20' : '#6a4a32', 3)).join('');
  s += `<path d="M1780 1000 V860 H1940" stroke="${INK}" stroke-width="6" fill="none"/>` + Array.from({ length: 4 }, (_, k) => `<path d="M1790 ${880 + k * 34} H1940" stroke="${n ? '#4a3626' : '#7a5a3e'}" stroke-width="10"/>`).join('');
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#3a2a20' : '#6a4a32'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="8"/>`;
  return s; }
ENV.chloft = L => chLoft(L); ENV.chlofto = L => chLoft(L, { open: 1 });

// ----- tower door at the back of the nave (floor y = 1000) -----
ENV.chdoor = L => { const n = cN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#262e40' : '#7a8496'}"/>`;
  for (let y = 0; y < 1000; y += 70) for (let x = (y / 70) % 2 ? 0 : 60; x < 1920; x += 120) s += `<rect x="${x}" y="${y}" width="118" height="68" fill="none" stroke="${INK}" stroke-width="2" opacity=".3"/>`;
  s += `<path d="M600 1000 V420 Q600 220 960 180 Q1320 220 1320 420 V1000Z" fill="${n ? '#3a3e48' : '#9aa0aa'}" stroke="${INK}" stroke-width="10"/>`;
  s += `<path d="M650 1000 V430 Q650 260 960 230 Q1270 260 1270 430 V1000Z" fill="${n ? '#4a3220' : '#7a5232'}" stroke="${INK}" stroke-width="8"/>`;
  for (let x = 720; x < 1270; x += 90) s += `<path d="M${x} 250 V1000" stroke="${INK}" stroke-width="4" opacity=".5"/>`;
  for (const y of [420, 640, 880]) s += `<path d="M650 ${y} H1270" stroke="#2a2a2e" stroke-width="22"/>` + [700, 860, 1060, 1220].map(x => C(x, y, 7, '#5a5a62', 3)).join('');
  s += R(1130, 660, 90, 140, '#2a2a2e', 5, 'rx="8"') + `<path d="M1175 700 v40 M1165 720 h20" stroke="#0a0a0a" stroke-width="10"/><circle cx="1175" cy="850" r="34" fill="none" stroke="#2a2a2e" stroke-width="12"/>`;
  s += R(800, 300, 320, 70, '#d8d0bc', 5) + T(960, 348, 36, 'BELL TOWER', '#3a2e22', 900);
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#2a2c34' : '#6a6c74'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="7"/><path d="M1500 1000 Q1700 900 1960 960 V1000Z" fill="${n ? '#8ea0bc' : '#eef4f8'}"/>`;
  s += R(-20, 760, 260, 60, n ? '#3a2a20' : '#6a4a32', 6) + R(200, 760, 40, 240, n ? '#4a3626' : '#7a5a3e', 6);
  return s; };

// ----- vestry (floor y = 1000) -----
ENV.chvest = L => { const n = cN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#2e2620' : '#8a7458'}"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<path d="M${x} 0 V1000" stroke="${INK}" stroke-width="3" opacity=".25"/>`;
  s += `<path d="M300 520 V260 Q360 180 420 260 V520Z" fill="#a8c4e0" stroke="${INK}" stroke-width="7"/><path d="M300 520 V430 Q360 400 420 430 V520Z" fill="#f4f8fb"/>`;
  s += `<path d="M560 140 V520" stroke="${INK}" stroke-width="5"/><path d="M500 160 H620 L660 560 H460Z" fill="#efeae0" stroke="${INK}" stroke-width="6"/><path d="M560 170 V540" stroke="#c8a040" stroke-width="10"/>`;
  s += R(60, 700, 380, 30, '#6a4a32', 6) + R(80, 730, 24, 270, '#5a3e2a', 4) + R(396, 730, 24, 270, '#5a3e2a', 4) + `<ellipse cx="200" cy="684" rx="80" ry="26" fill="#c9a46a" stroke="${INK}" stroke-width="5"/><path d="M290 690 l110 -10" stroke="#c8ccd0" stroke-width="10" stroke-linecap="round"/><path d="M370 682 l40 -4" stroke="#4a3424" stroke-width="12" stroke-linecap="round"/>`;
  s += R(700, 380, 300, 40, '#6a4a32', 5) + [0, 1, 2, 3, 4].map(k => `<rect x="${720 + k * 54}" y="${300}" width="26" height="80" rx="8" fill="#4a1a22" stroke="${INK}" stroke-width="4"/>`).join('');
  for (let r = 0; r < 4; r++) for (let i = 0; i < 4 - (r > 2 ? 1 : 0); i++) { const x = 1200 + i * 170 + r * 20, y = 1000 - (r + 1) * 120; s += R(x, y, 160, 118, ['#c9a46a', '#b89a68', '#d4b47a'][(r + i) % 3], 5) + T(x + 80, y + 50, 20, 'FOOD BANK', '#4a3a22', 900) + T(x + 80, y + 80, 18, 'ADVENT', '#7a2a2a', 800); }
  s += `<rect y="1000" width="1920" height="80" fill="${n ? '#3a2a20' : '#6a4a32'}"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="7"/>`;
  return s; };

// ----- the church from outside, buried to the windows (snow line y = 760) -----
function chExt(L, o = {}) { const n = sN(L); let s = sSky(L) + (n ? `<circle cx="1640" cy="150" r="48" fill="#dfe8f4" opacity=".85"/>` : '');
  s += `<path d="M-20 560 L200 420 L380 500 L560 380 L760 470 L980 360 L1200 480 L1420 400 L1660 470 L1940 380 V700 H-20Z" fill="${n ? '#3a4a6a' : '#c8d6e4'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M200 420 L240 460 L290 450 L380 500 M560 380 L600 430 L660 420 M980 360 L1030 410 L1090 400" stroke="${n ? '#e8eef6' : '#fafdff'}" stroke-width="10" fill="none"/>`;
  if (o.lights) { const sh = o.leave ? -60 : 0; for (const [x, y] of [[330 + sh, 492], [430 + sh, 500]]) s += `<circle cx="${x}" cy="${y}" r="40" fill="#ffe08a" opacity=".22"/><circle cx="${x}" cy="${y}" r="10" fill="#fff4c0" stroke="${INK}" stroke-width="2"/>`;
    s += `<path d="M${330 + sh} 492 L${200 + sh} 560 L${280 + sh} 570Z M${430 + sh} 500 L${330 + sh} 580 L${410 + sh} 586Z" fill="#fff2b0" opacity=".14"/>`; }
  s += pines(0, 1920, 700, .5, 20, 43, L);
  // church: nave roof + upper wall, tower on the right
  s += `<path d="M380 600 L460 380 H1180 L1180 600Z" fill="${n ? '#3a3036' : '#7a6058'}" stroke="${INK}" stroke-width="9"/><path d="M380 604 L460 380 H1180" fill="none" stroke="${n ? '#e8eef6' : '#fafdff'}" stroke-width="28"/>`;
  s += R(400, 600, 780, 170, n ? '#5a5e6a' : '#b8bcc4', 8);
  [520, 760, 1000].forEach((x, k) => { const kicked = o.kicked && k === 0; s += `<path d="M${x - 60} 780 V680 Q${x} 610 ${x + 60} 680 V780Z" fill="${kicked ? '#05070c' : (n ? '#2c4c80' : '#9ab8d4')}" stroke="${INK}" stroke-width="7"/>` + (kicked ? `<path d="M${x - 60} 690 l30 20 l-10 30 M${x + 60} 690 l-26 24" stroke="#cfe8f8" stroke-width="6"/>` : `<path d="M${x} 630 V780" stroke="${INK}" stroke-width="5"/>`); });
  s += R(1180, 260, 240, 520, n ? '#5a5e6a' : '#b8bcc4', 9);
  for (const x of [1230, 1330]) { s += `<path d="M${x} 430 V320 Q${x + 30} 280 ${x + 60} 320 V430Z" fill="#0a0c12" stroke="${INK}" stroke-width="6"/>`; for (let k = 0; k < 5; k++) s += `<path d="M${x + 2} ${330 + k * 20} l56 10" stroke="${n ? '#5a4a3a' : '#7a6a5a'}" stroke-width="7"/>`; }
  s += `<path d="M1170 262 L1300 30 L1430 262Z" fill="${n ? '#2e3a36' : '#5a7a6a'}" stroke="${INK}" stroke-width="9"/><path d="M1300 30 V-20 M1286 -4 H1314" stroke="${INK}" stroke-width="7"/><path d="M1170 262 L1300 30" stroke="${n ? '#e8eef6' : '#fafdff'}" stroke-width="12"/>`;
  // buried houses
  for (const [x, w] of [[60, 220], [1560, 260], [1800, 200]]) s += `<path d="M${x} 790 Q${x + w / 2} ${680} ${x + w} 790Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="6"/>` + R(x + w * .6, 700, 26, 50, n ? '#4a3a30' : '#7a5a48', 5);
  s += snowGround(760, L, 59);
  if (o.fire) s += `<g transform="translate(240 800)">${R(-40, -40, 80, 50, '#8a8c90', 5)}<path d="M-30 -40 Q-10 -110 0 -70 Q16 -120 30 -40Z" fill="#ff8a1a" stroke="${INK}" stroke-width="4"/></g>`;
  return s; }
ENV.chext = L => chExt(L); ENV.chextk = L => chExt(L, { kicked: 1 }); ENV.chextl = L => chExt(L, { lights: 1, kicked: 1 }); ENV.chextll = L => chExt(L, { lights: 1, leave: 1, kicked: 1 });

// ----- on the drift beside the church (ground y = 1000); choutv = edge above the valley; chdeep = open snowfield -----
function chOut(L, o = {}) { const n = sN(L); let s = sSky(L);
  s += `<path d="M-20 640 L240 470 L520 580 L780 430 L1060 560 L1340 450 L1620 560 L1940 470 V760 H-20Z" fill="${n ? '#3a4a6a' : '#c8d6e4'}" stroke="${INK}" stroke-width="5"/>`;
  if (o.valley) { s += `<path d="M-20 760 Q900 700 1940 740 V1080 H-20Z" fill="${n ? '#24304a' : '#9aacbe'}"/>` + pines(0, 1920, 860, .45, 36, 71, L) + `<rect y="780" width="1920" height="160" fill="${n ? '#3a4a6a' : '#dfe8f0'}" opacity=".35"/>`;
    for (let k = 0; k < 40; k++) { const x = 900 + rnd(k + 3) * 1000, y = 840 + rnd(k + 9) * 60; s += `<path d="M${x} ${y} v-16" stroke="#3a4030" stroke-width="7" stroke-linecap="round"/><circle cx="${x}" cy="${y - 20}" r="5" fill="#8f9c86"/>`; }
    s += `<path d="M-20 1080 V960 Q400 900 760 960 Q820 1000 860 1080Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="6"/>`; return s; }
  s += pines(0, 1920, 780, .55, 22, 63, L);
  if (o.deep) { s += `<g transform="translate(240 760) scale(.3)"><path d="M0 0 L40 -110 H400 V0Z" fill="${n ? '#3a3036' : '#7a6058'}" stroke="${INK}" stroke-width="12"/><path d="M0 4 L40 -110 H400" fill="none" stroke="${n ? '#e8eef6' : '#fafdff'}" stroke-width="30"/>${R(400, -380, 120, 380, n ? '#5a5e6a' : '#b8bcc4', 12)}<path d="M390 -378 L460 -560 L530 -378Z" fill="${n ? '#2e3a36' : '#5a7a6a'}" stroke="${INK}" stroke-width="12"/></g>`; s += snowGround(880, L, 67); return s; }
  // church roof + tower behind, right
  s += `<path d="M1000 820 L1120 640 H1960 V820Z" fill="${n ? '#3a3036' : '#7a6058'}" stroke="${INK}" stroke-width="9"/><path d="M1000 824 L1120 640 H1960" fill="none" stroke="${n ? '#e8eef6' : '#fafdff'}" stroke-width="36"/>`;
  s += R(1500, 160, 300, 700, n ? '#5a5e6a' : '#b8bcc4', 9) + `<path d="M1560 420 V270 Q1650 200 1740 270 V420Z" fill="#0a0c12" stroke="${INK}" stroke-width="7"/>` + Array.from({ length: 7 }, (_, k) => `<path d="M1564 ${284 + k * 20} l172 12" stroke="${n ? '#5a4a3a' : '#7a6a5a'}" stroke-width="8"/>`).join('');
  s += `<path d="M1480 162 L1650 -80 L1820 162Z" fill="${n ? '#2e3a36' : '#5a7a6a'}" stroke="${INK}" stroke-width="9"/>`;
  s += snowGround(900, L, 69);
  return s; }
ENV.chout = L => chOut(L); ENV.choutv = L => chOut(L, { valley: 1 }); ENV.chdeep = L => chOut(L, { deep: 1 });

// ----- roof space crawl (floor y = 1000) -----
ENV.chattic = L => { let s = `<rect width="1920" height="1080" fill="#0c0a0a"/>`;
  for (let k = 0; k < 9; k++) s += `<path d="M${-200 + k * 260} 1000 L${200 + k * 260} 0" stroke="#2a201a" stroke-width="40"/><path d="M${-200 + k * 260} 1000 L${200 + k * 260} 0" stroke="${INK}" stroke-width="4"/>`;
  s += `<path d="M0 140 H1920" stroke="#2a201a" stroke-width="50"/>`;
  s += `<rect x="1640" y="560" width="220" height="260" fill="#2a3e66"/><ellipse cx="1750" cy="760" rx="90" ry="50" fill="#8a6a3a" opacity=".55"/>` + Array.from({ length: 5 }, (_, k) => `<path d="M${1660 + k * 46} 560 V820" stroke="#1a1614" stroke-width="12"/>`).join('') + `<path d="M1640 650 H1860 M1640 740 H1860" stroke="#1a1614" stroke-width="12"/><rect x="1640" y="560" width="220" height="260" fill="none" stroke="${INK}" stroke-width="8"/>`;
  s += `<ellipse cx="1750" cy="700" rx="420" ry="300" fill="#4a6aa0" opacity=".08"/>`;
  for (let k = 0; k < 30; k++) s += `<circle cx="${rnd(k + 5) * 1920}" cy="${rnd(k + 15) * 1000}" r="${2 + rnd(k) * 3}" fill="#b8a890" opacity=".25"/>`;
  s += `<path d="M300 1000 q20 -30 50 -10 q20 -20 40 6" stroke="#6a5a48" stroke-width="5" fill="none"/><rect y="1000" width="1920" height="80" fill="#1e1814"/><path d="M0 1000 H1920" stroke="#3a2e26" stroke-width="10"/>`;
  return s; };

// ----- bell chamber (floor y = 1000): stone walls, louvres both sides, oak frame; the bell + Anton are drawn by fx 'anton' -----
ENV.chtower = L => { const n = cN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#2a2e38' : '#6a707a'}"/>`;
  for (let y = 0; y < 1000; y += 80) for (let x = (y / 80) % 2 ? 0 : 70; x < 1920; x += 140) s += `<rect x="${x}" y="${y}" width="138" height="78" fill="none" stroke="${INK}" stroke-width="2" opacity=".35"/>`;
  for (const x0 of [40, 1560]) { s += `<path d="M${x0} 880 V260 Q${x0 + 160} 120 ${x0 + 320} 260 V880Z" fill="#14244a" stroke="${INK}" stroke-width="10"/>`;
    for (let k = 0; k < 14; k++) s += `<path d="M${x0 + 4} ${280 + k * 44} l312 ${x0 < 900 ? 24 : -24}" stroke="${n ? '#4a3a2e' : '#6a5440'}" stroke-width="22"/>`;
    for (let k = 0; k < 10; k++) s += `<circle cx="${x0 + 30 + rnd(k + x0) * 260}" cy="${300 + rnd(k + 7) * 560}" r="4" fill="#eef6ff" opacity=".8"/>`; }
  s += `<path d="M380 60 H1460" stroke="#4a3626" stroke-width="56"/><path d="M380 60 H1460" stroke="${INK}" stroke-width="5"/><path d="M420 60 L520 1000 M1420 60 L1320 1000" stroke="#4a3626" stroke-width="44"/>`;
  s += `<rect y="1000" width="1920" height="80" fill="#3a2a20"/><path d="M0 1000 H1920" stroke="${INK}" stroke-width="8"/>` + R(500, 1004, 200, 40, '#2a1e16', 4) + `<ellipse cx="1240" cy="1010" rx="40" ry="12" fill="#050505"/>`;
  return s; };

// ----- cards -----
function ringCard(c, p, t) { const col = c.red ? '#ff5a4a' : '#ffd23a'; let s = `<rect width="1920" height="1080" fill="#0c0e14"/>` + T(960, 260, 64, c.title || "ANTON'S RING", '#f1ece2', 900, 'middle', 'letter-spacing="6"');
  const marks = [[600, .06], [800, .22], [1000, .38], [1260, .62]];
  marks.forEach(([x, st], i) => { const q = clamp((p - st) * 8, 0, 1); if (q <= 0) return; const long = i === 3;
    s += long ? `<rect x="${x - 140}" y="510" width="${280 * q}" height="60" rx="30" fill="${col}" stroke="${INK}" stroke-width="5"/>` : C(x, 540, 44 * q, col, 5);
    const r = (p - st) * 900; if (r < 260) s += `<circle cx="${long ? x : x}" cy="540" r="${60 + r}" fill="none" stroke="${col}" stroke-width="${6 * (1 - r / 260)}" opacity="${1 - r / 260}"/>`; });
  s += T(960, 760, 52, 'THREE SHORT · ONE LONG', col, 900, 'middle', `opacity="${clamp((p - .5) * 4, 0, 1)}" letter-spacing="4"`);
  return s; }
const _cardS11 = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'ring') return ringCard(c, p, t); return _cardS11(c, p, t, dur); };
const _iconS11 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'cbox') return g(`<path d="M-44 -26 L0 -44 L44 -26 V30 L0 46 L-44 30Z" fill="#c9a46a" stroke="${INK}" stroke-width="5"/><path d="M-44 -26 L0 -8 L44 -26 M0 -8 V46" stroke="${INK}" stroke-width="4" fill="none"/>`);
  if (k === 'cbook') return g(`<rect x="-30" y="-40" width="60" height="80" rx="4" fill="#6a1e22" stroke="${INK}" stroke-width="5"/><path d="M-22 -40 V40" stroke="#4a1418" stroke-width="5"/><path d="M4 -20 v30 M-8 -8 h24" stroke="#d8b04a" stroke-width="5"/>`);
  if (k === 'cwin') return g(`<path d="M-60 80 V-20 Q-60 -90 0 -110 Q60 -90 60 -20 V80Z" fill="#2c4c80" stroke="${INK}" stroke-width="8"/><path d="M-60 80 V40 Q0 20 60 40 V80Z" fill="#eef6fb"/><path d="M-20 -50 l30 40 M10 -60 l30 40" stroke="#eef8ff" stroke-width="8" stroke-linecap="round"/>`);
  if (k === 'cbell') return g(`<path d="M-56 50 Q-50 -10 -40 -40 Q0 -90 40 -40 Q50 -10 56 50Z" fill="#b8862a" stroke="${INK}" stroke-width="7"/><circle cx="0" cy="62" r="14" fill="#5a4a2a" stroke="${INK}" stroke-width="4"/><path d="M60 -80 V100" stroke="#8a6a42" stroke-width="12"/><path d="M-90 -100 L100 110" stroke="#c33a2f" stroke-width="16"/>`);
  return _iconS11(k, x, y, s); };

// ----- fx: rope in the nave, Anton + bell, grate, Luka's arm, deep snow, fire, torch, warm wind, rescue sled -----
function bellSVG(cx, top, sw, o = {}) { let s = `<g transform="rotate(${sw} ${cx} ${top - 40})">`;
  s += `<rect x="${cx - 70}" y="${top - 70}" width="140" height="60" fill="#3a2a1e" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M${cx - 280} ${top + 440} Q${cx - 250} ${top + 380} ${cx - 200} ${top + 200} Q${cx - 170} ${top} ${cx} ${top - 10} Q${cx + 170} ${top} ${cx + 200} ${top + 200} Q${cx + 250} ${top + 380} ${cx + 280} ${top + 440} Q${cx} ${top + 470} ${cx - 280} ${top + 440}Z" fill="#8a6a2a" stroke="${INK}" stroke-width="9"/>`;
  s += `<path d="M${cx - 160} ${top + 120} Q${cx - 130} ${top + 40} ${cx - 60} ${top + 20}" stroke="#c8a050" stroke-width="18" fill="none" opacity=".6"/><path d="M${cx - 230} ${top + 400} Q${cx} ${top + 430} ${cx + 230} ${top + 400}" stroke="#5a4418" stroke-width="10" fill="none"/>`;
  s += `<path d="M${cx} ${top + 200} V${top + 470}" stroke="#2a2420" stroke-width="18"/><circle cx="${cx}" cy="${top + 490}" r="34" fill="#3a3430" stroke="${INK}" stroke-width="6"/>`;
  if (o.muffle) s += `<path d="M${cx - 38} ${top + 470} Q${cx} ${top + 450} ${cx + 38} ${top + 470} L${cx + 40} ${top + 510} Q${cx} ${top + 530} ${cx - 40} ${top + 510}Z" fill="#f2c418" stroke="${INK}" stroke-width="5"/><path d="M${cx + 30} ${top + 505} q20 40 6 90" stroke="#f2c418" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M${cx - 30} ${top + 490} h60" stroke="${INK}" stroke-width="3"/>`;
  return s + `</g>`; }
function antonSVG(fx, fy, ang, eyes, o = {}) { let s = `<g transform="rotate(${ang} ${fx} ${fy}) translate(${fx} ${fy}) scale(1.3)">`;
  s += `<path d="M-14 -95 L-24 0 M14 -95 L22 0" stroke="#4a4e5a" stroke-width="14" stroke-linecap="round"/>`;
  s += `<path d="M-46 -150 L46 -150 L56 -30 L-56 -30Z" fill="#4a4e5a" stroke="${INK}" stroke-width="6"/><path d="M0 -150 V-40" stroke="#1a1c22" stroke-width="4"/>`;
  s += `<path d="M-40 -146 L-86 -200 L-104 -236" stroke="#2a2c34" stroke-width="16" fill="none" stroke-linecap="round"/><circle cx="-104" cy="-238" r="10" fill="#aab6ba" stroke="${INK}" stroke-width="3"/><path d="M-118 -250 q14 8 28 -2 q-4 14 -26 14Z" fill="#5a7a5a" stroke="${INK}" stroke-width="3"/><path d="M-96 -236 q30 30 16 90" stroke="#5a7a5a" stroke-width="12" fill="none" stroke-linecap="round"/>`;
  s += o.reach ? `<path d="M40 -146 L-10 -130 L-70 -120" stroke="#2a2c34" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-70 -120 l-20 -8 M-70 -120 l-22 4 M-70 -120 l-18 14" stroke="#aab6ba" stroke-width="7" stroke-linecap="round"/>`
    : `<path d="M40 -146 L54 -96 L50 -56" stroke="#2a2c34" stroke-width="16" fill="none" stroke-linecap="round"/><circle cx="50" cy="-52" r="10" fill="#aab6ba" stroke="${INK}" stroke-width="3"/>`;
  s += `<path d="M-50 -150 q50 -24 100 0" stroke="#fafdff" stroke-width="10" fill="none" opacity=".9"/>`;
  s += `<g transform="translate(0 -210)"><circle r="52" fill="${eyes === 'open' ? '#8f9c86' : '#aab6ba'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M-30 24 Q-16 14 0 22 Q16 14 30 24 Q16 34 0 28 Q-16 34 -30 24Z" fill="#eef2f2" stroke="${INK}" stroke-width="3"/>`;
  const shut = `<path d="M-28 -6 q10 6 20 0" stroke="${INK}" stroke-width="4" fill="none"/>`, shut2 = `<path d="M8 -6 q10 6 20 0" stroke="${INK}" stroke-width="4" fill="none"/>`;
  const red = x => `<circle cx="${x}" cy="-6" r="16" fill="#ff2a1a" opacity=".4"/><circle cx="${x}" cy="-6" r="6" fill="#ff3a2a"/>`;
  s += eyes === 'open' ? red(-18) + red(18) : eyes === 'one' ? shut + red(18) : shut + shut2;
  s += o.nocap ? `<path d="M-50 -14 Q-52 -60 0 -62 Q52 -60 50 -14 Q36 -38 0 -38 Q-36 -38 -50 -14Z" fill="#c8ccd0" stroke="${INK}" stroke-width="4"/>`
    : `<g transform="translate(0 -14)"><path d="M-56 -14 Q-54 -70 0 -72 Q54 -70 56 -14Z" fill="#7a5e40" stroke="${INK}" stroke-width="5"/><path d="M-58 -14 Q0 -26 70 -8 L66 2 Q0 -14 -58 -2Z" fill="#6a4e34" stroke="${INK}" stroke-width="4"/><ellipse cx="0" cy="-64" rx="40" ry="10" fill="#fafdff" opacity=".9"/></g>`;
  s += `</g></g>`; return s; }
const _fxS11 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS11(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('crope')) { const a = (shot.rs || 0) * Math.sin(lt * 2.6), mk = shot.mark; const g0 = 650 - (mk || 0) * 1.6;
    if (mk != null) s += `<path d="M1236 380 H1278 V900 H1236Z" fill="#323a4e" stroke="${INK}" stroke-width="5"/><path d="M1228 650 H1286" stroke="#f4f4f0" stroke-width="10"/><path d="M1236 646 l44 8" stroke="#fff" stroke-width="3"/>`;
    s += `<g transform="rotate(${a} 1150 40)"><path d="M1150 40 V${g0 + 140}" stroke="#8a6a42" stroke-width="14"/><path d="M1150 40 V${g0 + 140}" stroke="${INK}" stroke-width="3" stroke-dasharray="10 14"/>`;
    for (let k = 0; k < 6; k++) s += `<rect x="1136" y="${g0 - 60 + k * 20}" width="28" height="20" rx="6" fill="${k % 2 ? '#f4efe6' : '#c8302a'}" stroke="${INK}" stroke-width="3"/>`;
    s += `</g>`; }
  if (!front && has('anton')) { const amp = shot.an || 0, sw = amp * Math.sin(t * 1.7), ang = -sw * .5;
    const fx0 = 1450, fy0 = 1000, rad = ang * Math.PI / 180, wx0 = -104 * 1.3, wy0 = -238 * 1.3;
    const wx = fx0 + wx0 * Math.cos(rad) - wy0 * Math.sin(rad), wy = fy0 + wx0 * Math.sin(rad) + wy0 * Math.cos(rad);
    s += `<circle cx="900" cy="410" r="330" fill="none" stroke="#4a3626" stroke-width="30"/><circle cx="900" cy="410" r="330" fill="none" stroke="${INK}" stroke-width="4"/>` + [0, 1, 2, 3].map(k => `<path d="M${900 + 330 * Math.cos(k * .785 + sw * .02)} ${410 + 330 * Math.sin(k * .785 + sw * .02)} L${900 - 330 * Math.cos(k * .785 + sw * .02)} ${410 - 330 * Math.sin(k * .785 + sw * .02)}" stroke="#4a3626" stroke-width="16"/>`).join('');
    s += `<path d="M900 60 V160" stroke="#4a3626" stroke-width="30"/>` + bellSVG(900, 200, sw * .6, { muffle: shot.muffle });
    if (shot.cut) s += `<path d="M1230 410 V600" stroke="#8a6a42" stroke-width="12"/><path d="M1222 600 l8 20 l8 -20" stroke="#8a6a42" stroke-width="5"/><path d="M${wx} ${wy} l-10 70" stroke="#8a6a42" stroke-width="12"/>`;
    else s += `<path d="M1230 410 L${wx} ${wy} L1240 1004" stroke="#8a6a42" stroke-width="12" fill="none"/><path d="M1230 410 L${wx} ${wy} L1240 1004" stroke="${INK}" stroke-width="3" stroke-dasharray="8 12" fill="none"/>`;
    s += antonSVG(fx0, fy0, ang, shot.ae || 'shut', { reach: shot.ae === 'open' && !shot.cut, nocap: shot.nocap }); }
  if (front && has('grate')) { s += `<path d="M0 0 H1920 V1080 H0Z M260 140 H1660 V960 H260Z" fill="#050404" fill-rule="evenodd" opacity=".92"/>`;
    for (let k = 0; k < 7; k++) s += `<path d="M${260 + k * 233} 140 V960" stroke="#2a1e18" stroke-width="30"/><path d="M${260 + k * 233} 140 V960" stroke="#6a3a22" stroke-width="6" opacity=".6"/>`;
    s += `<path d="M260 420 H1660 M260 700 H1660" stroke="#2a1e18" stroke-width="30"/>`; }
  if (front && has('lukarm')) s += `<path d="M260 1100 Q560 860 860 720" stroke="${INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M260 1100 Q560 860 860 720" stroke="#2a7a9a" stroke-width="34" fill="none" stroke-linecap="round"/><circle cx="866" cy="712" r="22" fill="#fbfaf6" stroke="${INK}" stroke-width="5"/>`;
  if (front && has('deep')) { let d = 'M-40 1100 V912'; for (let x = 0; x <= 1980; x += 60) d += ` L${x} ${905 + Math.sin(x * .013) * 14 + rnd(x) * 10}`; s += `<path d="${d} V1100Z" fill="${sN(shot.light) ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="6"/>`; }
  if (!front && has('cfire')) { const fl = Math.sin(t * 13) * 6; s += `<g transform="translate(720 1000)"><ellipse cx="0" cy="-40" rx="120" ry="80" fill="#ffb048" opacity=".2"/>${R(-50, -50, 100, 50, '#8a8c90', 5)}<path d="M-36 -50 Q${-16 + fl} -140 0 -90 Q${14 - fl} -150 36 -50Z" fill="#ff8a1a" stroke="${INK}" stroke-width="4"/><path d="M-14 -50 Q0 -100 14 -50Z" fill="#ffd45a"/>${R(-44, -130, 88, 60, '#5a5e66', 5)}<path d="M-20 -140 q10 -30 0 -60 M14 -140 q-10 -30 0 -60" stroke="#e8eef6" stroke-width="6" fill="none" opacity=".6"/><rect x="-60" y="-14" width="34" height="14" fill="#6a1e22" stroke="${INK}" stroke-width="3" transform="rotate(-10)"/></g>`; }
  if (front && has('torch')) { const fl = Math.sin(t * 15) * 4; s += `<circle cx="800" cy="655" r="40" fill="#ffb048" opacity=".3"/><path d="M786 670 Q${792 + fl} 620 800 640 Q${808 - fl} 610 816 670Z" fill="#ff8a1a" stroke="${INK}" stroke-width="3"/>`; }
  if (front && has('wind')) for (let k = 0; k < 26; k++) { const x = (rnd(k) * 2400 + t * 900) % 2400 - 240, y = rnd(k + 9) * 1000; s += `<path d="M${x} ${y} l140 -18" stroke="#fff2dc" stroke-width="4" opacity=".35"/>`; }
  if (!front && has('sled')) { const pos = shot.env === 'chext' ? [700, 790, .5] : [1500 + lt * 40, 960, .7]; s += `<g transform="translate(${pos[0]} ${pos[1]}) scale(${pos[2]})">${R(-160, -70, 170, 60, '#e85a1a', 6)}<path d="M-180 0 H20 M-170 -10 l-10 10" stroke="${INK}" stroke-width="8"/><path d="M20 -40 L200 -40 L240 -10 H20Z" fill="#c33a2f" stroke="${INK}" stroke-width="6"/><path d="M30 0 H240" stroke="${INK}" stroke-width="8"/><circle cx="236" cy="-28" r="10" fill="#fff4c0" stroke="${INK}" stroke-width="3"/></g>`; }
  return s; };
Object.assign(LIGHT, {
  cnight: t => `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".22"/>`,
  cday: t => `<rect width="1920" height="1080" fill="#c8d8f0" opacity=".06"/>`,
});

// Oda's iron candlestick (actor flag stick=1), drawn from her right hand
const _figS11 = figure;
figure = function (a, t, lt, light) { let g = _figS11(a, t, lt, light);
  if (a.k === 'oda' && a.stick) { const ps = poseOf(a.p, lt + (a.x % 7) * .37, a.k), hnd = ps.arms[0][2], x = a.x + (a.mv || 0) * lt, fl = a.f ? -1 : 1;
    const o = `<g transform="translate(${hnd[0]} ${hnd[1]}) rotate(${a.p === 'lift' ? 175 : a.p === 'push' ? -100 : 10})"><path d="M0 0 V150" stroke="${INK}" stroke-width="16" stroke-linecap="round"/><path d="M0 0 V150" stroke="#4a4a52" stroke-width="9"/><path d="M-26 150 H26 M-18 140 Q0 120 18 140" stroke="${INK}" stroke-width="9" fill="none"/><ellipse cx="0" cy="-8" rx="22" ry="8" fill="#4a4a52" stroke="${INK}" stroke-width="5"/></g>`;
    g += `<g transform="translate(${x},${a.y}) scale(${a.s * fl},${a.s})">${o}</g>`; }
  return g; };

// =====================================================================
// ===== S2E12: THE SKI PATROL HUT (Kamm patrol hut, 2,460 m) ==========
// =====================================================================
const pN = L => L === 'snight' || L === 'sred';
// ----- people: MARA (ski patroller, black bun; v=1 Noa asleep on her chest, v=2 Noa wrapped in YOUR red scarf) -----
const _torsoS12 = torso, _hatS12 = hat;
function noaSVG(cx, cy, v) { const blank = v === 2 ? '#c8302a' : '#f2c418';
  return `<ellipse cx="${cx}" cy="${cy}" rx="40" ry="30" fill="${blank}" stroke="${INK}" stroke-width="5"/>` + (v === 2 ? `<path d="M${cx - 36} ${cy - 4} q36 16 72 0 M${cx - 30} ${cy + 14} q30 10 60 0" stroke="#9a1f1a" stroke-width="5" fill="none"/><path d="M${cx + 30} ${cy + 10} l14 30 l10 -4 l-8 -30" fill="#c8302a" stroke="${INK}" stroke-width="4"/>` : `<path d="M${cx - 34} ${cy + 2} q34 14 68 0" stroke="#d8a810" stroke-width="4" fill="none"/>`) +
    `<circle cx="${cx + 16}" cy="${cy - 22}" r="20" fill="#f4dccb" stroke="${INK}" stroke-width="5"/><path d="M${cx + 6} ${cy - 22} q4 4 8 0 M${cx + 20} ${cy - 22} q4 4 8 0" stroke="${INK}" stroke-width="3" fill="none"/><circle cx="${cx + 8}" cy="${cy - 14}" r="4" fill="#f0a0a0" opacity=".7"/>` +
    `<path d="M${cx - 4} ${cy - 30} Q${cx - 2} ${cy - 48} ${cx + 16} ${cy - 48} Q${cx + 34} ${cy - 48} ${cx + 36} ${cy - 30}Z" fill="#f2c418" stroke="${INK}" stroke-width="4"/><circle cx="${cx + 16}" cy="${cy - 52}" r="7" fill="#fff4c0" stroke="${INK}" stroke-width="3"/>`; }
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'mara') { let s = P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 36} ${h[1] + 24} L${h[0] - 36} ${h[1] + 24}Z`, '#b8261e', 5) +
      `<path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 16} ${n[0] + 30} ${n[1] + 2}" stroke="#7e1812" stroke-width="12" fill="none"/><path d="M${h[0] - 36} ${h[1] + 8} H${h[0] + 36}" stroke="#2a2a30" stroke-width="10"/>` +
      `<rect x="${n[0] - 26}" y="${n[1] + 18}" width="22" height="22" fill="#f4efe6" stroke="${INK}" stroke-width="3"/><path d="M${n[0] - 15} ${n[1] + 21} v16 M${n[0] - 23} ${n[1] + 29} h16" stroke="#b8261e" stroke-width="5"/>`;
    if (v === 1 || v === 2) s += `<path d="M${n[0] + 30} ${n[1] + 4} L${h[0] - 30} ${h[1] + 10}" stroke="#6a6e78" stroke-width="16"/>` + noaSVG(n[0] + 4, n[1] + 58, v);
    return s; }
  return _torsoS12(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'mara') return `<path d="M-56 6 Q-60 -74 0 -76 Q60 -74 56 6 Q46 -38 0 -44 Q-46 -38 -56 6Z" fill="#1e1a1c" stroke="${INK}" stroke-width="5"/><ellipse cx="6" cy="-84" rx="26" ry="20" fill="#1e1a1c" stroke="${INK}" stroke-width="5"/><path d="M-50 -30 Q0 -54 50 -30" stroke="#c8302a" stroke-width="9" fill="none"/>`;
  return _hatS12(kind, v, e); };

// a frozen figure seen from BEHIND, arms up, palms on the door (origin = feet)
function backFig(x, y, sc, seed, o = {}) { const coats = ['#3a4252', '#5a3a2e', '#2e4a3a', '#4a3a5a', '#2a5a7a', '#6a5a48'], coat = coats[seed % 6];
  const tw = o.wake ? Math.sin((o.t || 0) * 6 + seed) * 4 : 0; const skin = o.wake ? '#8f9c86' : '#b9c6d0';
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<path d="M-18 0 L-14 -90 M18 0 L14 -90" stroke="#2a2c34" stroke-width="18" stroke-linecap="round"/>`;
  s += `<path d="M-46 -90 L-40 -200 Q0 -214 40 -200 L46 -90Z" fill="${coat}" stroke="${INK}" stroke-width="6"/>`;
  const ha = seed % 2 ? 1 : -1;
  s += `<path d="M-38 -196 L${-64 + tw} -260 L${-60 + tw} -330" stroke="${coat}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M38 -196 L${64 - tw} -262 L${58 - tw} -320" stroke="${coat}" stroke-width="22" fill="none" stroke-linecap="round"/>`;
  s += `<path d="M-38 -196 L${-64 + tw} -260 L${-60 + tw} -330 M38 -196 L${64 - tw} -262 L${58 - tw} -320" stroke="${INK}" stroke-width="4" fill="none" opacity=".6"/>`;
  for (const [hx, hy] of [[-60 + tw, -346], [58 - tw, -336]]) s += `<ellipse cx="${hx}" cy="${hy}" rx="17" ry="22" fill="${skin}" stroke="${INK}" stroke-width="5"/><path d="M${hx - 12} ${hy - 16} v-16 M${hx - 4} ${hy - 20} v-20 M${hx + 4} ${hy - 20} v-20 M${hx + 12} ${hy - 16} v-14" stroke="${skin}" stroke-width="9" stroke-linecap="round"/><path d="M${hx - 12} ${hy - 16} v-16 M${hx - 4} ${hy - 20} v-20 M${hx + 4} ${hy - 20} v-20 M${hx + 12} ${hy - 16} v-14" stroke="${INK}" stroke-width="2" opacity=".5"/>`;
  s += `<path d="M-40 -200 q40 -14 80 0" stroke="#fafdff" stroke-width="9" fill="none" opacity=".9"/>`;
  s += `<circle cx="0" cy="${-246 + (o.turn ? 0 : 0)}" r="40" fill="${o.turn ? skin : '#3a3030'}" stroke="${INK}" stroke-width="6"/>`;
  if (o.turn) s += `<circle cx="-12" cy="-250" r="14" fill="#ff2a1a" opacity=".4"/><circle cx="-12" cy="-250" r="5" fill="#ff3a2a"/>`;
  else s += `<path d="M-38 -250 Q0 -300 38 -250" fill="${['#5a4a3a', '#8a3a3a', '#2a3a5a', '#d8d8dc', '#4a3a2e', '#6a6a60'][seed % 6]}" stroke="${INK}" stroke-width="4"/>`;
  s += `<ellipse cx="0" cy="-284" rx="26" ry="8" fill="#fafdff" opacity=".9"/></g>`; return s; }

// the patrol hut, front view. o: lit, sun, sheet, wake, ring (0 none,1 far,2 close), door figures (df)
function pHut(cx, by, sc, L, o = {}) { const n = pN(L), t = o.t || 0; let s = `<g transform="translate(${cx} ${by}) scale(${sc})">`;
  if (o.lit) s += `<ellipse cx="-190" cy="60" rx="330" ry="80" fill="#ffb048" opacity=".28"/><path d="M-260 -120 L-120 -120 L40 140 L-420 140Z" fill="#ffb048" opacity=".12"/>`;
  s += R(-330, -330, 660, 330, n ? '#4a3020' : '#8a5a38', 7);
  for (let x = -330; x < 330; x += 60) s += `<path d="M${x} -330 V0" stroke="${INK}" stroke-width="3" opacity=".45"/>`;
  s += `<path d="M-390 -316 L0 -520 L390 -316 L390 -284 L0 -488 L-390 -284Z" fill="${n ? '#8ea0bc' : '#fafdff'}" stroke="${INK}" stroke-width="7"/><path d="M-372 -300 Q-200 -280 -120 -330 Q60 -300 160 -340 Q280 -290 372 -300" stroke="${n ? '#b8c8de' : '#ffffff'}" stroke-width="22" fill="none"/>`;
  s += R(170, -600, 60, 130, n ? '#3a3a40' : '#6a6a70', 6);
  if (o.lit) for (let k = 0; k < 3; k++) s += `<circle cx="${200 + Math.sin(t + k) * 12 + k * 10}" cy="${-640 - k * 60 - (t * 30 % 60)}" r="${22 + k * 10}" fill="#c8d0dc" opacity="${.35 - k * .08}"/>`;
  // window
  s += R(-260, -250, 170, 130, '#3a2618', 8) + `<rect x="-250" y="-240" width="150" height="110" fill="${o.lit ? '#ffb347' : (n ? '#16223a' : '#cfe0ec')}"/>` + `<path d="M-175 -240 V-130 M-250 -185 H-100" stroke="#3a2618" stroke-width="9"/>`;
  if (o.lit) s += `<rect x="-250" y="-240" width="150" height="110" fill="#fff2b0" opacity="${.25 + .1 * Math.sin(t * 9)}"/>`;
  else s += `<path d="M-246 -236 l30 20 M-150 -236 l-24 26 M-244 -150 l26 -14" stroke="#eef8ff" stroke-width="5" opacity=".7"/>`;
  // door: red steel with white cross
  const dc = n ? '#8a1a16' : '#c42a20';
  s += R(20, -280, 200, 280, '#2a1a10', 8) + `<rect x="30" y="-270" width="180" height="270" fill="${dc}"/>`;
  if (o.sun) s += `<rect x="30" y="-270" width="180" height="270" fill="#ff8a3a" opacity="${.25 + .1 * Math.sin(t * 3)}"/>` + [0, 1, 2].map(k => `<path d="M${60 + k * 60} -290 q-14 -30 0 -60 q14 -30 0 -60" stroke="#fff2d0" stroke-width="5" fill="none" opacity=".55"/>`).join('');
  s += `<rect x="100" y="-240" width="40" height="110" fill="#f4efe6"/><rect x="65" y="-205" width="110" height="40" fill="#f4efe6"/><circle cx="190" cy="-130" r="9" fill="#d8c070" stroke="${INK}" stroke-width="3"/>`;
  if (!o.sun && !o.lit) s += `<path d="M36 -260 l40 14 M150 -40 l50 -10 M40 -60 l30 -20" stroke="#eef8ff" stroke-width="5" opacity=".6"/>`;
  if (o.open) s += `<rect x="30" y="-270" width="180" height="270" fill="#2a1206"/><rect x="40" y="-260" width="160" height="260" fill="#ff9a3a" opacity=".55"/><path d="M30 -270 L-30 -250 L-30 10 L30 0Z" fill="${dc}" stroke="${INK}" stroke-width="6"/>`;
  if (o.sheet) s += `<path d="M10 -296 L230 -296 L238 4 Q190 -10 150 6 Q110 -12 70 6 Q40 -8 6 4Z" fill="#f2f4f6" stroke="${INK}" stroke-width="6"/><path d="M60 -290 q-10 140 6 290 M120 -292 q12 150 -4 296 M180 -290 q-10 140 8 290" stroke="#c8d0da" stroke-width="5" fill="none"/>`;
  s += `<path d="M-360 0 Q0 -26 360 0 L380 30 H-380Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="5"/>`;
  s += `</g>`;
  // the six at the door
  if (o.df) { const dx = cx + 120 * sc, dy = by + 10 * sc; [[-70, 0], [60, 4], [-10, 12]].forEach(([ox, oy], k) => s += backFig(dx + ox * sc, dy + oy * sc + 60 * sc, .82 * sc, k + 1, { wake: o.wake, turn: o.turn && k === 1, t })); }
  return s; }
// a ring of frozen people standing in the snow around the hut (all facing the door)
function pRing(cx, by, sc, L, close, wake, t) { const pos = close ? [[-560, 40, .9], [-440, 120, 1], [500, 60, .95], [640, 130, 1.05], [-700, -20, .75], [760, -10, .8], [-300, 170, 1.08], [360, 180, 1.1], [-860, 60, .9], [900, 80, .9]]
  : [[-760, -40, .7], [-640, 60, .8], [700, -30, .72], [840, 40, .8], [-900, -80, .6], [980, -70, .62], [-520, 150, .92], [560, 160, .94], [-1040, 20, .7], [1100, 10, .72], [-380, 240, 1.02], [420, 250, 1.04]];
  let s = ''; pos.forEach(([dx, dy, k], i) => { const x = cx + dx * sc, y = by + dy * sc; s += crowdAt(x, y, k * sc * 1.25, L, i + 70);
    if (wake) s += `<circle cx="${x - 8 * k * sc * 1.25}" cy="${y - 166 * k * sc * 1.25}" r="${5 * k * sc * 1.25}" fill="#ff3a2a"/><circle cx="${x + 8 * k * sc * 1.25}" cy="${y - 166 * k * sc * 1.25}" r="${5 * k * sc * 1.25}" fill="#ff3a2a"/>`; });
  return s; }
function pExt(L, o = {}) { let s = sSky(L) + pines(0, 1920, 760, .8, 16, 21, L) + snowGround(820, L, 5);
  s += pRing(900, 900, 1, L, o.close, o.wake, 0) + pHut(900, 880, 1, L, Object.assign({ df: 1 }, o));
  return s; }
ENV.pext = L => pExt(L); ENV.pextl = L => pExt(L, { lit: 1 }); ENV.pexth = L => pExt(L, { lit: 1, wake: 1, close: 1 });
ENV.pextd = L => pExt(L, { sun: 1 }); ENV.pexts = L => pExt(L, { sheet: 1 }); ENV.pextc = L => pExt(L, { close: 1 }); ENV.pextw = L => pExt(L, { close: 1, wake: 1 });
ENV.pextt = L => pExt(L, { turn: 1 });

// ----- the ridge: hut low left, helipad up on the right -----
function pRidge(L, o = {}) { const n = pN(L); let s = sSky(L);
  const sn = n ? '#3a4e72' : '#e4edf4', sh = n ? '#2a3a5a' : '#c4d2de';
  s += `<path d="M0 1080 V860 Q500 820 900 700 Q1300 560 1920 430 V1080Z" fill="${sn}" stroke="${INK}" stroke-width="7"/>` + snowTex(100, 760, 1900, 1060, 31, 26, sh);
  // helipad
  s += `<path d="M1380 560 L1720 500 L1760 530 L1420 594Z" fill="${n ? '#5a4a3a' : '#8a6a4a'}" stroke="${INK}" stroke-width="6"/><path d="M1420 594 V640 M1756 530 V576" stroke="${INK}" stroke-width="10"/>`;
  s += `<g transform="translate(1570 548) skewX(-30) scale(1 .35)"><path d="M-60 -70 V70 M60 -70 V70 M-60 0 H60" stroke="#f2c418" stroke-width="26"/></g>`;
  s += `<path d="M1800 520 V380" stroke="${INK}" stroke-width="8"/><path d="M1800 384 L1880 400 L1876 420 L1800 416Z" fill="#ff8a1a" stroke="${INK}" stroke-width="4"/>`;
  s += pRing(440, 900, .42, L, o.open ? 1 : 0, o.wake, 0) + pHut(440, 890, .42, L, { lit: o.lit, df: 1, wake: o.wake, open: o.open });
  if (o.tracks) s += `<path d="M560 900 Q900 820 1200 700 Q1400 620 1560 560" stroke="${sh}" stroke-width="16" fill="none" stroke-dasharray="20 18"/>`;
  return s; }
ENV.pridge = L => pRidge(L); ENV.pridgel = L => pRidge(L, { lit: 1, wake: 1 }); ENV.pridget = L => pRidge(L, { tracks: 1, lit: 1, wake: 1 }); ENV.pridgeo = L => pRidge(L, { tracks: 1, lit: 1, wake: 1, open: 1 });

// ----- close-up: the red door from the outside, hands on the steel -----
ENV.pdoorx = L => { const n = pN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3a2416' : '#6a4228'}"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<path d="M${x} 0 V1080" stroke="${INK}" stroke-width="4" opacity=".5"/>`;
  s += R(470, -20, 980, 1120, '#1a120c', 12) + `<rect x="500" y="0" width="920" height="1080" fill="${n ? '#8a1a16' : '#c42a20'}"/>`;
  for (let y = 60; y < 1080; y += 180) for (const x of [530, 1390]) s += `<circle cx="${x}" cy="${y}" r="9" fill="#5a0e0a" stroke="${INK}" stroke-width="3"/>`;
  s += `<rect x="880" y="40" width="160" height="380" fill="#f4efe6" opacity=".95"/><rect x="760" y="150" width="400" height="160" fill="#f4efe6" opacity=".95"/>`;
  s += `<rect x="1330" y="560" width="40" height="120" rx="10" fill="#c8b060" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M0 1000 Q960 960 1920 1000 V1080 H0Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="6"/>`;
  return s; };
ENV.pdoorxl = ENV.pdoorx;

// ----- inside the hut -----
function pIn(L, o = {}) { const n = pN(L), w = L === 'hwarm'; let s = `<rect width="1920" height="1080" fill="${w ? '#6a4630' : n ? '#5a4232' : '#5a3a26'}"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" y="0" width="118" height="880" fill="${(x / 120) % 2 ? (w ? '#7a5034' : n ? '#62483a' : '#6a4630') : (w ? '#704a30' : n ? '#584032' : '#5e3e28')}" stroke="${INK}" stroke-width="3"/>`;
  s += `<rect y="880" width="1920" height="200" fill="${w ? '#4a3020' : n ? '#3e2c20' : '#2a1c12'}"/><path d="M0 880 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="0" y="0" width="1920" height="90" fill="#2a1c12" stroke="${INK}" stroke-width="6"/>`;
  // window (back wall, left)
  s += R(150, 220, 340, 280, '#2a1c12', 10) + `<rect x="168" y="238" width="304" height="244" fill="${n ? '#14203a' : '#dfeaf2'}"/>` + `<path d="M320 238 V482 M168 360 H472" stroke="#2a1c12" stroke-width="12"/>`;
  s += `<path d="M176 250 l40 26 M460 250 l-40 30 M178 470 l50 -20 M462 470 l-36 -26" stroke="#eef8ff" stroke-width="6" opacity=".7"/>`;
  if (o.blizz) s += snowTex(170, 240, 470, 480, 7, 14, '#eef4fa');
  // tally marks under the window
  for (let k = 0; k < 9; k++) s += `<path d="M${180 + k * 34} 560 l12 -4 v40 M${184 + k * 34} 560 v40 M${192 + k * 34} 560 v40 M${200 + k * 34} 560 v40 M${176 + k * 34} 590 l34 -24" stroke="#d8c8a8" stroke-width="3" opacity=".6"/>`;
  // shelves + boxes
  s += `<rect x="560" y="300" width="380" height="14" fill="#2a1c12"/><rect x="560" y="440" width="380" height="14" fill="#2a1c12"/>`;
  const nb = o.empty ? 1 : 5; for (let k = 0; k < nb; k++) s += R(574 + k * 72, 236, 62, 64, '#d8c08a', 4) + `<path d="M${590 + k * 72} 260 h30" stroke="#8a6a3a" stroke-width="4"/>`;
  s += R(580, 380, 110, 60, '#3a3e46', 5) + `<path d="M600 380 l-14 -60" stroke="${INK}" stroke-width="5"/><circle cx="660" cy="410" r="10" fill="#4fe07a"/>` + R(720, 392, 60, 48, '#f4efe6', 4) + `<path d="M750 398 v36 M732 416 h36" stroke="#c42a20" stroke-width="7"/>`;
  // bunk
  if (!o.burnt) s += `<rect x="560" y="700" width="420" height="40" fill="#5a3a22" stroke="${INK}" stroke-width="6"/><rect x="570" y="676" width="400" height="30" rx="10" fill="#3a5a7a" stroke="${INK}" stroke-width="4"/><path d="M570 740 V880 M970 740 V880" stroke="#3a2618" stroke-width="16"/>`;
  else s += `<path d="M570 860 l120 -30 l30 40 M820 870 l80 -20" stroke="#2a1c12" stroke-width="14"/>`;
  // stove + pipe
  const lit = o.lit;
  if (lit) s += `<ellipse cx="1230" cy="760" rx="300" ry="240" fill="#ffb048" opacity=".22"/>`;
  s += `<path d="M1230 560 V90" stroke="${INK}" stroke-width="30"/><path d="M1230 560 V90" stroke="#3a3a40" stroke-width="20"/>`;
  s += R(1110, 560, 240, 320, '#2a2a30', 8) + R(1160, 650, 140, 110, lit ? '#2a0e04' : '#101014', 6);
  if (lit) s += `<path d="M1176 756 Q1200 680 1220 720 Q1236 650 1256 716 Q1272 676 1288 756Z" fill="#ff8a1a" stroke="${INK}" stroke-width="3"/><path d="M1206 756 Q1230 700 1254 756Z" fill="#ffd45a"/><rect x="1110" y="560" width="240" height="320" fill="#ff6a1a" opacity=".12"/>`;
  s += R(1130, 540, 200, 26, '#3a3a40', 5);
  // logs
  const nl = o.logs == null ? 7 : o.logs; for (let k = 0; k < nl; k++) { const x = 1400 + (k % 4) * 0 + (k % 3) * 46, y = 850 - Math.floor(k / 3) * 40; s += `<circle cx="${x}" cy="${y}" r="20" fill="#a8743c" stroke="${INK}" stroke-width="4"/><circle cx="${x}" cy="${y}" r="7" fill="#d8a060"/>`; }
  // red steel door (right) + wooden bar
  s += R(1560, 250, 300, 630, '#1a120c', 10) + `<rect x="1574" y="262" width="272" height="618" fill="${n ? '#9a2018' : '#b8261e'}"/>`;
  s += `<rect x="1690" y="300" width="40" height="120" fill="#f4efe6" opacity=".9"/><rect x="1650" y="340" width="120" height="40" fill="#f4efe6" opacity=".9"/>`;
  s += `<rect x="1540" y="560" width="340" height="30" fill="#6a4628" stroke="${INK}" stroke-width="5"/>`;
  if (!o.warmdoor) s += `<path d="M1586 280 l40 20 M1830 300 l-34 30 M1590 840 l50 -30 M1830 850 l-40 -26" stroke="#eef8ff" stroke-width="6" opacity=".75"/>`;
  else s += `<rect x="1574" y="262" width="272" height="618" fill="#ff7a2a" opacity=".18"/>`;
  return s; }
ENV.pin = L => pIn(L); ENV.pinl = L => pIn(L, { lit: 1, warmdoor: 1 }); ENV.pinb = L => pIn(L, { blizz: 1, logs: 3 });
ENV.pinx = L => pIn(L, { lit: 1, warmdoor: 1, burnt: 1, logs: 0, empty: 1 });

// ----- close-up: the door from the inside, with a dial thermometer stuck to it -----
ENV.pdoori = L => { const n = pN(L), w = L === 'hwarm'; let s = `<rect width="1920" height="1080" fill="${w ? '#6a4630' : n ? '#584032' : '#5e3e28'}"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<path d="M${x} 0 V1080" stroke="${INK}" stroke-width="4" opacity=".5"/>`;
  s += R(420, -20, 1080, 1120, '#1a120c', 12) + `<rect x="450" y="0" width="1020" height="1080" fill="${n ? '#9a2018' : '#b8261e'}"/>`;
  s += `<rect x="410" y="560" width="1100" height="70" fill="#6a4628" stroke="${INK}" stroke-width="6"/>`;
  for (let y = 60; y < 1080; y += 180) for (const x of [480, 1440]) s += `<circle cx="${x}" cy="${y}" r="9" fill="#4a0c08" stroke="${INK}" stroke-width="3"/>`;
  return s; };

// ----- the helicopter + from the helicopter: the ridge of red doors, and one green one -----
function heliSVG(x, y, sc, t, f = 1) { let s = `<g transform="translate(${x} ${y}) scale(${sc * f} ${sc})">`;
  s += `<path d="M60 -10 L420 -30 L430 0 L80 30Z" fill="#4a5a3a" stroke="${INK}" stroke-width="6"/><path d="M400 -30 L440 -90 L470 -80 L440 0Z" fill="#4a5a3a" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M-180 -40 Q-170 -120 0 -124 Q130 -124 150 -40 Q150 40 60 50 L-120 50 Q-190 40 -180 -40Z" fill="#5a6a46" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-160 -40 Q-150 -100 -60 -104 L-40 -40Z" fill="#9ad0f0" stroke="${INK}" stroke-width="5"/><rect x="-20" y="-90" width="90" height="80" fill="#2a3424" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M-140 70 H120 M-100 50 V70 M80 50 V70" stroke="${INK}" stroke-width="8"/><path d="M0 -124 V-146" stroke="${INK}" stroke-width="12"/>`;
  const r = 340 * Math.abs(Math.cos(t * 40)); s += `<ellipse cx="0" cy="-150" rx="${340}" ry="14" fill="#2a2a2a" opacity=".25"/><path d="M${-r} -150 H${r}" stroke="${INK}" stroke-width="9"/>`;
  s += `<circle cx="440" cy="-60" r="${40}" fill="#2a2a2a" opacity=".2"/><circle cx="20" cy="40" r="10" fill="#ff3a2a"/>`;
  return s + `</g>`; }
ENV.paerial = L => { const n = pN(L); let s = sSky(L);
  s += `<path d="M0 1080 V700 L400 480 L700 600 L1060 260 L1400 520 L1700 380 L1920 520 V1080Z" fill="${n ? '#3a4e72' : '#e4edf4'}" stroke="${INK}" stroke-width="7"/><path d="M1060 260 L1130 330 L1060 350 L990 330Z" fill="#fff" stroke="${INK}" stroke-width="4"/>`;
  [[300, 760, .16], [700, 700, .14], [1420, 640, .14], [1720, 560, .13], [500, 930, .2], [1300, 900, .2]].forEach(([x, y, sc], i) => { s += pRing(x, y, sc * 1.6, L, 0, 0, 0) + pHut(x, y, sc, L, { df: 0 }); });
  // the highest hut: a green door, one lit window, footprints to it
  s += `<path d="M880 640 Q940 520 1000 420 Q1030 380 1040 346" stroke="${n ? '#2a3a5a' : '#c4d2de'}" stroke-width="7" fill="none" stroke-dasharray="6 10"/>`;
  s += `<g transform="translate(1040 350) scale(.16)">` + R(-330, -330, 660, 330, n ? '#4a3020' : '#8a5a38', 7) + `<path d="M-390 -316 L0 -520 L390 -316Z" fill="#eef4fa" stroke="${INK}" stroke-width="7"/><rect x="30" y="-270" width="180" height="270" fill="#2e8a4a" stroke="${INK}" stroke-width="8"/><rect x="-250" y="-240" width="150" height="110" fill="#ffb347" stroke="${INK}" stroke-width="8"/></g>`;
  return s; };

// ----- cards: Noa's body temperature -----
function btempCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="${c.dark ? '#0e1622' : CREAM}"/>`; const fg = c.dark ? '#f1ece2' : '#222';
  s += T(960, 150, 56, c.title || 'NOA · BODY TEMPERATURE', fg, 900, 'middle', 'letter-spacing="4"');
  const q = clamp(p * 2, 0, 1), v = c.from_ + (c.temp - c.from_) * ease(q), bad = v < 36;
  s += `<g transform="translate(560 620) scale(3.4)">` + noaSVG(0, 0, c.scarf ? 2 : 1) + `</g>`;
  s += T(1300, 600, 190, v.toFixed(1) + '°', bad ? '#e0402a' : '#3aa060', 900);
  s += T(1300, 700, 40, 'SAFE: 36.5 – 37.5 °C', fg, 800) + `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(1300, 790, 44, c.note || '', bad ? '#e0402a' : fg, 900) + `</g>`;
  return s; }
const _cardS12 = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'btemp') return btempCard(c, p, t); return _cardS12(c, p, t, dur); };

// ----- fx: hands on the door (close-up), dial on the inside, heli, sheet tearing -----
const _fxS12 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS12(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('dhands')) { const hw = shot.hw || 0, n = shot.nh || 6;
    const H = [[660, 760, -96, 1.0], [1180, 700, -84, 1.05], [880, 520, -92, .95], [1300, 380, -100, .9], [600, 380, -80, .9], [1060, 880, -90, 1.0], [760, 960, -70, .95], [1420, 860, -110, .9]];
    H.slice(0, n).forEach(([x, y, a, sc], k) => { s += snowHand(x, y + (hw ? Math.sin(t * 3 + k) * 4 : 0), a, sc * 1.25, t, k, { still: !hw, frost: !hw && !shot.heat }); });
    if (shot.heat) for (let k = 0; k < 7; k++) { const y = (lt * 60 + k * 150) % 1000; s += `<path d="M${560 + k * 130} ${y + 60} q-16 -30 0 -60 q16 -30 0 -60" stroke="#fff2d0" stroke-width="6" fill="none" opacity=".45"/>`; }
    if (shot.heat) for (let k = 0; k < 6; k++) s += `<path d="M${640 + k * 140} ${120 + k * 30} v${20 + (lt * 40 + k * 17) % 80}" stroke="#cfe8ff" stroke-width="7" stroke-linecap="round" opacity=".8"/>`; }
  if (!front && has('ddial')) { const v = shot.dv0 + (shot.dv1 - shot.dv0) * ease(clamp(p * 1.6, 0, 1)), ang = -135 + (v + 30) / 40 * 270;
    s += `<g transform="translate(960 380)"><circle r="130" fill="#f4efe6" stroke="${INK}" stroke-width="10"/><path d="M-92 92 A130 130 0 1 1 92 92" stroke="#6aa8e0" stroke-width="14" fill="none" opacity=".5"/>`;
    s += `<g transform="rotate(${ang})"><path d="M0 0 V-104" stroke="#c33a2f" stroke-width="9" stroke-linecap="round"/></g><circle r="14" fill="${INK}"/>` + T(0, 80, 46, (Math.round(v) > 0 ? '+' : Math.round(v) < 0 ? '−' : '') + Math.abs(Math.round(v)) + '°', v > -10 ? '#c33a2f' : '#2a6ab0', 900) + `</g>`; }
  if (front && has('heli')) { const pos = shot.hp || [1500, 300, .8], hx = pos[0] + (pos[3] || 0) * lt, hy = pos[1] + (pos[4] || 0) * lt; s += heliSVG(hx, hy, pos[2], t, pos[5] || 1); }
  if (front && has('sunb')) s += `<circle cx="1700" cy="160" r="90" fill="#fff4c0" opacity=".9"/><circle cx="1700" cy="160" r="220" fill="#fff4c0" opacity=".18"/>`;
  if (front && has('glowin')) s += `<rect width="1920" height="1080" fill="#ff8a2a" opacity="${.08 + .04 * Math.sin(t * 8)}"/>`;
  return s; };
const _iconS12 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'pshade') return g(`<circle cx="-70" cy="-60" r="30" fill="#ffd23a" stroke="${INK}" stroke-width="5"/>` + [0,1,2,3,4,5,6,7].map(i => `<path d="M${-70 + 42 * Math.cos(i * .785)} ${-60 + 42 * Math.sin(i * .785)} l${12 * Math.cos(i * .785)} ${12 * Math.sin(i * .785)}" stroke="#e8a010" stroke-width="6"/>`).join('') + `<rect x="-10" y="-90" width="90" height="150" fill="#c42a20" stroke="${INK}" stroke-width="6"/><path d="M-16 -96 H86 L92 70 Q60 60 36 72 Q10 60 -20 70Z" fill="#f4f6f8" stroke="${INK}" stroke-width="5"/><path d="M14 -90 q-6 80 4 156 M54 -90 q6 80 -4 156" stroke="#c8d0da" stroke-width="4" fill="none"/>`);
  if (k === 'plog') return g(`<rect x="-50" y="-22" width="90" height="44" rx="6" fill="#a8743c" stroke="${INK}" stroke-width="5"/><ellipse cx="42" cy="0" rx="14" ry="22" fill="#d8a060" stroke="${INK}" stroke-width="5"/><circle cx="42" cy="0" r="6" fill="#a8743c"/>`);
  return _iconS12(k, x, y, s); };

// =====================================================================
// ===== S2E13: THE SNOWPLOW (Plow Four, Arlen pass road) ===============
// =====================================================================
const xN = L => L === 'snight' || L === 'sred';
// ----- people: HEDDA (driver), OSCAR (9), KARL (Plow Seven) -----
const _torsoSP2x13 = torso, _hatSP2x13 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip, mx = k => n[0] + (h[0] - n[0]) * k, my = k => n[1] + (h[1] - n[1]) * k;
  const body = (c, w = 34) => P(`M${n[0] - w} ${n[1] + 4} L${n[0] + w} ${n[1] + 4} L${h[0] + w + 4} ${h[1] + 22} L${h[0] - w - 4} ${h[1] + 22}Z`, c, 5);
  const band = (k, w, c = '#e8eef2') => `<path d="M${mx(k) - w} ${my(k)} L${mx(k) + w} ${my(k)}" stroke="${c}" stroke-width="10"/>`;
  if (kind === 'hedda') return body('#f07c18', 36) + band(.45, 35) + band(.85, 37) + `<path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 18} ${n[0] + 30} ${n[1] + 2}" stroke="#2c3440" stroke-width="13" fill="none"/>`;
  if (kind === 'oscar') return body('#2a62b8', 32) + band(.5, 32, '#ffd23a') + `<path d="M${n[0]} ${n[1] + 6} L${h[0]} ${h[1] + 20}" stroke="#163a72" stroke-width="5"/><path d="M${n[0] - 28} ${n[1] + 2} Q${n[0]} ${n[1] - 14} ${n[0] + 28} ${n[1] + 2}" stroke="#ffd23a" stroke-width="12" fill="none"/>`;
  if (kind === 'karl') return body('#c46414', 36) + band(.45, 35, '#c9d4da') + band(.85, 37, '#c9d4da') + `<path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 14} ${n[0] + 30} ${n[1] + 2}" stroke="#eef8ff" stroke-width="10" fill="none"/>`;
  return _torsoSP2x13(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'hedda') return `<path d="M-56 16 Q-64 -72 0 -70 Q64 -72 56 16 Q48 -36 0 -40 Q-48 -36 -56 16Z" fill="#b9bcc2" stroke="${INK}" stroke-width="5"/><path d="M-54 -8 Q-50 -86 0 -88 Q50 -86 54 -8" fill="none" stroke="#2a2a30" stroke-width="10"/><rect x="-70" y="-20" width="26" height="40" rx="12" fill="#2e8a4a" stroke="${INK}" stroke-width="5"/><rect x="44" y="-20" width="26" height="40" rx="12" fill="#2e8a4a" stroke="${INK}" stroke-width="5"/>`;
  if (kind === 'oscar') return `<path d="M-54 -16 Q-56 -80 0 -82 Q56 -80 54 -16Z" fill="#7a5030" stroke="${INK}" stroke-width="5"/><path d="M-56 -26 Q0 -44 56 -26 L56 -12 Q0 -30 -56 -12Z" fill="#e9dcc0" stroke="${INK}" stroke-width="4"/><path d="M-54 -18 Q-72 14 -56 40 Q-40 36 -42 -10Z M54 -18 Q72 14 56 40 Q40 36 42 -10Z" fill="#7a5030" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="-86" r="12" fill="#e9dcc0" stroke="${INK}" stroke-width="4"/>`;
  if (kind === 'karl') return `<circle r="49" fill="#7f9ab8" opacity=".42"/><path d="M-20 16 Q-10 8 0 15 Q10 8 20 16 Q8 22 0 18 Q-8 22 -20 16Z" fill="#eef4fa" stroke="${INK}" stroke-width="3"/><path d="M-30 34 l4 6 M-16 40 l2 7 M0 42 v8 M16 40 l-2 7 M30 34 l-4 6" stroke="#eef4fa" stroke-width="5" stroke-linecap="round"/><path d="M-52 -20 Q-50 -72 0 -72 Q50 -72 52 -20Z" fill="#3a4250" stroke="${INK}" stroke-width="5"/><path d="M-8 -26 h72" stroke="${INK}" stroke-width="9" stroke-linecap="round"/><path d="M-40 -64 q40 -12 80 0 M-30 -24 l-8 14 M20 -22 l6 16" stroke="#f4faff" stroke-width="6" fill="none"/>`;
  return _hatSP2x13(kind, v, e); };

const HS = (kind, x, wy, w, h, e, L, f = 0, s = 1) => { const id = 'hs' + (_sb++); return `<clipPath id="${id}"><rect x="${x - w / 2}" y="${wy}" width="${w}" height="${h}"/></clipPath><g clip-path="url(#${id})">` + figure({ k: kind, x: x, y: wy + 74 * s + 178 * s, s, p: 'sit', f, e }, 1, 1, L) + `</g>`; };

// ----- the orange plow, side view, facing right (origin = ground, middle) -----
function plow(x, y, sc, L, o = {}) { const n = xN(L), or = o.dead ? '#b86418' : (n ? '#d9700f' : '#f08418'), or2 = n ? '#a9540a' : '#c46410', t = o.t || 0; let s = `<g transform="translate(${x} ${y}) scale(${sc * (o.flip ? -1 : 1)} ${sc})">`;
  // chassis + rear bed
  s += `<rect x="-420" y="-150" width="760" height="62" fill="#2c2f36" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-430 -150 L-400 -300 H-130 L-110 -150Z" fill="${or2}" stroke="${INK}" stroke-width="8"/><path d="M-384 -282 H-148 M-396 -224 H-134" stroke="${INK}" stroke-width="5" opacity=".5"/>`;
  s += `<path d="M-400 -300 Q-270 -350 -130 -300" fill="#eef4f8" stroke="${INK}" stroke-width="5"/>`;
  // cab
  s += `<path d="M-110 -150 V-440 Q-110 -466 -84 -466 H180 Q206 -466 214 -444 L262 -300 H330 Q344 -298 344 -282 V-150Z" fill="${or}" stroke="${INK}" stroke-width="9"/>`;
  s += `<path d="M-92 -446 H176 Q192 -446 198 -432 L240 -308 H-92Z" fill="${o.lit ? '#d8a050' : (n ? '#16223a' : '#bcd4e4')}" stroke="${INK}" stroke-width="6"/>`;
  const who = o.cab || []; const slots = { 1: [-30], 2: [-30, 110], 3: [-44, 52, 140] }[who.length] || [];
  who.forEach((k, i) => { s += HS(k, slots[i], -444, 118, 134, (o.ex || [])[i] || 'fear', L, 0, k === 'oscar' ? .66 : .82); });
  s += `<path d="M2 -446 V-308 M96 -446 V-308" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-70 -436 L-20 -436 L-80 -340Z" fill="#fff" opacity=".18"/>`;
  s += `<path d="M2 -300 V-160 M-70 -270 h40" stroke="${INK}" stroke-width="6"/>`;
  if (o.num) s += `<circle cx="140" cy="-225" r="52" fill="#f4efe6" stroke="${INK}" stroke-width="6"/><text x="${o.flip ? -140 : 140}" y="-200" ${o.flip ? 'transform="scale(-1 1)"' : ''} font-size="76" font-weight="900" text-anchor="middle" fill="${INK}" font-family="DejaVu Sans">${o.num}</text>`;
  // beacon
  const on = !o.dead && Math.floor(t * 3) % 2 === 0;
  s += `<rect x="-20" y="-506" width="90" height="40" rx="14" fill="${o.dead ? '#8a7a3a' : '#ffb81a'}" stroke="${INK}" stroke-width="6"/>` + (on ? `<circle cx="25" cy="-486" r="80" fill="#ffc53a" opacity=".22"/>` : '');
  s += `<path d="M-108 -466 q60 -28 120 0 q60 -26 180 2" stroke="#f4faff" stroke-width="14" fill="none" stroke-linecap="round"/>`;
  // exhaust stack
  s += `<rect x="-140" y="-420" width="24" height="270" fill="#3a3d44" stroke="${INK}" stroke-width="6"/>`;
  if (!o.dead && !o.noex) for (let k = 0; k < 4; k++) { const q = (t * .6 + k / 4) % 1; s += `<circle cx="${-128 - q * 110}" cy="${-430 - q * 160}" r="${18 + q * 46}" fill="#c8d0dc" opacity="${.45 * (1 - q)}"/>`; }
  // headlights
  s += `<rect x="300" y="-270" width="44" height="36" rx="8" fill="${o.dead ? '#5a5a52' : '#fff6c8'}" stroke="${INK}" stroke-width="5"/>`;
  // blade
  s += `<rect x="320" y="-168" width="150" height="58" rx="10" fill="#8a929c" stroke="${INK}" stroke-width="8"/><path d="M430 -262 Q520 -250 540 -150 Q556 -70 524 6 L462 6 Q486 -130 400 -238Z" fill="#c9ced6" stroke="${INK}" stroke-width="9"/><path d="M452 -236 Q514 -180 510 -30" stroke="#8a929c" stroke-width="8" fill="none"/><path d="M462 6 H536" stroke="#e8b820" stroke-width="16"/>`;
  // wheels
  for (const [wx, spin] of [[-310, o.spin], [-170, o.spin], [240, 0]]) { const a = spin ? t * 20 : 0;
    s += `<circle cx="${wx}" cy="-72" r="80" fill="#1b1c20" stroke="${INK}" stroke-width="8"/><circle cx="${wx}" cy="-72" r="34" fill="#8a929c" stroke="${INK}" stroke-width="6"/><g transform="rotate(${a * 57} ${wx} -72)"><path d="M${wx - 30} -72 H${wx + 30} M${wx} -102 V-42" stroke="${INK}" stroke-width="7"/></g>`;
    if (o.chains && wx < 0) for (let k = 0; k < 10; k++) { const an = k * .628; s += `<path d="M${wx + Math.cos(an) * 56} ${-72 + Math.sin(an) * 56} L${wx + Math.cos(an + .2) * 86} ${-72 + Math.sin(an + .2) * 86}" stroke="#aab4be" stroke-width="9" stroke-linecap="round"/>`; } }
  if (o.spin) for (let k = 0; k < 34; k++) { const q = (t * 1.8 + rnd(k)) % 1; s += `<circle cx="${-390 - q * (220 + rnd(k + 3) * 200)}" cy="${-20 - Math.sin(q * 2.6) * (130 + rnd(k + 5) * 140)}" r="${6 + rnd(k + 8) * 14}" fill="#f4faff" opacity="${1 - q}"/>`; }
  return s + `</g>`; }

const xsnow = (n) => n ? '#3a4e72' : '#e4edf4';
// a frozen person locked in the snow (origin = feet). wake: red eyes
function frozen(x, y, sc, seed, wake, t = 0) { const jit = wake ? Math.sin(t * 8 + seed) * 4 : 0;
  let s = figure({ k: 'inf', x: x + jit, y, s: sc, p: wake && seed % 3 === 0 ? 'press' : (seed % 4 === 1 ? 'reach' : 'still'), f: seed % 2, v: seed % 6, e: 'fear' }, wake ? t : 0, wake ? t * .3 : 0, 'snight');
  if (!wake) s += `<circle cx="${x}" cy="${y - 210 * sc}" r="${52 * sc}" fill="#9ab8d8" opacity=".34"/>`;
  else { const f = seed % 2 ? -1 : 1; s += `<circle cx="${x + jit - 14 * sc * f}" cy="${y - 216 * sc}" r="${16 * sc}" fill="#ff2a1a" opacity=".45"/><circle cx="${x + jit + 15 * sc * f}" cy="${y - 218 * sc}" r="${16 * sc}" fill="#ff2a1a" opacity=".45"/><circle cx="${x + jit - 14 * sc * f}" cy="${y - 216 * sc}" r="${6 * sc}" fill="#ff5a3a"/><circle cx="${x + jit + 15 * sc * f}" cy="${y - 218 * sc}" r="${6 * sc}" fill="#ff5a3a"/>`; }
  return s; }
// snow wall (side view) with people locked inside, left edge at x0
function sideWall(x0, L, o = {}) { const n = xN(L), t = o.t || 0; let s = `<path d="M${x0} 1080 L${x0 + 40} 880 L${x0 - 10} 690 L${x0 + 60} 520 L${x0 + 30} 360 L${x0 + 140} 250 L1960 190 V1080Z" fill="${n ? '#7a92b8' : '#cfe0ee'}" stroke="${INK}" stroke-width="8"/>`;
  const pos = [[130, 940, .95], [330, 900, .9], [520, 960, 1], [700, 910, .9], [230, 650, .8], [430, 620, .85], [640, 660, .8], [340, 420, .65], [580, 400, .65], [760, 560, .7]];
  pos.forEach(([dx, y, k], i) => { s += frozen(x0 + dx, y, k, i + (o.seed || 0), o.wake, t); });
  s += `<path d="M${x0} 1080 L${x0 + 40} 880 L${x0 - 10} 690 L${x0 + 60} 520 L${x0 + 30} 360 L${x0 + 140} 250 L1960 190 V1080Z" fill="#dceaff" opacity="${o.wake ? .12 : .3}"/>` + snowTex(x0 + 40, 300, 1900, 1060, 41, 26, '#f4faff');
  if (o.drip) for (let k = 0; k < 24; k++) { const y = (t * 120 + rnd(k) * 600) % 640; s += `<path d="M${x0 + 30 + rnd(k + 2) * 700} ${330 + y} v${16 + rnd(k + 4) * 24}" stroke="#cfe8ff" stroke-width="8" stroke-linecap="round"/>`; }
  if (o.wake) [[20, 720, 190], [70, 500, 165]].forEach(([dx, y, a], i) => { s += snowHand(x0 + dx, y, a, 1.0, t, i, {}); });
  return s; }
const beam = (x, y, x1, y0, y1, a = .26) => `<path d="M${x} ${y - 14} L${x1} ${y0} V${y1} L${x} ${y + 14}Z" fill="#fff2b0" opacity="${a}"/>`;
function xBack(L, gy = 960) { const n = xN(L); let s = sSky(L) + pines(0, 1920, 700, .7, 16, 33, L);
  s += `<path d="M0 ${gy - 260} Q400 ${gy - 330} 800 ${gy - 240} T1920 ${gy - 280} V1080 H0Z" fill="${n ? '#2e4064' : '#d2dee8'}" stroke="${INK}" stroke-width="6"/>` + snowGround(gy - 20, L, 9); return s; }
function xFace(L, t, o = {}) { let s = xBack(L, 980);
  s += sideWall(1170, L, { wake: o.wake, drip: o.drip, t });
  s += plow(560, o.sink ? 1010 : 965, o.s || .95, L, Object.assign({ t, cab: ['hedda', 'oscar', 'you'] }, o));
  if (o.sink) s += `<path d="M60 1080 Q80 940 220 950 Q330 910 420 990 L520 1080Z" fill="${xsnow(xN(L))}" stroke="${INK}" stroke-width="7"/>`;
  s += beam(880, 965 - 250 * .95, 1800, 300, 1040);
  return s; }

// ----- through the windshield: headlights on the wall of frozen people -----
function xPov(L, t, o = {}) { const n = xN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#5a749a' : '#b8cbe0'}"/>`;
  s += `<path d="M0 0 H1920 V150 Q1500 90 1200 140 T600 120 T0 160Z" fill="#101a30" stroke="${INK}" stroke-width="8"/>`;
  const rows = [[330, 560, .95, 9], [240, 720, 1.25, 7], [200, 930, 1.6, 6]];
  rows.forEach(([x0, y, k, cnt], r) => { for (let i = 0; i < cnt; i++) { const x = x0 + i * ((1920 - 2 * x0) / (cnt - 1)) + (rnd(r * 9 + i) - .5) * 80; s += frozen(x, y + (rnd(i + r) - .5) * 40 + 200 * k * .5, k, r * 11 + i, o.wake && (o.wake > 1 || (r * 11 + i) % 3 === 0), t); }
    s += `<rect y="120" width="1920" height="960" fill="#cfe2ff" opacity="${o.wake ? .03 : .12}"/>`; });
  s += `<ellipse cx="960" cy="640" rx="860" ry="430" fill="#fff2b0" opacity=".16"/>` + snowTex(100, 200, 1820, 900, 71, 18, '#f4faff');
  if (o.drip) for (let k = 0; k < 30; k++) { const y = (t * 150 + rnd(k) * 700) % 700; s += `<path d="M${100 + rnd(k + 2) * 1720} ${180 + y} v${20 + rnd(k + 4) * 30}" stroke="#e4f4ff" stroke-width="8" stroke-linecap="round"/>`; }
  if (o.wake > 1) [[560, 760, -80], [1360, 700, -100], [960, 520, -90]].forEach(([x, y, a], i) => { s += snowHand(x, y + Math.sin(t * 6 + i) * 8, a, 1.3, t, i, {}); });
  // the cab frame, dash, wheel
  s += `<path d="M0 0 H1920 V1080 H0Z M120 90 Q960 40 1800 90 L1740 850 H180Z" fill="#8a4a10" fill-rule="evenodd" stroke="${INK}" stroke-width="12"/>`;
  s += `<path d="M960 66 V850" stroke="${INK}" stroke-width="20"/>`;
  s += `<path d="M300 850 L800 520" stroke="#111" stroke-width="12" stroke-linecap="round"/><path d="M1120 850 L1620 520" stroke="#111" stroke-width="12" stroke-linecap="round"/>`;
  s += `<path d="M0 840 Q960 790 1920 840 V1080 H0Z" fill="#23262e" stroke="${INK}" stroke-width="10"/><rect x="1150" y="880" width="300" height="130" rx="18" fill="#3a3f48" stroke="${INK}" stroke-width="7"/><circle cx="1210" cy="946" r="26" fill="${o.wake ? '#ff3a2a' : '#4fe07a'}"/><path d="M1260 920 h160 M1260 950 h160 M1260 980 h160" stroke="#15171c" stroke-width="10"/>`;
  s += `<circle cx="560" cy="1010" r="230" fill="none" stroke="#111216" stroke-width="56"/><path d="M560 1010 L360 920 M560 1010 L760 920" stroke="#111216" stroke-width="34"/>`;
  if (o.hands !== 0) s += `<ellipse cx="370" cy="910" rx="48" ry="38" fill="#3a2a1c" stroke="${INK}" stroke-width="7"/><ellipse cx="750" cy="910" rx="48" ry="38" fill="#3a2a1c" stroke="${INK}" stroke-width="7"/><path d="M330 930 L200 1090 M790 930 L920 1090" stroke="#f07c18" stroke-width="80" stroke-linecap="round"/>`;
  return s; }

// ----- inside the cab (facing the three seats) -----
function xCab(L, t, o = {}) { const n = xN(L); let s = `<rect width="1920" height="1080" fill="${o.warm ? '#6a3a1c' : '#3a2e2a'}"/>`;
  s += `<path d="M0 0 H1920 V130 Q960 210 0 130Z" fill="#8a4a10" stroke="${INK}" stroke-width="8"/>`;
  const win = (x, w) => { let g = R(x, 190, w, 350, n ? '#14203a' : '#dfeaf2', 14, 'rx="50"') + snowTex(x + 30, 300, x + w - 130, 520, x % 97, 6, n ? '#6a7a96' : '#fff');
    for (let k = 0; k < 40; k++) { const q = (t * .25 + rnd(k + x)) % 1; g += `<circle cx="${x + 20 + rnd(k * 3 + x) * (w - 40)}" cy="${200 + q * 320}" r="4" fill="#eef4fa" opacity=".7"/>`; }
    const fr = o.frost == null ? 1 : o.frost; if (fr) g += `<path d="M${x + 6} 250 q60 30 40 90 M${x + w - 8} 240 q-70 40 -30 110 M${x + 10} 520 q80 -20 90 -80 M${x + w - 10} 520 q-90 -10 -100 -90" stroke="#eef8ff" stroke-width="12" fill="none" opacity=".75" stroke-linecap="round"/>`;
    return g; };
  s += win(120, 540) + win(720, 480) + win(1260, 540);
  if (o.marks) for (let k = 0; k < 14; k++) s += `<path d="M${760 + k * 28 + Math.floor(k / 5) * 14} 260 v60" stroke="#eef8ff" stroke-width="7" opacity=".9" stroke-linecap="round"/>`;
  // seats
  s += `<rect x="330" y="540" width="1260" height="330" rx="46" fill="#2c3440" stroke="${INK}" stroke-width="10"/><path d="M750 556 V860 M1170 556 V860" stroke="${INK}" stroke-width="8" opacity=".6"/>`;
  s += `<rect x="290" y="850" width="1340" height="90" rx="30" fill="#232a34" stroke="${INK}" stroke-width="10"/><rect y="940" width="1920" height="140" fill="#1a1c22" stroke="${INK}" stroke-width="8"/>`;
  // heater vent + CB radio
  s += `<rect x="1640" y="700" width="220" height="160" rx="18" fill="#3a3f48" stroke="${INK}" stroke-width="8"/>` + [0, 1, 2, 3].map(k => `<path d="M1660 ${730 + k * 32} h180" stroke="${o.warm ? '#ff8a2a' : '#15171c'}" stroke-width="12"/>`).join('');
  if (o.warm) for (let k = 0; k < 5; k++) { const q = (t * .7 + k / 5) % 1; s += `<path d="M${1660 + k * 36} ${690 - q * 200} q-20 -30 0 -60 q20 -30 0 -60" stroke="#ffb070" stroke-width="8" fill="none" opacity="${.8 * (1 - q)}"/>`; }
  s += `<rect x="60" y="640" width="220" height="140" rx="16" fill="#23262e" stroke="${INK}" stroke-width="8"/><circle cx="110" cy="690" r="18" fill="${o.radio ? '#4fe07a' : '#24382a'}"/><path d="M150 680 h100 M150 710 h100 M90 750 h150" stroke="#0c0d10" stroke-width="10"/><path d="M280 700 q80 20 40 120" stroke="${INK}" stroke-width="10" fill="none"/>`;
  return s; }

// ----- roads / outside -----
function xRoad(L, t, o = {}) { const n = xN(L); let s = xBack(L, 920);
  if (o.fires) for (let i = 0; i < 7; i++) { const x = 90 + i * 120 + rnd(i) * 70, y = 690 + rnd(i + 3) * 40; s += `<circle cx="${x}" cy="${y}" r="${26 + rnd(i + 5) * 20 + Math.sin(t * 9 + i) * 5}" fill="#ff7a1a" opacity=".55"/><path d="M${x} ${y} q-30 -90 10 -160 q40 -60 0 -130" stroke="#3a3040" stroke-width="30" fill="none" opacity=".6" stroke-linecap="round"/>`; }
  if (o.plow !== 0) { s += plow(o.px == null ? 1100 : o.px, 950, o.s || .8, L, Object.assign({ t, flip: 1, cab: ['hedda'] }, o)); s += beam((o.px == null ? 1100 : o.px) - 260, 750, 0, 620, 1060, .2); }
  return s; }
function xSlideAv(L, t, lt) { let s = xRoad(L, t, { px: 1300 }); const q = clamp(lt / 1.6, 0, 1);
  for (let k = 0; k < 90; k++) { const x = -100 + rnd(k) * 900 * (.4 + q * .7), y = 100 + q * (500 + rnd(k + 2) * 420) + rnd(k + 7) * 90; s += `<circle cx="${x}" cy="${y}" r="${40 + rnd(k + 9) * 90}" fill="${rnd(k + 1) > .5 ? '#dfe8f4' : '#aebcd4'}" stroke="${INK}" stroke-width="4" opacity=".96"/>`; }
  return s; }
// buried car beside the exhaust: a man behind the glass
function xCar(L, t, o = {}) { const n = xN(L); let s = `<rect width="1920" height="1080" fill="${xsnow(n)}"/>` + snowTex(0, 60, 1900, 1000, 13, 40, n ? '#2a3a5a' : '#c4d2de');
  s += `<path d="M160 940 V560 Q200 520 340 500 L520 230 Q560 190 640 190 H1340 Q1420 196 1460 250 L1640 520 Q1780 560 1780 640 V940Z" fill="#6a2a34" stroke="${INK}" stroke-width="12"/>`;
  s += `<path d="M570 260 H1310 L1500 540 H430Z" fill="#1a2740" stroke="${INK}" stroke-width="10"/>`;
  const w = o.wake, hx = 940 + (w ? Math.sin(t * 5) * 8 : 0);
  const id = 'xc' + (_sb++); s += `<clipPath id="${id}"><path d="M570 260 H1310 L1500 540 H430Z"/></clipPath><g clip-path="url(#${id})">` + figure({ k: 'inf', x: hx, y: 775, s: 2.0, p: 'sit', f: 0, v: 1, e: 'fear' }, w ? t : 0, w ? t * .2 : 0, 'snight') + `</g>`;
  if (w) s += `<circle cx="${hx - 28}" cy="410" r="30" fill="#ff2a1a" opacity=".4"/><circle cx="${hx - 28}" cy="410" r="10" fill="#ff5a3a"/><circle cx="${hx + 30}" cy="406" r="30" fill="#ff2a1a" opacity=".4"/><circle cx="${hx + 30}" cy="406" r="10" fill="#ff5a3a"/>`;
  s += `<path d="M570 260 H1310 L1500 540 H430Z" fill="#cfe2ff" opacity="${w ? .1 : .34}" stroke="${INK}" stroke-width="10"/><path d="M620 290 l110 60 M1270 300 l-90 90 M520 500 l140 -50 M1420 500 l-120 -40 M700 270 l-40 100" stroke="#f4faff" stroke-width="10" opacity=".85" stroke-linecap="round"/>`;
  if (w) s += snowHand(720, 505 + Math.sin(t * 7) * 5, -84, 1.1, t, 2, { frost: 1 });
  s += `<path d="M380 250 Q960 90 1500 250 Q1200 200 960 210 Q700 200 380 250Z" fill="#f4faff" stroke="${INK}" stroke-width="7"/><path d="M0 1080 V900 Q500 830 960 900 T1920 880 V1080Z" fill="${n ? '#4a5e82' : '#eef4f8'}" stroke="${INK}" stroke-width="7"/>`;
  if (o.exhaust) for (let k = 0; k < 9; k++) { const q = (t * .45 + k / 9) % 1; s += `<circle cx="${1900 - q * 900}" cy="${760 - q * 380 + Math.sin(k) * 40}" r="${50 + q * 90}" fill="#d8dee8" opacity="${.55 * (1 - q * .7)}"/>`; }
  return s; }
// morning after a snowfall: the plow up to its door handles
function xDay(L, t, o = {}) { const n = xN(L); let s = xBack(L, 940) + plow(880, 950, .9, L, { t, cab: o.cab || [], dead: 0, noex: 1 });
  const d = o.deep || 140; s += `<path d="M0 1080 V${1000 - d} Q400 ${960 - d} 700 ${1010 - d} T1400 ${990 - d} T1920 ${1000 - d} V1080Z" fill="${xsnow(n)}" stroke="${INK}" stroke-width="7"/>` + snowTex(100, 1020 - d, 1800, 1060, 17, 18, n ? '#2a3a5a' : '#c4d2de');
  return s; }
// timber lorry on its side
function xTruck(L, t) { const n = xN(L); let s = xBack(L, 930);
  for (let k = 0; k < 6; k++) s += `<rect x="${180 + k * 36}" y="${800 - k * 44}" width="640" height="56" rx="28" fill="#8a5a30" stroke="${INK}" stroke-width="7" transform="rotate(${-4 + k} 500 800)"/><circle cx="${180 + k * 36}" cy="${828 - k * 44}" r="26" fill="#d8a868" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M950 930 V640 Q950 600 1000 600 H1330 Q1380 610 1400 680 L1450 930Z" fill="#2e6a4a" stroke="${INK}" stroke-width="10"/><rect x="1040" y="650" width="260" height="150" rx="16" fill="#14203a" stroke="${INK}" stroke-width="8"/>`;
  const id = 'xt' + (_sb++); s += `<clipPath id="${id}"><rect x="1040" y="650" width="260" height="150"/></clipPath><g clip-path="url(#${id})">` + figure({ k: 'inf', x: 1200, y: 925, s: 1.1, p: 'sit', f: 1, v: 2, e: 'fear' }, 0, 0, 'snight') + `</g>`;
  s += `<rect x="760" y="820" width="240" height="120" rx="50" fill="#aab4be" stroke="${INK}" stroke-width="9"/><path d="M880 830 C880 700 700 760 660 900" stroke="#1b1c20" stroke-width="18" fill="none"/><rect x="610" y="880" width="110" height="130" rx="14" fill="#c8302a" stroke="${INK}" stroke-width="8"/><path d="M636 880 v-26 h40 v26" stroke="${INK}" stroke-width="8" fill="none"/>`;
  s += `<path d="M0 1080 V990 Q600 950 1100 1000 T1920 980 V1080Z" fill="${xsnow(n)}" stroke="${INK}" stroke-width="7"/>`; return s; }
// action: rear wheel, chain, and the wall
function xChain(L, t, o = {}) { const n = xN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#16223c' : '#a8b8cc'}"/>` + sideWall(1180, L, { wake: 1, drip: 1, t, seed: 3 });
  s += `<rect x="0" y="0" width="760" height="420" fill="#a9540a" stroke="${INK}" stroke-width="12"/><path d="M90 560 A360 360 0 0 1 810 560" stroke="#d9700f" stroke-width="80" fill="none"/>`;
  s += `<circle cx="450" cy="640" r="300" fill="#1b1c20" stroke="${INK}" stroke-width="12"/><circle cx="450" cy="640" r="130" fill="#8a929c" stroke="${INK}" stroke-width="10"/>`;
  for (let k = 0; k < 24; k++) { const a = k * .262; s += `<path d="M${450 + Math.cos(a) * 290} ${640 + Math.sin(a) * 290} l${Math.cos(a) * 34} ${Math.sin(a) * 34}" stroke="#2c2e34" stroke-width="30"/>`; }
  if (o.chain !== 0) for (let k = 0; k < 16; k++) { const a = -2.6 + k * .2 * (o.chain || 1); s += `<ellipse cx="${450 + Math.cos(a) * 316}" cy="${640 + Math.sin(a) * 316}" rx="34" ry="18" fill="none" stroke="#c4ccd6" stroke-width="14" transform="rotate(${a * 57 + 90 + (k % 2) * 60} ${450 + Math.cos(a) * 316} ${640 + Math.sin(a) * 316})"/>`; }
  s += `<path d="M0 1080 V940 Q500 880 900 960 T1920 930 V1080Z" fill="${xsnow(n)}" stroke="${INK}" stroke-width="8"/>`;
  if (o.grab) s += snowHand((o.gx || 900) - Math.sin(t * 4) * 16, 955, 184, 1.7, t, 1, {});
  return s; }
// heater hose torn
function xHose(L, t) { let s = `<rect width="1920" height="1080" fill="#4a5266"/><path d="M0 0 H1920 V300 L0 380Z" fill="#a9540a" stroke="${INK}" stroke-width="10"/>`;
  s += `<path d="M-20 520 C400 500 600 700 860 620" stroke="${INK}" stroke-width="96" fill="none"/><path d="M-20 520 C400 500 600 700 860 620" stroke="#23252b" stroke-width="78" fill="none"/><path d="M1080 640 C1300 560 1500 720 1940 560" stroke="${INK}" stroke-width="96" fill="none"/><path d="M1080 640 C1300 560 1500 720 1940 560" stroke="#3a3d44" stroke-width="78" fill="none"/>`;
  s += `<path d="M860 570 l40 20 l-20 24 l36 26 l-50 20 M1080 590 l-36 24 l30 20 l-34 30 l44 22" stroke="#8a929c" stroke-width="9" fill="none"/>`;
  for (let k = 0; k < 26; k++) { const q = (t * 1.4 + rnd(k)) % 1; s += `<circle cx="${880 + rnd(k + 2) * 90 - q * 40}" cy="${650 + q * 330}" r="${8 + rnd(k) * 12}" fill="#5ae08a" opacity="${.9 - q * .4}"/>`; }
  for (let k = 0; k < 6; k++) { const q = (t * .5 + k / 6) % 1; s += `<circle cx="${960 + Math.sin(k) * 160}" cy="${900 - q * 300}" r="${50 + q * 80}" fill="#d8dee8" opacity="${.4 * (1 - q)}"/>`; }
  s += `<path d="M0 1080 V970 Q900 900 1920 990 V1080Z" fill="#3a4e72" stroke="${INK}" stroke-width="8"/>`; return s; }
// Plow Seven, half buried in the slide
function xSeven(L, t, o = {}) { const n = xN(L); let s = xBack(L, 950) + plow(1100, 955, .95, L, { t, flip: 1, num: 7, dead: !o.lit, cab: ['karl'], ex: ['sleep'], lit: o.lit });
  s += `<path d="M1150 1080 Q1200 760 1320 790 Q1420 560 1560 600 Q1720 520 1960 480 V1080Z" fill="${n ? '#7a92b8' : '#cfe0ee'}" stroke="${INK}" stroke-width="8"/><path d="M-40 1080 V900 Q200 820 420 940 Q600 1000 760 1080Z" fill="${xsnow(n)}" stroke="${INK}" stroke-width="7"/>` + snowTex(1300, 700, 1900, 1050, 51, 14, '#f4faff');
  return s; }
// close-up: Karl at the wheel of Seven
function xK7(L, t, o = {}) { let s = `<rect width="1920" height="1080" fill="${o.lit ? '#4a2e1c' : '#1c2436'}"/>`;
  s += R(120, 100, 760, 470, '#0e1830', 16, 'rx="50"') + R(980, 100, 820, 470, '#0e1830', 16, 'rx="50"');
  s += `<path d="M130 180 q90 40 60 140 M870 170 q-100 60 -40 170 M990 200 q90 30 70 120 M1790 180 q-90 70 -40 160 M140 560 q120 -20 130 -110 M1790 560 q-130 -20 -140 -120" stroke="#e4f2ff" stroke-width="16" fill="none" opacity=".75" stroke-linecap="round"/>`;
  s += `<rect x="620" y="420" width="620" height="520" rx="60" fill="#2c3440" stroke="${INK}" stroke-width="10"/>`;
  s += figure({ k: 'karl', x: 930, y: 900, s: 2.3, p: 'sit', f: 0, e: o.e || 'sleep' }, 0, 0, 'snight');
  s += `<path d="M0 850 Q960 800 1920 850 V1080 H0Z" fill="#23262e" stroke="${INK}" stroke-width="10"/>`;
  s += `<circle cx="1000" cy="1050" r="270" fill="none" stroke="#111216" stroke-width="54"/>`;
  s += `<rect x="1340" y="870" width="340" height="140" rx="18" fill="#3a3f48" stroke="${INK}" stroke-width="8"/><circle cx="1410" cy="940" r="30" fill="${o.radio ? '#4fe07a' : '#24382a'}"/><path d="M1470 910 h180 M1470 945 h180 M1470 980 h180" stroke="#15171c" stroke-width="10"/>`;
  s += `<circle cx="260" cy="940" r="80" fill="#4a4f58" stroke="${INK}" stroke-width="9"/><path d="M260 940 L${260 + 56} ${940 + 20}" stroke="#ff5a2a" stroke-width="14" stroke-linecap="round"/><text x="260" y="850" font-size="40" font-weight="900" fill="#ffb070" text-anchor="middle" font-family="DejaVu Sans">HEAT MAX</text>`;
  return s; }
// the radio at 3 a.m.
function xRadio(L, t) { let s = `<rect width="1920" height="1080" fill="#0c101a"/><rect x="420" y="250" width="1080" height="600" rx="60" fill="#2a2e38" stroke="${INK}" stroke-width="14"/><rect x="500" y="330" width="600" height="220" rx="20" fill="#0b1a10" stroke="${INK}" stroke-width="8"/>`;
  s += `<text x="800" y="480" font-size="130" font-weight="900" fill="#4fe07a" text-anchor="middle" font-family="DejaVu Sans Mono, monospace">03:00</text>`;
  s += `<circle cx="1290" cy="440" r="110" fill="#3a3f48" stroke="${INK}" stroke-width="10"/><path d="M1290 440 L1350 370" stroke="#c9ced6" stroke-width="16" stroke-linecap="round"/>`;
  for (let k = 0; k < 8; k++) s += `<path d="M520 ${610 + k * 26} h560" stroke="#111318" stroke-width="12"/>`;
  s += `<circle cx="1290" cy="700" r="40" fill="#4fe07a" opacity="${.5 + .5 * Math.sin(t * 8)}"/><circle cx="1290" cy="700" r="100" fill="#4fe07a" opacity=".15"/><path d="M640 250 L560 40" stroke="${INK}" stroke-width="22"/>`;
  return s; }
// the tunnel mouth
function xTunnel(L, t, o = {}) { const n = xN(L); let s = xBack(L, 940);
  s += `<path d="M700 940 V520 Q1150 40 1600 520 V940Z" fill="#8a8e96" stroke="${INK}" stroke-width="12"/><path d="M790 940 V560 Q1150 180 1510 560 V940Z" fill="#2a2620" stroke="${INK}" stroke-width="10"/><path d="M880 940 V640 Q1150 370 1420 640 V940Z" fill="#c8a860" opacity=".5"/>`;
  s += `<rect x="890" y="240" width="520" height="90" rx="12" fill="#1e5a3a" stroke="${INK}" stroke-width="7"/><text x="1150" y="300" font-size="50" font-weight="900" fill="#fff" text-anchor="middle" font-family="DejaVu Sans">ARLEN TUNNEL</text>`;
  if (o.plow !== 0) s += plow(o.px || 470, 955, .66, L, { t, cab: ['hedda', 'oscar', 'you'], ex: ['soft', 'soft', 'soft'] });
  for (const x of [720, 1580]) s += `<path d="M${x} 940 V430" stroke="${INK}" stroke-width="16"/><circle cx="${x}" cy="420" r="30" fill="#fff6c8" stroke="${INK}" stroke-width="6"/><circle cx="${x}" cy="420" r="130" fill="#fff6c8" opacity=".18"/>`;
  return s; }
// through the steel gate: the long cut, headlights, and what walks in the lane
function xGate(L, t, o = {}) { let s = `<rect width="1920" height="1080" fill="#0a1228"/>` + `<circle cx="1620" cy="120" r="50" fill="#eef2f8" opacity=".8"/>`;
  s += `<path d="M0 0 L760 420 L760 620 L0 1080Z" fill="#46608a" stroke="${INK}" stroke-width="8"/><path d="M1920 0 L1160 420 L1160 620 L1920 1080Z" fill="#3a5078" stroke="${INK}" stroke-width="8"/><path d="M760 620 L1160 620 L1920 1080 L0 1080Z" fill="#5a749a" stroke="${INK}" stroke-width="8"/>` + snowTex(30, 500, 620, 1000, 23, 14, '#7a92b8') + snowTex(1300, 500, 1800, 1000, 29, 14, '#6a82a8');
  const near = o.near || 0;
  if (near >= 0) { const q = near, k = .32 + q * .7, cx = 960, by = 640 + q * 290;
    if (o.crowd) for (let r = 2; r >= 0; r--) for (let i = 0; i < 7 + r * 2; i++) { const x = cx - 330 * k - r * 60 + i * (660 * k + r * 120) / (6 + r * 2) + (rnd(i + r * 9) - .5) * 40, y = by - 90 * k - r * 34 * k + (rnd(i + 3) - .5) * 20; s += frozen(x, y, k * (.62 - r * .09), i + r * 13, 1, t + i * .3); }
    if (o.many) for (let r = 0; r < 11; r++) { const d = r / 10, yy = 640 + d * 330, half = 150 + d * 640, cnt = 14 - Math.floor(r * .7); for (let i = 0; i < cnt; i++) { const x = cx - half + (i + .5) * (2 * half / cnt) + (rnd(i + r * 17) - .5) * 60; if (r > 3 && Math.abs(x - cx) < 390 * k + 40) continue; s += frozen(x, yy + (rnd(i * 3 + r) - .5) * 24, .2 + d * .42, i + r * 13, 1, t + i * .3); } }
    s += `<g transform="translate(${cx} ${by}) scale(${k})">`;
    s += `<path d="M-230 -130 V-420 Q-230 -450 -200 -450 H200 Q230 -450 230 -420 V-130Z" fill="#c96a10" stroke="${INK}" stroke-width="12"/><rect x="-200" y="-420" width="400" height="170" rx="20" fill="#2a1e14" stroke="${INK}" stroke-width="9"/>`;
    s += HS('karl', 0, -420, 400, 170, 'det', 'snight', 0, 1.1);
    s += `<circle cx="-58" cy="-305" r="10" fill="#ff5a3a"/><circle cx="-62" cy="-305" r="34" fill="#ff2a1a" opacity=".3"/>`;
    s += `<rect x="-60" y="-500" width="120" height="50" rx="18" fill="#ffb81a" stroke="${INK}" stroke-width="8"/>` + (Math.floor(t * 3) % 2 ? `<circle cy="-475" r="130" fill="#ffc53a" opacity=".2"/>` : '');
    s += `<circle cx="0" cy="-190" r="44" fill="#f4efe6" stroke="${INK}" stroke-width="7"/><text y="-168" font-size="66" font-weight="900" text-anchor="middle" fill="${INK}" font-family="DejaVu Sans">7</text>`;
    s += `<path d="M-380 -130 Q0 -180 380 -130 L360 30 Q0 -20 -360 30Z" fill="#c9ced6" stroke="${INK}" stroke-width="12"/><path d="M-360 30 Q0 -20 360 30" stroke="#e8b820" stroke-width="16" fill="none"/>`;
    for (const x of [-180, 180]) s += `<circle cx="${x}" cy="-190" r="40" fill="#fff6c8" stroke="${INK}" stroke-width="7"/><circle cx="${x}" cy="-190" r="190" fill="#fff6c8" opacity=".16"/><circle cx="${x}" cy="-190" r="90" fill="#fff6c8" opacity=".25"/>`;
    s += `</g>`; }
  if (o.bars !== 0) { for (let x = 60; x < 1920; x += 190) s += `<rect x="${x}" y="-20" width="34" height="1120" fill="#1c1e24" stroke="${INK}" stroke-width="6"/>`; s += `<rect y="240" width="1920" height="40" fill="#1c1e24" stroke="${INK}" stroke-width="6"/><rect y="900" width="1920" height="40" fill="#1c1e24" stroke="${INK}" stroke-width="6"/>`; }
  return s; }
// the gate lever
function xLever(L, t) { let s = `<rect width="1920" height="1080" fill="#2a2c32"/>` + tiles(0, 0, 1920, 1080, '#3a3e46', '#2c2f36', 120);
  s += `<rect x="640" y="150" width="640" height="800" rx="30" fill="#e8b820" stroke="${INK}" stroke-width="14"/><text x="960" y="260" font-size="74" font-weight="900" text-anchor="middle" fill="${INK}" font-family="DejaVu Sans">GATE</text><rect x="920" y="360" width="80" height="420" rx="30" fill="#1b1c20" stroke="${INK}" stroke-width="8"/><path d="M960 700 L960 480" stroke="#8a929c" stroke-width="40" stroke-linecap="round"/><circle cx="960" cy="470" r="60" fill="#c8302a" stroke="${INK}" stroke-width="10"/>`;
  s += `<text x="1150" y="460" font-size="46" font-weight="900" fill="${INK}" text-anchor="middle" font-family="DejaVu Sans">OPEN</text><text x="1150" y="760" font-size="46" font-weight="900" fill="${INK}" text-anchor="middle" font-family="DejaVu Sans">SHUT</text>`;
  const q = Math.sin(t * 2) * 8; s += `<path d="M180 1100 L${820 + q} 540" stroke="#f07c18" stroke-width="150" stroke-linecap="round"/><ellipse cx="${872 + q}" cy="500" rx="80" ry="60" fill="#3a2a1c" stroke="${INK}" stroke-width="10"/><path d="M${900 + q} 470 h60 M${910 + q} 505 h52" stroke="#3a2a1c" stroke-width="30" stroke-linecap="round"/>`;
  return s; }

let _xt = 0, _xl = 0;
const _bgEnv = (f) => L => f(L, _xt, _xl);
ENV.xface = L => xFace(L, _xt); ENV.xfacew = L => xFace(L, _xt, { wake: 1, drip: 1 }); ENV.xfaced = L => xFace(L, _xt, { drip: 1 });
ENV.xstuck = L => xFace(L, _xt, { wake: 1, drip: 1, spin: 1, sink: 1 }); ENV.xchained = L => xFace(L, _xt, { wake: 1, chains: 1, spin: 1 });
ENV.xpov = L => xPov(L, _xt); ENV.xpovd = L => xPov(L, _xt, { drip: 1 }); ENV.xpovw = L => xPov(L, _xt, { wake: 1, drip: 1 }); ENV.xpovx = L => xPov(L, _xt, { wake: 2, drip: 1 });
ENV.xcab = L => xCab(L, _xt); ENV.xcabw = L => xCab(L, _xt, { warm: 1, frost: 0 }); ENV.xcabr = L => xCab(L, _xt, { radio: 1 }); ENV.xcabm = L => xCab(L, _xt, { marks: 1 }); ENV.xcabwr = L => xCab(L, _xt, { warm: 1 });
ENV.xroad = L => xRoad(L, _xt); ENV.xroadf = L => xRoad(L, _xt, { fires: 1 }); ENV.xslide = L => xSlideAv(L, _xt, _xl); ENV.xroade = L => xRoad(L, _xt, { plow: 0, fires: 1 });
ENV.xcar = L => xCar(L, _xt); ENV.xcarx = L => xCar(L, _xt, { exhaust: 1 }); ENV.xcarw = L => xCar(L, _xt, { wake: 1, exhaust: 1 });
ENV.xday = L => xDay(L, _xt); ENV.xdayc = L => xDay(L, _xt, { cab: ['hedda', 'oscar', 'you'], deep: 90 });
ENV.xtruck = L => xTruck(L, _xt); ENV.xchain = L => xChain(L, _xt, { chain: 1 }); ENV.xchaing = L => xChain(L, _xt, { chain: 1, grab: 1 }); ENV.xchaing2 = L => xChain(L, _xt, { chain: 1, grab: 1, gx: 1180 });
ENV.xhose = L => xHose(L, _xt);
ENV.xseven = L => xSeven(L, _xt); ENV.xsevenl = L => xSeven(L, _xt, { lit: 1 });
ENV.xk7 = L => xK7(L, _xt); ENV.xk7r = L => xK7(L, _xt, { radio: 1 });
ENV.xradio = L => xRadio(L, _xt);
ENV.xtunnel = L => xTunnel(L, _xt);
ENV.xgate0 = L => xGate(L, _xt, { near: 0 }); ENV.xgate1 = L => xGate(L, _xt, { near: .25, crowd: 1 }); ENV.xgate2 = L => xGate(L, _xt, { near: .8, crowd: 1 });
ENV.xlever = L => xLever(L, _xt); ENV.xgate3 = L => xGate(L, _xt, { near: .45, many: 1 });
// env functions read the current time (for smoke, drips, wheels)
const _renderSP2x13 = window.render;
window.render = function (tm) { _xt = tm; const sh = (window.TL || []).find(s => tm >= s.start && tm < s.end); _xl = sh ? tm - sh.start : 0; return _renderSP2x13(tm); };

// ----- cards: the road (metres of slide left) and the diesel gauge -----
function roadCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>`; const q = ease(clamp(p * 2, 0, 1)), v = c.from_ + (c.m - c.from_) * q;
  s += T(960, 215, 60, c.title || 'SNOW BETWEEN YOU AND THE TUNNEL', '#f1ece2', 900, 'middle', 'letter-spacing="3"');
  s += `<rect x="220" y="620" width="1480" height="70" fill="#3a3f48" stroke="${INK}" stroke-width="7"/>`;
  const x0 = 260, x1 = 1600, px = x1 - (v / 200) * (x1 - x0);
  s += `<path d="M${px} 620 L${px + 30} 470 Q${(px + x1) / 2} 400 ${x1} 460 V620Z" fill="#dfe8f4" stroke="${INK}" stroke-width="7"/>`;
  for (let k = 0; k < 9; k++) { const x = px + 40 + rnd(k) * (x1 - px - 80); if (x1 - px > 100) s += `<circle cx="${x}" cy="${540 + rnd(k + 3) * 60}" r="13" fill="#8a9a88" stroke="${INK}" stroke-width="4"/>`; }
  s += `<g transform="translate(${px - 130} 620) scale(.25)">` + plow(0, 0, 1, 'sday', { t }) + `</g>`;
  s += `<path d="M1600 690 V470 Q1680 380 1760 470 V690Z" fill="#2a2620" stroke="${INK}" stroke-width="9"/>` + T(1680, 750, 34, 'TUNNEL', '#f1ece2', 900);
  s += T(960, 890, 170, Math.round(v) + ' m', v > 0 ? '#ffd23a' : '#4fe07a', 900);
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 320, 44, c.note, '#9fb4d8', 800) + `</g>`;
  return s; }
function gaugeCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>`; const q = ease(clamp(p * 2, 0, 1)), v = c.from_ + (c.l - c.from_) * q, a = -120 + v / 300 * 240;
  s += T(960, 150, 60, c.title || 'DIESEL', '#f1ece2', 900, 'middle', 'letter-spacing="6"');
  s += `<circle cx="960" cy="600" r="350" fill="#1d2028" stroke="#8a929c" stroke-width="22"/><path d="M660 773 A346 346 0 0 1 640 468" stroke="#e0402a" stroke-width="34" fill="none"/>`;
  for (let k = 0; k <= 10; k++) s += `<g transform="rotate(${-120 + k * 24} 960 600)"><path d="M960 285 V325" stroke="#f1ece2" stroke-width="9"/></g>`;
  s += `<g transform="rotate(${a + (v < 8 ? Math.sin(t * 14) * 2 : 0)} 960 600)"><path d="M960 620 V330" stroke="#ff5a2a" stroke-width="18" stroke-linecap="round"/></g><circle cx="960" cy="600" r="36" fill="#8a929c" stroke="${INK}" stroke-width="7"/>`;
  s += T(960, 800, 110, Math.round(v) + ' L', v < 50 ? '#ff5a4a' : '#f1ece2', 900);
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 260, 42, c.note, '#9fb4d8', 800) + `</g>`;
  return s; }
const _cardSP2x13 = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'road') return roadCard(c, p, t); if (c.t === 'gauge') return gaugeCard(c, p, t); return _cardSP2x13(c, p, t, dur); };
const _iconSP2x13 = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'xengine') return g(`<circle r="80" fill="#f4efe6" stroke="${INK}" stroke-width="9"/><path d="M0 -44 V4 M-30 -28 a46 46 0 1 0 60 0" stroke="#c33a2f" stroke-width="15" fill="none" stroke-linecap="round"/>`);
  if (k === 'xblade') return g(`<g transform="scale(.3)">` + plow(-40, 250, 1, 'sday', {}) + `</g>`);
  if (k === 'xboot') return g(`<path d="M-40 -80 H20 V0 L70 20 Q86 30 80 60 H-40Z" fill="#6a4a2e" stroke="${INK}" stroke-width="9"/><path d="M-44 66 H84" stroke="#1b1c20" stroke-width="16"/><path d="M-95 -95 L100 95" stroke="#c33a2f" stroke-width="18"/>`);
  if (k === 'xcrate') return g(`<rect x="-34" y="-30" width="68" height="60" fill="#c9a060" stroke="${INK}" stroke-width="5"/><path d="M-34 -6 H34" stroke="#8a6a3a" stroke-width="6"/>`);
  if (k === 'xjerry') return g(`<rect x="-30" y="-34" width="60" height="70" rx="8" fill="#c8302a" stroke="${INK}" stroke-width="5"/><path d="M-18 -34 v-12 h24 v12 M-14 -18 L14 20 M14 -18 L-14 20" stroke="${INK}" stroke-width="5" fill="none"/>`);
  return _iconSP2x13(k, x, y, s); };
// thumbnail: you in the cab, headlights on the frozen wall
ENV.xthumb = L => { let s = `<rect width="1920" height="1080" fill="#0a1430"/>` + pines(600, 1100, 640, .7, 5, 3, 'snight');
  s += `<path d="M1040 1080 L1100 760 L1010 560 L1130 380 L1090 220 L1250 90 L1960 40 V1080Z" fill="#b8d4f4" stroke="${INK}" stroke-width="10"/>`;
  [[1240, 1150, 2.0, 7], [1800, 1100, 1.7, 3], [1520, 1200, 2.5, 6], [1330, 700, 1.25, 4], [1720, 680, 1.2, 9]].forEach(([x, y, k, seed]) => { s += frozen(x, y, k, seed, 1, .4); });
  s += snowTex(1100, 200, 1900, 1040, 5, 20, '#f4faff');
  s += `<path d="M780 640 L1750 260 V1080 L780 760Z" fill="#fff2a0" opacity=".26"/>`;
  s += `<path d="M-40 1080 V120 Q-40 70 10 70 H620 Q690 72 715 130 L860 640 H960 Q1000 645 1000 690 V1080Z" fill="#f4840f" stroke="${INK}" stroke-width="16"/>`;
  s += `<path d="M40 140 H600 Q640 142 655 180 L800 720 H40Z" fill="#d89a48" stroke="${INK}" stroke-width="13"/>`;
  s += `<clipPath id="thw"><path d="M40 140 H600 Q640 142 655 180 L800 720 H40Z"/></clipPath><g clip-path="url(#thw)">` + figure({ k: 'you', x: 350, y: 1065, s: 3.45, p: 'sit', f: 0, e: 'fear' }, 1, 1, 'sday') + `</g>`;
  s += `<path d="M40 140 H600 Q640 142 655 180 L800 720 H40Z" fill="none" stroke="${INK}" stroke-width="14"/><path d="M560 160 L610 160 L720 560Z" fill="#fff" opacity=".3"/>`;
  s += `<rect x="220" y="4" width="240" height="80" rx="30" fill="#ffc01a" stroke="${INK}" stroke-width="12"/><circle cx="340" cy="40" r="150" fill="#ffc53a" opacity=".22"/>`;
  s += `<rect x="880" y="700" width="110" height="90" rx="18" fill="#fff6c8" stroke="${INK}" stroke-width="10"/><circle cx="940" cy="745" r="110" fill="#fff6c8" opacity=".35"/>`;
  s += `<path d="M-40 1080 V930 Q200 820 480 930 Q760 830 1000 940 Q1150 970 1200 1080Z" fill="#dfeaf8" stroke="${INK}" stroke-width="10"/>`;
  return s; };

// =====================================================================
// ===== S2E19: THE SNOWED-IN SCHOOL (Larch Valley School, Room 6) =====
// =====================================================================
const kkN = L => L === 'snight' || L === 'sred';
let __TCH = null, _kt = 0, _kl = 0;

// ----- people: IDRIS (caretaker), NELL (8), the teachers of Room 6 -----
const _torsoK = torso, _hatK = hat, _faceK = face;
const TCH = [ // coat, detail
  ['#6a5236', 'tie'], ['#8a2f34', 'jumper'], ['#2f5a78', 'blouse'], ['#4a4a52', 'tie'], ['#2e6a58', 'track'], ['#7a4a78', 'jumper'],
  ['#8a6a2a', 'cardi'], ['#56606a', 'blouse'], ['#9a4a2a', 'jumper'], ['#35456a', 'cardi'], ['#5a6a3a', 'track'] ];
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  const body = (c, w = 32, dw = 30, drop = 14) => P(`M${n[0] - w} ${n[1] + 4} L${n[0] + w} ${n[1] + 4} L${h[0] + dw} ${h[1] + drop} L${h[0] - dw} ${h[1] + drop}Z`, c, 5);
  const lanyard = `<path d="M${n[0] - 16} ${n[1] + 4} L${n[0]} ${n[1] + 34} L${n[0] + 16} ${n[1] + 4}" stroke="#2a62b8" stroke-width="5" fill="none"/><rect x="${n[0] - 13}" y="${n[1] + 32}" width="26" height="18" rx="3" fill="#f4efe6" stroke="${INK}" stroke-width="3"/>`;
  if (__TCH === 'carter') return body('#f2c230', 34, 36, 26) + `<path d="M${n[0] - 12} ${n[1] + 4} L${h[0] - 4} ${h[1] + 24} M${n[0] + 12} ${n[1] + 4} L${h[0] + 4} ${h[1] + 24}" stroke="#b88a14" stroke-width="5"/>` + lanyard;
  if (__TCH != null) { const [c, d] = TCH[__TCH % TCH.length];
    let s = body(c);
    if (d === 'tie') s += `<path d="M${n[0] - 14} ${n[1] + 4} L${n[0]} ${n[1] + 22} L${n[0] + 14} ${n[1] + 4}Z" fill="#e8e4da" stroke="${INK}" stroke-width="3"/><path d="M${n[0]} ${n[1] + 16} l-7 30 l7 9 l7 -9Z" fill="#a8302a" stroke="${INK}" stroke-width="3"/>`;
    else if (d === 'jumper') s += `<path d="M${n[0] - 30} ${n[1] + 26} H${n[0] + 30}" stroke="#f4efe6" stroke-width="6" opacity=".7"/>` + lanyard;
    else if (d === 'blouse') s += lanyard;
    else if (d === 'cardi') s += `<path d="M${n[0]} ${n[1] + 4} L${h[0]} ${h[1] + 12}" stroke="#e8e4da" stroke-width="10"/>`;
    else s += `<path d="M${n[0] - 22} ${n[1] + 4} L${h[0] - 20} ${h[1] + 12} M${n[0] + 22} ${n[1] + 4} L${h[0] + 20} ${h[1] + 12}" stroke="#f4efe6" stroke-width="5"/>`;
    return s; }
  if (kind === 'idris') return body('#2f6a4a', 34, 34, 18) + `<path d="M${n[0] - 20} ${n[1] + 4} L${h[0] - 18} ${h[1] + 2} M${n[0] + 20} ${n[1] + 4} L${h[0] + 18} ${h[1] + 2}" stroke="#1d4230" stroke-width="7"/><rect x="${h[0] - 20}" y="${h[1] - 26}" width="40" height="24" fill="#3a7a58" stroke="${INK}" stroke-width="3"/><circle cx="${h[0] + 30}" cy="${h[1] + 8}" r="12" fill="none" stroke="#d8b23a" stroke-width="5"/><path d="M${h[0] + 26} ${h[1] + 18} v22 M${h[0] + 36} ${h[1] + 17} l6 18" stroke="#d8b23a" stroke-width="5"/>`;
  if (kind === 'nell') return body('#7a4ab8', 34, 40, 24) + `<path d="M${n[0]} ${n[1] + 6} L${h[0]} ${h[1] + 22}" stroke="#4a2a78" stroke-width="5"/><path d="M${n[0] - 36} ${n[1] + 36} H${n[0] + 36} M${h[0] - 38} ${h[1] - 2} H${h[0] + 38}" stroke="#4a2a78" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 2} Q${n[0]} ${n[1] - 16} ${n[0] + 30} ${n[1] + 2}" stroke="#f28aa8" stroke-width="12" fill="none"/>`;
  return _torsoK(kind, v, ps); };
hat = function (kind, v, e) {
  if (__TCH === 'carter') return `<path d="M-54 6 Q-62 -70 0 -70 Q62 -70 54 6 Q46 -36 8 -38 Q-20 -16 -46 -28 Q-52 -14 -54 6Z" fill="#6a3f24" stroke="${INK}" stroke-width="5"/><circle cx="4" cy="-76" r="24" fill="#6a3f24" stroke="${INK}" stroke-width="5"/>`;
  if (__TCH != null) { const t = __TCH % TCH.length;
    const hairs = [
      `<path d="M-50 -20 Q-50 -40 -30 -46 M50 -20 Q50 -40 30 -46" stroke="#b9b9bd" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M-30 -8 h24 v8 h-24z M6 -10 h24 v8 h-24z M-6 -6 h12" fill="none" stroke="#2a2a2a" stroke-width="3"/>`,
      `<path d="M-52 -14 Q-56 -66 0 -66 Q56 -66 52 -14 Q30 -44 0 -44 Q-30 -44 -52 -14Z" fill="#2a1c16" stroke="${INK}" stroke-width="5"/><path d="M-52 -14 q-12 30 -2 54 M52 -14 q12 30 2 54" stroke="#2a1c16" stroke-width="16" fill="none" stroke-linecap="round"/>`,
      `<path d="M-52 -18 Q-52 -64 0 -64 Q52 -64 52 -18 Q10 -50 -52 -18Z" fill="#c9a050" stroke="${INK}" stroke-width="5"/><circle cx="0" cy="-70" r="17" fill="#c9a050" stroke="${INK}" stroke-width="5"/>`,
      `<path d="M-50 -22 Q-48 -62 0 -62 Q48 -62 50 -22 Q20 -40 -50 -22Z" fill="#3a2a20" stroke="${INK}" stroke-width="5"/>`,
      `<path d="M-54 -18 Q-54 -70 0 -70 Q54 -70 54 -18Z" fill="#b8402e" stroke="${INK}" stroke-width="5"/><path d="M20 -22 h56" stroke="${INK}" stroke-width="10" stroke-linecap="round"/>`,
      `<path d="M-52 -14 Q-60 -72 0 -70 Q60 -72 52 -14 Q34 -48 0 -46 Q-34 -48 -52 -14Z" fill="#9a9aa0" stroke="${INK}" stroke-width="5"/>`];
    return hairs[t % hairs.length]; }
  if (kind === 'idris') return (e === 'back' ? '' : `<path d="M-44 14 Q-48 66 0 70 Q48 66 44 14 Q30 34 12 26 Q0 22 -12 26 Q-30 34 -44 14Z" fill="#e8e8ea" stroke="${INK}" stroke-width="5"/>`) + `<path d="M-54 -28 Q-50 -72 2 -72 Q54 -72 56 -30 Q10 -44 -54 -28Z" fill="#5a5f6a" stroke="${INK}" stroke-width="5"/><path d="M20 -34 Q50 -36 78 -24" stroke="#3a3f48" stroke-width="11" fill="none" stroke-linecap="round"/>`;
  if (kind === 'nell') return `<path d="M-52 -14 Q-54 -62 0 -62 Q54 -62 52 -14 Q34 -42 0 -42 Q-34 -42 -52 -14Z" fill="#3a2216" stroke="${INK}" stroke-width="5"/><circle cx="-48" cy="-52" r="26" fill="#3a2216" stroke="${INK}" stroke-width="5"/><circle cx="48" cy="-52" r="26" fill="#3a2216" stroke="${INK}" stroke-width="5"/><circle cx="-34" cy="-38" r="9" fill="#f28aa8"/><circle cx="34" cy="-38" r="9" fill="#f28aa8"/>`;
  return _hatK(kind, v, e); };
face = function (kind, e, t, seed) {
  if (__TCH === 'carter' && e === 'mum') return `<circle cx="-14" cy="-6" r="10" fill="#f4f2e6" stroke="${INK}" stroke-width="3"/><circle cx="16" cy="-6" r="10" fill="#f4f2e6" stroke="${INK}" stroke-width="3"/><circle cx="-14" cy="-3" r="5" fill="#4a3020"/><circle cx="16" cy="-3" r="5" fill="#4a3020"/><path d="M-26 -22 l16 -6 M12 -28 l16 6" stroke="${INK}" stroke-width="4" stroke-linecap="round"/><path d="M-8 24 q9 -5 18 0" stroke="${INK}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-18 6 q-4 14 0 18 q5 -4 0 -18" fill="#bfe4ff" stroke="${INK}" stroke-width="2"/>`;
  return _faceK(kind, e, t, seed); };

// a teacher: st = 'froz' | 'wake'; who = index or 'carter'
function teacher(who, x, y, s, o = {}) { const st = o.st || 'froz', p = o.p || 'still', f = o.f || 0, t = (st === 'wake' || o.anim) ? _kt : 0;
  const jit = st === 'wake' ? Math.sin(_kt * 9 + x) * 3 : 0;
  __TCH = who;
  let g = figure({ k: 'inf', x: x + jit, y, s, p, f, v: 0, e: o.e || 'x' }, t, o.anim ? _kl : (st === 'wake' ? _kt * .2 : 0), 'snight');
  const ps = poseOf(p, (st === 'wake' ? _kt * .2 : 0) + ((x + jit) % 7) * .37, 'inf');
  __TCH = null;
  const d = f ? -1 : 1, hx = x + jit + d * ps.head[0] * s, hy = y + ps.head[1] * s;
  if (st === 'froz') g += `<circle cx="${hx}" cy="${hy}" r="${52 * s}" fill="#9ab8d8" opacity=".3"/><path d="M${hx - 34 * s} ${hy - 34 * s} q${34 * s} ${-18 * s} ${68 * s} 0" stroke="#f4fbff" stroke-width="${7 * s}" fill="none" stroke-linecap="round" opacity=".9"/>` +
    [-1, 1].map(k => `<path d="M${x + jit + k * 30 * s} ${y - 150 * s} q${k * 8 * s} ${-6 * s} ${k * 14 * s} ${4 * s} l${-k * 3 * s} ${16 * s} l${-k * 4 * s} ${-10 * s}" fill="#e8f6ff" stroke="#bcd8ee" stroke-width="2"/>`).join('');
  if (st === 'wake' && o.e !== 'mum') g += [-1, 1].map(k => `<circle cx="${hx + d * (k < 0 ? -15 : 15) * s}" cy="${hy - 7 * s}" r="${17 * s}" fill="#ff2a1a" opacity=".4"/><circle cx="${hx + d * (k < 0 ? -15 : 15) * s}" cy="${hy - 7 * s}" r="${6 * s}" fill="#ff5a3a"/>`).join('');
  if (o.drip) for (let k = 0; k < 3; k++) { const yy = hy + 50 * s + ((_kt * 190 + k * 70 + x) % (150 * s)); g += `<path d="M${hx - 30 * s + k * 30 * s} ${yy} q7 14 0 22 q-7 -8 0 -22Z" fill="#8ac4ee" stroke="${INK}" stroke-width="2"/>`; }
  return g; }

// school desk; (x, y) = floor centre
function kDesk(x, y, s, broken = 0) { let g = `<g transform="translate(${x} ${y}) scale(${s})">`;
  g += `<path d="M-230 -282 V0 M230 -282 V0" stroke="${INK}" stroke-width="30"/><path d="M-230 -282 V0 M230 -282 V0" stroke="#8a919c" stroke-width="18"/>`;
  g += `<rect x="-282" y="-322" width="564" height="46" rx="12" fill="#c9954e" stroke="${INK}" stroke-width="10"/><path d="M-250 -300 H250" stroke="#a8762e" stroke-width="6"/><rect x="-250" y="-276" width="500" height="34" fill="#a8762e" stroke="${INK}" stroke-width="8"/>`;
  if (broken) g += `<path d="M20 -324 l-26 30 l30 6 l-18 38" stroke="${INK}" stroke-width="9" fill="none"/><path d="M-4 -330 l-18 -26 l16 6 M34 -330 l24 -22 l-4 18" stroke="#e8c48a" stroke-width="7" fill="none"/><path d="M-60 -420 Q-20 -360 10 -334" stroke="#b9beb6" stroke-width="34" fill="none" stroke-linecap="round"/><path d="M10 -334 l-30 26 M10 -334 l-4 34 M10 -334 l28 24" stroke="#b9beb6" stroke-width="13" stroke-linecap="round"/>`;
  return g + `</g>`; }
const _figureK = figure;
// animated things are actors (env backgrounds are rasterised once)
function kSmoke(x, y, k, t, lt, delay) { const g = clamp((lt - delay) * 1.5, 0, 1); let s = ''; if (g <= 0) return s;
  s += `<rect x="${x - 34}" y="${y - 6}" width="68" height="14" fill="#ffb060" opacity="${g}"/>`;
  for (let p = 0; p < 12; p++) { const q = ((p / 12 + t * .22) % 1); s += `<circle cx="${x + q * 110 * k * 3 + Math.sin(p * 2 + t) * 10}" cy="${y - 10 - q * 200 * g}" r="${(16 + q * 46) * (.55 + k)}" fill="#eef1f8" stroke="#8a90a4" stroke-width="3" opacity="${(1 - q * .8) * g}"/>`; } return s; }
function kAval(lt) { const q = clamp(.12 + lt * .42, 0, 1); let s = `<path d="M1920 80 Q${1700 - q * 700} ${330 + q * 150} ${1700 - q * 1150} 1080 L1920 1080Z" fill="#f4f9fd" stroke="${INK}" stroke-width="8"/>`;
  for (let i = 0; i < 50; i++) s += `<circle cx="${1880 - rnd(i) * 1250 * q}" cy="${360 + rnd(i + 3) * 640 + Math.sin(_kt * 9 + i) * 14}" r="${24 + rnd(i + 7) * 96 * q}" fill="#f4f9fd" stroke="#b4c8da" stroke-width="5"/>`; return s; }
figure = function (a, t, lt, light) { if (a.k === 'desk') return kDesk(a.x, a.y, a.s, a.broken);
  if (a.k === 'smoke') return kSmoke(a.x, a.y - 1, a.s, t, lt, a.delay);
  if (a.k === 'aval') return kAval(lt);
  if (a.k === 'mumw') return teacher('carter', a.x - Math.min(330, lt * 85), a.y, a.s, { st: 'thaw', p: 'walk', f: 1, e: 'mum', anim: 1 });
  return _figureK(a, t, lt, light); };

const KCH = 'font-family="DejaVu Sans" font-weight="700" font-style="italic"';
function chalk(x, y, size, txt, op = .95) { return `<text x="${x}" y="${y}" font-size="${size}" ${KCH} fill="#f4f4ee" text-anchor="middle" opacity="${op}" letter-spacing="3">${txt}</text>`; }

// snow drifting in through an open window
function kFlakes(x, y, w, h, n, seed) { let s = ''; for (let i = 0; i < n; i++) { const xx = x + ((rnd(seed + i) * w + _kt * (40 + rnd(i) * 60)) % w), yy = y + ((rnd(seed + i + 9) * h + _kt * (50 + rnd(i + 2) * 60)) % h); s += `<circle cx="${xx}" cy="${yy}" r="${3 + rnd(i + 4) * 4}" fill="#f4faff" opacity=".85"/>`; } return s; }
function kWin(x, y, w, h, L, open, seed) { const n = kkN(L); let s = `<rect x="${x - 14}" y="${y - 14}" width="${w + 28}" height="${h + 28}" fill="#7a5a3a" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${n ? '#14254a' : '#b4d4ea'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M${x} ${y + h} L${x} ${y + h * .7} Q${x + w * .4} ${y + h * .55} ${x + w} ${y + h * .76} V${y + h}Z" fill="${n ? '#5a749a' : '#f4fafd'}"/>`;
  if (open) { s += `<path d="M${x} ${y} l-44 26 v${h - 30} l44 -12Z" fill="${n ? '#26405c' : '#d8ecf6'}" fill-opacity=".85" stroke="${INK}" stroke-width="7"/>` + kFlakes(x, y, w + 60, h + 90, 16, seed); }
  else s += `<path d="M${x + w / 2} ${y} V${y + h} M${x} ${y + h / 2} H${x + w}" stroke="#7a5a3a" stroke-width="12"/><rect x="${x + 6}" y="${y + 6}" width="${w - 12}" height="${h - 12}" fill="#eaf4fa" opacity=".45"/>`;
  s += `<path d="M${x - 20} ${y + h + 14} Q${x + w / 2} ${y + h - 22} ${x + w + 20} ${y + h + 14}Z" fill="#f4faff" stroke="${INK}" stroke-width="4"/>`;
  return s; }
function kRadiator(x, y, w, h, warm) { let s = ''; if (warm) s += `<ellipse cx="${x + w / 2}" cy="${y + h / 2}" rx="${w * .75}" ry="${h}" fill="#ff6a2a" opacity=".22"/>`;
  for (let k = 0; k < Math.floor(w / 36); k++) s += `<rect x="${x + k * 36}" y="${y}" width="28" height="${h}" rx="12" fill="${warm ? '#e8a080' : '#d8dce2'}" stroke="${INK}" stroke-width="5"/>`;
  if (warm) for (let k = 0; k < 4; k++) { const xx = x + 30 + k * w / 4; s += `<path d="M${xx} ${y - 8} q${16 * Math.sin(_kt * 4 + k)} -28 0 -52 q${-16 * Math.sin(_kt * 4 + k)} -24 0 -46" stroke="#ffb080" stroke-width="7" fill="none" opacity=".75" stroke-linecap="round"/>`; }
  return s; }
function kClock(x, y, r, h, m) { const a = (h % 12) * 30 + m * .5, b = m * 6; return `<circle cx="${x}" cy="${y}" r="${r}" fill="#f4efe6" stroke="${INK}" stroke-width="8"/><g transform="rotate(${a} ${x} ${y})"><path d="M${x} ${y} v${-r * .5}" stroke="${INK}" stroke-width="9" stroke-linecap="round"/></g><g transform="rotate(${b} ${x} ${y})"><path d="M${x} ${y} v${-r * .76}" stroke="${INK}" stroke-width="6" stroke-linecap="round"/></g>`; }

// ----- ROOM 6 -----
// o: msg [lines], st, mum: 'stand'|'write'|'shh'|'hold'|'walk'|'open'|'board'|'none', sun, open (all 4), warm, drip, frost
function kRoom(L, o = {}) { const n = kkN(L), st = o.st || 'froz';
  let s = `<rect width="1920" height="1080" fill="${n ? '#4a5870' : '#d8cfb4'}"/><rect y="660" width="1920" height="90" fill="${n ? '#3a4660' : '#b8ac8c'}"/>`;
  s += `<rect y="750" width="1920" height="330" fill="${n ? '#4a3a30' : '#a8784a'}" stroke="${INK}" stroke-width="7"/>`;
  for (let i = 0; i < 14; i++) s += `<path d="M${960 + (i - 7) * 80} 750 L${960 + (i - 7) * 240} 1080" stroke="${n ? '#382c24' : '#8a5e36'}" stroke-width="4"/>`;
  // board
  s += `<rect x="640" y="96" width="980" height="420" rx="10" fill="#8a6238" stroke="${INK}" stroke-width="9"/><rect x="664" y="118" width="932" height="376" fill="#234236" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M700 160 q120 -20 240 6 M1320 450 q100 20 230 -8" stroke="#f4f4ee" stroke-width="30" opacity=".07" fill="none" stroke-linecap="round"/><rect x="664" y="496" width="932" height="20" fill="#a8784a" stroke="${INK}" stroke-width="4"/><rect x="760" y="486" width="50" height="11" fill="#f4f4ee"/><rect x="860" y="488" width="30" height="9" fill="#ffd0d8"/>`;
  if (o.msg) o.msg.forEach((m, i) => s += chalk(1130, o.msg.length > 1 ? 260 + i * 140 : 340, o.size || (o.msg.length > 1 ? 120 : 140), m));
  else s += `<text x="1130" y="182" font-size="30" ${KCH} fill="#f4f4ee" text-anchor="middle" opacity=".5">STAFF MEETING · FRIDAY 2 P.M.</text>`;
  s += kClock(1760, 130, 66, st === 'wake' ? 1 : 12, st === 'wake' ? 5 : 0);
  s += R(1720, 240, 74, 200, '#f4efe6', 6, 'rx="16"') + `<rect x="1748" y="${o.warm ? 290 : 370}" width="18" height="${o.warm ? 130 : 50}" fill="${o.warm ? '#e0402a' : '#2a6ab0'}"/><circle cx="1757" cy="420" r="20" fill="${o.warm ? '#e0402a' : '#2a6ab0'}"/>`;
  s += `<rect x="1660" y="460" width="210" height="300" fill="${n ? '#5a4030' : '#9a6a40'}" stroke="${INK}" stroke-width="8"/><rect x="1690" y="486" width="150" height="90" fill="#f4efe6" stroke="${INK}" stroke-width="5"/>` + T(1765, 650, 40, 'ROOM 6', '#f4efe6', 900);
  // windows + radiator (south wall, left)
  const op = o.open ? [1, 1, 1] : [1, 0, 1];
  [0, 1, 2].forEach(i => s += kWin(60 + i * 180, 170, 140, 360, L, op[i], 5 + i * 30));
  s += kRadiator(70, 570, 500, 130, o.warm);
  if (o.sun) s += `<path d="M420 170 L560 170 L760 960 L360 960Z" fill="#ffdc70" opacity=".34"/><ellipse cx="560" cy="930" rx="230" ry="50" fill="#ffdc70" opacity=".4"/>`;
  // teachers
  const wk = st, pose = i => wk === 'wake' ? (i % 3 === 0 ? 'reach' : i % 3 === 1 ? 'press' : 'still') : 'still';
  const rest = o.mum === 'hold' ? [3] : [];
  [[800, 0], [990, 1], [1180, 2], [1370, 3], [1550, 4]].forEach(([x, w]) => { if (o.st === 'wake' && o.turn) w = w; s += teacher(w, x, 865, 1.12, { st, p: pose(w), f: w % 2, drip: o.drip && w % 2 === 0 }); });
  const front = [[730, 5], [905, 6], [1095, 7], [1285, 8], [1465, 9]];
  front.forEach(([x, w], i) => { if (o.mum === 'hold' && w === 6) return; if (o.mum === 'shh' && (w === 5 || w === 6)) return; s += teacher(w, x, 990, 1.3, { st, p: pose(w), f: i % 2, drip: o.drip && i % 2 === 1 }); });
  // headmaster
  if (o.mum !== 'hold') s += teacher(0, 1620, 1000, 1.4, { st, p: pose(10), f: 1, drip: o.drip });
  // Mrs Carter
  const m = o.mum || 'stand';
  if (m === 'stand') s += teacher('carter', 560, 990, 1.36, { st, drip: o.drip });
  if (m === 'write') s += teacher('carter', 620, 728, 1.3, { st: 'thaw', p: 'point', e: 'x', drip: 1 }) + `<path d="M742 515 l28 -13" stroke="#f4f4ee" stroke-width="10" stroke-linecap="round"/>`;
  if (m === 'write2') s += teacher('carter', 620, 728, 1.3, { st: 'thaw', p: 'point', e: 'mum' }) + `<path d="M742 515 l28 -13" stroke="#f4f4ee" stroke-width="10" stroke-linecap="round"/>`;
  if (m === 'shh') s += teacher('carter', 760, 1000, 1.5, { st: 'thaw', p: 'shh', e: 'mum', drip: 1 });
  if (m === 'hold') s += teacher(0, 1010, 960, 1.25, { st: 'wake', p: 'press', f: 1, drip: 1 }) + teacher('carter', 860, 965, 1.22, { st: 'thaw', p: 'reach', e: 'mum', drip: 1 }) + `<path d="M860 790 Q980 770 1060 820" stroke="#f2c230" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M870 850 Q990 870 1055 850" stroke="#f2c230" stroke-width="20" fill="none" stroke-linecap="round"/>`;
  if (m === 'walk') s += teacher('carter', 620 - Math.min(160, _kl * 34), 950, 1.2, { st: 'thaw', p: 'walk', f: 1, e: 'mum' });
  if (m === 'open') s += teacher('carter', 320, 940, 1.15, { st: 'thaw', p: 'lift', e: 'mum' }) + kFlakes(40, 160, 800, 700, 50, 77);
  // desks in front
  if (!o.nodesk) [[120, 1190], [1500, 1200], [1900, 1180]].forEach(([x, y]) => s += kDesk(x, y, .9));
  return s; }
ENV.kroom = L => kRoom(L);
ENV.kroomn = L => kRoom(L, { msg: ['N'], size: 190 });
ENV.kroomq = L => kRoom(L, { msg: ['STAY', 'QUIET'] });
ENV.kroomqw = L => kRoom(L, { msg: ['STAY', 'QUIET'], drip: 1, warm: 0 });
ENV.kroomqk = L => kRoom(L, { msg: ['STAY', 'QUIET'], st: 'wake', drip: 1 });
ENV.krooms = L => kRoom(L, { sun: 1, msg: ['N'], size: 190 });
ENV.kroomsw = L => kRoom(L, { sun: 1, drip: 1, msg: ['N'], size: 190 });
ENV.kroomwr = L => kRoom(L, { sun: 1, msg: ['NEL'], size: 180, mum: 'write' });
ENV.kroomwr6 = L => kRoom(L, { sun: 1, msg: ['NELL', '6 AM'], mum: 'write' });
ENV.kroomm = L => kRoom(L, { msg: ['STAY', 'QUIET'], st: 'wake', drip: 1, mum: 'shh' });
ENV.kroommsh = L => kRoom(L, { msg: ['STAY', 'QUIET'], st: 'wake', drip: 1, mum: 'shh' });
ENV.kroomhold = L => kRoom(L, { msg: ['STAY', 'QUIET'], st: 'wake', drip: 1, mum: 'hold' });
ENV.kroomk = L => kRoom(L, { msg: ['NELL', '6 AM'], st: 'wake', drip: 1, warm: 1 });
ENV.kroomwalk = L => kRoom(L, { msg: ['NELL', '6 AM'], st: 'wake', drip: 1, warm: 1, mum: 'none' });
ENV.kroomopen = L => kRoom(L, { msg: ['NELL', '6 AM'], st: 'wake', warm: 1, mum: 'open', open: 1 });
ENV.kroomfreeze = L => kRoom(L, { msg: ['NELL', '6 AM'], open: 1, mum: 'stand' });
ENV.kroomwr2 = L => kRoom(L, { msg: ['CLASS'], size: 170, mum: 'write2', open: 1 });

// ----- corridor: the door of Room 6 -----
function kHall(L, o = {}) { const n = kkN(L), t = _kt; let s = `<rect width="1920" height="1080" fill="${n ? '#3c4a62' : '#c9d0c4'}"/>`;
  s += `<path d="M0 0 H1920 L1360 200 H560Z" fill="${n ? '#2c3850' : '#e4e8de'}" stroke="${INK}" stroke-width="6"/><path d="M560 820 H1360 L1920 1080 H0Z" fill="${n ? '#4a4450' : '#8a9a94'}" stroke="${INK}" stroke-width="7"/>`;
  for (let k = 1; k < 5; k++) s += `<path d="M${560 - k * k * 30} ${820 + k * k * 14} H${1360 + k * k * 30}" stroke="${n ? '#3a3440' : '#70807a'}" stroke-width="5"/>`;
  s += `<path d="M0 0 L560 200 V820 L0 1080Z" fill="${n ? '#46566e' : '#d4dacb'}" stroke="${INK}" stroke-width="7"/><path d="M1920 0 L1360 200 V820 L1920 1080Z" fill="${n ? '#404e66' : '#c4cab8'}" stroke="${INK}" stroke-width="7"/>`;
  const col = ['#c25a3a', '#3a7ab0', '#d8a030', '#4a8a5a'];
  for (let k = 0; k < 4; k++) { const x0 = k * 130, x1 = x0 + 118, top = x => 330 + x * .11, bot = x => 1020 - x * .38;
    s += `<path d="M${x0 + 10} ${top(x0)} L${x1} ${top(x1)} V${bot(x1)} L${x0 + 10} ${bot(x0)}Z" fill="${col[k]}" stroke="${INK}" stroke-width="6"/><path d="M${x0 + 40} ${top(x0) + 50} l60 8 M${x0 + 40} ${top(x0) + 80} l60 8" stroke="${INK}" stroke-width="5"/>`;
    const X0 = 1920 - x0, X1 = 1920 - x1; s += `<path d="M${X0 - 10} ${top(x0)} L${X1} ${top(x1)} V${bot(x1)} L${X0 - 10} ${bot(x0)}Z" fill="${col[(k + 2) % 4]}" stroke="${INK}" stroke-width="6"/><path d="M${X0 - 40} ${top(x0) + 50} l-60 8 M${X0 - 40} ${top(x0) + 80} l-60 8" stroke="${INK}" stroke-width="5"/>`; }
  // the door
  const jx = o.shake ? Math.sin(t * 37) * 9 * (Math.sin(t * 7) > -.3 ? 1 : 0) : 0;
  s += `<rect x="760" y="250" width="400" height="570" fill="#5a4030" stroke="${INK}" stroke-width="9"/><g transform="translate(${jx} 0)"><rect x="782" y="272" width="356" height="548" fill="${n ? '#8a5a38' : '#b07848'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="860" y="320" width="200" height="230" fill="#22303a" stroke="${INK}" stroke-width="8"/><path d="M866 326 h188 l-6 220 l-178 -4Z" fill="#f1ece2" stroke="${INK}" stroke-width="4"/>` + [[872, 332], [1046, 334], [876, 538], [1044, 536]].map(([x, y]) => `<rect x="${x - 14}" y="${y - 8}" width="28" height="16" fill="#d8c070" opacity=".85" transform="rotate(30 ${x} ${y})"/>`).join('');
  if (o.shake) s += `<ellipse cx="960" cy="440" rx="46" ry="56" fill="#6a7a70" opacity=".5"/><path d="M920 500 q-30 -20 -20 -50 M1000 500 q30 -20 20 -50" stroke="#6a7a70" stroke-width="18" opacity=".45" fill="none" stroke-linecap="round"/>`;
  s += `<rect x="840" y="590" width="150" height="70" rx="8" fill="#f4efe6" stroke="${INK}" stroke-width="5"/>` + T(915, 640, 46, 'ROOM 6', '#222', 900);
  s += `<circle cx="1100" cy="610" r="22" fill="#d9dde2" stroke="${INK}" stroke-width="6"/><path d="M1100 610 h-50" stroke="#d9dde2" stroke-width="18" stroke-linecap="round"/></g>`;
  if (o.shake) s += `<path d="M720 300 l-40 -30 M710 420 h-60 M1200 300 l40 -30 M1210 420 h60" stroke="#f4efe6" stroke-width="10" stroke-linecap="round"/>`;
  s += `<rect x="1185" y="360" width="140" height="170" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M1205 500 q20 -90 40 0 q20 -60 40 0" stroke="#c33a2f" stroke-width="8" fill="none"/><circle cx="1290" cy="395" r="18" fill="#ffc83a"/>`;
  return s; }
ENV.khall = L => kHall(L); ENV.khallb = L => kHall(L, { shake: 1 });

// ----- library den: shelves, gym mats, Nell's wall drawing -----
function kDen(L, o = {}) { const n = kkN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#5a4a52' : '#c4a888'}"/><rect y="840" width="1920" height="240" fill="${n ? '#3c3440' : '#8a6a4a'}" stroke="${INK}" stroke-width="7"/>`;
  const bc = ['#c33a2f', '#3a6ab0', '#d8a030', '#4a8a5a', '#8a4a8a', '#e9e2cc'];
  for (const sx of [40, 450]) { s += R(sx, 120, 370, 640, '#6a4a30', 8); for (let r = 0; r < 4; r++) { const y = 260 + r * 150; let x = sx + 20; let i = 0; while (x < sx + 340) { const w = 22 + rnd(sx + r * 31 + i) * 24, h = 80 + rnd(i + r + sx) * 45; s += `<rect x="${x}" y="${y - h}" width="${w}" height="${h}" fill="${bc[(i + r + (sx > 100 ? 2 : 0)) % 6]}" stroke="${INK}" stroke-width="4"/>`; x += w + 4; i++; } s += `<path d="M${sx} ${y} h370" stroke="${INK}" stroke-width="12"/>`; } }
  s += kWin(930, 190, 220, 240, L, 0, 3);
  if (o.draw) { s += `<rect x="1240" y="150" width="600" height="440" fill="#f4efe6" stroke="${INK}" stroke-width="6"/>`;
    const kid = (x, h, c, hair) => `<circle cx="${x}" cy="${470 - h}" r="34" fill="none" stroke="#333" stroke-width="7"/><path d="M${x} ${504 - h} V470 M${x} 470 l-24 60 M${x} 470 l24 60 M${x - 40} ${530 - h} h80" stroke="#333" stroke-width="7" fill="none" stroke-linecap="round"/>` + `<path d="M${x - 22} ${530 - h} L${x - 34} 470 H${x + 34} L${x + 22} ${530 - h}Z" fill="${c}" opacity=".8"/>` + hair;
    s += kid(1330, 120, '#3f5a3a', `<path d="M1300 ${470 - 120 - 24} q30 -40 60 0" stroke="#2e4a7a" stroke-width="16" fill="none"/><path d="M1308 ${506 - 120} h44 l8 50" stroke="#c8382f" stroke-width="14" fill="none"/>`);
    s += kid(1440, 40, '#7a4ab8', `<circle cx="1416" cy="398" r="14" fill="#3a2216"/><circle cx="1464" cy="398" r="14" fill="#3a2216"/>`);
    s += kid(1560, 140, '#2f6a4a', `<path d="M1530 340 q30 26 60 0" stroke="#999" stroke-width="12" fill="none"/>`);
    if (o.draw > 1) s += kid(1730, 110, '#f2c230', `<circle cx="1730" cy="${470 - 110 - 40}" r="16" fill="#6a3f24"/>`);
    s += T(1540, 190, 36, 'BY NELL, AGE 8', '#666', 800); }
  else s += R(1300, 200, 460, 300, '#e9e2cc', 6) + T(1530, 300, 56, 'READ A BOOK', '#c33a2f', 900) + T(1530, 380, 56, 'GO ANYWHERE', '#3a6ab0', 900);
  s += `<rect x="340" y="980" width="1280" height="90" rx="30" fill="#2f6ab0" stroke="${INK}" stroke-width="7"/><path d="M660 980 v90 M960 980 v90 M1290 980 v90" stroke="${INK}" stroke-width="6"/>`;
  return s; }
ENV.kden = L => kDen(L); ENV.kdend = L => kDen(L, { draw: _kl > 1.2 && _kt > 0 ? 1 : 1 });
ENV.kdend2 = L => kDen(L, { draw: 2 });

// ----- canteen -----
ENV.kcant = L => { let s = `<rect width="1920" height="1080" fill="#cfd8d4"/>` + tiles(0, 420, 1920, 300, '#e4ece8', '#b9c6c0', 80) + `<rect y="820" width="1920" height="260" fill="#8a9a94" stroke="${INK}" stroke-width="7"/>`;
  s += R(80, 120, 620, 250, '#2a3430', 8) + chalk(390, 210, 48, 'LAST DAY OF TERM!') + chalk(390, 280, 40, 'FISH FINGERS · PEAS') + chalk(390, 335, 40, 'JAM SPONGE');
  s += R(1250, 130, 600, 260, '#8a6a48', 8); for (let i = 0; i < 9; i++) s += `<rect x="${1270 + i * 63}" y="${180 + (i % 3) * 14}" width="46" height="${80 - (i % 3) * 14}" rx="10" fill="${['#e0a020', '#c33a2f', '#3a6ab0'][i % 3]}" stroke="${INK}" stroke-width="4"/>`; s += `<path d="M1250 262 h600" stroke="${INK}" stroke-width="12"/>`; for (let i = 0; i < 7; i++) s += `<rect x="${1280 + i * 80}" y="290" width="60" height="90" fill="#e9e2cc" stroke="${INK}" stroke-width="4"/>` + T(1310 + i * 80, 345, 20, 'OATS', '#6a4a2a', 900);
  s += R(620, 730, 700, 190, '#a8784a', 8) + `<rect x="600" y="700" width="740" height="36" fill="#c9954e" stroke="${INK}" stroke-width="7"/>`;
  for (let i = 0; i < 8; i++) s += `<rect x="${650 + i * 82}" y="${630 - (i % 2) * 20}" width="60" height="${70 + (i % 2) * 20}" rx="8" fill="${['#c33a2f', '#e9e2cc', '#4a8a5a', '#e0a020'][i % 4]}" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="1000" y="560" width="70" height="90" rx="14" fill="#e8a820" stroke="${INK}" stroke-width="5"/><rect x="996" y="546" width="78" height="20" fill="#8a5a2a" stroke="${INK}" stroke-width="4"/>` + T(1035, 618, 20, 'HONEY', '#222', 900);
  return s; };

// ----- radiator close-up -----
ENV.krad = L => { const n = kkN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#4a5266' : '#c4beaa'}"/>` + kWin(560, 40, 800, 330, L, 0, 1) + `<rect y="900" width="1920" height="180" fill="#6a4a34" stroke="${INK}" stroke-width="7"/><path d="M130 420 V880 H330" stroke="#8a929c" stroke-width="30" fill="none"/>`;
  s += kRadiator(330, 440, 1260, 440, n ? 1 : 0) + `<circle cx="300" cy="880" r="46" fill="#c33a2f" stroke="${INK}" stroke-width="8"/>`;
  return s; };

// ----- the school outside -----
function kBuilding(L, x, y, s, o = {}) { const sign = o.sign !== 0; const n = kkN(L) || L === 'sdusk'; let g = `<g transform="translate(${x} ${y}) scale(${s})">`;
  g += `<rect x="-560" y="-420" width="1120" height="420" fill="${n ? '#7a4438' : '#b0604a'}" stroke="${INK}" stroke-width="10"/><path d="M-590 -420 L0 -620 L590 -420Z" fill="${n ? '#5a3a30' : '#7a4a38'}" stroke="${INK}" stroke-width="10"/>`;
  g += `<path d="M-600 -420 L-20 -636 Q0 -646 20 -636 L600 -420 Q300 -470 0 -590 Q-300 -470 -600 -420Z" fill="#f4faff" stroke="${INK}" stroke-width="7"/>`;
  g += `<rect x="360" y="-640" width="70" height="140" fill="#8a4a3a" stroke="${INK}" stroke-width="8"/>`;
  for (let r = 0; r < 2; r++) for (let k = 0; k < 8; k++) { if (r === 1 && (k === 3 || k === 4)) continue; const lit = o.lit && (k === 1); g += `<rect x="${-520 + k * 136}" y="${-370 + r * 190}" width="90" height="120" fill="${lit ? '#f8c470' : n ? '#1c2a44' : '#bcd8ea'}" stroke="${INK}" stroke-width="7"/><path d="M${-475 + k * 136} ${-370 + r * 190} v120" stroke="${INK}" stroke-width="5"/>`; }
  g += `<rect x="-80" y="-190" width="160" height="190" fill="#2f6a4a" stroke="${INK}" stroke-width="9"/><path d="M0 -190 v190" stroke="${INK}" stroke-width="7"/>` + (sign ? `<rect x="-250" y="-450" width="500" height="66" fill="#f4efe6" stroke="${INK}" stroke-width="7"/>` + T(0, -402, 42, 'LARCH VALLEY SCHOOL', '#222', 900) : '');
  g += `<path d="M-620 0 Q-450 -70 -260 -16 Q-100 -40 -90 0Z M90 0 Q120 -44 300 -20 Q480 -100 640 0Z" fill="#eef6fc" stroke="${INK}" stroke-width="7"/>`;
  return g + `</g>`; }
function kBus(x, y, s) { return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-190" y="-170" width="380" height="140" rx="26" fill="#f2b824" stroke="${INK}" stroke-width="9"/>` + [0, 1, 2, 3].map(k => `<rect x="${-165 + k * 82}" y="-148" width="62" height="54" fill="#bcd8ea" stroke="${INK}" stroke-width="6"/>`).join('') + `<circle cx="-110" cy="-30" r="32" fill="#17181c" stroke="${INK}" stroke-width="7"/><circle cx="110" cy="-30" r="32" fill="#17181c" stroke="${INK}" stroke-width="7"/></g>`; }
function kCat(x, y, s) { const b = Math.floor(_kt * 3) % 2; return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-220" y="-70" width="440" height="80" rx="40" fill="#2a2c32" stroke="${INK}" stroke-width="9"/>` + [-160, -55, 55, 160].map(k => `<circle cx="${k}" cy="-30" r="30" fill="#8a929c" stroke="${INK}" stroke-width="7"/>`).join('') + `<path d="M-180 -70 V-250 H60 L150 -160 V-70Z" fill="#d8402a" stroke="${INK}" stroke-width="9"/><rect x="-150" y="-225" width="100" height="80" fill="#f8d880" stroke="${INK}" stroke-width="7"/><path d="M-30 -225 H50 L112 -160 H-30Z" fill="#f8d880" stroke="${INK}" stroke-width="7"/><rect x="-80" y="-286" width="60" height="34" rx="10" fill="#ffb81a" stroke="${INK}" stroke-width="7"/>` + (b ? `<circle cx="-50" cy="-270" r="120" fill="#ffc53a" opacity=".25"/>` : '') + `<circle cx="150" cy="-100" r="24" fill="#fff6c8" stroke="${INK}" stroke-width="6"/><circle cx="150" cy="-100" r="130" fill="#fff6c8" opacity=".22"/></g>`; }
function kOut(L, o = {}) { let s = sSky(L) + pines(0, 520, 760, 1.0, 7, 41, L) + pines(1440, 1920, 760, 1.0, 6, 61, L) + snowGround(760, L, 4);
  s += kBuilding(L, 960, 800, .9, { lit: o.lit });
  if (o.bus) s += kBus(1640 + _kl * 90, 960, .9);
  if (o.cat) s += kCat(1540, 1010, 1.2);
  if (0) { const q = clamp(_kl * .45, 0, 1); s += `<path d="M1920 80 Q${1700 - q * 500} ${330 + q * 150} ${1500 - q * 700} ${980} L1920 1080Z" fill="#f4f9fd" stroke="${INK}" stroke-width="8"/>`; for (let i = 0; i < 44; i++) s += `<circle cx="${1900 - rnd(i) * 1000 * q - 60}" cy="${300 + rnd(i + 3) * 660}" r="${20 + rnd(i + 7) * 90 * q}" fill="#f4f9fd" stroke="#c4d6e4" stroke-width="5" opacity=".95"/>`; }
  return s; }
ENV.kout = L => kOut(L); ENV.koutb = L => kOut(L, { bus: 1, lit: 1 }); ENV.koutav = L => kOut(L, { av: 1 }); ENV.koutc = L => kOut(L, { cat: 1 });
// back yard: the windows of Room 6, seen from the drift
ENV.kyard = L => { const n = kkN(L); let s = sSky(L) + `<rect x="0" y="120" width="1920" height="960" fill="${n ? '#6a3c34' : '#a85a46'}" stroke="${INK}" stroke-width="9"/>`;
  for (let r = 0; r < 14; r++) s += `<path d="M0 ${180 + r * 64} H1920" stroke="${n ? '#54302a' : '#8a4a3a'}" stroke-width="4"/>`;
  [760, 1130, 1500].forEach((x, i) => { s += `<rect x="${x}" y="260" width="300" height="420" fill="#1c2a3c" stroke="${INK}" stroke-width="12"/>`; if (i !== 1) { s += teacher(i === 0 ? 1 : 3, x + 90, 830, 1.0, {}) + teacher(i === 0 ? 4 : 'carter', x + 215, 850, 1.0, {}); s += `<rect x="${x - 6}" y="680" width="312" height="200" fill="${n ? '#6a3c34' : '#a85a46'}"/>`; s += `<path d="M${x} 260 l-60 30 v370 l60 20Z" fill="#cfe4f2" fill-opacity=".8" stroke="${INK}" stroke-width="9"/>`; } else s += `<rect x="${x + 8}" y="268" width="284" height="404" fill="#d8ecf6" opacity=".7"/><path d="M${x + 150} 260 V680 M${x} 470 H${x + 300}" stroke="#7a5a3a" stroke-width="12"/>`; s += `<rect x="${x - 20}" y="676" width="340" height="34" fill="#c9c4b8" stroke="${INK}" stroke-width="7"/><path d="M${x - 20} 676 Q${x + 150} 644 ${x + 320} 676Z" fill="#f4faff" stroke="${INK}" stroke-width="5"/>`; });
  s += `<path d="M-20 1080 V760 Q300 690 640 780 Q900 860 1200 880 Q1600 900 1940 860 V1080Z" fill="${n ? '#8aa0c4' : '#eef6fc'}" stroke="${INK}" stroke-width="9"/>`;
  return s; };

// ----- digging behind the gym -----
function kDig(L, o = {}) { let s = sSky(L) + pines(0, 700, 560, .7, 8, 15, L);
  s += `<path d="M960 620 V320 L1230 230 L1330 420 L1440 250 L1520 470 L1640 300 L1900 360 V620Z" fill="#6a3c34" stroke="${INK}" stroke-width="9"/>` + [0, 1, 2].map(k => `<rect x="${1010 + k * 290}" y="460" width="110" height="90" fill="#101828" stroke="${INK}" stroke-width="7"/>`).join('');
  s += `<path d="M-40 1080 V700 Q250 660 520 640 Q900 430 1400 500 Q1750 540 1960 470 V1080Z" fill="${kkN(L) ? '#8aa0c4' : '#eef6fc'}" stroke="${INK}" stroke-width="9"/>` + snowTex(100, 700, 1800, 1020, 8, 26, '#6a82a8');
  if (!o.col) s += `<path d="M900 1010 Q880 640 1180 630 Q1480 640 1460 1010Z" fill="#1a2640" stroke="${INK}" stroke-width="10"/><path d="M990 1010 Q990 730 1180 720 Q1360 730 1370 1010Z" fill="#0b1222"/><circle cx="1150" cy="850" r="30" fill="#ffd56a"/><circle cx="1150" cy="850" r="130" fill="#ffd56a" opacity=".22"/>`;
  else { s += `<path d="M880 1010 Q900 760 1020 800 Q1100 640 1220 780 Q1370 700 1490 1010Z" fill="#b4c8e4" stroke="${INK}" stroke-width="10"/>`; for (let i = 0; i < 16; i++) s += `<rect x="${920 + rnd(i) * 520}" y="${740 + rnd(i + 4) * 250 + (_kl < .7 ? _kl * 60 : 42)}" width="${50 + rnd(i + 2) * 70}" height="${40 + rnd(i + 6) * 50}" rx="14" fill="#dfeaf8" stroke="${INK}" stroke-width="6" transform="rotate(${rnd(i + 8) * 40 - 20} ${940 + rnd(i) * 520} 850)"/>`; }
  s += `<path d="M1600 1000 q30 -90 120 -80 q90 10 110 80Z" fill="#dfeaf8" stroke="${INK}" stroke-width="7"/>`;
  return s; }
ENV.kdig = L => kDig(L); ENV.kdigc = L => kDig(L, { col: 1 });

// ----- the gas valve under the ice -----
function kHand(x, y, dir, c, s = 1) { return `<g transform="translate(${x} ${y}) scale(${dir * s} ${s})"><path d="M-520 180 L-90 20" stroke="${INK}" stroke-width="150" stroke-linecap="round"/><path d="M-520 180 L-90 20" stroke="${c}" stroke-width="130" stroke-linecap="round"/><path d="M-90 20 q60 -60 130 -30 q40 20 20 50 q30 14 6 46 q10 34 -36 38 q-60 30 -120 -20Z" fill="#c98a62" stroke="${INK}" stroke-width="11"/><path d="M-10 10 h64 M-6 48 h58" stroke="${INK}" stroke-width="7" opacity=".6"/></g>`; }
function kValve(o = {}) { let s = `<rect width="1920" height="1080" fill="#26344e"/>` + snowTex(0, 0, 1920, 1080, 19, 60, '#4a5c80');
  s += `<rect x="120" y="200" width="1680" height="420" rx="200" fill="#d8dce2" stroke="${INK}" stroke-width="14"/><path d="M200 300 H1720" stroke="#f4f6f8" stroke-width="30" stroke-linecap="round" opacity=".7"/>` + T(520, 450, 90, 'PROPANE', '#c33a2f', 900);
  s += `<rect x="760" y="360" width="440" height="420" rx="30" fill="#e8b820" stroke="${INK}" stroke-width="14"/><circle cx="980" cy="560" r="120" fill="#8a929c" stroke="${INK}" stroke-width="12"/>` + T(980, 420, 46, 'GAS MAIN', '#222', 900) + T(850, 740, 36, 'ON', '#c33a2f', 900) + T(1110, 740, 36, 'OFF', '#222', 900);
  const a = o.turned ? 90 : (o.pull ? 20 + Math.sin(_kt * 26) * 5 : 0);
  if (!o.ice) s += `<g transform="rotate(${a} 980 560)"><rect x="958" y="330" width="44" height="260" rx="14" fill="#d8a82a" stroke="${INK}" stroke-width="10"/><circle cx="980" cy="300" r="70" fill="none" stroke="#d8a82a" stroke-width="30"/><circle cx="980" cy="300" r="86" fill="none" stroke="${INK}" stroke-width="7"/></g>`;
  if (o.ice) { s += `<path d="M720 340 L900 310 L1060 350 L1240 320 L1230 560 L1260 790 L1040 820 L860 780 L710 800 L740 560Z" fill="#cfeaff" fill-opacity=".72" stroke="#f4fbff" stroke-width="12"/><path d="M800 380 l80 120 l-30 90 M1120 380 l-60 150 l90 80 M930 640 l60 120" stroke="#f4fbff" stroke-width="9" fill="none"/>`; for (let i = 0; i < 18; i++) s += `<path d="M${700 + rnd(i) * 560} ${780 + ((_kt * 160 + i * 40) % 200)} l14 20 l-22 6Z" fill="#e8f6ff"/>`; }
  s += `<path d="M-20 1080 V900 Q400 800 800 900 Q1300 980 1940 860 V1080Z" fill="#8aa0c4" stroke="${INK}" stroke-width="10"/>`;
  if (o.hands) s += kHand(850, 320, 1, '#3f5a3a', 1) + kHand(1100, 330, -1, '#7a4ab8', .72);
  else if (o.one) s += kHand(880, 320, 1, '#3f5a3a', 1);
  return s; }
ENV.kvalve = () => kValve({ ice: 1 }); ENV.kvalvek = () => kValve({ pull: 1, one: 1 }); ENV.kvalveh = () => kValve({ pull: 1, hands: 1 }); ENV.kvalvet = () => kValve({ turned: 1, hands: 1 });

// ----- teacher's drawer -----
ENV.kdrawer = () => { let s = `<rect width="1920" height="1080" fill="#3a2a22"/><rect x="180" y="90" width="1560" height="820" rx="24" fill="#c9954e" stroke="${INK}" stroke-width="16"/><rect x="250" y="160" width="1420" height="680" fill="#8a5e36" stroke="${INK}" stroke-width="10"/>`;
  s += `<g transform="rotate(-8 560 480)"><rect x="330" y="260" width="460" height="420" fill="#f4efe6" stroke="${INK}" stroke-width="7"/><circle cx="480" cy="390" r="42" fill="none" stroke="#f2c230" stroke-width="12"/><path d="M480 432 v120 l-40 70 M480 552 l40 70 M420 470 h120" stroke="#f2c230" stroke-width="12" fill="none"/><circle cx="640" cy="440" r="32" fill="none" stroke="#7a4ab8" stroke-width="12"/><path d="M640 472 v90 l-28 60 M640 562 l28 60 M596 500 h88" stroke="#7a4ab8" stroke-width="12" fill="none"/><text x="560" y="325" font-size="52" font-weight="900" fill="#c33a2f" text-anchor="middle" font-family="DejaVu Sans">MY MUM + ME</text></g>`;
  for (let i = 0; i < 6; i++) s += `<rect x="${860 + i * 46}" y="${220 + (i % 2) * 30}" width="28" height="170" rx="6" fill="${['#f4f4ee', '#ffd0d8', '#ffe98a'][i % 3]}" stroke="${INK}" stroke-width="5"/>`;
  s += `<g transform="translate(1340 520) rotate(14)"><rect x="-80" y="-210" width="160" height="300" rx="36" fill="#2a72c8" stroke="${INK}" stroke-width="12"/><rect x="-80" y="40" width="300" height="140" rx="40" fill="#2a72c8" stroke="${INK}" stroke-width="12"/><rect x="200" y="62" width="50" height="96" rx="14" fill="#174a8a" stroke="${INK}" stroke-width="9"/><rect x="-54" y="-250" width="108" height="56" rx="14" fill="#d8dce2" stroke="${INK}" stroke-width="9"/><path d="M-44 -160 v180" stroke="#8ac4ff" stroke-width="18" stroke-linecap="round"/></g>`;
  return s; };

// ----- the valley, chimneys -----
function kValley(L, smoke) { let s = sSky(L) + snowGround(560, L, 12) + pines(0, 1920, 600, .35, 40, 71, L);
  [[300, 760, .28], [760, 690, .22], [1190, 800, .34], [1640, 720, .25]].forEach(([x, y, k], i) => { s += kBuilding(L, x, y, k, { lit: smoke && _kl > .2 + i * .6, sign: 0 });
    if (smoke && _kl > .2 + i * .6) { const g = clamp((_kl - .2 - i * .6) * 1.4, .25, 1); for (let p = 0; p < 9; p++) { const q = ((p * .13 + _kt * .16) % 1); s += `<circle cx="${x + 395 * k + q * 60 + Math.sin(p * 2 + _kt) * 14}" cy="${y - 650 * k - q * 260 * g}" r="${(18 + q * 52) * (k * 2.6)}" fill="#e8ecf4" opacity="${(1 - q) * .85 * g}"/>`; } } });
  s += `<path d="M-20 1080 V940 Q400 860 900 960 Q1400 1040 1940 900 V1080Z" fill="#3a4e72" stroke="${INK}" stroke-width="9"/>` + pines(0, 420, 1080, 1.1, 4, 9, L);
  return s; }
ENV.kvalley0 = L => kValley(L, 0); ENV.kvalley = L => kValley(L, 1);

// keep the current time for snow, drips, smoke
const _renderK = window.render;
window.render = function (tm) { _kt = tm; const sh = (window.TL || []).find(s => tm >= s.start && tm < s.end); _kl = sh ? tm - sh.start : 0; return _renderK(tm); };

// ----- cards -----
function puffsCard(c, p) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>`; const v = Math.round(c.from_ + (c.n - c.from_) * ease(clamp(p * 2, 0, 1)));
  s += T(960, 140, 60, "NELL'S INHALER", '#f1ece2', 900, 'middle', 'letter-spacing="5"');
  s += `<g transform="translate(560 520)"><rect x="-90" y="-230" width="180" height="340" rx="40" fill="#2a72c8" stroke="${INK}" stroke-width="12"/><rect x="-90" y="60" width="340" height="160" rx="44" fill="#2a72c8" stroke="${INK}" stroke-width="12"/><rect x="230" y="84" width="54" height="112" rx="14" fill="#174a8a" stroke="${INK}" stroke-width="9"/><rect x="-60" y="-280" width="120" height="62" rx="14" fill="#d8dce2" stroke="${INK}" stroke-width="9"/></g>`;
  s += R(1000, 300, 640, 420, '#1d2430', 10, 'rx="40"') + T(1320, 590, 270, v, v < 5 ? '#ff5a4a' : v < 30 ? '#ffd23a' : '#4fe07a', 900) + T(1320, 680, 46, 'PUFFS LEFT', '#9fb4d8', 800);
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 880, 54, c.note, '#f1ece2', 900) + `</g>`;
  return s; }
function boilerCard(c, p) { let s = `<rect width="1920" height="1080" fill="#2a2e36"/>` + R(440, 150, 1040, 700, '#e4e2da', 12, 'rx="40"') + T(960, 250, 52, 'SCHOOL HEATING TIMER', '#222', 900, 'middle', 'letter-spacing="3"');
  s += R(540, 300, 840, 370, '#16261c', 8, 'rx="20"') + `<text x="960" y="390" font-size="52" font-weight="900" fill="#4fe07a" text-anchor="middle" font-family="DejaVu Sans Mono, monospace">HOLIDAY: HEAT OFF</text><text x="960" y="490" font-size="52" font-weight="900" fill="#4fe07a" text-anchor="middle" font-family="DejaVu Sans Mono, monospace">NEXT START:</text>`;
  s += `<text x="960" y="620" font-size="92" font-weight="900" fill="#ffd23a" text-anchor="middle" font-family="DejaVu Sans Mono, monospace" opacity="${clamp((p - .2) * 4, 0, 1)}">DAY 30 · 06:00</text>`;
  [620, 760, 1160, 1300].forEach(x => s += `<circle cx="${x}" cy="760" r="42" fill="#8a929c" stroke="${INK}" stroke-width="7"/>`);
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 910, 46, c.note, '#f1ece2', 800) + `</g>`;
  return s; }
function bboardCard(c, p) { let s = `<rect width="1920" height="1080" fill="#8a6238"/><rect x="60" y="60" width="1800" height="900" fill="#234236" stroke="${INK}" stroke-width="12"/><path d="M160 180 q300 -50 620 10 M1100 880 q300 40 640 -20" stroke="#f4f4ee" stroke-width="60" opacity=".07" fill="none" stroke-linecap="round"/>`;
  const L = c.msg, size = L.join('').length < 3 ? 520 : L.length > 1 ? 290 : 420; const total = L.join('').length; let done = 0;
  L.forEach((m, i) => { const y = L.length > 1 ? 430 + i * 360 : 540 + size * .36; const q = clamp((p * 1.7 * total - done) / m.length, 0, 1); done += m.length; const id = 'bb' + (_sb++);
    s += `<clipPath id="${id}"><rect x="60" y="${y - size}" width="${1800 * q}" height="${size * 1.3}"/></clipPath><g clip-path="url(#${id})">` + chalk(960, y, m.length > 7 ? size * .82 : size, m) + `</g>`; });
  return s; }
function idCard(c, p) { let s = `<rect width="1920" height="1080" fill="#f2c230"/><path d="M0 0 L960 330 L1920 0" stroke="#2a62b8" stroke-width="70" fill="none"/>`;
  s += R(510, 300, 900, 560, '#f4efe6', 12, 'rx="40"') + R(580, 390, 260, 320, '#cfd8e0', 7) + `<circle cx="710" cy="500" r="70" fill="#e8c4a8" stroke="${INK}" stroke-width="7"/><path d="M632 490 Q630 400 710 402 Q790 400 788 490 Q760 440 710 446 Q660 440 632 490Z" fill="#6a3f24" stroke="${INK}" stroke-width="6"/><circle cx="710" cy="398" r="34" fill="#6a3f24" stroke="${INK}" stroke-width="6"/><circle cx="688" cy="500" r="7" fill="${INK}"/><circle cx="732" cy="500" r="7" fill="${INK}"/><path d="M686 534 q24 20 48 0" stroke="${INK}" stroke-width="6" fill="none"/><path d="M620 710 Q630 590 710 590 Q790 590 800 710Z" fill="#f2c230" stroke="${INK}" stroke-width="7"/>`;
  s += T(890, 450, 40, 'LARCH VALLEY SCHOOL', '#666', 800, 'start') + T(890, 570, 84, 'MRS. CARTER', '#222', 900, 'start') + `<g opacity="${clamp((p - .35) * 4, 0, 1)}">` + T(890, 680, 68, 'CLASS 3', '#c33a2f', 900, 'start') + `</g>`;
  return s; }
function tunnelCard(c, p) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>` + T(960, 190, 60, 'THE TUNNEL TO THE GAS TANK', '#f1ece2', 900, 'middle', 'letter-spacing="3"');
  s += `<path d="M180 760 V470 Q600 360 960 420 Q1400 350 1740 440 V760Z" fill="#dfe8f4" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="100" y="360" width="140" height="400" fill="#8a4a3a" stroke="${INK}" stroke-width="8"/>` + T(170, 830, 40, 'GYM', '#f1ece2', 900) + `<rect x="1660" y="640" width="200" height="120" rx="56" fill="#d8dce2" stroke="${INK}" stroke-width="8"/>` + T(1760, 830, 40, 'GAS', '#ffd23a', 900);
  const q = ease(clamp(p * 1.6, 0, 1)); s += `<path d="M240 700 H1660" stroke="#8a929c" stroke-width="90" stroke-dasharray="40 30"/><path d="M240 700 H${240 + 110 * q}" stroke="#ffb040" stroke-width="90"/>`;
  for (let k = 0; k <= 9; k++) s += `<path d="M${240 + k * 157.8} 760 v26" stroke="#f1ece2" stroke-width="6"/>` + T(240 + k * 157.8, 830 + (k === 0 ? 60 : 0), 30, k + ' m', '#9fb4d8', 800);
  s += T(960, 320, 64, '9 m OF SNOW · 70 cm A NIGHT', '#ffd23a', 900);
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 960, 70, c.note, '#ff5a4a', 900) + `</g>`;
  return s; }
const _cardK = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'puffs') return puffsCard(c, p); if (c.t === 'boiler') return boilerCard(c, p); if (c.t === 'bboard') return bboardCard(c, p); if (c.t === 'idcard') return idCard(c, p); if (c.t === 'tunnel') return tunnelCard(c, p); return _cardK(c, p, t, dur); };
const _iconK = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'kinh') return g(`<rect x="-20" y="-40" width="40" height="62" rx="10" fill="#2a72c8" stroke="${INK}" stroke-width="5"/><rect x="-20" y="8" width="60" height="30" rx="9" fill="#2a72c8" stroke="${INK}" stroke-width="5"/><rect x="-12" y="-52" width="24" height="14" fill="#d8dce2" stroke="${INK}" stroke-width="4"/>`);
  if (k === 'knoheat') return g(`<circle r="96" fill="#fff" stroke="${INK}" stroke-width="9"/><path d="M0 60 q-44 -10 -34 -52 q8 -26 30 -48 q-2 30 16 36 q6 -18 20 -24 q22 40 8 64 q-12 24 -40 24Z" fill="#f08418" stroke="${INK}" stroke-width="7"/><path d="M-66 -66 L66 66" stroke="#c33a2f" stroke-width="18"/>`);
  if (k === 'kshh') return g(`<circle r="90" fill="#f4efe6" stroke="${INK}" stroke-width="8"/><circle cx="-30" cy="-22" r="9" fill="${INK}"/><circle cx="30" cy="-22" r="9" fill="${INK}"/><ellipse cy="34" rx="18" ry="12" fill="${INK}"/><path d="M0 96 V4" stroke="${INK}" stroke-width="32" stroke-linecap="round"/><path d="M0 96 V4" stroke="#c98a62" stroke-width="20" stroke-linecap="round"/>`);
  return _iconK(k, x, y, s); };

// =====================================================================
// ===== S2E22: THE FROZEN SUPERMARKET (Snowline Market) ===============
// =====================================================================
const mN = L => L === 'snight' || L === 'sred';
let __MK = null;

// ----- people: DOT (night cashier), LEO (delivery driver) -----
const _torsoM = torso, _hatM = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  const body = (c, w = 32, dw = 30, drop = 14) => P(`M${n[0] - w} ${n[1] + 4} L${n[0] + w} ${n[1] + 4} L${h[0] + dw} ${h[1] + drop} L${h[0] - dw} ${h[1] + drop}Z`, c, 5);
  if (kind === 'dot') return body('#8a8a96', 32, 34, 30) + P(`M${n[0] - 24} ${n[1] + 22} L${n[0] + 24} ${n[1] + 22} L${h[0] + 30} ${h[1] + 34} L${h[0] - 30} ${h[1] + 34}Z`, '#c8382f', 5) + `<path d="M${n[0] - 20} ${n[1] + 22} L${n[0] - 12} ${n[1] + 2} M${n[0] + 20} ${n[1] + 22} L${n[0] + 12} ${n[1] + 2}" stroke="#c8382f" stroke-width="7"/><rect x="${n[0] - 2}" y="${n[1] + 30}" width="24" height="13" rx="2" fill="#fff" stroke="${INK}" stroke-width="3"/><path d="M${h[0] - 16} ${h[1] + 4} h32" stroke="#8a241e" stroke-width="5"/>`;
  if (__MK === 'leo' || kind === 'leo') return body('#2a5aa8', 36, 34, 20) + `<path d="M${n[0] - 33} ${n[1] + 34} L${n[0] + 33} ${n[1] + 34} M${h[0] - 34} ${h[1]} L${h[0] + 34} ${h[1]}" stroke="#e8f05a" stroke-width="10"/><path d="M${n[0]} ${n[1] + 6} L${h[0]} ${h[1] + 18}" stroke="#1a3a78" stroke-width="5"/><path d="M${h[0] - 34} ${h[1] + 14} h68" stroke="#1d1d21" stroke-width="10"/><circle cx="${h[0] + 26}" cy="${h[1] + 30}" r="10" fill="none" stroke="#d8b23a" stroke-width="5"/>`;
  return _torsoM(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'dot') return [[-46, -24, 22], [-30, -50, 24], [-4, -62, 25], [24, -54, 24], [44, -30, 22]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#c9c9d2" stroke="${INK}" stroke-width="5"/>`).join('') + (e === 'back' ? '' : `<circle cx="-13" cy="-7" r="14" fill="#cfe6ff" fill-opacity=".15" stroke="#7a3a2a" stroke-width="4"/><circle cx="17" cy="-7" r="14" fill="#cfe6ff" fill-opacity=".15" stroke="#7a3a2a" stroke-width="4"/><path d="M1 -7h4 M-27 -8 Q-52 20 -36 46 M31 -8 Q52 20 36 46" stroke="#7a3a2a" stroke-width="3" fill="none"/>`);
  if (__MK === 'leo' || kind === 'leo') return `<path d="M-54 -20 Q-56 -74 0 -76 Q56 -74 54 -20Z" fill="#2a5aa8" stroke="${INK}" stroke-width="6"/><path d="M6 -26 h76" stroke="${INK}" stroke-width="14" stroke-linecap="round"/><path d="M6 -26 h74" stroke="#1a3a78" stroke-width="8" stroke-linecap="round"/>` + (e === 'back' ? '' : `<path d="M-30 34 Q0 46 30 34" stroke="#6a4a32" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/>`);
  return _hatM(kind, v, e); };

// ----- freezers -----
const mFace = (x, y, r, o = {}) => { let s = `<g transform="translate(${x} ${y}) rotate(${o.rot || 0})"><circle r="${r}" fill="#b9beb6" stroke="${INK}" stroke-width="${r * .11}"/>`;
  if (o.cap) s += `<path d="M${-r * 1.04} ${-r * .38} Q${-r * 1.08} ${-r * 1.42} 0 ${-r * 1.46} Q${r * 1.08} ${-r * 1.42} ${r * 1.04} ${-r * .38}Z" fill="#2a5aa8" stroke="${INK}" stroke-width="${r * .11}"/><path d="M${r * .1} ${-r * .5} h${r * 1.4}" stroke="#1a3a78" stroke-width="${r * .2}" stroke-linecap="round"/>`;
  [-1, 1].forEach(k => { const ex = k * r * .32; if (o.shut) s += `<path d="M${ex - r * .18} ${-r * .1} q${r * .18} ${r * .14} ${r * .36} 0" stroke="${INK}" stroke-width="${r * .08}" fill="none"/>`;
    else { s += `<circle cx="${ex}" cy="${-r * .12}" r="${r * .22}" fill="${o.red ? '#5a1410' : '#3b3f33'}"/>` + (o.red ? `<circle cx="${ex}" cy="${-r * .12}" r="${r * .36}" fill="#ff2a1a" opacity=".35"/>` : '') + `<circle cx="${ex + (o.look || 0) * r * .1}" cy="${-r * .12}" r="${r * .08}" fill="${o.red ? '#ff7a5a' : '#f2f0d8'}"/>`; } });
  s += `<path d="M${-r * .34} ${r * .44} l${r * .14} ${-r * .12} l${r * .14} ${r * .12} l${r * .14} ${-r * .12} l${r * .14} ${r * .12} l${r * .1} ${-r * .08}" stroke="${INK}" stroke-width="${r * .08}" fill="#3a3436"/>`;
  if (o.frost !== 0) s += `<path d="M${-r * .66} ${-r * .34} q${r * .36} ${-r * .14} ${r * .7} 0 M${r * .1} ${-r * .4} q${r * .3} ${-r * .08} ${r * .56} ${r * .1}" stroke="#f4fbff" stroke-width="${r * .09}" fill="none" stroke-linecap="round"/>`;
  return s + `</g>`; };
const mGrey = (x, y, sc, rot = 0) => `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${sc})"><path d="M-4 90 L0 20" stroke="${INK}" stroke-width="50" stroke-linecap="round"/><path d="M-4 90 L0 20" stroke="#b9beb6" stroke-width="38" stroke-linecap="round"/><path d="M-30 -52 L-16 0 M-8 -72 L-2 -4 M18 -68 L12 -2 M40 -46 L22 6 M-44 8 L-14 20" stroke="${INK}" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M-30 -52 L-16 0 M-8 -72 L-2 -4 M18 -68 L12 -2 M40 -46 L22 6 M-44 8 L-14 20" stroke="#b9beb6" stroke-width="13" stroke-linecap="round" fill="none"/><ellipse cx="0" cy="8" rx="26" ry="24" fill="#b9beb6"/></g>`;

// one chest freezer; (cx, by) = front bottom centre. o: n, open (0..1), hand, red, glow, drip, shut
function mFreezer(cx, by, sc, L, o = {}) { const n = mN(L); let s = `<g transform="translate(${cx} ${by}) scale(${sc})">`;
  if (o.glow) s += `<ellipse cx="0" cy="-10" rx="180" ry="54" fill="#ff7a2a" opacity=".5"/>`;
  s += `<path d="M-116 -250 H116 L140 -170 H-140Z" fill="${n ? '#26405c' : '#5a7a98'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M-108 -186 Q-40 -200 30 -188 T130 -184" stroke="#dff0fb" stroke-width="12" fill="none" opacity=".7" stroke-linecap="round"/>`;
  s += mFace(-20, -208, 30, { rot: -12, red: o.red, shut: o.shut });
  s += `<rect x="-140" y="-170" width="280" height="170" rx="14" fill="${n ? '#b4c2d6' : '#eef2f6'}" stroke="${INK}" stroke-width="8"/><rect x="-140" y="-170" width="280" height="22" fill="${n ? '#8a9ab4' : '#c8d2dc'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<g transform="rotate(${((o.n || 1) % 3 - 1) * 2})"><rect x="-112" y="-126" width="224" height="50" fill="#e8d9a0" stroke="${INK}" stroke-width="3"/>` + T(0, -90, 27, "DON'T OPEN IT", '#1a1a1a', 900) + `</g>`;
  s += T(0, -28, 40, String(o.n || ''), '#2a4a72', 900) + `<circle cx="112" cy="-30" r="8" fill="${o.glow ? '#ff7a2a' : '#4fe07a'}" stroke="${INK}" stroke-width="3"/>`;
  const q = o.open || 0; if (!o.nolid) s += mLidPath(-116, 116, -250, -140, 140, -170, q);
  if (o.glow || o.drip) for (let k = 0; k < 4; k++) s += `<path d="M${-90 + k * 58} ${-190 + (k % 2) * 22} q8 15 0 22 q-8 -7 0 -22Z" fill="#9fd3ff" stroke="${INK}" stroke-width="2"/>`;
  if (o.hand) s += mGrey(60, -176, .7, 24);
  return s + `</g>`; }
// glass lid hinged on its back edge; q = 0 closed .. 1 wide open
function mLidPath(bx0, bx1, byy, fx0, fx1, fy, q) { const y = fy - q * (fy - byy) * 2.1, a = fx0 + (bx0 - fx0) * q * .4, b = fx1 + (bx1 - fx1) * q * .4, sw = Math.max(5, (bx1 - bx0) * .025);
  return `<path d="M${bx0} ${byy} H${bx1} L${b} ${y} H${a}Z" fill="#cfeaff" fill-opacity="${q > .5 ? .34 : .26}" stroke="${INK}" stroke-width="${sw * 1.7}" stroke-linejoin="round"/><path d="M${bx0} ${byy} H${bx1} L${b} ${y} H${a}Z" fill="none" stroke="#f4f8fb" stroke-width="${sw}" stroke-linejoin="round"/>` +
    `<path d="M${bx0 + (bx1 - bx0) * .16} ${byy + (y - byy) * .22} L${a + (b - a) * .3} ${byy + (y - byy) * .8}" stroke="#fff" stroke-width="${sw * 1.6}" opacity=".45" stroke-linecap="round"/><rect x="${(a + b) / 2 - (b - a) * .14}" y="${y - sw}" width="${(b - a) * .28}" height="${sw * 2}" rx="${sw}" fill="#8a9aae" stroke="${INK}" stroke-width="${sw * .5}"/>`; }

function mRoom(L) { const n = mN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3c4a62' : '#cdd6dc'}"/><rect y="520" width="1920" height="560" fill="${n ? '#53607a' : '#dfe3e2'}"/>`;
  for (let i = 0; i < 13; i++) s += `<path d="M${960 + (i - 6) * 110} 520 L${960 + (i - 6) * 330} 1080" stroke="${n ? '#44506a' : '#c4cac8'}" stroke-width="4"/>`;
  [600, 720, 880].forEach(y => s += `<path d="M0 ${y} H1920" stroke="${n ? '#44506a' : '#c4cac8'}" stroke-width="4"/>`);
  return s; }
function mShelf(x, y, w, h, L, seed, fill = .18) { const n = mN(L); let s = `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${n ? '#2c3648' : '#8a96a4'}" stroke="${INK}" stroke-width="7"/>`;
  const cols = ['#c8382f', '#e8b62a', '#3a7a58', '#d9d4c7', '#2a62b8'];
  for (let k = 0; k < 3; k++) { const yy = y + (k + 1) * h / 3 - 12; s += `<rect x="${x}" y="${yy}" width="${w}" height="14" fill="${n ? '#6a768c' : '#e4e8ea'}" stroke="${INK}" stroke-width="4"/>`;
    for (let i = 0; i < w / 46 - 1; i++) if (rnd(seed + k * 31 + i) < fill) s += `<rect x="${x + 14 + i * 46}" y="${yy - 46}" width="32" height="46" rx="5" fill="${cols[(i + k + seed) % 5]}" stroke="${INK}" stroke-width="4" opacity="${n ? .75 : 1}"/>`; }
  return s; }
function mFroz(L, o = {}) { const n = mN(L); let s = mRoom(L);
  s += mShelf(40, 170, 520, 300, L, 3) + mShelf(600, 170, 520, 300, L, 9) + mShelf(1160, 170, 520, 300, L, 17);
  s += `<rect x="680" y="50" width="560" height="84" rx="14" fill="#2a62b8" stroke="${INK}" stroke-width="7"/>` + T(960, 110, 52, 'FROZEN FOODS', '#fff', 900, 'middle', 'letter-spacing="4"');
  s += `<rect x="1720" y="190" width="160" height="280" fill="${n ? '#14254a' : '#b4d4ea'}" stroke="${INK}" stroke-width="8"/><path d="M1720 470 V380 Q1800 340 1880 400 V470Z" fill="#eef6fb"/>`;
  const op = o.open || {};
  for (let i = 0; i < 6; i++) s += mFreezer(360 + i * 240, 650, .78, L, { n: i + 1, open: op[i + 1], hand: op[i + 1] > .3, red: o.red && op[i + 1], glow: o.glow, drip: o.drip });
  for (let i = 0; i < 6; i++) { const k = i + 7; s += mFreezer(180 + i * 312, 905, 1.06, L, { n: k, open: op[k], nolid: o.nolid7 && k === 7, hand: op[k] > .3, red: o.red && (op[k] || (o.nolid7 && k === 7)), glow: o.glow, drip: o.drip }); }
  return s; }
ENV.mfroz = L => mFroz(L);
ENV.mfroz7 = L => mFroz(L, { nolid7: 1, red: 1 });
ENV.mfrozd = L => mFroz(L, { glow: 1, drip: 1 });
ENV.mfrozw = L => mFroz(L, { glow: 1, drip: 1, red: 1, open: { 2: .5, 4: .35, 6: .6, 8: .45, 9: .8, 11: .6 } });
ENV.mfrozx = L => mFroz(L, { drip: 1, red: 1, open: { 7: .9 } });

// ----- freezer seven, close -----
function mF7Front(L, o) { let s = '';
  s += `<rect x="510" y="540" width="900" height="420" rx="34" fill="${mN(L) ? '#b4c2d6' : '#eef2f6'}" stroke="${INK}" stroke-width="13"/><rect x="510" y="540" width="900" height="50" fill="${mN(L) ? '#8a9ab4' : '#c8d2dc'}" stroke="${INK}" stroke-width="8"/>`;
  if (!o.nosign) s += `<g transform="rotate(-2 960 690)"><rect x="640" y="630" width="640" height="120" fill="#e8d9a0" stroke="${INK}" stroke-width="6"/>` + T(960, 716, 72, "DON'T OPEN IT", '#1a1a1a', 900) + `</g>`;
  s += T(820, 880, 100, '7', '#2a4a72', 900) + T(1060, 862, 52, 'LEO', '#1a1a1a', 900, 'middle', 'transform="rotate(3 1060 862)"');
  s += `<rect x="1210" y="820" width="150" height="80" rx="10" fill="#14201a" stroke="${INK}" stroke-width="6"/>` + T(1285, 878, 46, o.temp || '−22°', o.temp ? '#ffb040' : '#4fe07a', 900);
  if (o.drip) for (let k = 0; k < 10; k++) s += `<path d="M${560 + k * 88} ${560 + (k % 3) * 24} q14 28 0 40 q-14 -12 0 -40Z" fill="#9fd3ff" stroke="${INK}" stroke-width="3"/>`;
  return s; }
function mF7(L, o = {}) { let s = mRoom(L) + mShelf(40, 80, 470, 380, L, 23) + mShelf(1420, 80, 470, 380, L, 41);
  if (o.glow) s += `<ellipse cx="960" cy="950" rx="640" ry="140" fill="#ff7a2a" opacity=".45"/>`;
  s += `<path d="M560 300 H1360 L1400 540 H520Z" fill="${mN(L) ? '#2a4664' : '#5a7a98'}" stroke="${INK}" stroke-width="12"/>`;
  s += `<path d="M580 330 q200 -30 400 0 t370 6" stroke="#dff0fb" stroke-width="30" fill="none" opacity=".55" stroke-linecap="round"/>`;
  if (!o.empty) {
  s += `<path d="M1010 520 Q1000 420 1130 400 Q1300 400 1360 500 L1360 532 H1010Z" fill="#2a5aa8" stroke="${INK}" stroke-width="10"/><path d="M1040 470 Q1180 440 1340 480" stroke="#e8f05a" stroke-width="20" fill="none"/>`;
  s += mFace(890, 430, 82, { cap: 1, rot: -14 });
  }
  s += `<path d="M560 500 q100 -40 190 10 t170 14" stroke="#eaf6fd" stroke-width="34" fill="none" opacity=".8" stroke-linecap="round"/>`;
  s += mF7Front(L, o);
  return s; }
ENV.mf7 = L => mF7(L); ENV.mf7t = L => mF7(L); ENV.mf7d = L => mF7(L, { drip: 1, glow: 1, temp: '−9°' }); ENV.mf7th = L => mF7(L, { drip: 1, glow: 1, temp: '−9°', empty: 1, nosign: 1 }); ENV.mf7e = L => mF7(L, { drip: 1, glow: 1, temp: '−9°', empty: 1 });

// ----- animated props -----
const mLidAnim = (a, lt) => { const q = clamp((lt - (a.delay || 0)) / 1.3, 0, 1); return a.a + (a.b - a.a) * ease(q); };
function mActor(a, t, lt) {
  if (a.k === 'mlid') return mLidPath(560, 1360, 300, 520, 1400, 540, mLidAnim(a, lt));
  if (a.k === 'mlid7') { const q = clamp(.06 + lt * .2, 0, .75), g = clamp((lt - 1.6) * 1.2, 0, 1); return `<g transform="translate(${a.x} ${a.y}) scale(1.06)">${mLidPath(-116, 116, -250, -140, 140, -170, q)}${g > 0 ? mGrey(60, -150 - 32 * ease(g), .75 * (.6 + .4 * g), 22) : ''}</g>`; }
  if (a.k === 'mhand') { const g = a.grab || a.inside ? 1 : ease(clamp((lt - (a.delay || 0)) / 1.1, 0, 1));
    if (a.inside) { const tap = a.bottle ? 0 : Math.max(0, Math.sin(t * 7)) * 8; return (a.bottle ? `<g transform="translate(1150 420) rotate(-24)"><rect x="-70" y="-45" width="140" height="100" rx="34" fill="#c8382f" stroke="${INK}" stroke-width="9"/><rect x="66" y="-18" width="40" height="44" fill="#8a241e" stroke="${INK}" stroke-width="7"/></g>` : '') + mGrey(1140, 430 + tap, 1.3, a.bottle ? -50 : -20); }
    if (a.grab) return `<path d="M1180 520 Q980 640 640 680" stroke="${INK}" stroke-width="74" fill="none" stroke-linecap="round"/><path d="M1180 520 Q980 640 640 680" stroke="#2a5aa8" stroke-width="56" fill="none" stroke-linecap="round"/>` + mGrey(640, 682, 1.3, -80);
    return `<g opacity="${clamp(g * 4, 0, 1)}"><path d="M1190 500 L1200 ${600 - 40 * g}" stroke="${INK}" stroke-width="72" stroke-linecap="round"/><path d="M1190 500 L1200 ${600 - 40 * g}" stroke="#2a5aa8" stroke-width="54" stroke-linecap="round"/>${mGrey(1200, 590 - 10 * g, 1.6 * (.75 + .25 * g), 172)}</g>`; }
  if (a.k === 'mtorch') { const r = a.ang * Math.PI / 180, x = a.x + (a.mv || 0) * lt, y = a.y, n = a.n, w = n * .26, fl = .9 + .1 * Math.sin(t * 13);
    return `<g transform="translate(${x} ${y}) rotate(${a.ang})"><path d="M36 -12 L${n} ${-w} Q${n + w * .5} 0 ${n} ${w} L36 12Z" fill="#fff2b0" opacity="${.2 * fl}"/><path d="M36 -8 L${n * .8} ${-w * .5} L${n * .8} ${w * .5} L36 8Z" fill="#fffbe0" opacity="${.14 * fl}"/><rect x="-22" y="-13" width="48" height="26" rx="7" fill="#4a4d55" stroke="${INK}" stroke-width="5"/><rect x="24" y="-18" width="16" height="36" rx="4" fill="#f4e7b0" stroke="${INK}" stroke-width="4"/></g>`; }
  if (a.k === 'mthumbhand') return `<clipPath id="mth"><rect x="0" y="0" width="1920" height="535"/></clipPath><g clip-path="url(#mth)">` + mGrey(1420, 345, 3.3, -6) + `</g><path d="M1290 535 H1600" stroke="${INK}" stroke-width="22" stroke-linecap="round"/>`;
  if (a.k === 'mbigtorch') return `<g transform="translate(${a.x} ${a.y}) rotate(-14)"><rect x="-90" y="-38" width="180" height="76" rx="20" fill="#5a5e68" stroke="${INK}" stroke-width="11"/><path d="M80 -48 L150 -66 V66 L80 48Z" fill="#8a909a" stroke="${INK}" stroke-width="11" stroke-linejoin="round"/><ellipse cx="150" cy="0" rx="20" ry="62" fill="#fff6c0" stroke="${INK}" stroke-width="9"/><circle cx="-20" cy="6" r="42" fill="#fbfaf6" stroke="${INK}" stroke-width="10"/></g>`;
  if (a.k === 'mfront') return mF7Front(a.L, { drip: 1, temp: '−9°' });
  if (a.k === 'mlamb') { const sw = a.swing ? Math.abs(Math.sin(t * 9)) * -50 : 0; return `<g transform="translate(${a.x} ${a.y}) rotate(${a.rot + sw}) scale(1.35)"><path d="M0 30 L0 -26" stroke="${INK}" stroke-width="28" stroke-linecap="round"/><path d="M0 30 L0 -26" stroke="#f3ead8" stroke-width="16" stroke-linecap="round"/><circle cx="-10" cy="36" r="12" fill="#f3ead8" stroke="${INK}" stroke-width="6"/><circle cx="10" cy="36" r="12" fill="#f3ead8" stroke="${INK}" stroke-width="6"/><path d="M-14 -20 C-30 -46 -66 -74 -56 -122 C-46 -164 14 -176 44 -140 C70 -106 48 -62 18 -36 L12 -20Z" fill="#9c4a3c" stroke="${INK}" stroke-width="7" stroke-linejoin="round"/><path d="M-46 -122 C-36 -156 10 -162 36 -136" stroke="#ead9c4" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M-50 -100 L30 -56 M-42 -134 L50 -86 M-30 -64 L40 -128 M-52 -96 L6 -156" stroke="#e6e0d4" stroke-width="3" opacity=".8"/></g>`; }
  if (a.k === 'mtrolley') { const x0 = a.x + (a.mv || 0) * lt; let s = `<g transform="translate(${x0} ${a.y}) scale(${a.s})">`;
    for (let k = (a.n || 1) - 1; k >= 0; k--) { const x = k * 92; s += `<g transform="translate(${x} 0)"><path d="M-10 -40 L120 -40 M-44 -210 L-10 -200 L10 -90 H120 L150 -190 H-8" stroke="${INK}" stroke-width="15" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-10 -40 L120 -40 M-44 -210 L-10 -200 L10 -90 H120 L150 -190 H-8" stroke="#c4ccd4" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M24 -188 V-92 M52 -188 V-92 M80 -188 V-92 M108 -188 V-92 M4 -150 H138 M10 -120 H128 M10 -90 L-4 -40" stroke="#aab4be" stroke-width="5" fill="none"/><path d="M-44 -212 l-12 -2" stroke="#c8382f" stroke-width="14" stroke-linecap="round"/><circle cx="4" cy="-18" r="17" fill="#2a2c32" stroke="${INK}" stroke-width="5"/><circle cx="110" cy="-18" r="17" fill="#2a2c32" stroke="${INK}" stroke-width="5"/></g>`; }
    return s + `</g>`; }
  if (a.k === 'mpaper') { const g = a.full ? 1 : clamp(.15 + lt * .35, 0, 1), h = 300 * g, x = a.x, y = a.y, j = a.full ? 0 : Math.sin(t * 40) * 2;
    let s = `<g transform="translate(${x + j} ${y})"><path d="M-70 0 V${-h} q40 -34 90 -6 q40 24 56 -4 L70 0Z" fill="#fbf8f0" stroke="${INK}" stroke-width="6"/>`;
    for (let k = 0; k < Math.floor(h / 34); k++) s += `<path d="M-48 ${-24 - k * 32} h${50 + rnd(k) * 46}" stroke="#4a4a52" stroke-width="8"/>`; return s + `</g>`; }
  if (a.k === 'mbroom') return `<path d="M${a.x - 40} ${a.y - 40} L${a.x + 210} ${a.y + 90}" stroke="${INK}" stroke-width="20" stroke-linecap="round"/><path d="M${a.x - 40} ${a.y - 40} L${a.x + 210} ${a.y + 90}" stroke="#b8864e" stroke-width="11" stroke-linecap="round"/><path d="M${a.x + 175} ${a.y + 110} l70 -50 l50 60 l-70 60Z" fill="#c8a24a" stroke="${INK}" stroke-width="7"/>`;
  if (a.k === 'mglove') { const x = a.x + lt * 260, y = a.y - lt * 70 + Math.sin(t * 8) * 30; return `<g transform="translate(${x} ${y}) rotate(${t * 220 % 360})"><path d="M-24 30 V-10 q0 -30 16 -28 q6 -16 20 -8 q18 -2 16 18 l18 4 q6 16 -20 22 V30Z" fill="#c8382f" stroke="${INK}" stroke-width="6"/></g>`; }
  if (a.k === 'mbag') { const x = a.x + (a.mv || 0) * lt; return `<path d="M${x - 130} ${a.y} q10 -56 130 -52 q110 -6 130 52Z" fill="#4a7a5a" stroke="${INK}" stroke-width="7"/><path d="M${x - 70} ${a.y - 40} v38 M${x + 40} ${a.y - 44} v42" stroke="#2e5a3e" stroke-width="7"/>`; }
  if (a.k === 'mdriver') { const j = a.broke ? 0 : Math.abs(Math.sin(t * 10)) * 26; return a.broke ? `<g transform="translate(${a.x} ${a.y})"><path d="M10 -10 L70 -70" stroke="#aab4be" stroke-width="20" stroke-linecap="round"/><rect x="60" y="-150" width="60" height="96" rx="18" fill="#e8a02a" stroke="${INK}" stroke-width="9" transform="rotate(42 90 -100)"/><path d="M-60 40 l40 -26" stroke="#aab4be" stroke-width="18" stroke-linecap="round" transform="rotate(${lt * 40})"/><path d="M-6 6 l-26 -18 M-2 14 l-34 4 M8 -10 l-6 -36" stroke="#ffd23a" stroke-width="9" stroke-linecap="round"/></g>` :
    `<g transform="translate(${a.x + j} ${a.y - j})"><path d="M0 0 L80 -80" stroke="${INK}" stroke-width="26" stroke-linecap="round"/><path d="M0 0 L80 -80" stroke="#aab4be" stroke-width="15" stroke-linecap="round"/><rect x="66" y="-168" width="66" height="112" rx="20" fill="#e8a02a" stroke="${INK}" stroke-width="9" transform="rotate(45 99 -112)"/><ellipse cx="124" cy="-118" rx="58" ry="44" fill="#fbfaf6" stroke="${INK}" stroke-width="8"/><path d="M150 -90 L300 90" stroke="#3f5a3a" stroke-width="72" stroke-linecap="round"/>${j < 6 ? '<path d="M-14 6 l-30 14 M-6 16 l-12 32" stroke="#f4fbff" stroke-width="10" stroke-linecap="round"/>' : ''}</g>`; }
  if (a.k === 'mkettle') { let s = `<g transform="translate(${a.x} ${a.y})"><rect x="-80" y="-26" width="160" height="26" fill="#3a3f46" stroke="${INK}" stroke-width="6"/><path d="M-24 -26 q-8 -40 10 -10 q10 -40 18 2 q14 -30 14 8" fill="#4a9aff" stroke="#2a62b8" stroke-width="4"/><path d="M-64 -40 Q-70 -140 0 -142 Q70 -140 64 -40Z" fill="#c4ccd4" stroke="${INK}" stroke-width="7"/><path d="M58 -70 l56 -46" stroke="${INK}" stroke-width="18" stroke-linecap="round"/><path d="M-40 -136 q40 -50 80 0" stroke="${INK}" stroke-width="12" fill="none"/>`;
    for (let k = 0; k < 6; k++) { const q = (t * .6 + k / 6) % 1; s += `<circle cx="${118 + q * 50 + Math.sin(k + t) * 8}" cy="${-126 - q * 170}" r="${12 + q * 36}" fill="#f4f8fb" opacity="${.5 * (1 - q)}"/>`; } return s + `</g>`; }
  if (a.k === 'mtruck') { const x = a.x + (a.mv || 0) * lt; return `<path d="M${x + 250} ${a.y - 90} L${x + 900} ${a.y - 200} L${x + 900} ${a.y + 60} L${x + 250} ${a.y - 50}Z" fill="#fff2b0" opacity=".25"/>` + mTruck(x, a.y + Math.sin(t * 11) * 3, a.s, 'snight'); }
  if (a.k === 'mlamp') { const on = lt > .5 && Math.floor(t * 3) % 4 !== 3; return `<g transform="translate(${a.x} ${a.y})"><rect x="-230" y="-110" width="460" height="220" rx="18" fill="#0e1a14" stroke="${INK}" stroke-width="10"/>` + T(0, -44, 36, 'TRAILER UNIT', '#8fb4a0', 900) + (on ? `<circle cx="-150" cy="34" r="24" fill="#ffb020"/><circle cx="-150" cy="34" r="50" fill="#ffb020" opacity=".3"/>` + T(40, 52, 56, 'DEFROST', '#ffb020', 900) : T(0, 52, 56, lt > .5 ? '' : '−20 °C', '#4fe07a', 900)) + `</g>`; }
  return null; }
const _figureM = figure;
figure = function (a, t, lt, light) {
  if (a.k === 'leoz') { __MK = 'leo'; const g = _figureM(Object.assign({}, a, { k: 'inf', v: 0, e: 'x' }), t, lt, light); __MK = null;
    const ps = poseOf(a.p, lt + (a.x % 7) * .37, 'inf'), x = a.x + (a.mv || 0) * lt, hx = x + ps.head[0] * a.s, hy = a.y + ps.head[1] * a.s;
    const all = g + [-15, 15].map(k => `<circle cx="${hx + k * a.s}" cy="${hy - 7 * a.s}" r="${16 * a.s}" fill="#ff2a1a" opacity=".4"/><circle cx="${hx + k * a.s}" cy="${hy - 7 * a.s}" r="${5 * a.s}" fill="#ff6a4a"/>`).join('');
    return a.clip ? `<clipPath id="mcl"><rect x="0" y="0" width="1920" height="${a.clip}"/></clipPath><g clip-path="url(#mcl)">${all}</g>` : all; }
  const m = a.k && a.k[0] === 'm' ? mActor(a, t, lt) : null; if (m != null) return m;
  return _figureM(a, t, lt, light); };

// ----- outside -----
function mTruck(x, y, s, L) { const n = mN(L); let g = `<g transform="translate(${x} ${y}) scale(${s})">`;
  g += `<rect x="-300" y="-270" width="390" height="220" rx="12" fill="${n ? '#b4c2d6' : '#eef2f6'}" stroke="${INK}" stroke-width="9"/><rect x="-330" y="-240" width="34" height="100" fill="#8a96a4" stroke="${INK}" stroke-width="7"/><path d="M-270 -130 H60" stroke="#2a62b8" stroke-width="22"/>` + T(-105, -160, 44, 'CHILLED DELIVERY', '#2a4a72', 900);
  g += `<path d="M106 -50 V-220 H200 L256 -140 V-50Z" fill="#c8382f" stroke="${INK}" stroke-width="9"/><path d="M130 -200 H190 L228 -142 H130Z" fill="${n ? '#14254a' : '#b4d4ea'}" stroke="${INK}" stroke-width="6"/><rect x="236" y="-100" width="28" height="30" fill="#ffe98a" stroke="${INK}" stroke-width="5"/>`;
  [-240, -150, 190].forEach(wx => g += `<circle cx="${wx}" cy="-40" r="48" fill="#1d1d21" stroke="${INK}" stroke-width="7"/><circle cx="${wx}" cy="-40" r="18" fill="#8a929c"/><circle cx="${wx}" cy="-40" r="52" fill="none" stroke="#c4ccd4" stroke-width="7" stroke-dasharray="14 14"/>`);
  g += `<path d="M-300 -270 Q-100 -310 90 -270" fill="#f4f9fd" stroke="${INK}" stroke-width="6"/>`;
  return g + `</g>`; }
function mMarket(L) { const n = mN(L); let s = sSky(L) + pines(0, 1920, 640, .45, 34, 5, L) + snowGround(690, L, 7);
  s += `<rect x="260" y="340" width="1120" height="420" fill="${n ? '#5a5a72' : '#c9b9a0'}" stroke="${INK}" stroke-width="10"/><path d="M230 350 Q820 280 1410 350 L1410 372 H230Z" fill="#f4f9fd" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="420" y="385" width="800" height="110" rx="14" fill="#2a62b8" stroke="${INK}" stroke-width="8"/>` + T(820, 464, 66, 'SNOWLINE MARKET', '#fff', 900, 'middle', 'letter-spacing="4"');
  for (const x of [300, 500, 1000, 1200]) s += `<rect x="${x}" y="530" width="160" height="180" fill="${n ? '#1a2a48' : '#8aa8c0'}" stroke="${INK}" stroke-width="7"/><path d="M${x} 710 v-40 q80 -40 160 4 v36Z" fill="#eef6fb"/>`;
  s += `<rect x="720" y="530" width="220" height="230" fill="#14161c" stroke="${INK}" stroke-width="8"/><rect x="720" y="530" width="74" height="230" fill="#7a98b4" opacity=".8" stroke="${INK}" stroke-width="6"/><rect x="872" y="530" width="68" height="230" fill="#7a98b4" opacity=".8" stroke="${INK}" stroke-width="6"/>`;
  s += mTruck(1610, 800, .95, L);
  s += `<path d="M0 1080 V900 Q500 830 960 900 T1920 870 V1080Z" fill="${n ? '#3a4e72' : '#eef4f9'}" stroke="${INK}" stroke-width="7"/>`;
  return s; }
ENV.mext = L => mMarket(L);
ENV.mext2 = L => sSky(L) + pines(0, 1920, 620, .5, 36, 19, L) + snowGround(640, L, 9) + `<path d="M-20 880 Q900 780 1940 900 V1000 Q900 880 -20 990Z" fill="#4a5470" stroke="${INK}" stroke-width="8"/>` + pines(0, 1920, 1110, .8, 9, 61, L);

// ----- inside -----
function mStore(L) { const n = mN(L); let s = mRoom(L);
  for (const x of [80, 520, 960]) s += `<rect x="${x}" y="90" width="400" height="300" fill="${n ? '#14254a' : '#b4d4ea'}" stroke="${INK}" stroke-width="10"/><path d="M${x} 390 V300 Q${x + 160} 240 ${x + 400} 320 V390Z" fill="${n ? '#5a749a' : '#f4fafd'}"/><path d="M${x + 200} 90 V390" stroke="${INK}" stroke-width="8"/>`;
  s += mShelf(30, 420, 360, 300, L, 51, .1) + mShelf(440, 420, 360, 300, L, 63, .08) + mShelf(850, 420, 360, 300, L, 77, .14);
  s += `<rect x="1440" y="560" width="440" height="200" fill="${n ? '#4a5266' : '#aab4be'}" stroke="${INK}" stroke-width="8"/><rect x="1420" y="540" width="480" height="40" fill="#2a2e38" stroke="${INK}" stroke-width="6"/><rect x="1620" y="420" width="140" height="110" rx="10" fill="#1d2430" stroke="${INK}" stroke-width="7"/>` + T(1690, 700, 60, '4', '#fff', 900);
  [[420, 900, 190], [1200, 960, 240], [1650, 860, 150]].forEach(([x, y, r]) => s += `<ellipse cx="${x}" cy="${y}" rx="${r}" ry="${r * .2}" fill="#bfe0f4" opacity="${n ? .35 : .7}" stroke="#eaf6fd" stroke-width="5"/>`);
  return s; }
ENV.mstore = L => mStore(L);
ENV.mnook = L => { let s = mRoom(L) + mShelf(-40, 90, 560, 680, L, 5, .25) + mShelf(1400, 90, 560, 680, L, 11, .2) + mShelf(560, 260, 800, 380, L, 29, .07);
  s += `<ellipse cx="960" cy="880" rx="520" ry="170" fill="#ffb050" opacity=".18"/><path d="M430 1020 q80 -80 420 -60 v70Z" fill="#4a7a5a" stroke="${INK}" stroke-width="7"/><path d="M1080 1030 q90 -70 400 -50 v60Z" fill="#8a4a6a" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="920" y="900" width="80" height="24" fill="#3a3f46" stroke="${INK}" stroke-width="5"/><rect x="928" y="830" width="64" height="72" rx="14" fill="#ffd98a" stroke="${INK}" stroke-width="6"/><rect x="920" y="814" width="80" height="22" rx="8" fill="#3a3f46" stroke="${INK}" stroke-width="5"/><circle cx="960" cy="866" r="150" fill="url(#glow)" opacity=".8"/>`;
  return s; };
ENV.mtill = L => { let s = mRoom(L) + mShelf(60, 80, 520, 430, L, 33, .1) + mShelf(1340, 80, 520, 430, L, 47, .12);
  s += `<rect x="260" y="690" width="1400" height="390" fill="${mN(L) ? '#4a5266' : '#aab4be'}" stroke="${INK}" stroke-width="10"/><rect x="220" y="650" width="1480" height="60" fill="#2a2e38" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="1120" y="360" width="340" height="230" rx="18" fill="#1d2430" stroke="${INK}" stroke-width="10"/><rect x="1145" y="385" width="290" height="170" fill="#16361f"/>` + T(1290, 462, 56, 'TILL 4', '#4fe07a', 900) + T(1290, 520, 34, '03:00', '#4fe07a', 800) + `<path d="M1290 590 v60" stroke="${INK}" stroke-width="28"/><rect x="1140" y="600" width="0" height="0"/>`;
  s += `<rect x="890" y="590" width="220" height="70" rx="14" fill="#3a3f4a" stroke="${INK}" stroke-width="8"/><path d="M930 606 h140" stroke="#14161a" stroke-width="12"/>`;
  s += `<rect x="1180" y="790" width="180" height="180" rx="16" fill="#f4efe6" stroke="${INK}" stroke-width="7"/>` + T(1270, 905, 110, '4', '#c33a2f', 900);
  return s; };
ENV.mroof = L => { let s = sSky(L) + pines(0, 1920, 640, .3, 40, 27, L);
  s += `<path d="M-20 700 H1940 V1100 H-20Z" fill="${mN(L) ? '#4a5e82' : '#eef4f9'}" stroke="${INK}" stroke-width="9"/>`;
  [760, 1090, 1420].forEach((x, i) => { s += `<path d="M${x} 800 L${x + 90} 560 L${x + 390} 560 L${x + 300} 800Z" fill="#1d3a6a" stroke="${INK}" stroke-width="9"/><path d="M${x + 60} 640 H${x + 360} M${x + 30} 720 H${x + 330} M${x + 190} 560 L${x + 100} 800 M${x + 290} 560 L${x + 200} 800" stroke="#6a9ad0" stroke-width="5"/>`;
    if (i > 0) s += `<path d="M${x - 10} 800 Q${x + 80} ${660 - i * 40} ${x + 240} 690 Q${x + 330} 720 ${x + 310} 800Z" fill="#f4f9fd" stroke="${INK}" stroke-width="7"/>`; });
  s += `<rect x="-20" y="960" width="1960" height="50" fill="#8a96a4" stroke="${INK}" stroke-width="8"/>`; return s; };
ENV.mfuse = L => { let s = `<rect width="1920" height="1080" fill="${mN(L) ? '#4a5468' : '#b8beb8'}"/><path d="M0 930 H1920" stroke="${INK}" stroke-width="8"/><rect y="930" width="1920" height="150" fill="#3a4050"/>`;
  for (let i = 0; i < 9; i++) s += `<path d="M0 ${i * 120} H1920" stroke="#000" stroke-width="3" opacity=".18"/>`;
  s += `<rect x="1000" y="230" width="560" height="680" rx="16" fill="#8a929c" stroke="${INK}" stroke-width="11"/><rect x="1040" y="270" width="480" height="90" fill="#f4efe6" stroke="${INK}" stroke-width="6"/>` + T(1280, 333, 50, 'FREEZERS', '#1a1a1a', 900);
  for (let i = 0; i < 6; i++) s += `<rect x="${1060 + i * 76}" y="410" width="52" height="130" rx="8" fill="#2a2e36" stroke="${INK}" stroke-width="6"/><rect x="${1070 + i * 76}" y="420" width="32" height="56" fill="#e4e8ea"/><circle cx="${1086 + i * 76}" cy="575" r="11" fill="#4fe07a"/>`;
  s += `<circle cx="1090" cy="740" r="84" fill="#c33a2f" stroke="${INK}" stroke-width="9"/><rect x="1064" y="660" width="52" height="150" rx="18" fill="#e0b030" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="1210" y="650" width="310" height="180" fill="#f2d040" stroke="${INK}" stroke-width="7"/>` + T(1365, 718, 40, 'DEFROST', '#1a1a1a', 900) + T(1365, 772, 34, 'TIMER: AUTO', '#1a1a1a', 900) + T(1365, 815, 30, '03:00 DAILY', '#c33a2f', 900);
  s += `<path d="M1280 230 V0 M1180 230 V0 M1380 230 V0" stroke="${INK}" stroke-width="16"/>`;
  return s; };

// ----- inside freezer seven, from above -----
function mTop(L, o = {}) { let s = `<rect width="1920" height="1080" fill="${mN(L) ? '#16223c' : '#4a5468'}"/><rect x="220" y="80" width="1480" height="940" rx="90" fill="#e4eaf0" stroke="${INK}" stroke-width="16"/><rect x="310" y="160" width="1300" height="780" rx="60" fill="#7a9ab8" stroke="${INK}" stroke-width="11"/>`;
  for (let i = 0; i < 60; i++) s += `<circle cx="${340 + rnd(i) * 1240}" cy="${190 + rnd(i + 70) * 720}" r="${4 + rnd(i + 9) * 16}" fill="#eaf6fd" opacity="${.35 + rnd(i + 3) * .4}"/>`;
  // legs, bent
  s += `<path d="M900 540 L1340 430 L1280 700 M900 610 L1420 560 L1450 800" stroke="${INK}" stroke-width="104" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M900 540 L1340 430 L1280 700 M900 610 L1420 560 L1450 800" stroke="#3a4a6a" stroke-width="86" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`;
  s += `<ellipse cx="1280" cy="732" rx="70" ry="50" fill="#4a3428" stroke="${INK}" stroke-width="9"/><ellipse cx="1452" cy="832" rx="70" ry="50" fill="#4a3428" stroke="${INK}" stroke-width="9"/>`;
  // jacket
  s += `<path d="M560 400 Q760 330 960 480 Q1060 580 920 680 Q740 690 590 580Z" fill="#2a5aa8" stroke="${INK}" stroke-width="12"/><path d="M700 380 Q660 500 700 610 M850 430 Q790 560 830 670" stroke="#e8f05a" stroke-width="34" fill="none"/>`;
  s += `<path d="M880 470 Q960 570 870 675" stroke="#1d1d21" stroke-width="30" fill="none"/>`;
  s += mFace(490, 410, 130, { cap: 1, rot: -32, shut: !o.eyes, red: o.eyes === 2 });
  // arm
  if (o.grip) { s += `<path d="M660 450 Q820 330 960 430 L1010 520" stroke="${INK}" stroke-width="76" fill="none" stroke-linecap="round"/><path d="M660 450 Q820 330 960 430 L1010 520" stroke="#2a5aa8" stroke-width="58" fill="none" stroke-linecap="round"/>`; }
  else s += `<path d="M660 450 Q640 640 780 720" stroke="${INK}" stroke-width="76" fill="none" stroke-linecap="round"/><path d="M660 450 Q640 640 780 720" stroke="#2a5aa8" stroke-width="58" fill="none" stroke-linecap="round"/>` + mGrey(800, 735, 1.05, 100);
  // ice + chain + keys
  const free = o.free; if (!free) s += `<path d="M900 720 Q960 650 1080 690 Q1220 660 1240 770 Q1210 880 1070 860 Q920 880 900 720Z" fill="#cfeaff" opacity=".85" stroke="#f4fbff" stroke-width="12"/>`;
  if (free) s += `<path d="M900 720 Q960 650 1080 690 Q1220 660 1240 770 Q1210 880 1070 860 Q920 880 900 720Z" fill="#4a7aa0" opacity=".7" stroke="#bfe4ff" stroke-width="8"/>`;
  const kx = free ? 1100 : 1060, ky = free ? 830 : 780;
  s += `<path d="M905 650 Q930 760 ${kx - 20} ${ky - 20}" stroke="${INK}" stroke-width="24" fill="none" stroke-dasharray="26 8"/><path d="M905 650 Q930 760 ${kx - 20} ${ky - 20}" stroke="#d8dce2" stroke-width="14" fill="none" stroke-dasharray="26 8"/>`;
  s += `<g transform="translate(${kx} ${ky})"><circle r="34" fill="none" stroke="#e0b030" stroke-width="13"/><path d="M20 24 l66 50 M48 46 l-14 20 M68 60 l-14 20" stroke="#e0b030" stroke-width="17" stroke-linecap="round"/><rect x="-96" y="6" width="84" height="56" rx="12" fill="#c8382f" stroke="${INK}" stroke-width="7" transform="rotate(16 -54 34)"/></g>`;
  if (o.chips) { for (let i = 0; i < 22; i++) s += `<path d="M${1150 + rnd(i) * 190} ${720 + rnd(i + 8) * 190} l${14 + rnd(i + 2) * 18} ${-8 + rnd(i + 4) * 20} l-22 12Z" fill="#f4fbff" stroke="${INK}" stroke-width="3"/>`; s += `<path d="M1190 730 l-40 40 l26 8 l-34 44" stroke="${INK}" stroke-width="7" fill="none"/>`; }
  if (o.bottle) { s += `<g transform="translate(1030 ${o.grip ? 500 : 780}) rotate(${o.grip ? -30 : 18})"><rect x="-110" y="-70" width="220" height="150" rx="46" fill="#c8382f" stroke="${INK}" stroke-width="11"/><rect x="106" y="-26" width="54" height="60" fill="#8a241e" stroke="${INK}" stroke-width="9"/><path d="M-70 -30 h140 M-70 10 h140 M-70 50 h140" stroke="#8a241e" stroke-width="10"/></g>`;
    if (o.grip) s += mGrey(1000, 520, 1.3, 130);
    else for (let k = 0; k < 9; k++) s += `<path d="M${910 + rnd(k) * 330} ${680 + rnd(k + 5) * 200} q10 20 0 30 q-10 -10 0 -30Z" fill="#8ac4ee" stroke="${INK}" stroke-width="3"/>`; }
  if (o.reach) s += `<path d="M1400 1100 L1150 880" stroke="${INK}" stroke-width="118" stroke-linecap="round"/><path d="M1400 1100 L1150 880" stroke="#3f5a3a" stroke-width="100" stroke-linecap="round"/><circle cx="1130" cy="858" r="58" fill="#fbfaf6" stroke="${INK}" stroke-width="10"/><path d="M1100 830 q-30 -20 -40 -50" stroke="${INK}" stroke-width="30" stroke-linecap="round"/><path d="M1100 830 q-30 -20 -40 -50" stroke="#fbfaf6" stroke-width="16" stroke-linecap="round"/>`;
  return s; }
ENV.mtop = L => mTop(L); ENV.mtopc = L => mTop(L, { chips: 1 }); ENV.mtopb = L => mTop(L, { bottle: 1 }); ENV.mtopg = L => mTop(L, { bottle: 1, grip: 1 });
ENV.mtopr = L => mTop(L, { free: 1, reach: 1 }); ENV.mtope = L => mTop(L, { eyes: 2, free: 1, reach: 1 });
ENV.mkeys = L => { let s = `<rect width="1920" height="1080" fill="#14223a"/><circle cx="960" cy="520" r="620" fill="url(#glow)" opacity=".8"/>`;
  s += `<path d="M300 1150 L780 720" stroke="${INK}" stroke-width="250" stroke-linecap="round"/><path d="M300 1150 L780 720" stroke="#3f5a3a" stroke-width="220" stroke-linecap="round"/><circle cx="850" cy="650" r="150" fill="#fbfaf6" stroke="${INK}" stroke-width="16"/>`;
  s += `<circle cx="960" cy="420" r="110" fill="none" stroke="${INK}" stroke-width="56"/><circle cx="960" cy="420" r="110" fill="none" stroke="#e0b030" stroke-width="34"/><path d="M1040 500 L1340 720 M1190 610 l-60 80 M1270 668 l-60 80" stroke="${INK}" stroke-width="86" stroke-linecap="round"/><path d="M1040 500 L1340 720 M1190 610 l-60 80 M1270 668 l-60 80" stroke="#e0b030" stroke-width="62" stroke-linecap="round"/>`;
  s += `<g transform="rotate(-14 1220 320)"><rect x="1080" y="220" width="330" height="200" rx="30" fill="#c8382f" stroke="${INK}" stroke-width="13"/>` + T(1245, 345, 70, 'TRUCK', '#fff', 900) + `</g>`;
  s += `<path d="M880 560 q90 -60 150 -10" stroke="${INK}" stroke-width="70" stroke-linecap="round" fill="none"/><path d="M880 560 q90 -60 150 -10" stroke="#fbfaf6" stroke-width="46" stroke-linecap="round" fill="none"/>`;
  return s; };

// ----- loading bay + truck cab -----
function mBay(L, open) { const n = mN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3e485c' : '#a8aca8'}"/>`;
  for (let i = 0; i < 8; i++) s += `<path d="M0 ${90 + i * 120} H1920" stroke="#000" stroke-width="3" opacity=".2"/>`;
  s += `<rect x="460" y="110" width="1000" height="860" fill="#5a6270" stroke="${INK}" stroke-width="12"/>`;
  if (open) { s += `<svg x="490" y="140" width="940" height="820" viewBox="0 0 940 820"><rect width="940" height="820" fill="${n ? '#0e1c3a' : '#b4d4ea'}"/><path d="M0 560 Q470 500 940 570 V820 H0Z" fill="${n ? '#5a749a' : '#f4fafd'}" stroke="${INK}" stroke-width="7"/>${mTruck(560, 640, 1.05, L)}</svg><rect x="490" y="140" width="940" height="80" fill="#8a929c" stroke="${INK}" stroke-width="7"/>`; }
  else { for (let i = 0; i < 9; i++) s += `<rect x="490" y="${140 + i * 91}" width="940" height="91" fill="#8a929c" stroke="${INK}" stroke-width="6"/>`; s += `<path d="M490 960 Q700 880 900 940 Q1150 870 1430 950 V968 H490Z" fill="#eaf6fd" stroke="${INK}" stroke-width="6"/><rect x="900" y="850" width="120" height="30" rx="12" fill="#2a2c32" stroke="${INK}" stroke-width="6"/>`; }
  s += `<rect y="970" width="1920" height="110" fill="#3a3e48" stroke="${INK}" stroke-width="8"/>`;
  for (let i = 0; i < 24; i++) s += `<path d="M${i * 80} 970 l40 40" stroke="#e0b030" stroke-width="18"/>`;
  s += `<rect x="90" y="560" width="260" height="410" fill="#8a6a48" stroke="${INK}" stroke-width="8"/><path d="M90 690 H350 M90 830 H350" stroke="${INK}" stroke-width="7"/><rect x="1580" y="680" width="260" height="290" fill="#8a6a48" stroke="${INK}" stroke-width="8"/>`;
  return s; }
ENV.mbay = L => mBay(L, 0); ENV.mbayo = L => mBay(L, 1);
function mCab(L, mirror) { let s = `<rect width="1920" height="1080" fill="#20242e"/><path d="M180 90 H1740 L1840 640 H80Z" fill="#0e1c3a" stroke="${INK}" stroke-width="16"/>`;
  s += `<path d="M120 640 Q700 500 960 440 Q1220 500 1800 640Z" fill="#6a84aa" stroke="${INK}" stroke-width="7"/><path d="M700 640 L930 446 H990 L1220 640Z" fill="#fff2b0" opacity=".3"/>` + pines(220, 700, 500, .55, 6, 13, 'snight') + pines(1240, 1700, 500, .55, 6, 29, 'snight');
  for (let i = 0; i < 90; i++) s += `<circle cx="${200 + rnd(i) * 1520}" cy="${110 + rnd(i + 30) * 500}" r="${3 + rnd(i + 4) * 5}" fill="#eef6fb" opacity=".8"/>`;
  s += `<path d="M0 660 Q960 590 1920 660 V1080 H0Z" fill="#2c303a" stroke="${INK}" stroke-width="12"/>`;
  s += `<circle cx="620" cy="1010" r="270" fill="none" stroke="${INK}" stroke-width="66"/><circle cx="620" cy="1010" r="270" fill="none" stroke="#4a4f5a" stroke-width="42"/><path d="M360 1010 H880 M620 1010 V1080" stroke="#4a4f5a" stroke-width="40"/>`;
  s += `<rect x="1130" y="670" width="460" height="220" rx="18" fill="#0e1a14" stroke="${INK}" stroke-width="10"/>` + T(1360, 736, 36, 'TRAILER UNIT', '#8fb4a0', 900) + T(1360, 832, 56, '−20 °C', '#4fe07a', 900);
  [1010, 1700].forEach(x => s += `<circle cx="${x}" cy="780" r="54" fill="#1d1f26" stroke="${INK}" stroke-width="8"/><path d="M${x} 780 l28 -30" stroke="#ffb040" stroke-width="9"/>`);
  if (mirror) { s += `<rect x="250" y="170" width="520" height="520" rx="90" fill="#1d1f26" stroke="${INK}" stroke-width="18"/><svg x="285" y="205" width="450" height="450" viewBox="0 0 450 450"><rect width="450" height="450" fill="#2c3a56"/><rect y="300" width="450" height="150" fill="#44506a"/>${mShelf(-20, 100, 170, 220, 'snight', 4)}${mShelf(300, 100, 170, 220, 'snight', 8)}<g transform="translate(225 390)">${_figureM({ k: 'inf', x: 0, y: 0, s: 1.15, p: 'shamble', f: 0, v: 0, e: 'x' }, 1, 1, 'snight')}</g><path d="M193 172 h64 q4 -30 -32 -30 q-36 0 -32 30Z" fill="#2a5aa8" stroke="${INK}" stroke-width="5"/><path d="M200 250 h50 l8 66 h-66Z" fill="#2a5aa8" stroke="${INK}" stroke-width="5"/><path d="M196 282 h58" stroke="#e8f05a" stroke-width="8"/><circle cx="208" cy="185" r="6" fill="#ff5a3a"/><circle cx="242" cy="185" r="6" fill="#ff5a3a"/></svg>` + T(510, 724, 28, 'MIRROR', '#8a929c', 800); }
  return s; }
ENV.mcab = L => mCab(L, 0); ENV.mcabm = L => mCab(L, 1);

// ----- cards -----
function mReceipt(c, p) { const n = c.lines.length; let s = `<rect width="1920" height="1080" fill="#1a2234"/><g><path d="M560 1100 V90 ${Array.from({ length: 20 }, (_, i) => `L${560 + i * 40 + 20} ${60 + (i % 2) * 0} L${600 + i * 40} 90`).join(' ')} V1100Z" fill="#fbf8f0" stroke="${INK}" stroke-width="8"/></g>`;
  s += T(960, 210, 58, c.title, '#222', 900, 'middle', 'font-family="DejaVu Sans Mono, monospace" letter-spacing="3"') + `<path d="M620 250 H1300" stroke="#222" stroke-width="5" stroke-dasharray="14 10"/>`;
  c.lines.forEach((l, i) => { const q = clamp((p * 1.5 * n - i) * 2, 0, 1), y = 340 + i * 92; if (c.hi === i) s += `<rect x="600" y="${y - 56}" width="${720 * clamp((p - .55) * 4, 0, 1)}" height="76" fill="#ffe34a"/>`;
    s += `<text x="620" y="${y}" font-size="46" font-weight="700" fill="#222" font-family="DejaVu Sans Mono, monospace" opacity="${q}">${l}</text>`; });
  if (c.note) { const q = clamp((p - .4) * 5, 0, 1); s += `<g transform="translate(1130 760) rotate(-14) scale(${2 - q})" opacity="${q}"><rect x="-230" y="-100" width="460" height="190" rx="26" fill="none" stroke="#c33a2f" stroke-width="18"/>` + T(0, 46, 130, c.note, '#c33a2f', 900) + `</g>`; }
  return s; }
function mLids(c, p) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>` + T(960, 130, 64, 'THE LIDS · DAY ' + c.day, '#f1ece2', 900, 'middle', 'letter-spacing="4"');
  const v = Math.round(c.from_ + (c.temp - c.from_) * ease(clamp((p - .15) * 2, 0, 1))), col = v >= -12 ? '#ff5a4a' : v >= -19 ? '#ffb040' : '#4fe07a';
  for (let i = 0; i < 12; i++) { const x = 250 + (i % 6) * 244, y = 230 + Math.floor(i / 6) * 270;
    s += `<rect x="${x}" y="${y}" width="200" height="220" rx="22" fill="${i === 6 ? '#2a3a56' : '#1d2a40'}" stroke="${i === 6 ? '#e8d9a0' : INK}" stroke-width="${i === 6 ? 10 : 7}"/>` + T(x + 100, y + 58, 40, '№ ' + (i + 1), '#9fb4d8', 900) + T(x + 100, y + 160, 74, v + '°', col, 900); }
  s += T(960, 815, 46, 'WAKE AT −10 °C', '#ff5a4a', 900);
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 905, 60, c.note, '#f1ece2', 900) + `</g>`;
  return s; }
function mBadge(c, p) { let s = `<rect width="1920" height="1080" fill="#c8382f"/><path d="M0 250 H1920 M0 850 H1920" stroke="#8a241e" stroke-width="30"/>`;
  s += `<g transform="translate(960 550) rotate(-3)"><rect x="-560" y="-250" width="1120" height="500" rx="50" fill="#f4efe6" stroke="${INK}" stroke-width="14"/><rect x="-560" y="-250" width="1120" height="120" rx="50" fill="#2a62b8" stroke="${INK}" stroke-width="10"/>` + T(0, -168, 62, 'SNOWLINE MARKET', '#fff', 900, 'middle', 'letter-spacing="4"') + T(0, 60, 210, 'DOT', '#222', 900, 'middle', 'letter-spacing="14"') + `<g opacity="${clamp((p - .35) * 4, 0, 1)}">` + T(0, 180, 60, 'NIGHT CASHIER · 31 YEARS', '#c33a2f', 900) + `</g></g>`;
  return s; }
function mCross(c, p, t) { let s = `<rect width="1920" height="1080" fill="#e9e2cc"/>` + T(960, 120, 60, 'CHEST FREEZER · DEFROST', '#222', 900, 'middle', 'letter-spacing="4"');
  const w = c.warm ? clamp(p * 1.8, 0, 1) : 1;
  s += `<path d="M420 240 V760 H1500 V240" fill="none" stroke="${INK}" stroke-width="60" stroke-linejoin="round"/><path d="M420 240 V760 H1500 V240" fill="none" stroke="#eef2f6" stroke-width="42" stroke-linejoin="round"/>`;
  s += `<path d="M480 700 H1440" stroke="#ff6a2a" stroke-width="${18 + Math.sin(t * 6) * 4}" stroke-dasharray="40 18"/>`;
  s += `<rect x="452" y="${708 - 50}" width="1016" height="34" fill="${w > .4 ? '#8ac4ee' : '#dff4ff'}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M560 600 Q640 480 840 500 Q1040 470 1180 540 Q1380 520 1360 640 H560Z" fill="#2a5aa8" stroke="${INK}" stroke-width="10"/>` + mFace(600, 540, 70, { cap: 1, rot: -60, shut: 1 });
  s += T(960, 410, 56, 'MAN: STILL FROZEN', '#2a6ab0', 900) + T(960, 850, 54, 'FLOOR HEATER: ON', '#d8501a', 900);
  if (c.warm) s += `<g opacity="${clamp((p - .3) * 3, 0, 1)}">` + T(1560, 670, 44, 'ICE', '#222', 900, 'start') + T(1560, 724, 44, 'LETS GO', '#222', 900, 'start') + `</g>`;
  if (c.note) s += `<g opacity="${clamp((p - .4) * 3, 0, 1)}">` + T(960, 925, c.note.length > 30 ? 46 : 60, c.note, '#c33a2f', 900) + `</g>`;
  return s; }
function mTrailer(c, p, t) { let s = `<rect width="1920" height="1080" fill="#14161c"/><rect x="360" y="180" width="1200" height="720" rx="50" fill="#0e1a14" stroke="#4a4f5a" stroke-width="30"/>`;
  s += T(960, 320, 72, 'TRAILER UNIT', '#8fb4a0', 900, 'middle', 'letter-spacing="6"'); const on = Math.floor(t * 2.5) % 3 !== 2;
  s += T(960, 510, 140, 'DEFROST', on ? '#ffb020' : '#5a3a10', 900) + T(960, 640, 64, 'CYCLE STARTED', '#ffb020', 900) + `<g opacity="${clamp((p - .3) * 4, 0, 1)}">` + T(960, 800, 100, Math.round(-20 + 8 * p) + ' °C', '#ff5a4a', 900) + `</g>`;
  return s; }
const _cardM = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'receipt') return mReceipt(c, p); if (c.t === 'lids') return mLids(c, p); if (c.t === 'badge') return mBadge(c, p); if (c.t === 'cross') return mCross(c, p, t); if (c.t === 'trailer') return mTrailer(c, p, t); return _cardM(c, p, t, dur); };
const _iconM = icon;
icon = function (k, x, y, s = 1) { const g = i => `<g transform="translate(${x},${y}) scale(${s})">${i}</g>`;
  if (k === 'mcandle') return g(`<rect x="-13" y="-20" width="26" height="60" rx="5" fill="#f4efe6" stroke="${INK}" stroke-width="5"/><path d="M0 -20 v-10" stroke="${INK}" stroke-width="4"/><path d="M0 -62 q18 22 0 34 q-18 -12 0 -34Z" fill="#ffa42a" stroke="${INK}" stroke-width="4"/>`);
  if (k === 'mshut') return g(`<path d="M-120 -30 H120 L140 10 H-140Z" fill="#cfeaff" stroke="${INK}" stroke-width="8"/><rect x="-140" y="10" width="280" height="130" rx="14" fill="#eef2f6" stroke="${INK}" stroke-width="9"/><rect x="-108" y="44" width="216" height="52" fill="#e8d9a0" stroke="${INK}" stroke-width="4"/>` + T(0, 80, 28, "DON'T OPEN IT", '#1a1a1a', 900) + `<path d="M-60 -110 Q0 -150 60 -110 M-34 -96 v-20 q34 -40 68 0 v20" stroke="${INK}" stroke-width="10" fill="none"/><rect x="-46" y="-98" width="92" height="66" rx="10" fill="#e0b030" stroke="${INK}" stroke-width="7"/>`);
  return _iconM(k, x, y, s); };

// =====================================================================
// ===== S2E14: THE MOUNTAIN OBSERVATORY (Karst Observatory) ===========
// =====================================================================
let __QK = null;

// ----- people: EDDA (astronomer), PER (her husband, frozen) -----
const _torsoQ = torso, _hatQ = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  const body = (c, w = 33, dw = 31, drop = 20) => P(`M${n[0] - w} ${n[1] + 4} L${n[0] + w} ${n[1] + 4} L${h[0] + dw} ${h[1] + drop} L${h[0] - dw} ${h[1] + drop}Z`, c, 5);
  if (kind === 'edda') return body('#d99a22', 34, 38, 34) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 30}" stroke="#8a5e10" stroke-width="5"/><path d="M${n[0] - 32} ${n[1] + 6} Q${n[0]} ${n[1] + 30} ${n[0] + 32} ${n[1] + 6}" stroke="#efe6d4" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M${h[0] - 26} ${h[1] + 2} h18 M${h[0] + 8} ${h[1] + 2} h18" stroke="#8a5e10" stroke-width="5"/>`;
  if (__QK === 'per') return body('#6a2f2a', 36, 34, 26) + `<path d="M${n[0]} ${n[1] + 6} L${h[0]} ${h[1] + 22}" stroke="#3a1a18" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 30} h20 M${n[0] + 10} ${n[1] + 30} h20" stroke="#eaf4fa" stroke-width="8" stroke-linecap="round"/><path d="M${h[0] - 32} ${h[1] + 20} h64" stroke="#eaf4fa" stroke-width="9" stroke-linecap="round"/>`;
  return _torsoQ(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'edda') return `<path d="M-54 -8 Q-60 -76 0 -76 Q60 -76 54 -8 Q42 -46 0 -48 Q-42 -46 -54 -8Z" fill="#e4e6ea" stroke="${INK}" stroke-width="5"/><path d="M46 -30 q34 26 18 62 q-6 16 4 34" stroke="${INK}" stroke-width="24" fill="none" stroke-linecap="round"/><path d="M46 -30 q34 26 18 62 q-6 16 4 34" stroke="#e4e6ea" stroke-width="15" fill="none" stroke-linecap="round"/>` + (e === 'back' ? '' : `<circle cx="-13" cy="-7" r="14" fill="#cfe6ff" fill-opacity=".15" stroke="#3a3a44" stroke-width="4"/><circle cx="17" cy="-7" r="14" fill="#cfe6ff" fill-opacity=".15" stroke="#3a3a44" stroke-width="4"/><path d="M1 -7h4" stroke="#3a3a44" stroke-width="4"/>`);
  if (__QK === 'per') return `<path d="M-52 -22 Q-56 -86 0 -88 Q56 -86 52 -22Z" fill="#e8721e" stroke="${INK}" stroke-width="6"/><rect x="-56" y="-38" width="112" height="18" rx="8" fill="#c25a10" stroke="${INK}" stroke-width="5"/>` + (e === 'back' ? '' : `<path d="M-40 14 Q-44 58 0 64 Q44 58 40 14 Q20 34 0 26 Q-20 34 -40 14Z" fill="#eef2f4" stroke="${INK}" stroke-width="5"/><path d="M-18 40 v16 M2 46 v18 M20 40 v14" stroke="#bfe0f4" stroke-width="6" stroke-linecap="round"/>`);
  return _hatQ(kind, v, e); };

const qN = L => L === 'snight' || L === 'sred';
// Per figure with frost; red = awake eyes
function qPer(a, t, lt) { __QK = 'per'; let g = _figureM(Object.assign({}, a, { k: 'inf', v: 0, e: 'x' }), t, lt, 'snight'); __QK = null;
  const ps = poseOf(a.p, lt + (a.x % 7) * .37, 'inf'), x = a.x + (a.mv || 0) * lt, fl = a.f ? -1 : 1, hx = x + ps.head[0] * a.s * fl, hy = a.y + ps.head[1] * a.s;
  if (a.red) g += [-15, 15].map(k => `<circle cx="${hx + k * a.s}" cy="${hy - 7 * a.s}" r="${16 * a.s}" fill="#ff2a1a" opacity=".4"/><circle cx="${hx + k * a.s}" cy="${hy - 7 * a.s}" r="${5 * a.s}" fill="#ff6a4a"/>`).join('');
  if (a.drip) for (let k = 0; k < 6; k++) { const q = (t * .9 + k / 6) % 1, dx = (k - 2.5) * 22 * a.s, y0 = a.y - (150 + (k % 3) * 40) * a.s, y = y0 + q * q * 190 * a.s;
    g += `<path d="M${x + dx} ${y - 12} q9 16 0 23 q-9 -7 0 -23Z" fill="#9fd3ff" stroke="${INK}" stroke-width="3"/>`; }
  return g; }

// ----- telescope (great refractor) -----
function qScope(px, py, ang, L, o = {}) { const n = qN(L); const r = ang * Math.PI / 180, ux = Math.cos(r), uy = Math.sin(r);
  let s = `<path d="M${px - 90} 930 L${px - 52} ${py} H${px + 52} L${px + 90} 930Z" fill="${n ? '#4a546a' : '#8a93a4'}" stroke="${INK}" stroke-width="9"/><rect x="${px - 130}" y="916" width="260" height="34" rx="8" fill="${n ? '#333c50' : '#6a7282'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<g transform="translate(${px} ${py}) rotate(${ang})">`;
  s += `<rect x="-250" y="-46" width="260" height="92" rx="10" fill="${n ? '#b8c0d0' : '#e8ebf0'}" stroke="${INK}" stroke-width="8"/><rect x="-10" y="-62" width="340" height="124" rx="10" fill="${n ? '#c8d0de' : '#f4f6f8'}" stroke="${INK}" stroke-width="8"/>`;
  s += [-200, -20, 110, 250].map(x => `<rect x="${x}" y="${x < -10 ? -54 : -68}" width="30" height="${x < -10 ? 108 : 136}" rx="6" fill="#5a6272" stroke="${INK}" stroke-width="6"/>`).join('');
  s += `<rect x="318" y="-82" width="52" height="164" rx="14" fill="#3a4050" stroke="${INK}" stroke-width="8"/><ellipse cx="368" cy="0" rx="26" ry="68" fill="#16304e" stroke="${INK}" stroke-width="7"/><path d="M360 -44 q-12 40 4 82" stroke="#8ac4ee" stroke-width="7" fill="none" opacity=".8" stroke-linecap="round"/>`;
  s += `<rect x="-292" y="-24" width="46" height="48" rx="6" fill="#2a2e38" stroke="${INK}" stroke-width="7"/><rect x="40" y="-104" width="190" height="34" rx="10" fill="#8a92a4" stroke="${INK}" stroke-width="6"/></g>`;
  s += `<circle cx="${px}" cy="${py}" r="56" fill="#5a6272" stroke="${INK}" stroke-width="9"/><circle cx="${px}" cy="${py}" r="18" fill="#2a2e38" stroke="${INK}" stroke-width="5"/>`;
  return s; }
function qStars(x, y, w, h, n, seed) { let s = ''; for (let i = 0; i < n; i++) s += `<circle cx="${x + rnd(seed + i) * w}" cy="${y + rnd(seed + i + 50) * h}" r="${1.5 + rnd(seed + i + 9) * 3}" fill="#f4f8ff" opacity="${.45 + rnd(seed + i + 3) * .55}"/>`; return s; }

// ----- dome interior. o: down, open (gallery door), shut (slit) -----
function qDome(L, o = {}) { const n = qN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#3a455c' : '#8d99ac'}"/>`;
  s += `<path d="M-60 760 Q-20 -80 960 -100 Q1940 -80 1980 760Z" fill="${n ? '#465270' : '#9aa6ba'}" stroke="${INK}" stroke-width="12"/>`;
  [-760, -480, -220, 220, 480, 760].forEach(d => s += `<path d="M960 -100 Q${960 + d * 1.15} 120 ${960 + d} 760" stroke="${n ? '#2c364c' : '#6e7a90'}" stroke-width="12" fill="none"/>`);
  [200, 430].forEach(y => s += `<path d="M60 ${y + 120} Q960 ${y - 110} 1860 ${y + 120}" stroke="${n ? '#2c364c' : '#6e7a90'}" stroke-width="8" fill="none"/>`);
  const id = 'qsl' + (_sb++);
  s += `<clipPath id="${id}"><path d="M1180 -20 Q1500 60 1600 300 L1640 760 L1330 760 L1300 300 Q1250 100 1080 -20Z"/></clipPath><g clip-path="url(#${id})"><rect x="1000" y="-40" width="700" height="820" fill="${n ? '#0a1430' : (L === 'sdusk' ? '#8a6a86' : '#a8c4dc')}"/>` + (n ? qStars(1060, 0, 600, 520, 80, 7) : '') +
    `<path d="M1000 700 L1180 520 L1300 640 L1470 440 L1700 690 V790 H1000Z" fill="${n ? '#2a3a62' : '#c8d8e8'}" stroke="${INK}" stroke-width="6"/><path d="M1470 440 L1530 508 L1480 496 L1440 520 L1420 494Z" fill="#eef4fa"/></g>`;
  s += `<path d="M1180 -20 Q1500 60 1600 300 L1640 760 L1330 760 L1300 300 Q1250 100 1080 -20Z" fill="none" stroke="${INK}" stroke-width="16" stroke-linejoin="round"/>`;
  s += `<rect x="-20" y="740" width="1960" height="80" fill="${n ? '#2c364c' : '#6e7a90'}" stroke="${INK}" stroke-width="8"/>`; for (let i = 0; i < 26; i++) s += `<circle cx="${40 + i * 76}" cy="780" r="9" fill="${n ? '#5a667e' : '#aab4c4'}"/>`;
  s += `<rect x="-20" y="818" width="1960" height="280" fill="${n ? '#3a4054' : '#7a8290'}" stroke="${INK}" stroke-width="8"/>`; [880, 960, 1040].forEach(y => s += `<path d="M0 ${y} H1920" stroke="#000" stroke-width="4" opacity=".18"/>`);
  // gallery door, left
  if (o.open) { s += `<rect x="190" y="360" width="290" height="460" fill="${n ? '#0a1430' : '#cfe0ec'}" stroke="${INK}" stroke-width="12"/>` + qStars(200, 370, 270, 220, 26, 31) + `<path d="M190 760 Q330 720 480 760 V820 H190Z" fill="#dfeaf4" stroke="${INK}" stroke-width="6"/><path d="M190 360 L80 400 V850 L190 820Z" fill="${n ? '#6a3a34' : '#a85a48'}" stroke="${INK}" stroke-width="10"/><path d="M200 818 L420 1000 H640 L480 818Z" fill="#dfeaf4" opacity=".35"/>`; }
  else s += `<rect x="190" y="360" width="290" height="460" fill="${n ? '#6a3a34' : '#a85a48'}" stroke="${INK}" stroke-width="12"/><circle cx="335" cy="470" r="56" fill="${n ? '#14254a' : '#b4d4ea'}" stroke="${INK}" stroke-width="9"/><rect x="420" y="600" width="44" height="18" rx="6" fill="#c4ccd4" stroke="${INK}" stroke-width="5"/>`;
  // wall thermometer
  s += `<rect x="640" y="470" width="190" height="96" rx="14" fill="#14201a" stroke="${INK}" stroke-width="7"/>` + T(735, 536, 50, o.temp || '−20°', o.temp ? '#ffb040' : '#4fe07a', 900);
  return s; }
const QSC = (L, o = {}) => qScope(1200, 600, o.down ? 188 : (o.ang != null ? o.ang : -28), L, o);
ENV.qdome = L => qDome(L) + QSC(L);
ENV.qdomew = L => qDome(L, { temp: '−8°' }) + QSC(L);
ENV.qdomed = L => qDome(L) + qScope(1150, 600, 190, L);
ENV.qdomeo = L => qDome(L, { open: 1, temp: '−8°' }) + qScope(1400, 620, -34, L);
ENV.qdomef = L => qDome(L) + qScope(1180, 600, 186, L);
ENV.qdomes = L => qDome(L, { temp: '−6°' }) + qScope(1010, 690, -30, L);

// ----- the front lens as a mirror -----
function qLens(L, o = {}) { let s = qDome('snight', { temp: '−8°' }) + `<rect width="1920" height="1080" fill="#05080f" opacity=".45"/>`;
  s += `<path d="M1500 620 L1920 760 V1080 H1700 L1380 760Z" fill="#b8c0d0" stroke="${INK}" stroke-width="14"/>`;
  const cx = 960, cy = 540, r = 470; const id = 'qln' + (_sb++);
  s += `<circle cx="${cx}" cy="${cy}" r="${r + 66}" fill="#c8d0de" stroke="${INK}" stroke-width="14"/><circle cx="${cx}" cy="${cy}" r="${r + 26}" fill="#3a4050" stroke="${INK}" stroke-width="10"/>`;
  for (let i = 0; i < 16; i++) { const an = i / 16 * 6.283; s += `<circle cx="${cx + Math.cos(an) * (r + 46)}" cy="${cy + Math.sin(an) * (r + 46)}" r="11" fill="#8a92a4" stroke="${INK}" stroke-width="5"/>`; }
  s += `<clipPath id="${id}"><circle cx="${cx}" cy="${cy}" r="${r}"/></clipPath><circle cx="${cx}" cy="${cy}" r="${r}" fill="#0c1c34" stroke="${INK}" stroke-width="12"/><g clip-path="url(#${id})">`;
  // reflected dome
  s += `<path d="M560 900 Q600 180 960 130 Q1320 180 1360 900" stroke="#2c4a74" stroke-width="12" fill="none"/><path d="M760 900 Q800 320 960 130 Q1120 320 1160 900" stroke="#2c4a74" stroke-width="10" fill="none"/>`;
  if (o.who === 'edda') { s += figure({ k: 'edda', x: 960, y: 1570, s: 4.2, p: 'still', f: 0, e: 'sad' }, 1, 1, 'snight') + [-58, 66].map(k => `<ellipse cx="${960 + k}" cy="${735}" rx="62" ry="30" fill="#8a96a0" opacity=".55"/>`).join(''); }
  else { __QK = 'per'; s += `<g opacity="${o.ghost || 1}">` + _figureM({ k: 'inf', x: o.you ? 1080 : 960, y: o.you ? 1430 : 1650, s: o.you ? 3.4 : 4.6, p: 'still', f: 0, v: 0, e: 'x' }, 1, 1, 'snight') + `</g>`; __QK = null;
    const hx = o.you ? 1080 : 960, sc = o.you ? 3.4 : 4.6, hy = (o.you ? 1430 : 1650) - 210 * sc;
    if (!o.shut) s += [-15, 15].map(k => `<circle cx="${hx + k * sc}" cy="${hy - 7 * sc}" r="${15 * sc}" fill="#ff2a1a" opacity=".35"/><circle cx="${hx + k * sc}" cy="${hy - 7 * sc}" r="${5 * sc}" fill="#ff7a5a"/>`).join(''); }
  if (o.you) s += figure({ k: 'you', x: 690, y: 1500, s: 3.6, p: 'still', f: 0, e: 'fear' }, 1, 1, 'snight');
  s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#2a5a8a" opacity=".2"/></g>`;
  s += `<path d="M${cx - r * .82} ${cy - r * .2} Q${cx - r * .62} ${cy - r * .72} ${cx - r * .12} ${cy - r * .84}" stroke="#eaf6ff" stroke-width="30" fill="none" opacity=".6" stroke-linecap="round"/><path d="M${cx + r * .72} ${cy + r * .46} q-40 70 -110 116" stroke="#eaf6ff" stroke-width="18" fill="none" opacity=".4" stroke-linecap="round"/>`;
  for (let i = 0; i < 46; i++) { const an = rnd(i + 3) * 6.283, d = r - rnd(i + 11) * 46; s += `<circle cx="${cx + Math.cos(an) * d}" cy="${cy + Math.sin(an) * d}" r="${5 + rnd(i) * 17}" fill="#eaf6fd" opacity="${.35 + rnd(i + 5) * .4}"/>`; }
  return s; }
ENV.qlens = L => qLens(L, {});
ENV.qlensm = L => qLens(L, { you: 1 });
ENV.qlenee = L => qLens(L, { who: 'edda' });

// ----- through the eyepiece -----
function qPole(x, y, h, num) { let s = `<rect x="${x - h * .03}" y="${y - h}" width="${h * .06}" height="${h}" fill="#e05a2a" stroke="${INK}" stroke-width="${Math.max(3, h * .012)}"/>`;
  if (num) s += `<rect x="${x - h * .2}" y="${y - h - h * .24}" width="${h * .4}" height="${h * .26}" rx="${h * .04}" fill="#f4efe6" stroke="${INK}" stroke-width="${Math.max(3, h * .015)}"/>` + T(x, y - h - h * .045, h * .2, String(num), '#1a1a1a', 900);
  return s; }
function qDead(x, y, sc, k, p = 'still') { return figure({ k: 'inf', x, y, s: sc, p, f: k % 3 === 0 ? 1 : 0, v: k % 6, e: 'fear' }, 0, 0, 'snight'); }
function qEye(L, o = {}) { const id = 'qey' + (_sb++); const dusk = L === 'sdusk';
  let s = `<rect width="1920" height="1080" fill="#030406"/><clipPath id="${id}"><circle cx="960" cy="540" r="505"/></clipPath><g clip-path="url(#${id})">`;
  s += `<rect x="400" y="0" width="1120" height="1080" fill="${dusk ? '#5a5a82' : '#14264a'}"/>` + (dusk ? '' : qStars(500, 60, 920, 260, 50, 19));
  s += `<path d="M420 520 L700 300 L860 420 L1080 260 L1300 440 L1520 330 V700 H420Z" fill="${dusk ? '#7a7aa0' : '#22345c'}" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M420 520 Q900 430 1520 560 V1100 H420Z" fill="${dusk ? '#c8c4dc' : '#7088b0'}" stroke="${INK}" stroke-width="7"/>`;
  s += `<path d="M1110 520 C900 620 1180 700 940 800 S 820 980 760 1100 H1080 C1100 960 1180 900 1140 820 S 1080 640 1150 525Z" fill="${dusk ? '#e4e0ee' : '#93a8cc'}" stroke="${INK}" stroke-width="4"/>`;
  if (o.man) { const [x, y, sc] = o.man; s += qPole(x - 140 * sc, y + 4, 230 * sc, o.pole);
    __QK = 'per'; s += _figureM({ k: 'inf', x, y, s: sc, p: o.walk ? 'walk' : 'still', f: 1, v: 0, e: 'x' }, .7, .7, 'snight'); __QK = null;
    const hy = y - 210 * sc; s += [-15, 15].map(k => `<circle cx="${x + k * sc}" cy="${hy - 7 * sc}" r="${11 * sc}" fill="#dff4ff" opacity=".5"/><circle cx="${x + k * sc}" cy="${hy - 7 * sc}" r="${4 * sc}" fill="#f4fbff"/>`).join(''); }
  else if (o.pole) s += qPole(900, 800, 270, o.pole) + [0, 1, 2, 3, 4].map(k => `<ellipse cx="${1010 + k * 16 + (k % 2) * 40}" cy="${800 - k * 46}" rx="${20 - k * 2}" ry="${9 - k}" fill="#3a4a6a"/>`).join('');
  if (o.bus) { s += `<g transform="translate(900 700) rotate(-7)"><rect x="-290" y="-170" width="580" height="190" rx="34" fill="#d8b52a" stroke="${INK}" stroke-width="10"/>` + [0, 1, 2, 3, 4].map(k => `<rect x="${-250 + k * 108}" y="-140" width="84" height="70" rx="8" fill="#14223a" stroke="${INK}" stroke-width="6"/>`).join('') + T(0, -28, 44, 'SKI BUS', '#1a1a1a', 900) + `<rect x="296" y="-160" width="60" height="170" fill="#10161e" stroke="${INK}" stroke-width="7"/><path d="M356 -160 l70 30 V40 l-70 -30Z" fill="#b8982a" stroke="${INK}" stroke-width="7"/><path d="M-300 -168 Q0 -240 300 -170" stroke="#f4f9fd" stroke-width="34" fill="none" stroke-linecap="round"/></g>` + qPole(520, 800, 230, 25);
    [[1330, 800, .7], [1420, 860, .8], [620, 900, .85], [760, 960, .95]].forEach(([x, y, sc], k) => s += qDead(x, y, sc, k + 1, 'still')); }
  if (o.many) for (let k = 0; k < 31; k++) { const r = Math.floor(k / 7), x = 560 + (k % 7) * 130 + r * 36 + rnd(k) * 40, y = 640 + r * 90 + rnd(k + 5) * 20, sc = .34 + r * .12; s += qDead(x, y, sc, k, o.climb ? 'shamble' : 'still'); }
  if (o.lit) s += `<circle cx="960" cy="540" r="505" fill="#fff6c8" opacity=".2"/>`;
  s += `</g><circle cx="960" cy="540" r="505" fill="none" stroke="#000" stroke-width="44" opacity=".65"/><circle cx="960" cy="540" r="524" fill="none" stroke="#4a5060" stroke-width="20"/>`;
  s += `<path d="M960 60 V150 M960 930 V1020 M480 540 H570 M1350 540 H1440" stroke="#ff6a4a" stroke-width="5" opacity=".8"/>`;
  return s; }
ENV.qeye21 = L => qEye(L, { man: [1000, 800, 1.05], pole: 21 });
ENV.qeyex = L => qEye(L, { pole: 21 });
ENV.qeye13 = L => qEye(L, { man: [1010, 870, 1.5], pole: 13, walk: 1 });
ENV.qeyeb = L => qEye(L, { bus: 1 });
ENV.qeyem = L => qEye(L, { many: 1 });
ENV.qeye6 = L => qEye(L, { man: [1010, 960, 2.3], pole: 6 });

// ----- exterior -----
function qExt(L, o = {}) { const n = qN(L); let s = sSky(L) + (n ? qStars(0, 0, 1920, 330, 110, 3) : '') + pines(0, 500, 1010, .5, 7, 41, L);
  s += `<path d="M180 1100 L520 690 L720 620 H1200 L1420 700 L1760 1100Z" fill="${n ? '#3a4e72' : '#e4edf4'}" stroke="${INK}" stroke-width="9"/><path d="M720 620 L660 760 L760 720 L700 900 M1200 620 L1280 800 L1210 770" stroke="${n ? '#2a3a5a' : '#c4d2de'}" stroke-width="10" fill="none"/>`;
  s += `<rect x="720" y="420" width="480" height="210" fill="${n ? '#55607a' : '#b8bcc8'}" stroke="${INK}" stroke-width="10"/><rect x="700" y="400" width="520" height="34" rx="8" fill="${n ? '#6a768e' : '#d4d8e0'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M740 402 Q750 170 960 165 Q1170 170 1180 402Z" fill="${n ? '#b4c2d6' : '#f4f6f8'}" stroke="${INK}" stroke-width="11"/><path d="M940 168 Q990 170 1010 190 L1030 402 H960 L950 190Z" fill="${n ? '#14203c' : '#3a4a62'}" stroke="${INK}" stroke-width="8"/>`;
  [800, 1110].forEach(x => s += `<rect x="${x - 26}" y="480" width="70" height="70" rx="8" fill="#ffd98a" stroke="${INK}" stroke-width="7"/>`);
  s += `<rect x="930" y="500" width="70" height="128" fill="#6a3a34" stroke="${INK}" stroke-width="7"/><rect x="1085" y="622" width="50" height="34" rx="8" fill="#ffe9a8" stroke="${INK}" stroke-width="5"/>`;
  if (!o.nopanel) for (let i = 0; i < 4; i++) s += `<path d="M${1230 + i * 100} 740 l30 -100 h80 l-30 100Z" fill="#1d3a6a" stroke="${INK}" stroke-width="7" transform="translate(0 ${i * 26})"/>`;
  s += `<path d="M960 660 C700 760 900 860 620 1100" stroke="${n ? '#5a749a' : '#c4d2de'}" stroke-width="44" fill="none" stroke-linecap="round"/>`; [[860, 750], [780, 850], [690, 960]].forEach(([x, y], k) => s += qPole(x - 50, y + 30, 90 + k * 20));
  return s; }
ENV.qext = L => qExt(L);

// ----- door, warm room -----
ENV.qdoor = L => { const n = qN(L) || L === 'sdusk'; let s = sSky(L) + `<rect x="300" y="160" width="1320" height="800" fill="${n ? '#55607a' : '#b8bcc8'}" stroke="${INK}" stroke-width="12"/>`;
  for (let y = 240; y < 940; y += 90) s += `<path d="M300 ${y} H1620" stroke="#000" stroke-width="4" opacity=".16"/>`;
  s += `<rect x="780" y="300" width="580" height="660" fill="#2a1a14" stroke="${INK}" stroke-width="14"/><rect x="1080" y="300" width="280" height="660" fill="#ffc870" opacity=".75"/><path d="M780 300 L1060 340 V920 L780 960Z" fill="#8a4a3c" stroke="${INK}" stroke-width="12"/><circle cx="1010" cy="660" r="20" fill="#c4ccd4" stroke="${INK}" stroke-width="7"/><path d="M1080 960 L860 1080 H1520 L1360 960Z" fill="#ffc870" opacity=".3"/>`;
  s += `<rect x="300" y="420" width="450" height="90" rx="12" fill="#f4efe6" stroke="${INK}" stroke-width="7"/>` + T(525, 480, 34, 'KARST OBS. 3,000 m', '#2a4a72', 900);
  return s + snowGround(960, L, 13); };
function qRoom(L, o = {}) { const n = qN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#4e4a5c' : '#b89c86'}"/>`;
  for (let x = 0; x < 1920; x += 150) s += `<path d="M${x} 0 V860" stroke="#000" stroke-width="4" opacity=".13"/>`;
  s += `<rect y="860" width="1920" height="220" fill="${n ? '#35313c' : '#7a5c46'}" stroke="${INK}" stroke-width="8"/>`;
  s += fwin(150, 180, 340, 300, n ? 'snight' : 'sday', { seed: 9 });
  s += `<rect x="640" y="150" width="520" height="360" rx="12" fill="#1a2444" stroke="${INK}" stroke-width="10"/>` + qStars(660, 170, 480, 320, 60, 23) + `<path d="M700 420 L820 300 L900 350 L1000 250 L1100 330" stroke="#6a8ac0" stroke-width="4" fill="none"/>` + T(900, 490, 30, 'NORTHERN SKY', '#aac0e8', 800);
  s += `<rect x="1430" y="640" width="440" height="34" fill="#6a4a34" stroke="${INK}" stroke-width="7"/><path d="M1460 674 V900 M1840 674 V900" stroke="${INK}" stroke-width="18"/><rect x="1490" y="430" width="270" height="190" rx="14" fill="#2a2e38" stroke="${INK}" stroke-width="9"/><rect x="1510" y="448" width="230" height="152" fill="#12301f"/>` + [0, 1, 2, 3].map(k => `<path d="M1530 ${476 + k * 32} h${90 + rnd(k) * 90}" stroke="#4fe07a" stroke-width="8"/>`).join('') + `<path d="M1625 620 v20" stroke="${INK}" stroke-width="22"/>`;
  s += `<rect x="30" y="700" width="170" height="200" rx="16" fill="#5a5e68" stroke="${INK}" stroke-width="8"/>` + [0, 1, 2].map(k => `<path d="M55 ${740 + k * 52} h120" stroke="${o.cold ? '#2a2e38' : '#ff7a2a'}" stroke-width="16" stroke-linecap="round"/>`).join('');
  if (!o.cold) s += `<circle cx="115" cy="790" r="330" fill="url(#glow)" opacity=".6"/>`;
  else s += `<rect width="1920" height="1080" fill="#2a4a7a" opacity=".22"/>`;
  return s; }
ENV.qroom = L => qRoom(L); ENV.qroomc = L => qRoom(L, { cold: 1 });

// ----- latch, tank, stop bolt, mirror, radio -----
const qDoorBase = L => { let s = `<rect width="1920" height="1080" fill="#465270"/><rect x="180" y="-40" width="1240" height="1160" fill="#6a3a34" stroke="${INK}" stroke-width="16"/>`;
  s += `<circle cx="620" cy="330" r="200" fill="#14254a" stroke="${INK}" stroke-width="18"/>` + qStars(460, 180, 300, 260, 30, 77) + `<path d="M460 420 Q620 340 780 420" stroke="#eaf4fa" stroke-width="30" fill="none"/>`;
  s += `<rect x="1420" y="-40" width="130" height="1160" fill="#3a2420" stroke="${INK}" stroke-width="14"/><rect x="1430" y="520" width="110" height="150" rx="14" fill="#8a929c" stroke="${INK}" stroke-width="10"/><rect x="960" y="540" width="240" height="110" rx="16" fill="#8a929c" stroke="${INK}" stroke-width="10"/>`;
  [[1000, 570], [1000, 620], [1160, 570], [1160, 620]].forEach(([x, y]) => s += `<circle cx="${x}" cy="${y}" r="11" fill="#3a3f46"/>`);
  return s; };
const qBar = up => `<g transform="rotate(${up ? -58 : 0} 1030 595)"><rect x="1000" y="568" width="${520}" height="54" rx="24" fill="#d8dce2" stroke="${INK}" stroke-width="10"/><circle cx="1030" cy="595" r="20" fill="#5a6272" stroke="${INK}" stroke-width="7"/></g>`;
ENV.qlatch = L => qDoorBase(L) + qBar(0); ENV.qlatchu = L => qDoorBase(L) + qBar(1); ENV.qlatchx = L => qDoorBase(L);
ENV.qtank = L => { let s = qDome(L) + qScope(1560, 470, 186, L);
  s += `<rect x="740" y="430" width="440" height="500" rx="90" fill="#d8dce6" stroke="${INK}" stroke-width="14"/><rect x="880" y="340" width="160" height="110" rx="20" fill="#8a929c" stroke="${INK}" stroke-width="10"/><path d="M790 440 q-10 -110 90 -90 M1130 440 q10 -110 -90 -90" stroke="${INK}" stroke-width="20" fill="none"/>`;
  s += `<rect x="790" y="560" width="340" height="190" rx="12" fill="#f2d040" stroke="${INK}" stroke-width="8"/>` + T(960, 640, 58, 'LIQUID N₂', '#1a1a1a', 900) + T(960, 710, 52, '−196 °C', '#c33a2f', 900);
  return s; };
ENV.qstop = L => { let s = qDome(L) + qScope(700, 520, -4, L);
  s += `<rect x="760" y="620" width="420" height="300" fill="#5a6272" stroke="${INK}" stroke-width="12"/><rect x="900" y="520" width="140" height="120" rx="12" fill="#c33a2f" stroke="${INK}" stroke-width="10"/>` + T(970, 600, 40, 'STOP', '#fff', 900) + `<circle cx="960" cy="710" r="58" fill="#c4ccd4" stroke="${INK}" stroke-width="10"/><path d="M930 710 h60 M960 680 v60" stroke="${INK}" stroke-width="12"/>`;
  return s; };
ENV.qmirror = L => { let s = qRoom(L) + `<rect width="1920" height="1080" fill="#101828" opacity=".35"/>`;
  s += figure({ k: 'edda', x: 640, y: 1500, s: 4.2, p: 'still', f: 0, e: 'sleep' }, 1, 1, 'sday');
  s += `<circle cx="1010" cy="540" r="170" fill="#cfe6f8" stroke="${INK}" stroke-width="16"/><circle cx="1010" cy="540" r="146" fill="#a8cce8" stroke="#8a929c" stroke-width="14"/><path d="M910 470 q40 -60 100 -66" stroke="#fff" stroke-width="18" fill="none" stroke-linecap="round"/><path d="M1120 660 L1330 900" stroke="${INK}" stroke-width="66" stroke-linecap="round"/><path d="M1120 660 L1330 900" stroke="#8a929c" stroke-width="44" stroke-linecap="round"/><circle cx="1320" cy="892" r="84" fill="#fbfaf6" stroke="${INK}" stroke-width="12"/>`;
  return s; };
ENV.qradio = L => { let s = qRoom(L);
  s += `<rect x="560" y="520" width="800" height="380" rx="30" fill="#3a4a3e" stroke="${INK}" stroke-width="14"/><rect x="630" y="590" width="330" height="120" rx="12" fill="#14301f" stroke="${INK}" stroke-width="8"/>` + T(795, 672, 56, '121.5', '#4fe07a', 900) + [0, 1, 2, 3, 4].map(k => `<path d="M1040 ${590 + k * 52} h250" stroke="#1d2620" stroke-width="20" stroke-linecap="round"/>`).join('') + `<circle cx="700" cy="810" r="46" fill="#c4ccd4" stroke="${INK}" stroke-width="9"/><circle cx="860" cy="810" r="46" fill="#c4ccd4" stroke="${INK}" stroke-width="9"/><path d="M1290 520 L1410 200" stroke="${INK}" stroke-width="16"/>`;
  return s; };

// ----- roof, gallery crowd, helicopter, binoculars, far view -----
function qHeliShape(x, y, sc) { return `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M-260 0 Q-250 -110 -80 -116 H90 Q200 -90 230 0 Q180 80 30 82 H-150 Q-250 70 -260 0Z" fill="#4a5a3a" stroke="${INK}" stroke-width="12"/><path d="M200 -30 L470 -60 L480 -120 L520 -124 L520 -20 L220 34Z" fill="#4a5a3a" stroke="${INK}" stroke-width="10"/><path d="M-220 -40 Q-170 -92 -80 -92 V-20 H-230Z" fill="#8ac4ee" stroke="${INK}" stroke-width="9"/><rect x="-40" y="-70" width="110" height="110" fill="#ffd98a" stroke="${INK}" stroke-width="9"/><path d="M-20 -116 v-40" stroke="${INK}" stroke-width="22"/><ellipse cx="-20" cy="-160" rx="420" ry="16" fill="#c4ccd4" opacity=".6"/><path d="M-190 130 H130 M-120 80 v50 M60 82 v48" stroke="${INK}" stroke-width="18" stroke-linecap="round"/></g>`; }
ENV.qroof = L => { let s = sSky('snight') + qStars(0, 0, 1920, 380, 130, 5) + `<path d="M180 1100 Q200 690 960 660 Q1720 690 1740 1100Z" fill="#b4c2d6" stroke="${INK}" stroke-width="14"/><path d="M960 662 Q760 800 720 1100 M960 662 Q1160 800 1200 1100 M960 662 V1100" stroke="#7a8aa8" stroke-width="10" fill="none"/>`;
  s += `<path d="M1010 680 L1090 1100 H960 L950 670Z" fill="#14203c" stroke="${INK}" stroke-width="10"/>` + [0, 1, 2, 3, 4].map(k => `<path d="M958 ${730 + k * 76} h${62 + k * 14}" stroke="#c4ccd4" stroke-width="14"/>`).join('');
  return s + qHeliShape(1240, 190, .9); };
ENV.qcrowd = L => { let s = `<rect width="1920" height="1080" fill="#22345a"/><circle cx="960" cy="560" r="330" fill="#b4c2d6" stroke="${INK}" stroke-width="14"/><path d="M930 232 Q990 232 1000 260 L1030 890 H950 L920 250Z" fill="#14203c" stroke="${INK}" stroke-width="9"/><circle cx="960" cy="560" r="420" fill="none" stroke="#55607a" stroke-width="120"/><circle cx="960" cy="560" r="486" fill="none" stroke="${INK}" stroke-width="14"/><circle cx="960" cy="560" r="354" fill="none" stroke="${INK}" stroke-width="10"/>`;
  for (let k = 0; k < 28; k++) { const an = k / 28 * 6.283 + .1, x = 960 + Math.cos(an) * 430, y = 610 + Math.sin(an) * 430; if (y < 1180) s += qDead(x, y, .55, k, 'lookup'); }
  s += `<rect x="560" y="520" width="60" height="100" fill="#6a3a34" stroke="${INK}" stroke-width="9"/>`;
  return s; };
ENV.qheli = L => { let s = `<rect width="1920" height="1080" fill="#22282e"/><rect x="960" y="140" width="820" height="640" rx="120" fill="#101c3a" stroke="${INK}" stroke-width="22"/>` + qStars(990, 170, 760, 340, 60, 61) + `<path d="M975 690 L1200 500 L1330 610 L1520 450 L1765 660 V740 Q1760 770 1700 770 H1040 Q975 770 975 720Z" fill="#3a4e72" stroke="${INK}" stroke-width="7"/><circle cx="1520" cy="440" r="14" fill="#ffe9a8"/><circle cx="1520" cy="440" r="42" fill="#ffd56a" opacity=".3"/>`;
  for (let i = 0; i < 9; i++) s += `<circle cx="${60 + i * 230}" cy="60" r="12" fill="#3a424a" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="120" y="760" width="640" height="340" rx="50" fill="#4a5a3a" stroke="${INK}" stroke-width="14"/><path d="M160 180 L330 760" stroke="#6a6044" stroke-width="44" opacity=".9"/>`;
  return s; };
ENV.qfar = L => { let s = sSky('snight') + qStars(0, 0, 1920, 420, 150, 9) + `<path d="M300 1100 L760 600 L880 560 H1060 L1200 620 L1640 1100Z" fill="#3a4e72" stroke="${INK}" stroke-width="9"/>`;
  s += `<rect x="850" y="490" width="220" height="80" fill="#55607a" stroke="${INK}" stroke-width="8"/><path d="M862 492 Q866 380 960 378 Q1054 380 1058 492Z" fill="#b4c2d6" stroke="${INK}" stroke-width="8"/><path d="M930 384 Q970 376 995 390 L1005 492 H935Z" fill="#14203c" stroke="${INK}" stroke-width="6"/><circle cx="966" cy="440" r="22" fill="#8ac4ee" stroke="${INK}" stroke-width="6"/><circle cx="966" cy="440" r="56" fill="#cfeaff" opacity=".3"/><circle cx="960" cy="440" r="10" fill="#fff"/>`;
  return s + pines(0, 560, 1100, .8, 8, 71, 'snight') + pines(1400, 1920, 1100, .8, 8, 83, 'snight'); };
ENV.qbino = L => { let s = qDome('snight', { open: 1, temp: '−12°' }) + qScope(1260, 600, 186, 'snight');
  s += figure({ k: 'edda', x: 990, y: 1010, s: 1.5, p: 'sit', f: 1, e: 'sleep' }, 1, 1, 'snight');
  __QK = 'per'; s += _figureM({ k: 'inf', x: 620, y: 1010, s: 1.65, p: 'reach', f: 0, v: 0, e: 'x' }, 1, 1, 'snight'); __QK = null;
  s += `<path d="M812 930 L812 1020" stroke="${INK}" stroke-width="16"/><rect x="772" y="836" width="80" height="100" rx="14" fill="#f2d040" stroke="${INK}" stroke-width="8"/><rect x="798" y="862" width="28" height="46" rx="8" fill="#3a3f46"/><path d="M630 792 Q720 850 806 872" stroke="${INK}" stroke-width="42" fill="none" stroke-linecap="round"/><path d="M630 792 Q720 850 806 872" stroke="#6a2f2a" stroke-width="28" fill="none" stroke-linecap="round"/><circle cx="808" cy="874" r="24" fill="#b9beb6" stroke="${INK}" stroke-width="7"/><path d="M806 866 l22 -2 M808 878 l22 2 M804 890 l18 6" stroke="${INK}" stroke-width="7" stroke-linecap="round"/>`;
  s += `<path fill-rule="evenodd" d="M-200 -200 H2120 V1280 H-200Z M960 160.5 A460 460 0 1 0 960 919.5 A460 460 0 1 0 960 160.5Z" fill="#030406"/>`;
  return s; };

// ----- animated props -----
function qActor(a, t, lt) { const x = (a.x || 0) + (a.mv || 0) * lt, y = a.y || 0;
  if (a.k === 'qsled') return `<g transform="translate(${x} ${y})"><path d="M-90 -6 H70 q30 0 34 -26 M-80 -6 v-18 M50 -6 v-18" stroke="${INK}" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="-86" y="-86" width="76" height="62" rx="8" fill="#8a6a48" stroke="${INK}" stroke-width="6"/><rect x="-6" y="-70" width="64" height="46" rx="8" fill="#4a7a5a" stroke="${INK}" stroke-width="6"/><path d="M72 -30 Q110 -90 150 -110" stroke="${INK}" stroke-width="6" fill="none"/></g>`;
  if (a.k === 'qmug') return `<g transform="translate(${x} ${y})"><rect x="-20" y="-18" width="40" height="46" rx="8" fill="#e8e0d0" stroke="${INK}" stroke-width="5"/><path d="M20 -8 q22 2 18 18 q-4 10 -18 8" stroke="${INK}" stroke-width="5" fill="none"/>` + [0, 1, 2].map(k => { const q = (t * .7 + k / 3) % 1; return `<circle cx="${Math.sin(t * 2 + k) * 8}" cy="${-30 - q * 60}" r="${6 + q * 12}" fill="#f4f8fb" opacity="${.45 * (1 - q)}"/>`; }).join('') + `</g>`;
  if (a.k === 'qlantern') return `<g transform="translate(${x} ${y})"><circle cy="-30" r="190" fill="url(#glow)" opacity=".85"/><rect x="-32" y="-62" width="64" height="74" rx="14" fill="#ffd98a" stroke="${INK}" stroke-width="7"/><rect x="-42" y="-80" width="84" height="22" rx="8" fill="#3a3f46" stroke="${INK}" stroke-width="6"/><rect x="-42" y="8" width="84" height="22" rx="8" fill="#3a3f46" stroke="${INK}" stroke-width="6"/></g>`;
  if (a.k === 'qfood') { let s = `<g transform="translate(${x} ${y})">`; for (let i = 0; i < 14; i++) { const px = (i % 7) * 52 - 180, py = Math.floor(i / 7) * 40 - 30; s += i % 3 === 0 ? `<rect x="${px}" y="${py - 34}" width="32" height="42" rx="6" fill="#c8382f" stroke="${INK}" stroke-width="4"/>` : `<rect x="${px}" y="${py - 18}" width="44" height="26" rx="4" fill="${['#e8b62a', '#3a7a58', '#2a62b8'][i % 3]}" stroke="${INK}" stroke-width="4"/>`; } return s + `</g>`; }
  if (a.k === 'qporch') { const c = lt - .5, on = c > 0 && c < a.flashes * .7 && (c % .7) < .38; return on ? `<circle cx="${x}" cy="${y}" r="26" fill="#fffbe0"/><circle cx="${x}" cy="${y}" r="90" fill="#ffe9a8" opacity=".45"/><circle cx="${x}" cy="${y}" r="200" fill="#ffd56a" opacity=".18"/>` : ''; }
  if (a.k === 'qpanels') { let s = ''; for (let i = 0; i < 3; i++) { const px = x + 640 + lt * (260 + i * 70) - i * 140, py = y - lt * (90 + i * 50) + i * 40; s += `<g transform="translate(${px} ${py}) rotate(${lt * (160 + i * 70) + i * 40})"><path d="M-60 40 l20 -80 h90 l-20 80Z" fill="#1d3a6a" stroke="${INK}" stroke-width="7"/><path d="M-30 -20 h80 M-40 10 h80 M0 -40 l-20 80" stroke="#6a9ad0" stroke-width="4"/></g>`; } return s; }
  if (a.k === 'qlatchup') return qBar(1);
  if (a.k === 'qgreyarm') return `<g transform="translate(${x} ${y})"><path d="M-6 -22 L40 -4" stroke="${INK}" stroke-width="30" stroke-linecap="round"/><path d="M-6 -22 L40 -4" stroke="#8f9a90" stroke-width="20" stroke-linecap="round"/><circle cx="44" cy="-2" r="17" fill="#8f9a90" stroke="${INK}" stroke-width="5"/><path d="M38 -8 l10 6 M36 2 l12 4" stroke="#4a5a4a" stroke-width="4"/></g>`;
  if (a.k === 'qchair') return `<g transform="translate(${x} ${y})"><path d="M-60 0 V-56 H40 M40 -150 V0" stroke="${INK}" stroke-width="20" fill="none" stroke-linecap="round"/><path d="M-60 0 V-56 H40 M40 -150 V0" stroke="#8a6a48" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
  if (a.k === 'qtankfall') { const q = clamp(lt * 2.2, 0, 1); return `<g transform="translate(${x} ${y}) rotate(${-92 * ease(q)})"><rect x="-56" y="-170" width="112" height="170" rx="28" fill="#d8dce6" stroke="${INK}" stroke-width="8"/><rect x="-26" y="-200" width="52" height="34" rx="8" fill="#8a929c" stroke="${INK}" stroke-width="6"/><rect x="-44" y="-118" width="88" height="44" fill="#f2d040" stroke="${INK}" stroke-width="4"/>` + T(0, -86, 28, 'N₂', '#1a1a1a', 900) + `</g>`; }
  if (a.k === 'qcloud') { const g = a.grow ? ease(clamp((lt - .25) * 1.4, 0, 1)) : 1; let s = ''; const n = a.thin ? 16 : 34; for (let i = 0; i < n; i++) { const px = x + (rnd(i) - .5) * 900 * g + Math.sin(t * 1.3 + i) * 18, py = y - rnd(i + 20) * (a.thin ? 50 : 130) * g; s += `<circle cx="${px}" cy="${py}" r="${(28 + rnd(i + 40) * 62) * g}" fill="#eef6fc" opacity="${a.thin ? .3 : .55}"/>`; } return s; }
  if (a.k === 'qlamp') { const on = a.on == null ? 1 : (lt > a.on ? 1 : 0); let s = `<g transform="translate(${x} ${y})">`; if (on) s += `<circle r="300" fill="#fff2b0" opacity="${.16 + .03 * Math.sin(t * 11)}"/><circle r="120" fill="#fff6c8" opacity=".35"/>`;
    s += `<rect x="-52" y="-46" width="104" height="92" rx="24" fill="#4a4d55" stroke="${INK}" stroke-width="9"/><circle cx="14" cy="0" r="30" fill="${on ? '#fffbe0' : '#8a929c'}" stroke="${INK}" stroke-width="7"/><path d="M-52 20 q-60 40 -20 140 q20 80 -40 120" stroke="${INK}" stroke-width="10" fill="none"/></g>`; return s; }
  if (a.k === 'qbeam') { let on = 1; if (a.flashes) { const c = lt - .5; on = c > 0 && c < a.flashes * .75 && (c % .75) < .45 ? 1 : 0; } if (!on) return ''; return `<path d="M${x + 30} ${y - 20} L1980 ${y - 190} L1980 ${y + 260} L${x + 34} ${y + 40}Z" fill="#fff2b0" opacity=".3"/><path d="M${x + 30} ${y - 6} L1980 ${y - 60} L1980 ${y + 120} L${x + 32} ${y + 24}Z" fill="#fffbe0" opacity=".42"/><circle cx="${x + 40}" cy="${y + 10}" r="34" fill="#fffbe0"/><circle cx="${x + 40}" cy="${y + 10}" r="120" fill="#ffe9a8" opacity=".4"/>`; }
  if (a.k === 'qglare') { return `<path d="M960 -60 L560 1120 H1360Z" fill="#fff2b0" opacity="${.16 + .03 * Math.sin(t * 9)}"/>`; }
  if (a.k === 'qfists') { let s = ''; [[500, 280], [760, 520], [420, 640], [900, 300], [640, 840]].forEach(([px, py], i) => { const q = (t * 3.2 + i * .37) % 1; if (q < .45) s += `<circle cx="${px}" cy="${py}" r="${60 + q * 120}" fill="none" stroke="#f4fbff" stroke-width="12" opacity="${1 - q * 2}"/>`; });
    const sh = Math.max(0, Math.sin(t * 20)) * 16; return s + qBar(0).replace('rotate(0 1030 595)', `rotate(${-sh} 1030 595)`) + mGrey(610, 300 + sh, 2.2, -8) + mGrey(380 - sh, 580, 1.9, -30) + mGrey(820, 760 + sh, 2, 14); }
  if (a.k === 'qline') { const sw = Math.sin(t * 2.6) * 90 * Math.max(0, 1 - lt * .25); return `<path d="M1220 210 Q${x + sw * .5} ${y - 200} ${x + sw} ${y}" stroke="${INK}" stroke-width="16" fill="none"/><path d="M1220 210 Q${x + sw * .5} ${y - 200} ${x + sw} ${y}" stroke="#e0b030" stroke-width="8" fill="none"/><ellipse cx="${x + sw}" cy="${y + 28}" rx="36" ry="30" fill="none" stroke="#e0b030" stroke-width="14"/>`; }
  if (a.k === 'qspanner') { const r = -30 + Math.sin(t * 5) * 14 * (lt < 1.6 ? 1 : 0); return `<g transform="translate(${x} ${y + 150}) rotate(${r})"><path d="M0 0 L250 70" stroke="${INK}" stroke-width="52" stroke-linecap="round"/><path d="M0 0 L250 70" stroke="#c4ccd4" stroke-width="32" stroke-linecap="round"/><circle r="52" fill="none" stroke="${INK}" stroke-width="44"/><circle r="52" fill="none" stroke="#c4ccd4" stroke-width="24"/><circle cx="250" cy="70" r="62" fill="#fbfaf6" stroke="${INK}" stroke-width="10"/></g>`; }
  if (a.k === 'qfog') { const q = .5 + .5 * Math.sin(lt * 3.1 - 1.2); return `<g opacity="${clamp(q, 0, 1)}">` + [[0, 0, 74], [-52, 14, 50], [56, 18, 52], [10, -34, 44], [-20, 40, 42]].map(([dx, dy, r]) => `<circle cx="${x + dx}" cy="${y + dy}" r="${r}" fill="#f4f9fd" opacity=".62"/>`).join('') + `</g>`; }
  return null; }
const _figureQ = figure;
figure = function (a, t, lt, light) {
  if (a.k === 'perz') return qPer(a, t, lt);
  if (a.k && a.k[0] === 'q') { const m = qActor(a, t, lt); if (m != null) return m; }
  return _figureQ(a, t, lt, light); };

// ----- cards: the path poles, Edda's line -----
function qPolesCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>` + T(960, 120, 64, 'THE PATH', '#f1ece2', 900, 'middle', 'letter-spacing="8"');
  const px = n => 1640 - (n / 25) * 1340, py = n => 330 + (n / 25) * 520;
  s += `<path d="M${px(25)} ${py(25)} L${px(0)} ${py(0)}" stroke="#7088b0" stroke-width="26" stroke-linecap="round"/>`;
  for (let n = 1; n <= 25; n += 4) s += `<path d="M${px(n)} ${py(n)} v-60" stroke="#e05a2a" stroke-width="12"/>` + T(px(n), py(n) + 62, 36, String(n), '#8fa4c8', 900);
  s += `<path d="M${px(0) - 70} ${py(0) - 40} Q${px(0) - 66} ${py(0) - 130} ${px(0) + 4} ${py(0) - 132} Q${px(0) + 74} ${py(0) - 130} ${px(0) + 78} ${py(0) - 40}Z" fill="#c8d0de" stroke="${INK}" stroke-width="7"/>` + T(px(0) + 4, py(0) - 160, 36, 'YOU', '#ffd56a', 900);
  const from = c.from_ != null ? c.from_ : c.at, v = from + (c.at - from) * ease(clamp((p - .2) * 1.7, 0, 1)), n = Math.round(v), x = px(v), y = py(v) - 70;
  s += `<circle cx="${x}" cy="${y}" r="40" fill="#e8721e" stroke="#fff" stroke-width="8"/><circle cx="${x}" cy="${y}" r="${60 + Math.sin(t * 5) * 8}" fill="none" stroke="#ff5a4a" stroke-width="7"/>`;
  s += T(560, 330, 110, 'POLE ' + n, '#f1ece2', 900) + T(560, 420, 54, (n * 100).toLocaleString('en-US') + ' metres', '#ff8a6a', 900);
  return s; }
function qEddaCard(c, p, t) { let s = `<rect width="1920" height="1080" fill="#0e1622"/>` + T(960, 130, 64, 'THE LINE FOR EDDA', '#f1ece2', 900, 'middle', 'letter-spacing="6"');
  s += `<rect x="260" y="470" width="700" height="130" fill="#2a6ab0"/><rect x="960" y="470" width="700" height="130" fill="#c33a2f"/><rect x="260" y="470" width="1400" height="130" rx="20" fill="none" stroke="#f1ece2" stroke-width="10"/>`;
  s += T(520, 700, 58, 'COLDER', '#7fb8f0', 900) + T(520, 770, 46, 'she never wakes', '#f1ece2', 800) + T(1400, 700, 58, 'WARMER', '#ff7a6a', 900) + T(1400, 770, 46, 'she turns', '#f1ece2', 800);
  const x = 960 + Math.sin(p * 9) * 230 * (1 - p * .6); s += `<path d="M${x} 455 l-44 -90 h88Z" fill="#ffd56a" stroke="${INK}" stroke-width="7"/><path d="M${x} 470 v130" stroke="#ffd56a" stroke-width="12"/>` + T(x, 330, 60, 'EDDA', '#ffd56a', 900);
  return s; }
const _cardQ = cardSVG;
cardSVG = function (c, p, t, dur) { if (c.t === 'poles') return qPolesCard(c, p, t); if (c.t === 'edda') return qEddaCard(c, p, t); return _cardQ(c, p, t, dur); };

// thumbnail-style establishing frame (Short / extra use)
ENV.qthumb = ENV.qdome;

const _iconQ = icon;
icon = function (k, x, y, s = 1) { if (k === 'qbatt') return `<g transform="translate(${x},${y}) scale(${s})"><rect x="-32" y="-52" width="64" height="104" rx="10" fill="#3a7a58" stroke="${INK}" stroke-width="7"/><rect x="-14" y="-66" width="28" height="16" fill="#c4ccd4" stroke="${INK}" stroke-width="6"/><path d="M8 -34 L-14 6 H2 L-8 36 L18 -6 H2Z" fill="#ffd21f" stroke="${INK}" stroke-width="4"/></g>`; return _iconQ(k, x, y, s); };

// ================= S2E15 — HOTEL =================
const hzN = L => L === 'snight' || L === 'sred';
const hDead = (x, y, sc, k, p = 'still', red = 0) => { let g = figure({ k: 'inf', x, y, s: sc, p, f: k % 3 === 0 ? 1 : 0, v: k % 6, e: 'fear' }, 0, 0, 'snight');
  g += `<g opacity=".14"><ellipse cx="${x}" cy="${y - 140 * sc}" rx="${62 * sc}" ry="${190 * sc}" fill="#dff1ff"/></g>`;
  if (red) g += [-15, 15].map(k2 => `<circle cx="${x + k2 * sc}" cy="${y - 200 * sc}" r="${12 * sc}" fill="#ff2a1a" opacity=".5"/>`).join('');
  return g; };
function hCorr(L, o = {}) { const n = hzN(L); let s = `<rect width="1920" height="1080" fill="${n ? '#39435a' : '#a9a6b4'}"/>`;
  for (let x = 0; x < 1920; x += 96) s += `<rect x="${x}" width="48" height="860" fill="#000" opacity=".07"/>`;
  s += `<rect width="1920" height="70" fill="${n ? '#2a3248' : '#8a8798'}" stroke="${INK}" stroke-width="8"/><rect y="700" width="1920" height="160" fill="${n ? '#2e3850' : '#8c7a6e'}"/><path d="M0 700 H1920" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect y="860" width="1920" height="220" fill="${n ? '#3a2a3a' : '#6a4850'}" stroke="${INK}" stroke-width="8"/><rect y="930" width="1920" height="150" fill="${n ? '#5a2a3e' : '#8a3a48'}" opacity=".85"/><path d="M0 930 H1920" stroke="#d8b868" stroke-width="5" opacity=".6"/>`;
  const start = o.start || 9;
  for (let i = 0; i < 9; i++) { const x = 40 + i * 225, num = start + i, op = num === 12 && o.open12;
    if (op) { s += `<rect x="${x}" y="400" width="170" height="460" fill="#ffd98a" stroke="${INK}" stroke-width="12"/><circle cx="${x + 85}" cy="650" r="440" fill="url(#glow)" opacity=".9"/><path d="M${x} 400 L${x - 90} 420 V880 L${x} 860Z" fill="#6a4a36" stroke="${INK}" stroke-width="10"/>`; }
    else { s += `<rect x="${x}" y="400" width="170" height="460" fill="#6a4a36" stroke="${INK}" stroke-width="12"/><rect x="${x + 22}" y="430" width="126" height="170" fill="#000" opacity=".16"/><rect x="${x + 22}" y="640" width="126" height="190" fill="#000" opacity=".16"/><circle cx="${x + 140}" cy="650" r="11" fill="#d8b868" stroke="${INK}" stroke-width="4"/><rect x="${x}" y="400" width="170" height="460" fill="#dff1ff" opacity="${n ? .16 : .1}"/>`; if (o.drip) s += `<path d="M${x + 30} 400 q4 30 0 52 M${x + 100} 400 q4 22 0 38" stroke="#9fd3ff" stroke-width="6" fill="none"/>`; }
    s += `<rect x="${x + 50}" y="352" width="70" height="38" rx="6" fill="#e8c868" stroke="${INK}" stroke-width="5"/>` + T(x + 85, 382, 30, num, '#3a2a14', 900);
    s += `<rect x="${x + 190}" y="420" width="26" height="30" rx="8" fill="${n ? '#bfa66a' : '#e8d8a0'}" stroke="${INK}" stroke-width="4" opacity=".7"/>`; }
  if (o.wake == null) { }
  for (let i = 0; i < 9; i++) { const x = 40 + i * 225, num = start + i; s += hDead(x + 85 + (rnd(i + 3) - .5) * 24, 1040, 1.45, i + 1, (i % 4 === 1 ? 'reach' : 'still'), o.wake && num === 12 ? 1 : 0); }
  if (o.glow) s += `<ellipse cx="${40 + 3 * 225 + 85}" cy="960" rx="520" ry="110" fill="#ffd56a" opacity=".38"/><circle cx="${40 + 3 * 225 + 85}" cy="620" r="520" fill="url(#glow)" opacity=".55"/>`;
  s += `<rect x="1750" y="120" width="130" height="80" rx="8" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(1815, 172, 44, o.temp || '−9°', o.open12 || o.glow ? '#ff7a5a' : '#6ae0a0', 900);
  s += `<rect x="${n ? 0 : 0}" y="0" width="1920" height="1080" fill="#cfe6ff" opacity="${n ? .07 : .05}"/>`;
  return s; }
ENV.hcorr = L => hCorr(L, {}); ENV.hcorro = L => hCorr(L, { open12: 1, glow: 1 }); ENV.hcorrw = L => hCorr(L, { open12: 1, glow: 1, wake: 1 }); ENV.hcorrf = L => hCorr(L, { temp: '−19°', drip: 0 });

function hDoorBase(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#39435a"/>`;
  for (let x = 0; x < 1920; x += 96) s += `<rect x="${x}" width="48" height="1080" fill="#000" opacity=".07"/>`;
  s += `<rect y="900" width="1920" height="180" fill="#3a2a3a" stroke="${INK}" stroke-width="8"/>`;
  const op = o.open;
  if (op) s += `<rect x="620" y="60" width="680" height="850" fill="#ffd98a" stroke="${INK}" stroke-width="14"/><circle cx="960" cy="560" r="760" fill="url(#glow)" opacity=".9"/><path d="M620 60 L430 110 V930 L620 910Z" fill="#6a4a36" stroke="${INK}" stroke-width="12"/><rect x="700" y="700" width="480" height="180" rx="20" fill="#e8dcc8" stroke="#262326" stroke-width="8"/><rect x="700" y="660" width="80" height="220" rx="14" fill="#7a3a3a" stroke="#262326" stroke-width="8"/><rect x="960" y="160" width="220" height="200" fill="#26405c" stroke="#262326" stroke-width="8"/><rect x="970" y="170" width="200" height="180" fill="#eaf4fa" opacity=".45"/><rect x="1180" y="620" width="70" height="260" fill="#d8dce2" stroke="#262326" stroke-width="6"/>`;
  else { s += `<rect x="620" y="60" width="680" height="850" fill="#6a4a36" stroke="${INK}" stroke-width="14"/><rect x="680" y="130" width="240" height="330" fill="#000" opacity=".16"/><rect x="1000" y="130" width="240" height="330" fill="#000" opacity=".16"/><rect x="680" y="520" width="560" height="330" fill="#000" opacity=".16"/><rect x="620" y="60" width="680" height="850" fill="#dff1ff" opacity=".18"/>`;
    s += `<circle cx="1230" cy="540" r="26" fill="#d8b868" stroke="${INK}" stroke-width="8"/><rect x="790" y="140" width="130" height="64" rx="8" fill="#e8c868" stroke="${INK}" stroke-width="6"/>` + T(855, 190, 52, '12', '#3a2a14', 900);
    if (o.warm) s += `<path d="M620 905 H1300 L1360 1080 H560Z" fill="#ffc870" opacity=".55"/>`;
    s += `<circle cx="1000" cy="300" r="20" fill="#1a1a1a" stroke="${INK}" stroke-width="6"/><circle cx="1000" cy="300" r="70" fill="#eaf6ff" opacity=".35"/><circle cx="780" cy="640" r="42" fill="#ffe9a8" opacity=".5"/>`;
    for (let k = 0; k < 7; k++) s += `<path d="M${640 + k * 90} 70 l9 ${20 + rnd(k) * 40} l9 -${20 + rnd(k) * 40}Z" fill="#dff1ff" stroke="${INK}" stroke-width="3"/>`; }
  if (o.hatch) { s += `<rect x="250" y="520" width="240" height="260" rx="14" fill="#8a929c" stroke="${INK}" stroke-width="12"/><rect x="274" y="544" width="192" height="212" rx="8" fill="#26303a" stroke="${INK}" stroke-width="7"/><rect x="274" y="544" width="192" height="212" rx="8" fill="#dff1ff" opacity=".18"/><circle cx="370" cy="650" r="50" fill="url(#glow)" opacity=".6"/>`;
    if (o.drawing) s += `<g transform="translate(330 610) rotate(-8)"><rect width="150" height="110" fill="#fbfaf6" stroke="${INK}" stroke-width="4"/><circle cx="110" cy="26" r="14" fill="#ff9a2a"/><path d="M30 90 v-34 M20 68 h20 M60 90 v-34 M50 68 h20" stroke="#1a1a1a" stroke-width="4"/><path d="M26 54 h8" stroke="#c33a2f" stroke-width="6"/></g>`; }
  return s; }
ENV.hdoor = L => hDoorBase(L, { warm: 1 }) + hDead(1240, 1090, 2.3, 4, 'reach') + `<path d="M690 520 L880 560" stroke="#b9beb6" stroke-width="30" stroke-linecap="round" opacity="0"/>`;
ENV.hhatch = L => hDoorBase(L, { warm: 1, hatch: 1, drawing: 1 }) + hDead(1290, 1090, 2.3, 4, 'reach');
ENV.hdooro = L => hDoorBase(L, { open: 1 });

function hRoom(L) { let s = `<rect width="1920" height="1080" fill="#b08a6e"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" width="60" height="860" fill="#000" opacity=".06"/>`;
  s += `<rect y="860" width="1920" height="220" fill="#7a5040" stroke="${INK}" stroke-width="8"/>`;
  s += fwin(150, 170, 340, 330, 'snight', { seed: 4 });
  s += `<rect x="1300" y="600" width="560" height="260" rx="20" fill="#e8dcc8" stroke="${INK}" stroke-width="10"/><rect x="1300" y="560" width="120" height="300" rx="20" fill="#7a3a3a" stroke="${INK}" stroke-width="10"/><rect x="1440" y="640" width="360" height="90" rx="30" fill="#f4efe6" stroke="${INK}" stroke-width="7"/>`;
  s += `<rect x="620" y="560" width="300" height="300" rx="10" fill="#d8dce2" stroke="${INK}" stroke-width="10"/>` + [0, 1, 2, 3, 4].map(k => `<rect x="${640 + k * 56}" y="580" width="34" height="260" rx="16" fill="#ff7a2a" stroke="${INK}" stroke-width="5"/>`).join('') + `<circle cx="770" cy="700" r="420" fill="url(#glow)" opacity=".7"/>`;
  [[980, 300, -4], [1100, 330, 5], [1240, 290, -2]].forEach(([x, y, r], k) => s += `<g transform="translate(${x} ${y}) rotate(${r})"><rect width="130" height="100" fill="#fbfaf6" stroke="${INK}" stroke-width="4"/><circle cx="${40 + k * 22}" cy="36" r="14" fill="${['#ff9a2a', '#3a9a5a', '#c33a2f'][k]}"/><path d="M20 84 h90" stroke="#1a1a1a" stroke-width="4"/></g>`);
  s += `<rect x="1000" y="800" width="190" height="60" rx="10" fill="#6a4a34" stroke="${INK}" stroke-width="8"/><circle cx="1050" cy="778" r="26" fill="#ff9a2a" stroke="${INK}" stroke-width="6"/><circle cx="1110" cy="784" r="22" fill="#ff9a2a" stroke="${INK}" stroke-width="6"/>`;
  return s + `<rect width="1920" height="1080" fill="#ff9a40" opacity=".1"/>`; }
ENV.hroom = L => hRoom(L);

function hLobby(L, o = {}) { const dark = o.dark; let s = `<rect width="1920" height="1080" fill="${dark ? '#2a2a3a' : '#a89480'}"/>`;
  s += `<rect y="0" width="1920" height="90" fill="${dark ? '#1c1c28' : '#6a5a4a'}" stroke="${INK}" stroke-width="8"/><rect y="860" width="1920" height="220" fill="${dark ? '#2e2630' : '#6a4a3e'}" stroke="${INK}" stroke-width="8"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" y="90" width="60" height="770" fill="#000" opacity=".06"/>`;
  s += `<rect x="1000" y="260" width="520" height="360" rx="10" fill="${dark ? '#161a24' : '#3a2a22'}" stroke="${INK}" stroke-width="10"/>`;
  for (let r = 0; r < 5; r++) for (let c = 0; c < 6; c++) s += `<rect x="${1030 + c * 80}" y="${290 + r * 62}" width="46" height="22" rx="4" fill="${dark ? '#8a7a40' : '#d8b868'}" stroke="${INK}" stroke-width="3"/>`;
  s += T(1260, 244, 36, 'HOTEL EDELWEISS', '#e8c868', 900);
  s += `<rect x="740" y="620" width="1000" height="240" rx="14" fill="${dark ? '#3a2a22' : '#7a5a44'}" stroke="${INK}" stroke-width="10"/><rect x="740" y="590" width="1000" height="48" rx="10" fill="${dark ? '#4a3a30' : '#9a7a5a'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="130" y="250" width="420" height="610" rx="14" fill="${dark ? '#1a2030' : '#cfe6f2'}" stroke="${INK}" stroke-width="12"/><path d="M340 250 V860 M130 555 H550" stroke="${INK}" stroke-width="10"/><rect x="140" y="260" width="400" height="590" fill="#eaf4fa" opacity=".4"/>`;
  if (!dark) s += `<path d="M960 90 L900 160 H1020Z" fill="#e8c868"/>`; else s += `<rect width="1920" height="1080" fill="#ff2a1a" opacity=".05"/><circle cx="1850" cy="140" r="14" fill="#ff3a2a"/>`;
  return s; }
ENV.hlobby = L => hLobby(L, { dark: hzN(L) }); ENV.hlobbyd = L => hLobby('snight', { dark: 1 });

function hStair(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#2f3550"/>`;
  for (let x = 0; x < 1920; x += 100) s += `<rect x="${x}" width="50" height="1080" fill="#000" opacity=".07"/>`;
  s += `<path d="M300 1000 L1700 220 V1080 H300Z" fill="#4a3a48" stroke="${INK}" stroke-width="10"/>`;
  for (let k = 0; k < 14; k++) { const x = 300 + k * 100, y = 1000 - k * 56; s += `<path d="M${x} ${y} H${x + 100} V${y - 56}" stroke="${INK}" stroke-width="7" fill="none"/><rect x="${x}" y="${y - 12}" width="100" height="12" fill="#6a5a68" opacity=".8"/>`; }
  s += `<path d="M300 700 L1700 -80" stroke="#8a6a4a" stroke-width="30" stroke-linecap="round"/><path d="M300 700 L1700 -80" stroke="${INK}" stroke-width="8" fill="none"/>`;
  s += `<rect x="1640" y="120" width="220" height="560" fill="#1a1a24" stroke="${INK}" stroke-width="12"/><rect y="1000" width="1920" height="80" fill="#2e2630"/>`;
  if (o.frozen) { [[620, 850, 1], [780, 760, 2], [900, 700, 3], [1060, 620, 4], [1220, 530, 5], [1380, 450, 6]].forEach(([x, y, k]) => s += hDead(x, y + 60, 1.05 - k * .03, k, 'shamble')); s += `<rect width="1920" height="1080" fill="#cfe6ff" opacity=".1"/>`; }
  return s; }
ENV.hstair = L => hStair(L, {}); ENV.hstairf = L => hStair(L, { frozen: 1 });

function hCell(L) { let s = `<rect width="1920" height="1080" fill="#3a3a48"/>`;
  s += `<rect y="860" width="1920" height="220" fill="#2a2830" stroke="${INK}" stroke-width="8"/>`;
  for (let r = 0; r < 3; r++) { s += `<rect x="60" y="${240 + r * 190}" width="800" height="20" fill="#8a6a48" stroke="${INK}" stroke-width="6"/>`;
    for (let c = 0; c < 14; c++) s += `<rect x="${80 + c * 56}" y="${180 + r * 190}" width="40" height="${56 + rnd(c + r * 20) * 20}" rx="5" fill="${['#c8382f', '#e8b62a', '#3a7a58', '#2a62b8'][(c + r) % 4]}" stroke="${INK}" stroke-width="4"/>`; }
  s += `<rect x="1380" y="260" width="130" height="600" rx="10" fill="#6a7280" stroke="${INK}" stroke-width="10"/>` + [0, 1, 2, 3, 4, 5].map(k => `<rect x="1396" y="${280 + k * 90}" width="98" height="66" rx="8" fill="#8a929c" stroke="${INK}" stroke-width="5"/>`).join('');
  s += `<rect x="1560" y="500" width="280" height="260" rx="16" fill="#5a6272" stroke="${INK}" stroke-width="9"/><rect x="1590" y="530" width="220" height="130" rx="8" fill="#1a2a20" stroke="${INK}" stroke-width="5"/>` + T(1700, 610, 44, 'RADIO', '#4fe07a', 900);
  s += `<path d="M1000 1000 q150 -70 300 0 q-150 40 -300 0Z" fill="#4a6a58" stroke="${INK}" stroke-width="8"/><circle cx="940" cy="940" r="400" fill="url(#glow)" opacity=".45"/>`;
  return s + `<rect width="1920" height="1080" fill="#0a1020" opacity=".25"/>`; }
ENV.hcell = L => hCell(L);

function hBoil(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#2c3040"/><rect y="880" width="1920" height="200" fill="#22242e" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="1040" y="140" width="540" height="740" rx="40" fill="#6a7280" stroke="${INK}" stroke-width="12"/><rect x="1110" y="220" width="400" height="260" rx="20" fill="#1a1a1a" stroke="${INK}" stroke-width="8"/><path d="M1310 460 A130 130 0 0 1 1180 330" stroke="#555" stroke-width="10" fill="none"/>`;
  s += `<path d="M1310 460 L${o.cold || o.dark ? 1190 : 1250} 340" stroke="#ff4a3a" stroke-width="10"/>` + T(1310, 530, 36, 'BOILER', '#c4ccd4', 900);
  s += `<path d="M0 340 H1040 M0 520 H900 M900 520 V880" stroke="${INK}" stroke-width="64" fill="none"/><path d="M0 340 H1040 M0 520 H900 M900 520 V880" stroke="#a8b0b8" stroke-width="44" fill="none"/><path d="M0 340 H1040 M0 520 H900 M900 520 V880" stroke="#dff1ff" stroke-width="44" fill="none" opacity=".3"/>`;
  s += `<g transform="translate(560 660)"><circle r="170" fill="none" stroke="${INK}" stroke-width="44"/><circle r="170" fill="none" stroke="${o.hot ? '#e8b030' : '#c33a2f'}" stroke-width="26"/>`;
  if (!o.broken) s += `<path d="M-170 0 H170 M0 -170 V170" stroke="${INK}" stroke-width="30"/><path d="M-170 0 H170 M0 -170 V170" stroke="${o.hot ? '#e8b030' : '#c33a2f'}" stroke-width="16"/>`;
  else s += `<path d="M-170 0 H-30 M0 -170 V-30 M30 30 L120 120" stroke="${INK}" stroke-width="30"/><path d="M-170 0 H-30 M0 -170 V-30" stroke="#c33a2f" stroke-width="16"/>`;
  s += `<rect x="-26" y="-26" width="52" height="52" rx="10" fill="#8a929c" stroke="${INK}" stroke-width="8"/>`;
  if (!o.hot) s += `<circle r="190" fill="#eaf6ff" opacity=".35"/>`; else s += `<g fill="#ffe3b0" stroke="#e8902a" stroke-width="4"><ellipse cx="0" cy="10" rx="46" ry="52"/><rect x="-46" y="-86" width="16" height="70" rx="8"/><rect x="-24" y="-102" width="16" height="84" rx="8"/><rect x="-2" y="-102" width="16" height="84" rx="8"/><rect x="20" y="-90" width="16" height="72" rx="8"/><rect x="46" y="-8" width="62" height="16" rx="8" transform="rotate(-30 46 0)"/></g>` + `<circle r="200" fill="url(#glow)" opacity=".6"/>`;
  s += `</g>`;
  if (o.hot) for (let k = 0; k < 4; k++) s += `<circle cx="${520 + k * 50}" cy="${420 - k * 40}" r="${24 + k * 8}" fill="#eef4f8" opacity=".18"/>`;
  return s; }
ENV.hboil = L => hBoil(L, { cold: 1 }); ENV.hboilb = L => hBoil(L, { broken: 1 }); ENV.hboilh = L => hBoil(L, { broken: 1, hot: 1 });

function hExt(L, o = {}) { const n = hzN(L); let s = sSky(L) + (n ? qStars(0, 0, 1920, 330, 110, 3) : '') + pines(0, 600, 1010, .5, 5, 41, L) + pines(1500, 1920, 1010, .5, 4, 61, L);
  s += snowGround(900, L, 5);
  s += `<rect x="360" y="260" width="1200" height="660" fill="${n ? '#4a4256' : '#d8c8b0'}" stroke="${INK}" stroke-width="12"/><path d="M320 270 L960 80 L1600 270Z" fill="${n ? '#e0ecf4' : '#f4f8fb'}" stroke="${INK}" stroke-width="12"/>`;
  for (let f = 0; f < 3; f++) for (let c = 0; c < 7; c++) { const x = 410 + c * 165, y = 320 + f * 190, lit = (o.lit3 && f === 0 && c === 5), warm = !n && false;
    s += `<rect x="${x}" y="${y}" width="100" height="130" fill="${lit ? '#ffcf70' : (n ? '#26405c' : '#bcd4e4')}" stroke="${INK}" stroke-width="7"/><path d="M${x + 50} ${y} V${y + 130} M${x} ${y + 65} H${x + 100}" stroke="${INK}" stroke-width="5"/>`;
    if (lit) s += `<circle cx="${x + 50}" cy="${y + 65}" r="260" fill="url(#glow)" opacity=".9"/>`; }
  s += `<rect x="860" y="740" width="200" height="180" fill="#2a1a14" stroke="${INK}" stroke-width="10"/><rect x="760" y="210" width="400" height="60" rx="8" fill="#6a4a36" stroke="${INK}" stroke-width="7"/>` + T(960, 254, 38, 'HOTEL EDELWEISS', '#e8c868', 900);
  if (L === 'sday' && !o.lit3) s += `<g transform="translate(1450 880)"><rect width="260" height="110" rx="10" fill="#f08a1a" stroke="${INK}" stroke-width="8"/><rect x="190" y="-40" width="70" height="60" fill="#8ac4ee" stroke="${INK}" stroke-width="6"/><path d="M-40 -10 L0 110 V0Z" fill="#c4ccd4" stroke="${INK}" stroke-width="6"/><circle cx="60" cy="116" r="30" fill="#2a2a30"/><circle cx="210" cy="116" r="30" fill="#2a2a30"/><circle cx="240" cy="-52" r="14" fill="#ffb43a"/></g>`;
  return s; }
ENV.hext = L => hExt(L, {}); ENV.hextl = L => hExt('snight', { lit3: 1 });

// ================= S2E16 — ICE HOTEL =================
const iN = L => L === 'snight' || L === 'sred';
// new people: ILSE (63, master ice carver, teal parka, grey braid, earflap hat), TOR (27, bartender, silver puffer, red beard)
const _torsoI = torso, _hatI = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'ilse') return P(`M${n[0] - 34} ${n[1] + 4} L${n[0] + 34} ${n[1] + 4} L${h[0] + 38} ${h[1] + 24} L${h[0] - 38} ${h[1] + 24}Z`, '#2f7a86', 5) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 22}" stroke="#1d4f58" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 4} Q${n[0]} ${n[1] - 14} ${n[0] + 30} ${n[1] + 4}" stroke="#e8902a" stroke-width="14" fill="none"/><rect x="${h[0] + 22}" y="${h[1] - 6}" width="12" height="46" rx="4" fill="#8a929c" stroke="${INK}" stroke-width="3"/>`;
  if (kind === 'tor') return P(`M${n[0] - 36} ${n[1] + 4} L${n[0] + 36} ${n[1] + 4} L${h[0] + 40} ${h[1] + 20} L${h[0] - 40} ${h[1] + 20}Z`, '#a6b0be', 5) + [0, 1, 2].map(k => `<path d="M${n[0] - 34 + k * 2} ${n[1] + 24 + k * 22} H${n[0] + 34 - k * 2}" stroke="#6a7686" stroke-width="5"/>`).join('') + `<path d="M${n[0]} ${n[1] + 6} L${h[0]} ${h[1] + 18}" stroke="#6a7686" stroke-width="5"/>`;
  return _torsoI(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'ilse') return `<path d="M-56 -14 Q-58 -78 0 -80 Q58 -78 56 -14 Q40 -46 0 -48 Q-40 -46 -56 -14Z" fill="#6a8a6a" stroke="${INK}" stroke-width="5"/><path d="M-56 -22 Q0 -42 56 -22 L56 -8 Q0 -26 -56 -8Z" fill="#e8dcc0" stroke="${INK}" stroke-width="4"/><path d="M-54 -16 Q-76 8 -62 40 Q-46 34 -46 -8Z M54 -16 Q76 8 62 40 Q46 34 46 -8Z" fill="#6a8a6a" stroke="${INK}" stroke-width="5"/><path d="M-50 34 q-8 20 4 40 q-10 10 -2 26" stroke="#b9b9bd" stroke-width="15" fill="none" stroke-linecap="round"/>`;
  if (kind === 'tor') return (e === 'back' ? '' : `<path d="M-46 12 Q-50 70 0 76 Q50 70 46 12 Q30 36 12 28 Q0 22 -12 28 Q-30 36 -46 12Z" fill="#b8502a" stroke="${INK}" stroke-width="5"/>`) + `<path d="M-54 -22 Q-52 -74 0 -74 Q52 -74 54 -22 Q10 -36 -54 -22Z" fill="#26262c" stroke="${INK}" stroke-width="5"/><rect x="-56" y="-30" width="112" height="14" rx="6" fill="#3a3a44" stroke="${INK}" stroke-width="4"/>`;
  return _hatI(kind, v, e); };

// ----- ice materials -----
function iceWall(x0, y0, w, h, seed, tone = 0) { const a = ['#86cdf0', '#6fb8e4', '#a6dcf6'][tone] || '#86cdf0'; let s = `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="${a}"/>`;
  for (let r = 0, y = y0; y < y0 + h; r++, y += 96) { const off = (r % 2) * 110; s += `<path d="M${x0} ${y} H${x0 + w}" stroke="#4f9ed0" stroke-width="4" opacity=".7"/>`;
    for (let x = x0 - off + 220; x < x0 + w; x += 220) if (x > x0) s += `<path d="M${x} ${y} v96" stroke="#4f9ed0" stroke-width="4" opacity=".7"/>`;
    for (let k = 0; k < 3; k++) { const bx = x0 + rnd(seed + r * 5 + k) * (w - 160), by = y + 10 + rnd(seed + r + k * 9) * 50; s += `<rect x="${bx}" y="${by}" width="${70 + rnd(seed + k) * 90}" height="${14 + rnd(seed + k * 3) * 20}" rx="6" fill="#dff4ff" opacity=".28"/>`; } }
  return s; }
function iceFloor(y0) { return `<rect y="${y0}" width="1920" height="${1080 - y0}" fill="#cfe8f6" stroke="${INK}" stroke-width="8"/><rect y="${y0 + 90}" width="1920" height="${1080 - y0 - 90}" fill="#b8d8ec" opacity=".8"/><path d="M0 ${y0 + 30} H1920" stroke="#fff" stroke-width="4" opacity=".5"/>`; }
function iceLamp(x, y, r = 300, c = '#9fe0ff') { return `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" opacity=".10"/><circle cx="${x}" cy="${y}" r="${r * .62}" fill="${c}" opacity=".10"/><circle cx="${x}" cy="${y}" r="${r * .3}" fill="#e8fbff" opacity=".16"/>`; }
function iceChand(x, y, sc = 1) { let s = `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M0 -200 V0" stroke="${INK}" stroke-width="8"/>`; for (let k = -3; k <= 3; k++) s += `<path d="M${k * 34} -10 L${k * 34 + 14} ${40 + (3 - Math.abs(k)) * 24} L${k * 34 - 14} ${40 + (3 - Math.abs(k)) * 24}Z" fill="#dff6ff" stroke="${INK}" stroke-width="5"/>`; s += `<circle cx="0" cy="10" r="26" fill="#fff" opacity=".9"/><circle cx="0" cy="10" r="120" fill="#bfeaff" opacity=".35"/></g>`; return s; }
// a sleeping guest in a bag on an ice bed. (x,y)= centre of the bed top. o: cloud, eye, drip, noskin
function iGuest(x, y, sc, seed, o = {}) { const coat = ['#3a4a7a', '#7a3a3a', '#3a7a5a', '#7a6a2a'][seed % 4]; const hd = o.eye ? '#b8c8b2' : '#aebcae';
  let s = `<g transform="translate(${x} ${y}) scale(${sc})">`;
  s += `<rect x="-262" y="-52" width="130" height="50" rx="20" fill="#eef6fc" stroke="${INK}" stroke-width="6"/>`;
  s += `<path d="M-150 -30 Q-146 -90 -70 -86 L190 -70 Q250 -54 250 -10 L250 10 L-150 10Z" fill="${coat}" stroke="${INK}" stroke-width="8"/><path d="M-60 -84 L200 -68" stroke="#e8f2f8" stroke-width="7"/>`;
  if (!o.noskin) { s += `<path d="M30 -78 L232 -66 Q262 -40 250 6 L30 6Z" fill="#9a8a78" stroke="${INK}" stroke-width="7"/>`; for (let k = 0; k < 9; k++) s += `<circle cx="${60 + rnd(seed + k) * 170}" cy="${-56 + rnd(seed + k + 9) * 56}" r="${6 + rnd(seed + k + 3) * 6}" fill="#7a6a58" opacity=".7"/>`; }
  s += `<circle cx="-198" cy="-70" r="64" fill="${hd}" stroke="${INK}" stroke-width="8"/><path d="M-262 -84 Q-250 -146 -190 -140 Q-134 -136 -132 -88 Q-172 -112 -262 -84Z" fill="#4a3a2e" stroke="${INK}" stroke-width="6"/>`;
  if (o.eye) s += `<ellipse cx="-222" cy="-70" rx="13" ry="14" fill="#f4efe6" stroke="${INK}" stroke-width="4"/><circle cx="-220" cy="-69" r="7" fill="#e0201a"/><path d="M-182 -70 q10 6 20 0" stroke="${INK}" stroke-width="5" fill="none"/><path d="M-236 -84 l24 -8" stroke="${INK}" stroke-width="5"/>`;
  else s += `<path d="M-236 -70 q12 8 24 0 M-190 -70 q12 8 24 0" stroke="${INK}" stroke-width="5" fill="none"/>`;
  s += `<path d="M-214 -40 q16 -8 32 0" stroke="${INK}" stroke-width="5" fill="none"/>`;
  s += `<path d="M-250 -100 q50 -30 110 -4 M-232 -50 q20 24 60 14" stroke="#f4fbff" stroke-width="12" fill="none" opacity=".7" stroke-linecap="round"/><ellipse cx="-198" cy="-70" rx="66" ry="66" fill="#eaf6ff" opacity="${o.eye ? .12 : .3}"/><rect x="-150" y="-30" width="400" height="40" fill="#eaf6ff" opacity=".28"/>`;
  if (o.drip) s += `<path d="M-236 -56 q-4 22 0 30 M-190 -56 q-4 18 0 26" stroke="#7fd0ff" stroke-width="6" fill="none"/>`;
  if (o.cloud) for (let k = 0; k < 5; k++) s += `<circle cx="${-176 + k * 34 + (o.t || 0) * 12 % 40}" cy="${-30 - k * 22}" r="${22 + k * 9}" fill="#f4fbff" opacity="${.62 - k * .09}"/>`;
  return s + '</g>'; }
// ice bed: (x,y) = bottom-left of the block; w = 560*sc
function iBed(x, y, sc, seed, o = {}) { const w = 560 * sc;
  let s = `<g transform="translate(${x} ${y}) scale(${sc})"><path d="M0 0 V-150 H560 V0Z" fill="#9adaf6" stroke="${INK}" stroke-width="9"/><path d="M0 -150 L40 -178 H520 L560 -150Z" fill="#c8eeff" stroke="${INK}" stroke-width="8"/><path d="M20 -20 H540 M20 -60 H540" stroke="#5ab0e0" stroke-width="5" opacity=".6"/>`;
  s += `<path d="M-10 -150 V-310 L20 -350 L50 -310 V-150Z" fill="#b8e8ff" stroke="${INK}" stroke-width="8"/><path d="M510 -150 V-250 L540 -285 L570 -250 V-150Z" fill="#b8e8ff" stroke="${INK}" stroke-width="8"/>`;
  s += `<ellipse cx="280" cy="-170" rx="300" ry="46" fill="#dff6ff" opacity=".45"/></g>`;
  if (!o.empty) s += iGuest(x + 290 * sc, y - 160 * sc, sc * .95, seed, o);
  else s += `<g transform="translate(${x + 290 * sc} ${y - 160 * sc}) scale(${sc * .95})"><path d="M-150 -26 Q-140 -50 -60 -50 L200 -40 Q250 -30 250 0 L250 10 L-150 10Z" fill="#4a5a7a" stroke="${INK}" stroke-width="7" opacity=".9"/></g>`;
  return s; }
const iPlate = (x, y, n) => `<rect x="${x - 40}" y="${y}" width="80" height="62" rx="10" fill="#e8f8ff" stroke="${INK}" stroke-width="6"/>` + T(x, y + 46, 46, n, '#1a4a78', 900);

// corridor: three bays with beds + guests
function iCorr(L, o = {}) { let s = iceWall(0, 0, 1920, 860, 3);
  s += `<path d="M0 0 H1920 V130 Q960 40 0 130Z" fill="#6fb8e4" stroke="${INK}" stroke-width="8"/><path d="M0 120 Q960 40 1920 120" stroke="#d8f6ff" stroke-width="9" opacity=".8"/>` + iceFloor(860);
  const bays = [[60, 6], [690, 7], [1320, 8]], n0 = o.start || 6;
  bays.forEach(([bx, k], i) => { s += `<path d="M${bx - 20} 860 V300 Q${bx + 270} 160 ${bx + 560} 300 V860Z" fill="#2a6a9a" stroke="${INK}" stroke-width="10"/><path d="M${bx - 20} 860 V300 Q${bx + 270} 160 ${bx + 560} 300 V860Z" fill="#9fe0ff" opacity=".18"/>` + iPlate(bx + 270, 250, n0 + i) + iceLamp(bx + 270, 420, 260);
    const emp = o.empty && o.empty.includes(n0 + i);
    s += iBed(bx + 30, 860, .85, 3 + i, { empty: emp, cloud: o.cloud === n0 + i, eye: o.eye === n0 + i, drip: o.drip, t: o.t }); });
  if (o.blizz) s += `<rect width="1920" height="1080" fill="#e8f4fc" opacity=".14"/>`;
  s += `<rect x="1760" y="90" width="120" height="72" rx="8" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(1820, 140, 38, o.temp || '−14°', '#6ae0a0', 900);
  return s; }
ENV.icor = L => iCorr(L, {}); ENV.icore = L => iCorr(L, { empty: [8] }); ENV.icorw = L => iCorr(L, { blizz: 1, temp: '−22°' }); ENV.icorb = L => iCorr(L, { empty: [8], cloud: 7 });
// a single room: bed 7 (left) + bed 8 (right)
function iRoom(L, o = {}) { let s = iceWall(0, 0, 1920, 880, 11, 1) + iceFloor(880);
  s += `<circle cx="1500" cy="330" r="190" fill="#0a1a3a" stroke="${INK}" stroke-width="12"/><path d="M1340 380 Q1500 250 1660 330 Q1560 280 1360 330Z" fill="#4fe08a" opacity=".7"/><path d="M1380 300 Q1500 220 1640 270" stroke="#9affc0" stroke-width="18" fill="none" opacity=".6"/>`;
  s += iceChand(760, 90, 1.2) + iceLamp(760, 300, 420) + iPlate(250, 120, 7);
  s += iBed(130, 900, 1.25, 5, { cloud: o.cloud, eye: o.eye, drip: o.drip, t: o.t, empty: o.bare });
  s += iBed(930, 900, 1.25, 9, { empty: 1 });
  if (o.wide) s += `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".1"/>`;
  return s; }
ENV.iroom = L => iRoom(L, {}); ENV.iroomc = L => iRoom(L, { cloud: 1, drip: 1 }); ENV.iroome = L => iRoom(L, { cloud: 1, drip: 1, eye: 1 }); ENV.iroomz = L => iRoom(L, { eye: 1, drip: 1 }); ENV.iroomx = L => iRoom(L, { bare: 1 });
// close view of a single bag-bed (for zip / probe shots)
function iBedClose(L, o = {}) { let s = iceWall(0, 0, 1920, 760, 21, 2) + iceFloor(900) + iceLamp(960, 400, 560);
  s += iBed(300, 1000, 1.7, o.seed || 2, { eye: o.eye, cloud: o.cloud, drip: o.drip, noskin: o.noskin, t: o.t });
  if (o.probe) s += `<g><path d="M1330 760 L1010 690" stroke="${INK}" stroke-width="16" stroke-linecap="round"/><path d="M1330 760 L1010 690" stroke="#e0a82a" stroke-width="8" stroke-linecap="round"/><rect x="1330" y="720" width="190" height="110" rx="14" fill="#1a1c24" stroke="${INK}" stroke-width="8"/>` + T(1425, 800, 56, o.probe, '#ff7a5a', 900) + `</g>`;
  if (o.zip) s += `<path d="M640 480 L1180 540" stroke="#f4f8fc" stroke-width="12" stroke-dasharray="6 8"/><circle cx="${o.zip}" cy="${480 + (o.zip - 640) * .11}" r="20" fill="#d8dce2" stroke="${INK}" stroke-width="7"/>`;
  return s; }
ENV.ibed = L => iBedClose(L, {}); ENV.ibedz = L => iBedClose(L, { zip: 900 }); ENV.ibedp = L => iBedClose(L, { probe: '−12°' }); ENV.ibede = L => iBedClose(L, { eye: 1, cloud: 1, drip: 1 });
// the ice bar
function iBar(L, o = {}) { let s = iceWall(0, 0, 1920, 820, 31, 0) + iceFloor(820) + iceLamp(960, 300, 520);
  for (let k = 0; k < 3; k++) s += `<rect x="${360 + k * 420}" y="${190 + (k % 2) * 40}" width="300" height="14" fill="#dff6ff" stroke="${INK}" stroke-width="4"/>` + Array.from({ length: 5 }, (_, j) => `<rect x="${380 + k * 420 + j * 52}" y="${100 + (k % 2) * 40}" width="30" height="${70 + rnd(j + k) * 20}" rx="8" fill="${['#e8302a', '#e8b62a', '#3a9a5a', '#2a62b8', '#c8a0e0'][j]}" opacity=".8" stroke="${INK}" stroke-width="4"/>`).join('');
  s += `<rect x="200" y="560" width="1500" height="300" fill="#b8e6fc" stroke="${INK}" stroke-width="10"/><rect x="170" y="520" width="1560" height="60" rx="10" fill="#dff6ff" stroke="${INK}" stroke-width="8"/>` + [0, 1, 2, 3, 4].map(k => `<path d="M${330 + k * 300} 515 l-14 -62 h56 l-14 62Z" fill="#eaf8ff" stroke="${INK}" stroke-width="5" opacity=".9"/>`).join('');
  s += [0, 1, 2].map(k => `<rect x="${360 + k * 420}" y="900" width="130" height="90" rx="14" fill="#a8dcf6" stroke="${INK}" stroke-width="8"/>`).join('');
  s += `<rect x="760" y="650" width="400" height="14" fill="#dff6ff" opacity=".6"/>` + T(960, 470, 52, 'ICE BAR', '#e8f8ff', 900, 'middle', 'letter-spacing="10"');
  return s; }
ENV.ibar = L => iBar(L, {});
// the ice lock (entrance tunnel) where you sleep
function iLock(L, o = {}) { let s = iceWall(0, 0, 1920, 900, 41, 1) + iceFloor(900);
  s += `<path d="M520 900 V340 Q960 100 1400 340 V900Z" fill="#dff4ff" stroke="${INK}" stroke-width="12"/><path d="M620 900 V400 Q960 220 1300 400 V900Z" fill="#cfe9f8" stroke="${INK}" stroke-width="8"/><path d="M760 900 V470 Q960 380 1160 470 V900Z" fill="#f4fbff" stroke="${INK}" stroke-width="8"/><circle cx="960" cy="640" r="200" fill="#ffffff" opacity=".5"/>`;
  s += `<path d="M0 900 Q300 830 560 900Z" fill="#f4f8fc" stroke="${INK}" stroke-width="6"/><path d="M1920 900 Q1600 830 1360 900Z" fill="#f4f8fc" stroke="${INK}" stroke-width="6"/>`;
  if (o.bags) [[200, 960], [700, 990], [1200, 960]].slice(0, o.bags).forEach(([bx, by], i) => s += `<g transform="translate(${bx} ${by})"><path d="M0 0 Q10 -64 120 -62 L330 -52 Q380 -40 380 0Z" fill="${['#2a62b8', '#c8382f', '#3a9a5a'][i]}" stroke="${INK}" stroke-width="8"/><path d="M120 -60 L330 -50" stroke="#f4f8fc" stroke-width="6"/></g>`);
  return s + iceLamp(260, 200, 300); }
ENV.ilock = L => iLock(L, {}); ENV.ilockb = L => iLock(L, { bags: 3 }); ENV.ilockb2 = L => iLock(L, { bags: 2 });
// roof hatch + iron lever
function iHatch(L, o = {}) { let s = iceWall(0, 0, 1920, 900, 51, 1) + iceFloor(900);
  s += `<path d="M1000 0 V380 H1500 V0Z" fill="${o.open ? '#e8f4fc' : '#26405c'}" stroke="${INK}" stroke-width="12"/>`;
  if (o.open) s += `<path d="M1000 380 L760 1000 H1700 L1500 380Z" fill="#f4fbff" opacity=".55"/>` + Array.from({ length: 24 }, (_, k) => `<circle cx="${1050 + rnd(k) * 420}" cy="${60 + rnd(k + 30) * 760}" r="${6 + rnd(k + 7) * 10}" fill="#fff" opacity=".9"/>`).join('');
  else s += `<rect x="1000" y="0" width="500" height="380" fill="#9fb8cc" opacity=".6"/>`;
  s += `<rect x="360" y="560" width="120" height="340" fill="#6a7280" stroke="${INK}" stroke-width="10"/><g transform="rotate(${o.open ? 70 : -40} 420 600)"><path d="M420 600 V210" stroke="${INK}" stroke-width="40" stroke-linecap="round"/><path d="M420 600 V210" stroke="#c33a2f" stroke-width="22" stroke-linecap="round"/><circle cx="420" cy="196" r="44" fill="#c33a2f" stroke="${INK}" stroke-width="10"/></g><circle cx="420" cy="600" r="46" fill="#8a929c" stroke="${INK}" stroke-width="10"/>`;
  s += `<path d="M420 700 q300 -140 580 -330" stroke="${INK}" stroke-width="18" fill="none"/><path d="M420 700 q300 -140 580 -330" stroke="#8a929c" stroke-width="8" fill="none"/>`;
  return s + iceLamp(900, 420, 340); }
ENV.ihatch = L => iHatch(L, {}); ENV.ihatcho = L => iHatch(L, { open: 1 });
// freezer store
function iKit(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#a8cce0"/>` + iceFloor(880);
  for (let r = 0; r < 3; r++) { s += `<rect x="120" y="${300 + r * 190}" width="1280" height="18" fill="#8a929c" stroke="${INK}" stroke-width="6"/>`; for (let c = 0; c < 11; c++) s += `<rect x="${150 + c * 112}" y="${210 + r * 190}" width="96" height="${80 + rnd(c + r * 11) * 10}" rx="6" fill="${['#e8a02a', '#e8562a', '#d8dce2', '#c8a0e0'][(c + r) % 4]}" stroke="${INK}" stroke-width="5"/><path d="M${150 + c * 112} ${220 + r * 190} h96" stroke="#fff" stroke-width="8" opacity=".5"/>`; }
  s += `<rect x="1500" y="200" width="320" height="680" rx="12" fill="#d8dce2" stroke="${INK}" stroke-width="10"/>` + T(1660, 320, 70, '−24°', '#2a62b8', 900) + `<rect width="1920" height="1080" fill="#eaf6ff" opacity=".12"/>`;
  return s + iceLamp(760, 160, 400, '#e8fbff'); }
ENV.ikit = L => iKit(L, {});
// exterior: aurora, vaulted ice hotel, river, pines
function iExt(L, o = {}) { const n = iN(L); let s = sSky(L) + (n ? qStars(0, 0, 1920, 360, 130, 3) : '');
  if (n || o.aurora) s += `<path d="M0 260 Q400 80 800 220 T1700 160 L1920 220 V80 Q1500 30 900 130 T0 120Z" fill="#4fe08a" opacity=".32"/><path d="M0 320 Q500 160 960 300 T1920 240" stroke="#9affc0" stroke-width="40" fill="none" opacity=".25"/><path d="M200 200 Q700 60 1200 200" stroke="#c8a0ff" stroke-width="28" fill="none" opacity=".2"/>`;
  s += pines(0, 460, 1010, .5, 5, 41, L) + pines(1560, 1920, 1010, .5, 4, 61, L) + snowGround(880, L, 5);
  s += `<path d="M260 900 V560 Q960 220 1660 560 V900Z" fill="${n ? '#6fb0dc' : '#cfeaf8'}" stroke="${INK}" stroke-width="12"/><path d="M360 900 V610 Q960 330 1560 610 V900Z" fill="${n ? '#8fcaec' : '#e4f4fc'}" opacity=".8"/>`;
  for (let k = 0; k < 7; k++) { const x = 420 + k * 190, lit = n || o.lit; s += `<path d="M${x} 880 V700 Q${x + 50} 650 ${x + 100} 700 V880Z" fill="${lit ? '#bff0ff' : '#7aa8c4'}" stroke="${INK}" stroke-width="7"/>` + (lit ? `<circle cx="${x + 50}" cy="780" r="120" fill="#9fe0ff" opacity=".3"/>` : ''); }
  s += `<path d="M830 900 V740 Q960 650 1090 740 V900Z" fill="#14304a" stroke="${INK}" stroke-width="10"/>` + T(960, 610, 40, 'ISBORG ICE HOTEL', '#e8f8ff', 900, 'middle', 'letter-spacing="6"');
  if (o.cat) s += `<g transform="translate(1380 930)"><rect width="300" height="120" rx="12" fill="#f08a1a" stroke="${INK}" stroke-width="8"/><rect x="200" y="-46" width="90" height="66" fill="#8ac4ee" stroke="${INK}" stroke-width="6"/><rect x="-10" y="100" width="320" height="50" rx="22" fill="#2a2a30" stroke="${INK}" stroke-width="6"/><circle cx="276" cy="-56" r="14" fill="#ffb43a"/><path d="M290 -30 L640 -80 L640 120Z" fill="#fff2b0" opacity=".25"/></g>`;
  return s; }
ENV.iext = L => iExt(L, {}); ENV.iextc = L => iExt(L, { cat: 1, aurora: 1 }); ENV.iextl = L => iExt('snight', { lit: 1 });

// ================= S2E17 — THE FROZEN DAM (Tarn Dam) =================
const dN = L => L === 'snight' || L === 'sred';
// people: ARNE (66, dam keeper, yellow hard hat, white beard, orange coverall), LINA (9, magenta parka, pink bobble hat, two braids)
const _torsoD = torso, _hatD = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'arne') return P(`M${n[0] - 36} ${n[1] + 4} L${n[0] + 36} ${n[1] + 4} L${h[0] + 40} ${h[1] + 24} L${h[0] - 40} ${h[1] + 24}Z`, '#e8782a', 5) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 22}" stroke="#a84a14" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 24} H${n[0] + 30} M${n[0] - 33} ${n[1] + 48} H${n[0] + 33}" stroke="#f4efe6" stroke-width="7"/>`;
  if (kind === 'lina') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 36} ${h[1] + 26} L${h[0] - 36} ${h[1] + 26}Z`, '#c83a7a', 5) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 24}" stroke="#8a2456" stroke-width="5"/><path d="M${n[0] - 28} ${n[1] + 4} Q${n[0]} ${n[1] - 12} ${n[0] + 28} ${n[1] + 4}" stroke="#f4a8c8" stroke-width="12" fill="none"/>`;
  return _torsoD(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'arne') return (e === 'back' ? '' : `<path d="M-48 10 Q-52 74 0 80 Q52 74 48 10 Q34 34 14 26 Q0 20 -14 26 Q-34 34 -48 10Z" fill="#eceef0" stroke="${INK}" stroke-width="5"/><path d="M-26 30 Q0 20 26 30" stroke="#eceef0" stroke-width="12" fill="none"/>`) + `<path d="M-58 -16 Q-62 -86 0 -90 Q62 -86 58 -16Z" fill="#f2c230" stroke="${INK}" stroke-width="5"/><path d="M-62 -18 H62 V-6 H-62Z" fill="#d9a81c" stroke="${INK}" stroke-width="5"/><path d="M-10 -90 V-38 M10 -90 V-38" stroke="#d9a81c" stroke-width="7"/>`;
  if (kind === 'lina') return `<path d="M-56 -12 Q-58 -78 0 -80 Q58 -78 56 -12 Q0 -30 -56 -12Z" fill="#e0508e" stroke="${INK}" stroke-width="5"/><rect x="-58" y="-26" width="116" height="16" rx="7" fill="#f47aa8" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-90" r="17" fill="#fff" stroke="${INK}" stroke-width="5"/>` + (e === 'back' ? '' : `<path d="M-50 10 q-12 30 -2 58 M50 10 q12 30 2 58" stroke="#6a4a2a" stroke-width="15" fill="none" stroke-linecap="round"/>`);
  return _hatD(kind, v, e); };

// ----- helpers -----
const dCol = n => n ? { a: '#3d4858', b: '#2c3544', c: '#566378', sn: '#8fa0bc' } : { a: '#9aa3aa', b: '#7d878f', c: '#b9c1c7', sn: '#f6fafc' };
function dCrack(cx, y0, y1, w, seed, glow = 1) { let d = `M${cx} ${y0}`, br = '';
  for (let i = 1; i <= 10; i++) { const u = i / 10, x = cx + (rnd(seed + i) - .5) * 90, y = y0 + (y1 - y0) * u; d += ` L${x} ${y}`; if (i % 2) br += `M${x} ${y} l${(rnd(seed + i + 3) - .5) * 260} ${(rnd(seed + i + 8) - .2) * 80} l${(rnd(seed + i + 4) - .5) * 120} ${rnd(seed + i + 9) * 50} `; }
  let s = `<path d="${d}" fill="none" stroke="#5ad0ff" stroke-width="${w * 4}" opacity="${.22 * glow}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="#0a1824" stroke-width="${w * 1.8}" stroke-linejoin="round" stroke-linecap="round"/><path d="${d}" fill="none" stroke="#9fe8ff" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/><path d="${br}" fill="none" stroke="#0a1824" stroke-width="${Math.max(3, w * .5)}"/><path d="${br}" fill="none" stroke="#bff0ff" stroke-width="${Math.max(2, w * .28)}"/>`;
  return s; }
// downstream face of the dam. o: crack 0..3, plug, stairs, fore (foreground parapet), glacier, door, rope
function dFace(L, o = {}) { const n = dN(L), c = dCol(n); let s = sSky(L) + (n ? qStars(0, 0, 1920, 300, 110, 7) : '');
  s += `<path d="M0 190 L320 240 L470 560 L560 940 L0 1010Z" fill="${n ? '#2a3446' : '#8a96a4'}" stroke="${INK}" stroke-width="8"/><path d="M0 190 L320 240 L250 300 L120 276 L0 330Z" fill="${c.sn}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M1920 190 L1600 240 L1450 560 L1360 940 L1920 1010Z" fill="${n ? '#2a3446' : '#8a96a4'}" stroke="${INK}" stroke-width="8"/><path d="M1920 190 L1600 240 L1670 300 L1800 276 L1920 330Z" fill="${c.sn}" stroke="${INK}" stroke-width="5"/>`;
  s += `<path d="M300 250 L1620 250 L1400 940 L520 940Z" fill="${c.a}" stroke="${INK}" stroke-width="10"/>`;
  for (let i = 1; i < 8; i++) s += `<path d="M${300 + i * 165} 250 L${520 + i * 110} 940" stroke="${c.b}" stroke-width="6" opacity=".8"/>`;
  for (let k = 1; k < 8; k++) { const y = 250 + k * 86, xl = 300 + (y - 250) * (220 / 690), xr = 1620 - (y - 250) * (220 / 690); s += `<path d="M${xl} ${y} H${xr}" stroke="${c.b}" stroke-width="5" opacity=".7"/>`; }
  for (let k = 0; k < 14; k++) { const x = 380 + rnd(k + 2) * 1100, y0 = 262, h = 40 + rnd(k + 9) * 140; s += `<path d="M${x} ${y0} v${h}" stroke="${c.sn}" stroke-width="${6 + rnd(k) * 8}" stroke-linecap="round" opacity=".75"/>`; }
  s += `<rect x="300" y="205" width="1320" height="46" fill="${c.c}" stroke="${INK}" stroke-width="7"/>`;
  for (let k = 0; k < 13; k++) s += `<rect x="${316 + k * 100}" y="170" width="22" height="40" fill="${c.c}" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="300" y="196" width="1320" height="14" fill="${c.sn}" stroke="${INK}" stroke-width="4"/>`;
  [[560], [1330]].forEach(([x]) => s += `<rect x="${x}" y="120" width="72" height="136" fill="${c.c}" stroke="${INK}" stroke-width="7"/><rect x="${x - 8}" y="108" width="88" height="22" fill="${c.sn}" stroke="${INK}" stroke-width="5"/>`);
  if (o.stairs) { let d = 'M1520 252'; const pts = [[1380, 400], [1520, 540], [1370, 690], [1480, 820], [1380, 930]]; pts.forEach(([x, y]) => d += ` L${x} ${y}`);
    s += `<path d="${d}" fill="none" stroke="${INK}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${n ? '#4a566a' : '#7a8690'}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${n ? '#8a96a8' : '#c8d0d8'}" stroke-width="3" stroke-dasharray="4 10"/>`; }
  const cw = [0, 4, 12, 30][o.crack || 0];
  if (o.crack) s += dCrack(950, 330, 810, cw, 5, o.glow == null ? 1 : o.glow);
  if (o.crack >= 3) s += `<path d="M930 380 Q890 560 940 800 Q1010 560 990 380Z" fill="#0a1824" opacity=".9"/><path d="M930 380 Q890 560 940 800 Q1010 560 990 380Z" fill="#5ad0ff" opacity=".35"/><ellipse cx="950" cy="580" rx="220" ry="320" fill="#5ad0ff" opacity=".13"/>`;
  if (o.plug) s += `<path d="M950 330 L940 420 L965 520 L935 640 L960 740 L950 810" fill="none" stroke="#f4fbff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><path d="M950 330 L940 420 L965 520 L935 640 L960 740 L950 810" fill="none" stroke="#bfe8fa" stroke-width="9" stroke-linecap="round"/>`;
  if (o.rope) s += `<path d="M1000 252 Q1010 420 975 ${o.rope}" stroke="${INK}" stroke-width="16" fill="none"/><path d="M1000 252 Q1010 420 975 ${o.rope}" stroke="#e8b62a" stroke-width="8" fill="none"/>`;
  if (o.crack) { s += `<ellipse cx="960" cy="860" rx="320" ry="60" fill="#dff1fb" opacity=".6"/>`; }
  s += snowGround(940, L, 9).replace(/V1080 H0Z/, 'V1080 H0Z');
  if (o.glacier) s += `<path d="M740 940 Q760 860 860 850 Q950 800 1050 850 Q1170 860 1190 940Z" fill="#e8f6ff" stroke="${INK}" stroke-width="8"/><path d="M800 930 Q830 880 900 880 M1010 900 Q1080 870 1140 930" stroke="#8fcaec" stroke-width="7" fill="none"/>`;
  if (o.fore) s += `<rect x="-40" y="800" width="2000" height="100" fill="${c.c}" stroke="${INK}" stroke-width="9"/><rect x="-40" y="780" width="2000" height="34" fill="${c.sn}" stroke="${INK}" stroke-width="6"/><rect x="-40" y="900" width="2000" height="190" fill="${n ? '#2a3446' : '#aab4bc'}" stroke="${INK}" stroke-width="8"/>` + [0, 1, 2, 3, 4].map(k => `<path d="M${130 + k * 440} 814 q10 40 0 60 M${160 + k * 440} 814 q8 30 0 40" stroke="#dff1fb" stroke-width="7" fill="none"/>`).join('') + `<rect x="-40" y="940" width="2000" height="14" fill="${n ? '#566378' : '#8d979f'}" opacity=".5"/>`;
  return s; }
ENV.dface = L => dFace(L, { stairs: 1 }); ENV.dface1 = L => dFace(L, { crack: 1, stairs: 1 }); ENV.dface2 = L => dFace(L, { crack: 2, stairs: 1 });
ENV.dface3 = L => dFace(L, { crack: 3, stairs: 1 }); ENV.dfacer = L => dFace(L, { crack: 2, rope: 560 }); ENV.dfacep = L => dFace(L, { crack: 2, plug: 1, rope: 560 });
ENV.dcrest = L => dFace(L, { crack: 1, fore: 1 }); ENV.dcrest3 = L => dFace(L, { crack: 3, fore: 1 }); ENV.dcrest0 = L => dFace(L, { fore: 1 });
ENV.dglac = L => dFace(L, { crack: 2, glacier: 1, stairs: 1 });
// the lake seen from the crest
ENV.dlake = L => { const n = dN(L), c = dCol(n); let s = sSky(L) + (n ? qStars(0, 0, 1920, 300, 110, 8) : '');
  s += pines(0, 1920, 560, .7, 22, 13, L) + `<path d="M0 560 Q500 520 960 540 T1920 540 V1080 H0Z" fill="${n ? '#5a7096' : '#dbeaf4'}" stroke="${INK}" stroke-width="7"/><path d="M0 700 Q700 640 1920 690" stroke="${n ? '#7e94b8' : '#b9d4e6'}" stroke-width="8" fill="none"/>`;
  for (let k = 0; k < 6; k++) s += `<path d="M${160 + k * 300} ${620 + rnd(k) * 120} l${120 + rnd(k + 2) * 100} ${rnd(k + 4) * 40 - 20} l${60} ${rnd(k + 5) * 30}" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>`;
  s += `<rect x="1520" y="520" width="24" height="420" fill="#f2c230" stroke="${INK}" stroke-width="6"/>` + [0, 1, 2, 3, 4, 5, 6, 7].map(k => `<path d="M1544 ${560 + k * 48} h${k % 2 ? 36 : 56}" stroke="${INK}" stroke-width="6"/>`).join('');
  s += `<rect x="-40" y="860" width="2000" height="100" fill="${c.c}" stroke="${INK}" stroke-width="9"/><rect x="-40" y="840" width="2000" height="34" fill="${c.sn}" stroke="${INK}" stroke-width="6"/><rect x="-40" y="960" width="2000" height="140" fill="${n ? '#2a3446' : '#aab4bc'}" stroke="${INK}" stroke-width="8"/>`;
  return s; };
// control house interior: heater, window onto the lake, gauge board, steel shaft door (chalk hearts)
function dHouse(L, o = {}) { const n = dN(L), c = dCol(n); let s = `<rect width="1920" height="1080" fill="${n ? '#2c3442' : '#7d868e'}"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" width="60" height="880" fill="#000" opacity=".06"/>`;
  s += `<rect y="880" width="1920" height="200" fill="${n ? '#222a36' : '#59626a'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="150" y="190" width="640" height="400" fill="${n ? '#0e1a30' : '#bcd4e6'}" stroke="${INK}" stroke-width="12"/><path d="M150 480 Q470 430 790 480 V590 H150Z" fill="${n ? '#5a7096' : '#e8f2f8'}"/><path d="M470 190 V590" stroke="${INK}" stroke-width="10"/><rect x="150" y="190" width="640" height="400" fill="#eaf4fa" opacity=".18"/>`;
  s += `<rect x="900" y="250" width="380" height="270" fill="#e8dfc8" stroke="${INK}" stroke-width="10"/>` + T(1090, 300, 36, 'CRACK LOG', '#3a2a14', 900) + [0, 1, 2, 3, 4].map(k => `<path d="M930 ${340 + k * 36} H1250" stroke="#8a7a5a" stroke-width="3"/>`).join('') + `<path d="M940 345 H1010 M940 381 H1020 M940 417 H1030" stroke="#2a62b8" stroke-width="5"/>`;
  s += `<rect x="1400" y="260" width="360" height="620" rx="8" fill="#5a6a76" stroke="${INK}" stroke-width="12"/><rect x="1420" y="280" width="320" height="580" fill="#6a7a86" stroke="${INK}" stroke-width="6"/><circle cx="1470" cy="600" r="18" fill="#c8302a" stroke="${INK}" stroke-width="6"/>` + T(1580, 340, 32, 'SHAFT · DOWN', '#f2c230', 900) + `<path d="M1440 380 h280" stroke="#f2c230" stroke-width="8" stroke-dasharray="28 18"/>`;
  const hearts = o.hearts || 0; for (let k = 0; k < hearts; k++) { const hx = 1450 + (k % 5) * 60, hy = 440 + Math.floor(k / 5) * 64; s += `<path d="M${hx} ${hy + 8} q-20 -20 -10 -30 q8 -10 10 4 q2 -14 10 -4 q10 10 -10 30Z" fill="#f48ab8" stroke="#fff" stroke-width="3"/>`; }
  s += `<rect x="1020" y="640" width="260" height="240" rx="10" fill="#4a4e56" stroke="${INK}" stroke-width="10"/><rect x="1060" y="690" width="180" height="90" fill="${o.heat ? '#ff7a1a' : '#2a2e36'}" stroke="${INK}" stroke-width="6"/><path d="M1130 640 V430" stroke="${INK}" stroke-width="30"/><path d="M1130 640 V430" stroke="#6a6e76" stroke-width="16"/>`;
  if (o.heat) s += `<circle cx="1150" cy="740" r="320" fill="#ffb04a" opacity=".16"/><circle cx="1150" cy="740" r="160" fill="#ffd28a" opacity=".2"/>`;
  s += `<rect x="260" y="640" width="520" height="40" fill="#6a5238" stroke="${INK}" stroke-width="8"/><path d="M290 680 V880 M750 680 V880" stroke="${INK}" stroke-width="14"/><rect x="420" y="590" width="190" height="50" rx="6" fill="#2a2e36" stroke="${INK}" stroke-width="6"/>`;
  s += `<rect width="1920" height="1080" fill="${n ? '#0a1a3a' : '#000'}" opacity="${n ? .22 : .05}"/>`; return s; }
ENV.dhouse = L => dHouse(L, { hearts: 0 }); ENV.dhouse3 = L => dHouse(L, { hearts: 3, heat: 1 }); ENV.dhouse9 = L => dHouse(L, { hearts: 9, heat: 1 }); ENV.dhouseh = L => dHouse(L, { hearts: 12, heat: 1 }); ENV.dhouse27 = L => dHouse(L, { hearts: 27, heat: 1 });
// the crack gauge G-7 close up. mm drives the gap
function dGauge(L, o = {}) { const n = dN(L), c = dCol(n); let s = `<rect width="1920" height="1080" fill="${c.a}"/>` + [0, 1, 2, 3, 4, 5].map(k => `<path d="M0 ${k * 190 + 40} H1920" stroke="${c.b}" stroke-width="6" opacity=".7"/>`).join('') + `<path d="M${1400} 0 V1080" stroke="${c.b}" stroke-width="6" opacity=".7"/>`;
  const gap = Math.min(160, 6 + o.mm * 7);
  s += `<path d="M${960 - gap / 2} -20 L${940 - gap / 2} 300 L${975 - gap / 2} 560 L${945 - gap / 2} 820 L${960 - gap / 2} 1100 L${960 + gap / 2} 1100 L${945 + gap / 2} 820 L${975 + gap / 2} 560 L${940 + gap / 2} 300 L${960 + gap / 2} -20Z" fill="${o.mm > 5 ? '#0a1824' : '#1a1e24'}" stroke="${INK}" stroke-width="8"/>`;
  if (o.mm > 5) s += `<path d="M${960 - gap / 2 + 10} 0 L${950 - gap / 2} 300 L${980 - gap / 2} 560 L${950 - gap / 2} 820 L${965 - gap / 2} 1080" fill="none" stroke="#5ad0ff" stroke-width="${Math.min(30, gap / 4)}" opacity=".5"/>`;
  s += `<rect x="560" y="380" width="800" height="150" rx="10" fill="#c8ced4" stroke="${INK}" stroke-width="10"/><rect x="570" y="390" width="780" height="40" fill="#e8ecf0"/>`;
  for (let k = 0; k <= 20; k++) s += `<path d="M${600 + k * 36} 430 v${k % 5 === 0 ? 50 : 28}" stroke="${INK}" stroke-width="${k % 5 === 0 ? 5 : 3}"/>` + (k % 5 === 0 ? T(600 + k * 36, 520, 24, k * 2, '#222', 800) : '');
  const px = 960 + gap / 2 - 10; s += `<path d="M${px} 330 L${px - 26} 390 H${px + 26}Z" fill="#e0302a" stroke="${INK}" stroke-width="5"/><rect x="${px - 5}" y="340" width="10" height="190" fill="#e0302a"/>`;
  s += `<rect x="1450" y="170" width="330" height="170" rx="14" fill="#10201a" stroke="${INK}" stroke-width="9"/>` + T(1615, 270, 92, o.mm + '', o.mm > 8 ? '#ff7a5a' : '#6ae0a0', 900) + T(1615, 318, 34, 'MILLIMETRES', '#9acbb4', 800);
  s += `<rect x="140" y="250" width="230" height="64" rx="8" fill="#f2c230" stroke="${INK}" stroke-width="7"/>` + T(255, 298, 44, 'G-7', '#222', 900);
  if (o.drip) s += `<path d="M${960 - gap / 2 - 20} 560 q4 70 0 120 M${960 + gap / 2 + 20} 540 q4 60 0 100" stroke="#8fd8ff" stroke-width="8" fill="none" stroke-linecap="round"/>`;
  return s + `<rect width="1920" height="1080" fill="#0a1a3a" opacity="${n ? .3 : 0}"/>`; }
ENV.dg0 = L => dGauge(L, { mm: .2 }); ENV.dg1 = L => dGauge(L, { mm: 1, drip: 1 }); ENV.dg2 = L => dGauge(L, { mm: 4, drip: 1 }); ENV.dg3 = L => dGauge(L, { mm: 9, drip: 1 }); ENV.dg4 = L => dGauge(L, { mm: 40, drip: 1 });
// the gallery: perspective tunnel, blue LED strip, frozen crowd. o: crack (right wall), awake
function dGal(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#0a1220"/>`;
  s += `<path d="M0 0 H1920 L1120 430 H800Z" fill="#26303e" stroke="${INK}" stroke-width="8"/><path d="M0 1080 H1920 L1120 620 H800Z" fill="#3a4658" stroke="${INK}" stroke-width="8"/><path d="M0 0 L800 430 V620 L0 1080Z" fill="#2f3a4a" stroke="${INK}" stroke-width="8"/><path d="M1920 0 L1120 430 V620 L1920 1080Z" fill="#2f3a4a" stroke="${INK}" stroke-width="8"/><rect x="800" y="430" width="320" height="190" fill="#05080e" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 1; k < 7; k++) { const u = k / 7; s += `<path d="M${800 * (1 - u)} ${430 * (1 - u)} V${620 + 460 * u}" stroke="#1c2432" stroke-width="5" opacity=".8"/><path d="M${1920 - 800 * (1 - u)} ${430 * (1 - u)} V${620 + 460 * u}" stroke="#1c2432" stroke-width="5" opacity=".8"/>`; }
  s += `<path d="M0 150 L800 470" stroke="#5ad0ff" stroke-width="16" opacity=".35"/><path d="M0 150 L800 470" stroke="#bff0ff" stroke-width="6"/><path d="M1920 150 L1120 470" stroke="#5ad0ff" stroke-width="16" opacity=".35"/><path d="M1920 150 L1120 470" stroke="#bff0ff" stroke-width="6"/>`;
  s += `<path d="M0 940 L800 600 M1920 940 L1120 600" stroke="#5ad0ff" stroke-width="10" opacity=".28"/><path d="M600 1080 L860 640 M1320 1080 L1060 640" stroke="#9fd8f0" stroke-width="5" opacity=".25"/>`;
  if (o.crack) { s += `<path d="M1120 430 L1300 420 L1280 640 L1120 620Z" fill="#7ad8ff" opacity=".18"/>` + dCrack(1280, 380, 760, 10, 11, 1.4) + `<ellipse cx="1280" cy="570" rx="330" ry="260" fill="#5ad0ff" opacity=".13"/>`; for (let k = 0; k < 14; k++) s += `<path d="M${1270 + rnd(k) * 30} ${560 + rnd(k + 4) * 120} q${-40 - rnd(k + 2) * 80} ${60 + rnd(k + 3) * 60} ${-90 - rnd(k + 9) * 120} ${160 + rnd(k) * 80}" stroke="#bff0ff" stroke-width="5" fill="none" opacity=".7" stroke-linecap="round"/>`; }
  const sizes = [.34, .4, .47, .55, .65, .78, .94, 1.14, 1.4];
  sizes.forEach((sc, i) => { const y = 560 + (sc - .34) / 1.06 * 560; const wx = 800 - (y - 620) * (800 / 460), xl = wx + (960 - wx) * .42, xr = 1920 - wx - (960 - (1920 - wx)) * .42 + 0;
    const xl2 = wx + (960 - wx) * .4, xr2 = 1920 - xl2; const aw = o.awake && sc >= .55 && sc <= 1.14;
    s += hDead(xl2 + (rnd(i + 3) - .5) * 20, y, sc, i + 1, 'still', 0) + hDead(xr2 + (rnd(i + 9) - .5) * 20, y, sc, i + 4, aw ? 'reach' : 'still', aw ? 1 : 0); });
  if (o.dim) s += `<rect width="1920" height="1080" fill="#000" opacity="${o.dim}"/>`;
  return s + `<rect x="1700" y="60" width="160" height="84" rx="8" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(1780, 120, 48, o.temp || '−14°', o.temp ? '#ff7a5a' : '#6ae0a0', 900); }
ENV.dgal = L => dGal(L, {}); ENV.dgalc = L => dGal(L, { crack: 1, temp: '−10°' }); ENV.dgalw = L => dGal(L, { crack: 1, awake: 1, temp: '−7°' });
// Marta, frozen at the valve chamber: orange hi-vis, lanyard + key
function dMarta(x, y, sc, key = 1) { let g = hDead(x, y, sc, 2, 'still', 0);
  g += `<path d="M${x - 40 * sc} ${y - 178 * sc} L${x + 40 * sc} ${y - 178 * sc} L${x + 46 * sc} ${y - 60 * sc} L${x - 46 * sc} ${y - 60 * sc}Z" fill="#f08a1a" stroke="${INK}" stroke-width="${5 * sc}" opacity=".95"/><path d="M${x - 42 * sc} ${y - 130 * sc} H${x + 44 * sc} M${x - 44 * sc} ${y - 96 * sc} H${x + 45 * sc}" stroke="#eef2c8" stroke-width="${8 * sc}"/>`;
  if (key) g += `<path d="M${x - 20 * sc} ${y - 184 * sc} L${x} ${y - 112 * sc} L${x + 20 * sc} ${y - 184 * sc}" stroke="#2a62b8" stroke-width="${5 * sc}" fill="none"/><g transform="translate(${x} ${y - 108 * sc}) scale(${sc})"><circle r="11" fill="none" stroke="#e8c23a" stroke-width="6"/><path d="M0 10 v34 M0 30 h12 M0 42 h10" stroke="#e8c23a" stroke-width="7"/></g>`;
  g += `<path d="M${x - 36 * sc} ${y - 236 * sc} q${36 * sc} ${-36 * sc} ${72 * sc} 0" stroke="#fff" stroke-width="${10 * sc}" fill="none" opacity=".75"/>`; return g; }
function dValve(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#1e2836"/>`;
  s += `<rect y="880" width="1920" height="200" fill="#2e3a4c" stroke="${INK}" stroke-width="8"/><rect width="1920" height="130" fill="#161e2a" stroke="${INK}" stroke-width="8"/>`;
  for (let x = 0; x < 1920; x += 160) s += `<path d="M${x} 130 V880" stroke="#161e2a" stroke-width="6" opacity=".7"/>`;
  s += `<path d="M0 100 H1920" stroke="#5ad0ff" stroke-width="14" opacity=".35"/><path d="M0 100 H1920" stroke="#bff0ff" stroke-width="5"/><path d="M0 930 H1920" stroke="#5ad0ff" stroke-width="10" opacity=".25"/>`;
  s += `<rect x="1100" y="500" width="720" height="260" rx="26" fill="#3a5a8a" stroke="${INK}" stroke-width="12"/><rect x="1100" y="470" width="130" height="320" rx="14" fill="#2a4a78" stroke="${INK}" stroke-width="10"/><rect x="1700" y="470" width="130" height="320" rx="14" fill="#2a4a78" stroke="${INK}" stroke-width="10"/><path d="M1460 500 V300" stroke="${INK}" stroke-width="34"/><path d="M1460 500 V300" stroke="#8a929c" stroke-width="18"/>`;
  s += `<g transform="rotate(${o.turn || 0} 1460 250)"><circle cx="1460" cy="250" r="190" fill="none" stroke="${INK}" stroke-width="40"/><circle cx="1460" cy="250" r="190" fill="none" stroke="#d8352a" stroke-width="24"/><path d="M1270 250 H1650 M1460 60 V440" stroke="${INK}" stroke-width="30"/><path d="M1270 250 H1650 M1460 60 V440" stroke="#d8352a" stroke-width="16"/><circle cx="1460" cy="250" r="34" fill="#8a929c" stroke="${INK}" stroke-width="10"/></g>`;
  s += `<rect x="1180" y="780" width="560" height="60" fill="#8a929c" stroke="${INK}" stroke-width="8"/>` + T(1460, 826, 34, 'OUTLET 2 · DO NOT CLOSE', '#10202c', 900);
  s += `<rect x="1230" y="560" width="180" height="120" rx="10" fill="#10201a" stroke="${INK}" stroke-width="7"/>` + T(1320, 640, 56, o.psi || '8.4 bar', '#6ae0a0', 900);
  s += `<path d="M40 880 V260 Q40 130 160 130 H300 V880Z" fill="#26323f" stroke="${INK}" stroke-width="10"/><path d="M60 880 V280 Q60 150 160 150 H280 V880Z" fill="#8a929c" opacity=".35"/><circle cx="262" cy="560" r="14" fill="#c8302a" stroke="${INK}" stroke-width="5"/>`;
  s += dMarta(700, 960, 1.55, o.key == null ? 1 : o.key);
  if (o.open) s += `<ellipse cx="1500" cy="690" rx="600" ry="180" fill="#dff6ff" opacity=".2"/>` + Array.from({ length: 16 }, (_, k) => `<path d="M${1120 + k * 44} 840 q10 -60 -6 -110" stroke="#e8f8ff" stroke-width="7" fill="none" opacity=".6" stroke-linecap="round"/>`).join('');
  return s + `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".12"/>`; }
ENV.dvalve = L => dValve(L, {}); ENV.dvalvek = L => dValve(L, { key: 0 }); ENV.dvalvet = L => dValve(L, { key: 0, turn: 40 }); ENV.dvalveo = L => dValve(L, { key: 0, open: 1, psi: '3.1 bar', turn: 80 });
// the foot of the dam: glacier of leak-ice over the valve-chamber door. ice 0..1
function dToe(L, o = {}) { const n = dN(L), c = dCol(n); let s = sSky(L) + (n ? qStars(0, 0, 1920, 300, 90, 9) : '');
  s += `<path d="M0 120 L1920 120 V860 H0Z" fill="${c.a}" stroke="${INK}" stroke-width="10"/>` + [1, 2, 3, 4, 5, 6].map(k => `<path d="M${k * 275} 120 V860" stroke="${c.b}" stroke-width="6" opacity=".7"/>`).join('') + [1, 2, 3, 4].map(k => `<path d="M0 ${120 + k * 150} H1920" stroke="${c.b}" stroke-width="5" opacity=".7"/>`).join('');
  s += `<path d="M900 120 L880 300 L920 460" stroke="#5ad0ff" stroke-width="10" opacity=".5" fill="none"/>`;
  s += snowGround(860, L, 4);
  s += `<path d="M700 860 V560 Q960 430 1220 560 V860Z" fill="#6a2f24" stroke="${INK}" stroke-width="12"/><path d="M790 860 V600 Q960 520 1130 600 V860Z" fill="#7e3a2c" stroke="${INK}" stroke-width="8"/>` + T(960, 560, 40, 'VALVE · 2', '#f2c230', 900) + `<circle cx="1060" cy="740" r="18" fill="#c8c2b8" stroke="${INK}" stroke-width="6"/>`;
  if (o.open) s += `<path d="M800 860 V620 Q930 560 1020 600 L1090 640 L1070 860Z" fill="#05080e" stroke="${INK}" stroke-width="8"/>`;
  const ice = o.ice == null ? 1 : o.ice; if (ice > 0) { const top = 860 - ice * 420; s += `<path d="M520 940 Q560 ${top + 80} 760 ${top + 40} Q960 ${top - 40} 1160 ${top + 40} Q1360 ${top + 80} 1400 940Z" fill="#e8f6ff" stroke="${INK}" stroke-width="9"/><path d="M640 900 Q700 ${top + 120} 800 ${top + 90} M1020 ${top + 60} Q1180 ${top + 120} 1260 900" stroke="#8fcaec" stroke-width="8" fill="none"/><path d="M700 ${top + 70} q70 -26 150 -10" stroke="#fff" stroke-width="8" fill="none" opacity=".8"/>`; if (o.ax) s += `<path d="M1180 ${top + 100} l120 160" stroke="${INK}" stroke-width="14" stroke-linecap="round"/>`; }
  if (o.out) s += `<rect x="1360" y="700" width="260" height="120" rx="18" fill="#6a7684" stroke="${INK}" stroke-width="10"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M${1620 + k * 20} 740 q60 ${20 + k * 8} ${120 + k * 20} ${80 + k * 6}" stroke="#e8f8ff" stroke-width="12" fill="none" opacity=".75" stroke-linecap="round"/>`).join('') + `<ellipse cx="1760" cy="900" rx="320" ry="90" fill="#dff6ff" opacity=".5"/>`;
  return s; }
ENV.dtoe = L => dToe(L, { ice: 1 }); ENV.dtoe2 = L => dToe(L, { ice: .22, ax: 1 }); ENV.dtoe3 = L => dToe(L, { ice: 0, open: 1 }); ENV.dtoeo = L => dToe(L, { ice: 0, out: 1, open: 1 });

// ----- fx: hands out of the crack, spray -----
const _fxS17 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS17(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (!front && has('chands')) { const cx = shot.cx || 950, cy = shot.cy || 560, sz = shot.hsz || .78, n = shot.nh || 7;
    const H = [[-10, -140, -150, 1.0], [20, -40, 30, 1.0], [-20, 40, 200, .95], [10, 110, -20, .95], [0, -90, 10, .9], [-10, 170, 160, .9], [30, 0, -60, .85]];
    H.slice(0, n).forEach(([dx, dy, a, sc], k) => { const r = a * Math.PI / 180, S = sc * sz * (.8 + .2 * Math.min(1, lt / 1.5)); s += snowHand(cx + dx * sz + Math.cos(r) * 150 * S, cy + dy * sz + Math.sin(r) * 150 * S, a, S, t, k, { still: !!shot.hstill, frost: !!shot.hstill }); }); }
  if (!front && has('cspray')) { const cx = shot.cx || 950, cy = shot.cy || 560; for (let k = 0; k < 16; k++) { const q = ((t * .9 + k * .13) % 1), x = cx + (rnd(k) - .5) * 160 + (rnd(k + 5) - .5) * q * 160, y = cy + q * 400; s += `<path d="M${x} ${y} v${22 + rnd(k + 2) * 30}" stroke="#cfeeff" stroke-width="${5 + rnd(k) * 5}" stroke-linecap="round" opacity="${.8 * (1 - q * .7)}"/>`; } }
  return s; };

// ================= S2E18 — THE KALTWAND TUNNEL =================
// people: GUS (61, trucker, red plaid, red ear-flap cap, grey moustache), TILDA (8, teal parka, yellow bobble beanie, dark ponytail)
const _torsoT18 = torso, _hatT18 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'gus') return P(`M${n[0] - 40} ${n[1] + 4} L${n[0] + 40} ${n[1] + 4} L${h[0] + 46} ${h[1] + 26} L${h[0] - 46} ${h[1] + 26}Z`, '#b8322a', 5) + [0, 1, 2, 3].map(k => `<path d="M${n[0] - 42} ${n[1] + 18 + k * ((h[1] - n[1]) / 3.4)} H${n[0] + 42}" stroke="#4a1210" stroke-width="6" opacity=".55"/>`).join('') + [0, 1, 2].map(k => `<path d="M${n[0] - 24 + k * 24} ${n[1] + 6} V${h[1] + 24}" stroke="#4a1210" stroke-width="5" opacity=".4"/>`).join('') + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 24}" stroke="#2a0a08" stroke-width="5"/>`;
  if (kind === 'tilda') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 38} ${h[1] + 26} L${h[0] - 38} ${h[1] + 26}Z`, '#2a9aa8', 5) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 24}" stroke="#1a6a76" stroke-width="5"/><path d="M${n[0] - 28} ${n[1] + 4} Q${n[0]} ${n[1] - 12} ${n[0] + 28} ${n[1] + 4}" stroke="#f4f0e0" stroke-width="13" fill="none"/><path d="M${n[0] - 34} ${h[1] + 6} H${n[0] + 34}" stroke="#f4f0e0" stroke-width="6"/>`;
  return _torsoT18(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'gus') return `<path d="M-60 -10 Q-62 -84 0 -86 Q62 -84 60 -10Z" fill="#c8302a" stroke="${INK}" stroke-width="5"/><path d="M-62 -14 H70 Q82 -6 68 0 H-62Z" fill="#a82a22" stroke="${INK}" stroke-width="5"/><path d="M-58 -8 q-14 44 4 72 l20 -8 q-10 -32 -2 -62Z" fill="#a82a22" stroke="${INK}" stroke-width="5"/><path d="M58 -8 q14 44 -4 72 l-20 -8 q10 -32 2 -62Z" fill="#a82a22" stroke="${INK}" stroke-width="5"/>` + (e === 'back' ? '' : `<path d="M-34 22 Q-16 6 0 20 Q16 6 34 22 Q16 38 0 28 Q-16 38 -34 22Z" fill="#d8d4cc" stroke="${INK}" stroke-width="4"/>`);
  if (kind === 'tilda') return `<path d="M-52 -10 Q-56 -74 0 -76 Q56 -74 52 -10 Q0 -26 -52 -10Z" fill="#f2c230" stroke="${INK}" stroke-width="5"/><rect x="-54" y="-24" width="108" height="15" rx="7" fill="#e0a818" stroke="${INK}" stroke-width="4"/><circle cx="0" cy="-86" r="16" fill="#fff" stroke="${INK}" stroke-width="5"/>` + (e === 'back' ? '' : `<path d="M-48 8 q-10 28 -2 50 M48 8 q10 28 2 50" stroke="#2a1a12" stroke-width="13" fill="none" stroke-linecap="round"/>`);
  return _hatT18(kind, v, e); };

// ----- perspective helpers: horizon y=525, far opening 800..1120 x 430..620, near plane 1920 wide at y=1080
const kYs = sc => 525 + sc / .00294;
const kX = (u, sc) => 960 + u * 586 * sc;
const kCeil = y => 430 - (y - 620) * (430 / 460);
function kCar(sc, u, k, o = {}) { const y = kYs(sc), x = kX(u, sc), w = 117 * sc, cols = ['#4a5a78', '#6a3a3a', '#3a5a4a', '#8a8470', '#2a2e3a', '#6a5a8a'], c = cols[k % 6]; const i = 5 * sc;
  let g = `<rect x="${x - w * .9}" y="${y - 26 * sc}" width="${w * 1.8}" height="${22 * sc}" rx="${6 * sc}" fill="#0e1016" stroke="${INK}" stroke-width="${i}"/>`;
  g += `<rect x="${x - w}" y="${y - 100 * sc}" width="${2 * w}" height="${76 * sc}" rx="${12 * sc}" fill="${c}" stroke="${INK}" stroke-width="${i}"/>`;
  g += `<path d="M${x - w * .8} ${y - 100 * sc} L${x - w * .6} ${y - 156 * sc} H${x + w * .6} L${x + w * .8} ${y - 100 * sc}Z" fill="#9db8cc" stroke="${INK}" stroke-width="${i}"/>`;
  if (!o.empty) g += `<circle cx="${x}" cy="${y - 128 * sc}" r="${15 * sc}" fill="#d5dde4" stroke="${INK}" stroke-width="${3 * sc}"/><path d="M${x - 30 * sc} ${y - 100 * sc} Q${x} ${y - 124 * sc} ${x + 30 * sc} ${y - 100 * sc}Z" fill="#7a8a9a"/>`;
  g += `<rect x="${x - w * .9}" y="${y - 70 * sc}" width="${w * .34}" height="${14 * sc}" rx="${4 * sc}" fill="#8a2a22" stroke="${INK}" stroke-width="${3 * sc}"/><rect x="${x + w * .56}" y="${y - 70 * sc}" width="${w * .34}" height="${14 * sc}" rx="${4 * sc}" fill="#8a2a22" stroke="${INK}" stroke-width="${3 * sc}"/>`;
  g += `<rect x="${x - w}" y="${y - 100 * sc}" width="${2 * w}" height="${76 * sc}" rx="${12 * sc}" fill="#eaf6ff" opacity=".2"/><path d="M${x - w} ${y - 100 * sc} h${2 * w}" stroke="#fff" stroke-width="${5 * sc}" opacity=".5"/>`;
  return g; }
// a crew member: orange vest, headband + lamp (lit unless o.off) and a beam toward the viewer. (x,y)=feet
function kCrew(x, y, sc, k, o = {}) { const f = o.f == null ? (k % 2) : o.f, p = o.p || 'still', fl = f ? -1 : 1;
  let g = figure({ k: 'inf', x, y, s: sc, p, f, v: k % 6, e: 'fear' }, o.t || 0, o.t ? o.t * .3 : 0, 'snight');
  const hx = x + 30 * sc * fl, hy = y - 232 * sc;
  g += `<path d="M${x - 38 * sc} ${y - 182 * sc} L${x + 38 * sc} ${y - 182 * sc} L${x + 44 * sc} ${y - 74 * sc} L${x - 44 * sc} ${y - 74 * sc}Z" fill="#f08a1a" stroke="${INK}" stroke-width="${4 * sc}" opacity=".93"/><path d="M${x - 40 * sc} ${y - 140 * sc} H${x + 42 * sc} M${x - 42 * sc} ${y - 108 * sc} H${x + 43 * sc}" stroke="#eef2c8" stroke-width="${7 * sc}"/>`;
  g += `<path d="M${hx - 44 * sc} ${hy - 4 * sc} Q${hx} ${hy - 34 * sc} ${hx + 44 * sc} ${hy - 4 * sc}" stroke="#1a1a1a" stroke-width="${9 * sc}" fill="none"/>`;
  if (o.frost) g += `<g opacity=".16"><ellipse cx="${x}" cy="${y - 140 * sc}" rx="${62 * sc}" ry="${190 * sc}" fill="#dff1ff"/></g>`;
  if (o.off) g += `<circle cx="${hx}" cy="${hy - 16 * sc}" r="${12 * sc}" fill="#4a4e56" stroke="${INK}" stroke-width="${3 * sc}"/>`;
  else g += `<path d="M${hx - 8 * sc} ${hy - 16 * sc} L${hx - 170 * sc} ${hy + 300 * sc} L${hx + 170 * sc} ${hy + 300 * sc} L${hx + 8 * sc} ${hy - 16 * sc}Z" fill="#fff0a0" opacity=".13"/><circle cx="${hx}" cy="${hy - 16 * sc}" r="${46 * sc}" fill="#fff3a0" opacity=".25"/><circle cx="${hx}" cy="${hy - 16 * sc}" r="${22 * sc}" fill="#fff6b8" opacity=".5"/><circle cx="${hx}" cy="${hy - 16 * sc}" r="${11 * sc}" fill="#fffef0" stroke="${INK}" stroke-width="${3 * sc}"/>`;
  return g; }
// the crew line. mode: far | still | walk | near | frozen | off
function kCrewLine(mode) { let s = '';
  const N = 12;
  if (mode === 'far') for (let k = N - 1; k >= 0; k--) { const sc = .16 + k * .011, u = -.2 + .12 * Math.sin(k * 1.7); s += kCrew(kX(u, sc), kYs(sc), sc, k, { frost: 0 }); }
  if (mode === 'still' || mode === 'off') for (let k = N - 1; k >= 0; k--) { const sc = .34 + k * .034, u = -.8 + .1 * (k % 3); s += kCrew(kX(u, sc), kYs(sc), sc, k, { frost: 1, off: mode === 'off' }); }
  if (mode === 'walk') for (let k = N - 1; k >= 0; k--) { const sc = .5 + k * .05 + (k ? 0 : .35), u = -.15 + .16 * Math.sin(k * 1.9) - (k ? 0 : .1); s += kCrew(kX(u, sc), kYs(sc), sc, k, { p: 'shamble', t: 1.1 + k * .37 }); }
  if (mode === 'near') for (let k = 7; k >= 0; k--) { const sc = k ? .62 + k * .13 - (k > 2 ? 0 : 0) : 1.85, sc2 = k ? Math.max(.4, 1.5 - k * .15) : 1.85, u = k ? -.55 + .3 * Math.sin(k * 2.1) : -.05; s += kCrew(kX(u, sc2), kYs(sc2) + (k ? 0 : 60), sc2, k, { p: k % 3 ? 'shamble' : 'reach', t: .8 + k * .41 }); }
  if (mode === 'frozen') for (let k = 9; k >= 0; k--) { const sc = k ? .5 + k * .1 : 1.7, u = k ? -.5 + .35 * Math.sin(k * 2.1) : -.1; s += kCrew(kX(u, sc), kYs(sc) + (k ? 0 : 50), sc, k, { p: k % 2 ? 'lunge' : 'reach', frost: 1 }); }
  return s; }
// the tunnel. o: cars (n slots), crew (mode), end: dark|snow|gate|light, temp, wind
function kTun(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#05070c"/>`;
  s += `<path d="M0 0 H1920 L1120 430 H800Z" fill="#202834" stroke="${INK}" stroke-width="8"/><path d="M0 1080 H1920 L1120 620 H800Z" fill="#2b313c" stroke="${INK}" stroke-width="8"/><path d="M0 0 L800 430 V620 L0 1080Z" fill="#2c3542" stroke="${INK}" stroke-width="8"/><path d="M1920 0 L1120 430 V620 L1920 1080Z" fill="#2c3542" stroke="${INK}" stroke-width="8"/>`;
  const end = o.end || 'dark';
  s += `<rect x="800" y="430" width="320" height="190" fill="${end === 'snow' ? '#dfe9f2' : end === 'light' ? '#fffdf0' : end === 'gate' ? '#4a4e56' : '#020306'}" stroke="${INK}" stroke-width="8"/>`;
  if (end === 'light') s += `<ellipse cx="960" cy="525" rx="380" ry="260" fill="#fffbe0" opacity=".35"/><path d="M800 620 H1120 L1500 1080 H420Z" fill="#e8f2f6" opacity=".25"/>`;
  for (let k = 1; k < 9; k++) { const u = k / 9, yy = 620 + 460 * u * u; const x0 = kWxs(yy); s += `<path d="M${x0} ${kCeil(yy)} V${yy}" stroke="#171d28" stroke-width="${3 + u * 6}" opacity=".9"/><path d="M${1920 - x0} ${kCeil(yy)} V${yy}" stroke="#171d28" stroke-width="${3 + u * 6}" opacity=".9"/>`; }
  s += `<path d="M960 560 V1080" stroke="#3a3e48" stroke-width="3" opacity=".0"/>`;
  for (let k = 0; k < 11; k++) { const sc = .22 + k * k * .0145, y0 = kYs(sc), y1 = kYs(sc * 1.22); s += `<path d="M${960 - 6 * sc} ${y0} L${960 + 6 * sc} ${y0} L${960 + 9 * sc} ${y1} L${960 - 9 * sc} ${y1}Z" fill="#c9c2a0" opacity=".55"/>`; }
  s += `<path d="M${kX(-1, .3)} ${kYs(.3)} L${kX(-1, 1.7)} ${kYs(1.7)} M${kX(1, .3)} ${kYs(.3)} L${kX(1, 1.7)} ${kYs(1.7)}" stroke="#7a7e88" stroke-width="3" opacity=".5"/>`;
  [.4, .7, 1.1].forEach((sc, i) => { const y = kYs(sc), x = kX(.97, sc); s += `<rect x="${x - 50 * sc}" y="${y - 236 * sc}" width="${100 * sc}" height="${46 * sc}" rx="${6 * sc}" fill="#1e8a46" stroke="${INK}" stroke-width="${4 * sc}"/><path d="M${x - 30 * sc} ${y - 213 * sc} h${50 * sc} l${-14 * sc} ${-12 * sc} m${14 * sc} ${12 * sc} l${-14 * sc} ${12 * sc}" stroke="#eafff0" stroke-width="${5 * sc}" fill="none"/><ellipse cx="${x}" cy="${y - 214 * sc}" rx="${120 * sc}" ry="${70 * sc}" fill="#3aff8a" opacity=".1"/>`; });
  [.3, .55, .95].forEach(sc => { const y = kYs(sc), yc = kCeil(y); [-.3, .3].forEach(u => s += `<rect x="${kX(u, sc) - 100 * sc}" y="${yc + 24 * sc}" width="${200 * sc}" height="${70 * sc}" rx="${34 * sc}" fill="#3a404c" stroke="${INK}" stroke-width="${5 * sc}"/><ellipse cx="${kX(u, sc) - 98 * sc}" cy="${yc + 59 * sc}" rx="${14 * sc}" ry="${34 * sc}" fill="#14171e" stroke="${INK}" stroke-width="${4 * sc}"/>`); });
  const cs = [.3, .4, .52, .68, .88, 1.14, 1.5], nc = o.cars == null ? 7 : o.cars;
  cs.slice(0, nc).forEach((sc, i) => { s += kCar(sc, -.6 + (i % 3) * .06, i); s += kCar(sc * 1.0, .6 - (i % 2) * .06, i + 2); });
  if (o.crew) s += kCrewLine(o.crew);
  s += `<rect width="1920" height="1080" fill="#000" opacity="${o.dim == null ? .2 : o.dim}"/>`;
  if (o.temp) s += `<rect x="1700" y="60" width="170" height="84" rx="8" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(1785, 120, 48, o.temp, '#ff7a5a', 900);
  return s; }
const kWxs = y => y >= 620 ? 800 - (y - 620) * (800 / 460) : 800;
ENV.kt0 = L => kTun(L, {}); ENV.kt1 = L => kTun(L, { crew: 'far', dim: .1 }); ENV.ktc = L => kTun(L, { crew: 'still', dim: .08 });
ENV.ktw = L => kTun(L, { crew: 'walk', dim: .02 }); ENV.ktn = L => kTun(L, { crew: 'near', dim: .0, cars: 5 });
ENV.ktf = L => kTun(L, { crew: 'frozen', dim: .0, cars: 5 }); ENV.ktf2 = L => kTun(L, { crew: 'off', dim: .05, end: 'light' });
ENV.kdawn = L => kTun(L, { end: 'light', dim: 0, cars: 7 });

// ----- Refuge Four -----
ENV.kref = L => { let s = `<rect width="1920" height="1080" fill="#38414e"/>`;
  for (let x = 0; x < 1920; x += 120) s += `<rect x="${x}" width="60" height="900" fill="#000" opacity=".07"/>`;
  s += `<rect y="900" width="1920" height="180" fill="#262c36" stroke="${INK}" stroke-width="8"/><rect width="1920" height="90" fill="#2a303a" stroke="${INK}" stroke-width="8"/><rect x="860" y="30" width="200" height="22" rx="6" fill="#5a606a"/><circle cx="1100" cy="40" r="7" fill="#e0a02a"/>`;
  [0, 1, 2].forEach(k => { const y = 250 + k * 210; s += `<rect x="70" y="${y}" width="560" height="26" fill="#6a6e76" stroke="${INK}" stroke-width="7"/><path d="M90 ${y + 26} V${y + 190} M610 ${y + 26} V${y + 190}" stroke="${INK}" stroke-width="12"/><path d="M110 ${y} q60 -44 130 -14 q80 -34 150 -8 q90 -30 190 4 V${y}Z" fill="#d8b848" stroke="${INK}" stroke-width="5"/><path d="M180 ${y - 22} l30 14 M320 ${y - 30} l26 14 M470 ${y - 24} l28 12" stroke="#fff2a8" stroke-width="5"/>`; });
  s += `<rect x="760" y="220" width="400" height="330" fill="#e8e0c8" stroke="${INK}" stroke-width="10"/>` + T(960, 268, 34, 'TEMPERATURE · KM 1.0', '#3a2a14', 900) + [0, 1, 2, 3, 4, 5].map(k => `<path d="M790 ${310 + k * 36} H1130" stroke="#8a7a5a" stroke-width="3"/>`).join('') + `<path d="M800 316 h60 M800 352 h60 M800 388 h60 M800 424 h60 M800 460 h66 M800 496 h66" stroke="#2a62b8" stroke-width="6"/><path d="M900 316 h40 M900 352 h40 M900 388 h40 M900 424 h46 M900 460 h46 M900 496 h46" stroke="#2a62b8" stroke-width="6"/>`;
  s += `<rect x="740" y="680" width="460" height="34" fill="#6a5238" stroke="${INK}" stroke-width="8"/><path d="M770 714 V900 M1170 714 V900" stroke="${INK}" stroke-width="14"/><rect x="800" y="610" width="220" height="70" rx="6" fill="#3a3e46" stroke="${INK}" stroke-width="7"/>` + [0, 1, 2, 3, 4, 5, 6].map(k => `<rect x="${812 + k * 28}" y="626" width="18" height="44" rx="4" fill="#d8a82a" stroke="${INK}" stroke-width="3"/>`).join('') + `<rect x="1060" y="648" width="70" height="32" fill="#e8e0c8" stroke="${INK}" stroke-width="4"/><path d="M1046 660 l50 -10" stroke="#2a62b8" stroke-width="8"/>`;
  s += `<rect x="1250" y="780" width="140" height="120" rx="8" fill="#4a4e56" stroke="${INK}" stroke-width="8"/><rect x="1280" y="812" width="80" height="50" fill="#2a2e36" stroke="${INK}" stroke-width="5"/>`;
  s += `<rect x="1470" y="230" width="360" height="670" rx="8" fill="#5a6672" stroke="${INK}" stroke-width="12"/><rect x="1490" y="250" width="320" height="630" fill="#6a7682" stroke="${INK}" stroke-width="6"/><rect x="1560" y="330" width="180" height="150" fill="#05070c" stroke="${INK}" stroke-width="9"/><path d="M1570 340 h160" stroke="#9fb4c8" stroke-width="4" opacity=".4"/><circle cx="1520" cy="640" r="16" fill="#c8302a" stroke="${INK}" stroke-width="6"/>` + T(1650, 560, 34, 'REFUGE 4 · KM 1.0', '#f2c230', 900);
  s += `<rect x="1400" y="470" width="60" height="100" rx="8" fill="#c8302a" stroke="${INK}" stroke-width="7"/><circle cx="1430" cy="500" r="12" fill="#2a0a08"/>` + T(1430, 600, 22, 'SOS', '#fff', 900);
  return s + `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".16"/>`; };
// ----- the two ends: o.gate (1) or snow (0); o.glow: light through cracks
function kEnd(gate, glow) { let s = `<rect width="1920" height="1080" fill="#0a0e16"/>`;
  s += `<path d="M180 1080 V430 Q180 120 960 120 Q1740 120 1740 430 V1080Z" fill="#3a4250" stroke="${INK}" stroke-width="14"/>`;
  if (gate) { s += `<path d="M260 1080 V440 Q260 200 960 200 Q1660 200 1660 440 V1080Z" fill="#6c7480" stroke="${INK}" stroke-width="12"/>`;
    for (let k = 0; k < 7; k++) s += `<path d="M${260 + k * 200} 1080 V230" stroke="${INK}" stroke-width="7" opacity=".55"/>`;
    for (let k = 0; k < 16; k++) s += `<circle cx="${300 + k * 90}" cy="${300 + (k % 2) * 8}" r="9" fill="#4a505a" stroke="${INK}" stroke-width="3"/>`;
    s += `<rect x="260" y="360" width="1400" height="80" fill="#f2c230"/>` + Array.from({ length: 22 }, (_, k) => `<path d="M${260 + k * 66} 440 l30 -80 h30 l-30 80Z" fill="#111"/>`).join('') + `<rect x="260" y="360" width="1400" height="80" fill="none" stroke="${INK}" stroke-width="8"/>` + T(960, 650, 120, 'ROAD CLOSED', '#e8e8e8', 900) + T(960, 730, 52, 'MILITARY ORDER · NO ENTRY', '#e8e8e8', 800);
    s += `<path d="M960 450 V1080" stroke="#e08a2a" stroke-width="7" opacity=".7"/><path d="M700 800 H1220" stroke="#e08a2a" stroke-width="7" opacity=".6"/>`;
    if (glow) s += `<path d="M960 450 V1080 M700 800 H1220 M520 900 V1000" stroke="#ffe08a" stroke-width="16" opacity=".5"/><path d="M960 450 V1080 M700 800 H1220" stroke="#fffbe0" stroke-width="6"/><ellipse cx="960" cy="800" rx="520" ry="300" fill="#ffd870" opacity=".08"/>`; }
  else { s += `<path d="M260 1080 V440 Q260 200 960 200 Q1660 200 1660 440 V1080Z" fill="#e6eef6" stroke="${INK}" stroke-width="12"/>`;
    for (let k = 0; k < 14; k++) s += `<path d="M${300 + rnd(k) * 1300} ${240 + rnd(k + 3) * 760} q${60 + rnd(k + 5) * 120} ${rnd(k + 9) * 40} ${120 + rnd(k) * 100} ${rnd(k + 2) * 30 - 20}" stroke="#9fc0dc" stroke-width="9" fill="none" stroke-linecap="round"/>`;
    s += `<path d="M180 430 Q180 120 960 120" stroke="#c9d8e6" stroke-width="30" fill="none"/>` + Array.from({ length: 14 }, (_, k) => `<path d="M${330 + k * 90} ${150 + Math.abs(7 - k) * 18} v${40 + rnd(k) * 60}" stroke="#bfe0f4" stroke-width="10" stroke-linecap="round"/>`).join('');
    s += `<rect x="1290" y="560" width="150" height="320" rx="10" fill="#2a2e36" stroke="${INK}" stroke-width="8"/><circle cx="1365" cy="610" r="30" fill="#c8302a" stroke="${INK}" stroke-width="6"/><circle cx="1365" cy="700" r="30" fill="#3a3a30" stroke="${INK}" stroke-width="6"/><circle cx="1365" cy="790" r="30" fill="#2a3a2a" stroke="${INK}" stroke-width="6"/>`; }
  s += `<rect y="1000" width="1920" height="80" fill="#262c36" stroke="${INK}" stroke-width="8"/>`; return s + `<rect width="1920" height="1080" fill="#000" opacity=".18"/>`; }
ENV.kgs = L => kEnd(1, 0); ENV.kgs2 = L => kEnd(1, 1); ENV.kgn = L => kEnd(0, 0);
// ----- Shaft Two (side cut-away). o.ice -----
function kShaft(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#0a0e16"/>`;
  s += `<rect x="610" y="0" width="700" height="940" fill="#2a303c" stroke="${INK}" stroke-width="12"/><rect x="690" y="0" width="540" height="940" fill="#10141c" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="880" y="0" width="160" height="64" fill="#e8f4ff" opacity=".85"/><path d="M830 64 L880 0 M1090 64 L1040 0" stroke="#fffbe0" stroke-width="10" opacity=".4"/><rect x="800" y="64" width="320" height="800" fill="#e8f4ff" opacity=".05"/>`;
  for (let k = 0; k < 24; k++) { const y = 90 + k * 36; s += `<path d="M900 ${y} h120" stroke="${o.ice ? '#cfeeff' : '#8a929c'}" stroke-width="${o.ice ? 11 : 6}" stroke-linecap="round"/>`; }
  s += `<path d="M900 80 V860 M1020 80 V860" stroke="${o.ice ? '#cfeeff' : '#8a929c'}" stroke-width="${o.ice ? 12 : 8}"/>`;
  if (o.ice) for (let k = 0; k < 18; k++) s += `<path d="M${700 + rnd(k) * 520} ${rnd(k + 5) * 800} q-10 40 0 70" stroke="#dff4ff" stroke-width="${8 + rnd(k) * 8}" stroke-linecap="round" opacity=".8"/>`;
  s += `<path d="M0 940 H1920 V1080 H0Z" fill="#2b313c" stroke="${INK}" stroke-width="10"/><path d="M0 940 H610 M1310 940 H1920" stroke="${INK}" stroke-width="8"/><rect x="0" y="780" width="610" height="160" fill="#2c3542" stroke="${INK}" stroke-width="8"/><rect x="1310" y="780" width="610" height="160" fill="#2c3542" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="1380" y="260" width="300" height="120" rx="8" fill="#e8b82a" stroke="${INK}" stroke-width="8"/>` + T(1530, 315, 34, 'SHAFT 2', '#222', 900) + T(1530, 356, 26, '310 m · KM 1.6', '#222', 800);
  return s + `<rect width="1920" height="1080" fill="#000" opacity=".15"/>`; }
ENV.ksh = L => kShaft(L, {}); ENV.ksh2 = L => kShaft(L, { ice: 1 });
// ----- fan + panel + batteries. o.on -----
function kFan(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#0a0e16"/>`;
  s += `<path d="M0 0 H1920 V220 L1700 300 H220 L0 220Z" fill="#202834" stroke="${INK}" stroke-width="10"/><path d="M0 1080 V820 L220 780 H1700 L1920 820 V1080Z" fill="#2b313c" stroke="${INK}" stroke-width="10"/>`;
  s += `<rect x="360" y="60" width="1200" height="260" rx="130" fill="#4a5260" stroke="${INK}" stroke-width="12"/><rect x="360" y="60" width="1200" height="60" rx="30" fill="#6a7482" opacity=".6"/><ellipse cx="400" cy="190" rx="52" ry="128" fill="#10131a" stroke="${INK}" stroke-width="10"/>`;
  if (o.on) { s += Array.from({ length: 6 }, (_, k) => `<path d="M400 190 L${400 + Math.cos(k * 1.05) * 30} ${190 + Math.sin(k * 1.05) * 120}" stroke="#bfc8d4" stroke-width="12" opacity=".55"/>`).join('') + `<ellipse cx="400" cy="190" rx="52" ry="128" fill="#cfeeff" opacity=".28"/>` + Array.from({ length: 12 }, (_, k) => `<path d="M${1560 + k * 20} ${120 + k * 14} h${160 + k * 20}" stroke="#e8f8ff" stroke-width="7" opacity=".6" stroke-linecap="round"/>`).join(''); }
  s += `<rect x="90" y="360" width="460" height="560" rx="14" fill="#5a6672" stroke="${INK}" stroke-width="12"/><rect x="120" y="390" width="400" height="500" fill="#6a7682" stroke="${INK}" stroke-width="6"/>` + T(320, 440, 36, 'FAN 7 · ZONE 2', '#10202c', 900);
  s += `<rect x="150" y="480" width="150" height="60" rx="6" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(225, 524, 40, o.on ? '22.0 kW' : '0.0 kW', o.on ? '#6ae0a0' : '#c8302a', 900);
  s += [0, 1, 2].map(k => `<circle cx="${190 + k * 70}" cy="610" r="18" fill="${o.on ? '#3aff8a' : '#7a2a22'}" stroke="${INK}" stroke-width="5"/>`).join('') + `<rect x="330" y="560" width="150" height="260" rx="10" fill="#2a2e36" stroke="${INK}" stroke-width="8"/><g transform="rotate(${o.on ? 30 : -30} 405 690)"><rect x="395" y="590" width="22" height="100" rx="10" fill="#e0302a" stroke="${INK}" stroke-width="6"/><circle cx="405" cy="590" r="26" fill="#e0302a" stroke="${INK}" stroke-width="6"/></g>`;
  s += [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(k => `<rect x="${660 + k * 100}" y="${830 + (k % 2) * 6}" width="84" height="64" rx="6" fill="#2a3a4a" stroke="${INK}" stroke-width="6"/><rect x="${676 + k * 100}" y="${820 + (k % 2) * 6}" width="16" height="12" fill="#c8302a"/><rect x="${712 + k * 100}" y="${820 + (k % 2) * 6}" width="16" height="12" fill="#222"/><path d="M${684 + k * 100} 820 q50 -30 ${100} 0" stroke="#f2c230" stroke-width="5" fill="none"/>`).join('');
  s += `<path d="M560 840 Q600 940 660 880" stroke="#e8a82a" stroke-width="9" fill="none"/><path d="M1690 880 Q1560 960 1400 900" stroke="#e8a82a" stroke-width="9" fill="none" opacity=".0"/>`;
  return s + `<rect width="1920" height="1080" fill="#000" opacity=".12"/>`; }
ENV.kfan = L => kFan(L, {}); ENV.kfan2 = L => kFan(L, { on: 1 });
// ----- inside a frozen car: open bonnet, battery. o.finger -----
function kCarClose(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#0a0e16"/>`;
  s += `<path d="M0 1080 V860 H1920 V1080Z" fill="#2b313c" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="260" y="560" width="1400" height="420" rx="46" fill="#3a5a4a" stroke="${INK}" stroke-width="12"/><path d="M360 560 L520 190 H1400 L1560 560Z" fill="#9db8cc" stroke="${INK}" stroke-width="12"/><path d="M360 560 L520 190 H1400 L1560 560Z" fill="#05070c" opacity=".45"/>`;
  s += `<path d="M300 540 L1620 540 L1520 330 L400 330Z" fill="#4a6a58" stroke="${INK}" stroke-width="12" opacity="0"/>`;
  const id = 'kc' + (_sb++); s += `<clipPath id="${id}"><path d="M380 548 L530 205 H1390 L1540 548Z"/></clipPath><g clip-path="url(#${id})">` + figure({ k: 'inf', x: 960, y: 980, s: 2.1, p: 'sit', f: 0, v: 2, e: 'fear' }, 0, 0, 'snight') + `<rect x="380" y="200" width="1170" height="360" fill="#dff1ff" opacity=".2"/></g>`;
  s += `<path d="M300 560 L1620 560 L1700 380 Q1700 330 1640 330 L280 330 Q220 330 220 380Z" fill="#4a6a58" stroke="${INK}" stroke-width="12" transform="translate(0 -60) rotate(0)" opacity="0"/>`;
  s += `<path d="M280 570 L1640 570 L1600 300 Q1596 260 1540 262 L380 262 Q324 260 320 300Z" fill="#3a5a4a" stroke="${INK}" stroke-width="12" opacity="0"/>`;
  s += `<rect x="360" y="610" width="1200" height="320" rx="30" fill="#10141c" stroke="${INK}" stroke-width="10"/><rect x="420" y="660" width="380" height="200" rx="10" fill="#2a3a4a" stroke="${INK}" stroke-width="8"/><rect x="450" y="640" width="70" height="36" fill="#c8302a" stroke="${INK}" stroke-width="5"/><rect x="700" y="640" width="70" height="36" fill="#222" stroke="${INK}" stroke-width="5"/>` + T(610, 780, 50, '12 V · 60 Ah', '#9fc0dc', 900) + `<path d="M440 676 q-10 30 8 50 M740 680 q8 24 -6 44" stroke="#eaf6ff" stroke-width="12" fill="none" stroke-linecap="round"/>` + `<path d="M860 700 H1480 M860 760 H1480 M860 820 H1480" stroke="#232a36" stroke-width="9"/><circle cx="1240" cy="780" r="90" fill="#1a2028" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M150 590 L1770 590 L1700 250 L220 250Z" fill="none"/><path d="M200 330 L1720 330 L1780 150 L140 150Z" fill="#3a5a4a" stroke="${INK}" stroke-width="12" opacity="0"/>`;
  s += `<path d="M180 600 L1740 600 L1860 100 L60 100Z" fill="#4a6a58" stroke="${INK}" stroke-width="12" opacity="0"/>`;
  s += `<path d="M100 640 L1820 640 L1700 110 L220 110Z" fill="none"/>`;
  s += `<path d="M160 560 L1760 560 L1860 80 L60 80Z" fill="#3a5a4a" stroke="${INK}" stroke-width="12" opacity="0"/>`;
  s += `<path d="M1500 570 L1830 330 L1830 220 L1480 520Z" fill="#46664f" stroke="${INK}" stroke-width="12"/>`;
  if (o.finger) s += `<rect x="560" y="880" width="800" height="160" rx="40" fill="#14181f" stroke="${INK}" stroke-width="8" opacity="0"/><circle cx="1300" cy="830" r="64" fill="#8a929c" stroke="${INK}" stroke-width="10" opacity="0"/>` + `<g transform="translate(1290 880)"><rect x="-90" y="0" width="180" height="70" rx="30" fill="#aeb7bf" stroke="${INK}" stroke-width="8"/><rect x="-20" y="-80" width="34" height="100" rx="16" fill="#aeb7bf" stroke="${INK}" stroke-width="8"/><path d="M-90 20 q-20 30 -4 50" stroke="#eaf6ff" stroke-width="8" fill="none"/></g>` + `<rect x="1640" y="60" width="190" height="90" rx="10" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(1735, 125, 52, '−10.4°', '#ff7a5a', 900);
  return s + `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".18"/>`; }
ENV.kcar = L => kCarClose(L, {}); ENV.kcar2 = L => kCarClose(L, { finger: 1 });
// ----- Anders close-ups -----
function kFace(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#06080e"/><path d="M0 0 L760 400 V640 L0 1080Z" fill="#1a212c"/><path d="M1920 0 L1160 400 V640 L1920 1080Z" fill="#1a212c"/><path d="M0 1080 H1920 L1160 640 H760Z" fill="#20262f"/>`;
  s += `<path d="M0 560 L760 600 M1920 560 L1160 600" stroke="#101620" stroke-width="40" opacity=".6"/>`;
  const sc = o.sc || 3.3, x = o.x || 700, y = o.y || 1186;
  s += kCrew(x, y, sc, 3, { p: o.p || 'still', f: 0, frost: 1, off: o.off });
  if (o.ring) s += `<ellipse cx="${x + 30 * sc}" cy="${y - 248 * sc}" rx="${60 * sc}" ry="${22 * sc}" fill="#bfe8ff" opacity=".35"/>`;
  if (o.frost) s += `<rect width="1920" height="1080" fill="#e8f6ff" opacity=".16"/>`;
  return s; }
ENV.kface = L => kFace(L, {}); ENV.kface2 = L => kFace(L, { sc: 5.2, x: 520, y: 1700, ring: 1 }); ENV.kface3 = L => kFace(L, { p: 'reach', frost: 1 }); ENV.kface4 = L => kFace(L, { off: 1, frost: 1 }) + `<g transform="translate(1000 420)"><circle r="48" fill="#4a4e56" stroke="${INK}" stroke-width="8"/><circle r="22" fill="#2a2e36"/></g><ellipse cx="930" cy="470" rx="46" ry="34" fill="#c8302a" stroke="${INK}" stroke-width="7"/><ellipse cx="1080" cy="480" rx="46" ry="34" fill="#c8302a" stroke="${INK}" stroke-width="7"/>`;

// ----- fx: cold wind streaks, chasing beams, SOS blink -----
const _fxS18 = fxSVG;
fxSVG = function (shot, lt, p, t, front) { let s = _fxS18(shot, lt, p, t, front); const f = shot.fx || [], has = k => f.includes(k);
  if (front && has('kwind')) for (let k = 0; k < 34; k++) { const q = ((t * 1.5 + k * .061) % 1), a = rnd(k) * 6.283, r0 = 60 + q * 900 * (.5 + rnd(k + 3)), x = 960 + Math.cos(a) * r0 * 1.7, y = 540 + Math.sin(a) * r0 * .9, d = 60 + q * 160; s += `<path d="M${x} ${y} l${Math.cos(a) * d * 1.7} ${Math.sin(a) * d * .9}" stroke="#eaf8ff" stroke-width="${3 + q * 6}" stroke-linecap="round" opacity="${.7 * Math.min(1, q * 4) * (1 - q * .5)}"/>`; }
  if (!front && has('kbeams')) for (let k = 0; k < 12; k++) { const q = Math.min(1, .15 + lt * .12 + k * .01), sx = 960 + (rnd(k) - .5) * 160 * q, sy = 560 - 20 * q + (k % 3) * 8; s += `<circle cx="${sx}" cy="${sy}" r="${6 + q * 14}" fill="#fff6b8" opacity=".55"/><circle cx="${sx}" cy="${sy}" r="${2 + q * 5}" fill="#fffef0"/>`; }
  if (!front && has('ksos')) { const seq = [1, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 0, 1, 0, 0, 0], on = seq[Math.floor(t * 3.2) % seq.length]; if (on) s += `<circle cx="960" cy="800" r="150" fill="#fff6b8" opacity=".5"/><circle cx="960" cy="800" r="46" fill="#fffef0"/>`; }
  return s; };

// ================= S2E20 — THE KALLMARK SILVER MINE =================
// people: OVE (68, retired foreman, grey cap, white beard), HANNE (31, pregnant guide, green parka, cream beanie, braid), GUNNAR (17, apprentice, hi-vis jacket, black beanie)
const _torsoT20 = torso, _hatT20 = hat;
torso = function (kind, v, ps) { const n = ps.neck, h = ps.hip;
  if (kind === 'ove') return P(`M${n[0] - 40} ${n[1] + 4} L${n[0] + 40} ${n[1] + 4} L${h[0] + 46} ${h[1] + 26} L${h[0] - 46} ${h[1] + 26}Z`, '#6a5a48', 5) + `<path d="M${n[0]} ${n[1] + 8} L${h[0]} ${h[1] + 24}" stroke="#2a2218" stroke-width="5"/>` + [0, 1, 2].map(k => `<circle cx="${n[0] + 12}" cy="${n[1] + 28 + k * ((h[1] - n[1]) / 3.4)}" r="5" fill="#2a2218"/>`).join('') + `<path d="M${n[0] - 28} ${n[1] + 4} Q${n[0]} ${n[1] - 12} ${n[0] + 28} ${n[1] + 4}" stroke="#b8322a" stroke-width="12" fill="none"/>`;
  if (kind === 'hanne') return P(`M${n[0] - 32} ${n[1] + 4} L${n[0] + 32} ${n[1] + 4} L${h[0] + 44} ${h[1] + 34} L${h[0] - 44} ${h[1] + 34}Z`, '#3a7a4a', 5) + `<ellipse cx="${n[0] + 22}" cy="${(n[1] + h[1]) / 2 + 22}" rx="40" ry="34" fill="#3f8650" stroke="${INK}" stroke-width="5"/><path d="M${n[0]} ${n[1] + 8} L${n[0] - 4} ${n[1] + 40}" stroke="#1a4a2a" stroke-width="5"/><path d="M${n[0] - 30} ${n[1] + 4} Q${n[0]} ${n[1] - 12} ${n[0] + 30} ${n[1] + 4}" stroke="#e8dcc0" stroke-width="12" fill="none"/>`;
  if (kind === 'gunnar') return P(`M${n[0] - 30} ${n[1] + 4} L${n[0] + 30} ${n[1] + 4} L${h[0] + 36} ${h[1] + 26} L${h[0] - 36} ${h[1] + 26}Z`, '#e8c020', 5) + `<path d="M${n[0] - 34} ${h[1] - 4} H${n[0] + 34} M${n[0] - 33} ${n[1] + 30} H${n[0] + 33}" stroke="#d8d8d0" stroke-width="8"/>`;
  return _torsoT20(kind, v, ps); };
hat = function (kind, v, e) {
  if (kind === 'ove') return `<path d="M-58 -20 Q-60 -76 0 -78 Q60 -76 58 -20Z" fill="#5a5f66" stroke="${INK}" stroke-width="5"/><path d="M-60 -22 H72 Q84 -14 70 -8 H-60Z" fill="#4a4f56" stroke="${INK}" stroke-width="5"/>` + (e === 'back' ? '' : `<path d="M-34 22 Q-30 60 0 66 Q30 60 34 22 Q16 40 0 30 Q-16 40 -34 22Z" fill="#f2f0ea" stroke="${INK}" stroke-width="4"/>`);
  if (kind === 'hanne') return `<path d="M-52 -10 Q-56 -74 0 -76 Q56 -74 52 -10 Q0 -26 -52 -10Z" fill="#e8dcc0" stroke="${INK}" stroke-width="5"/><rect x="-54" y="-24" width="108" height="15" rx="7" fill="#cfc2a0" stroke="${INK}" stroke-width="4"/>` + (e === 'back' ? '' : `<path d="M-46 8 q-12 40 -2 78 q10 8 18 -4 q-6 -34 -2 -70Z" fill="#6a3a22" stroke="${INK}" stroke-width="4"/>`);
  if (kind === 'gunnar') return `<path d="M-52 -10 Q-56 -72 0 -74 Q56 -72 52 -10Z" fill="#1c1c22" stroke="${INK}" stroke-width="5"/><rect x="-54" y="-22" width="108" height="14" rx="7" fill="#2a2a32" stroke="${INK}" stroke-width="4"/>`;
  return _hatT20(kind, v, e); };

// a frozen miner: denim overalls, yellow hard hat + lamp. (x,y)=feet. o: f, p, t, frost, off, jonas
function nMiner(x, y, sc, k, o = {}) { const f = o.f == null ? (k % 2) : o.f, p = o.p || 'still', fl = f ? -1 : 1;
  let g = figure({ k: 'inf', x, y, s: sc, p, f, v: k % 6, e: 'fear' }, o.t || 0, o.t ? o.t * .3 : 0, 'snight');
  g += `<path d="M${x - 38 * sc} ${y - 182 * sc} L${x + 38 * sc} ${y - 182 * sc} L${x + 44 * sc} ${y - 74 * sc} L${x - 44 * sc} ${y - 74 * sc}Z" fill="${o.jonas ? '#b8501a' : '#34507c'}" stroke="${INK}" stroke-width="${4 * sc}" opacity=".95"/><path d="M${x - 40 * sc} ${y - 118 * sc} H${x + 42 * sc}" stroke="#d8d4c0" stroke-width="${6 * sc}" opacity=".7"/>`;
  const hx = x + 22 * sc * fl, hy = y - 240 * sc;
  g += `<path d="M${hx - 50 * sc} ${hy + 6 * sc} Q${hx - 50 * sc} ${hy - 52 * sc} ${hx} ${hy - 54 * sc} Q${hx + 50 * sc} ${hy - 52 * sc} ${hx + 50 * sc} ${hy + 6 * sc}Z" fill="${o.jonas ? '#e8641a' : '#e8b820'}" stroke="${INK}" stroke-width="${5 * sc}"/><rect x="${hx - 58 * sc}" y="${hy + 2 * sc}" width="${116 * sc}" height="${10 * sc}" rx="${5 * sc}" fill="${o.jonas ? '#c8501a' : '#c89a18'}" stroke="${INK}" stroke-width="${4 * sc}"/>`;
  if (o.frost) g += `<g opacity=".16"><ellipse cx="${x}" cy="${y - 140 * sc}" rx="${62 * sc}" ry="${190 * sc}" fill="#dff1ff"/></g>`;
  if (o.off) g += `<circle cx="${hx}" cy="${hy - 22 * sc}" r="${11 * sc}" fill="#4a4e56" stroke="${INK}" stroke-width="${3 * sc}"/>`;
  else g += `<path d="M${hx - 8 * sc} ${hy - 22 * sc} L${hx - 160 * sc} ${hy + 290 * sc} L${hx + 160 * sc} ${hy + 290 * sc} L${hx + 8 * sc} ${hy - 22 * sc}Z" fill="#fff0a0" opacity=".12"/><circle cx="${hx}" cy="${hy - 22 * sc}" r="${40 * sc}" fill="#fff3a0" opacity=".25"/><circle cx="${hx}" cy="${hy - 22 * sc}" r="${11 * sc}" fill="#fffef0" stroke="${INK}" stroke-width="${3 * sc}"/>`;
  return g; }
// the gallery: perspective like the tunnel. o: miners (far|rows|near|frozenrows), temp, snowend
function nGal(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#05070c"/>`;
  s += `<path d="M0 0 H1920 L1120 430 H800Z" fill="#232a34" stroke="${INK}" stroke-width="8"/><path d="M0 1080 H1920 L1120 620 H800Z" fill="#2e333c" stroke="${INK}" stroke-width="8"/><path d="M0 0 L800 430 V620 L0 1080Z" fill="#323944" stroke="${INK}" stroke-width="8"/><path d="M1920 0 L1120 430 V620 L1920 1080Z" fill="#323944" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 0; k < 16; k++) s += `<path d="M${rnd(k) * 700} ${rnd(k + 4) * 1000} l${60 + rnd(k + 2) * 120} ${-20 + rnd(k + 7) * 50}" stroke="#1a1f28" stroke-width="${4 + rnd(k) * 6}" opacity=".5"/><path d="M${1920 - rnd(k + 9) * 700} ${rnd(k + 6) * 1000} l${-60 - rnd(k + 3) * 120} ${-20 + rnd(k + 8) * 50}" stroke="#1a1f28" stroke-width="${4 + rnd(k) * 6}" opacity=".5"/>`;
  s += `<rect x="800" y="430" width="320" height="190" fill="${o.snowend ? '#cfe0ee' : '#020306'}" stroke="${INK}" stroke-width="8"/>`;
  for (let k = 8; k >= 1; k--) { const u = k / 9, yy = 620 + 460 * u * u, x0 = kWxs(yy), cy = kCeil(yy), w = 5 + u * 16;
    s += `<path d="M${x0} ${yy} V${cy + 10} H${1920 - x0} V${yy}" stroke="#5a3e22" stroke-width="${w}" fill="none"/><path d="M${x0 + w * .6} ${yy} V${cy + 10 + w}" stroke="#7a5a34" stroke-width="${w * .25}" opacity=".8"/>`;
    s += `<path d="M${x0 + w} ${cy + w + 6} l${18 + u * 40} ${24 + u * 60} M${1920 - x0 - w} ${cy + w + 6} l${-18 - u * 40} ${24 + u * 60}" stroke="#4a3220" stroke-width="${w * .7}" stroke-linecap="round"/>`;
    if (o.ice) s += `<path d="M${x0 + 30 * u} ${cy + w} v${14 + u * 40} M${960 - 120 * u} ${cy + w} v${10 + u * 30} M${960 + 160 * u} ${cy + w} v${12 + u * 36}" stroke="#d8f0ff" stroke-width="${3 + u * 5}" stroke-linecap="round" opacity=".8"/>`; }
  const rl = [-.16, .16];
  rl.forEach(u => s += `<path d="M${kX(u, .3)} ${kYs(.3)} L${kX(u, 1.9)} ${kYs(1.9)}" stroke="#8a8f98" stroke-width="7"/>`);
  for (let k = 0; k < 16; k++) { const sc = .26 + k * k * .0085, y = kYs(sc); s += `<path d="M${kX(-.26, sc)} ${y} L${kX(.26, sc)} ${y}" stroke="#4a3622" stroke-width="${3 + sc * 7}" stroke-linecap="round"/>`; }
  const mode = o.miners;
  if (mode === 'far') for (let k = 13; k >= 0; k--) { const sc = .2 + k * .018, u = (k % 2 ? .5 : -.5) + .06 * Math.sin(k * 1.7); s += nMiner(kX(u, sc), kYs(sc), sc, k, { frost: 0, p: 'still', jonas: k === 5 }); }
  if (mode === 'rows') for (let k = 13; k >= 0; k--) { const sc = .34 + k * .065, u = (k % 2 ? .62 : -.62) + .05 * Math.sin(k * 1.9); s += nMiner(kX(u, sc), kYs(sc), sc, k, { frost: 1, p: k % 3 ? 'still' : 'reach', jonas: k === 5, off: k % 4 === 3 }); }
  if (mode === 'near') for (let k = 7; k >= 0; k--) { const sc = 1.0 + k * .12, u = (k % 2 ? .55 : -.55); s += nMiner(kX(u, Math.min(sc, 1.9)), kYs(Math.min(sc, 1.9)) + 30, Math.min(sc, 1.9), k, { frost: 1, p: 'lunge', t: o.t || 0 }); }
  if (mode === 'wake') for (let k = 11; k >= 0; k--) { const sc = .4 + k * .08, u = (k % 2 ? .45 : -.45) + .1 * Math.sin(k * 1.9); s += nMiner(kX(u, sc), kYs(sc), sc, k, { p: 'shamble', t: .9 + k * .37 }); }
  s += `<rect width="1920" height="1080" fill="#000" opacity="${o.dim == null ? .15 : o.dim}"/>`;
  if (o.temp) s += `<rect x="1700" y="60" width="170" height="84" rx="8" fill="#10201a" stroke="${INK}" stroke-width="6"/>` + T(1785, 120, 48, o.temp, '#ff7a5a', 900);
  return s; }
ENV.mgal = L => nGal(L, { ice: 1 }); ENV.mgalf = L => nGal(L, { miners: 'rows', ice: 1, dim: .05 }); ENV.mgalfar = L => nGal(L, { miners: 'far', ice: 1, dim: .1 });
ENV.mgaln = L => nGal(L, { miners: 'near', ice: 1, dim: 0 }); ENV.mgalw = L => nGal(L, { miners: 'wake', ice: 1, dim: 0 });
// ----- the portal, outside, night. o: deep (snow in the gap), wide (dug), storm, miners, dawn, cat -----
function nPortal(L, o = {}) { const dawn = o.dawn; let s = `<defs><linearGradient id="mpg${_sb}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${dawn ? '#6a86b8' : '#0a1226'}"/><stop offset="1" stop-color="${dawn ? '#f0c8a0' : '#2a3a5a'}"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#mpg${_sb++})"/>`;
  if (!dawn) for (let k = 0; k < 40; k++) s += `<circle cx="${rnd(k) * 1920}" cy="${rnd(k + 3) * 460}" r="${1.5 + rnd(k + 5) * 3}" fill="#fff" opacity=".7"/>`;
  s += `<path d="M0 560 L380 300 L620 440 L1000 150 L1420 420 L1700 300 L1920 480 V1080 H0Z" fill="${dawn ? '#aab8d0' : '#1c2840'}" stroke="${INK}" stroke-width="8"/><path d="M0 760 Q500 620 960 700 T1920 680 V1080 H0Z" fill="${dawn ? '#e8f0f8' : '#c8d6e6'}" stroke="${INK}" stroke-width="8"/>`;
  s += `<path d="M380 1080 V420 Q380 250 960 250 Q1540 250 1540 420 V1080Z" fill="#3a4250" stroke="${INK}" stroke-width="12"/><path d="M520 1000 V470 Q520 360 960 360 Q1400 360 1400 470 V1000Z" fill="#05070c" stroke="${INK}" stroke-width="10"/>`;
  s += `<path d="M520 470 H1400 M520 560 H1400" stroke="#5a3e22" stroke-width="0"/><rect x="500" y="440" width="40" height="560" fill="#6a4a2a" stroke="${INK}" stroke-width="9"/><rect x="1380" y="440" width="40" height="560" fill="#6a4a2a" stroke="${INK}" stroke-width="9"/><rect x="470" y="400" width="980" height="56" fill="#7a5a34" stroke="${INK}" stroke-width="9"/>`;
  s += `<path d="M470 400 q60 -30 130 -10 q80 -26 150 -6 q90 -24 190 0 q100 -22 200 4 q90 -14 150 6 q60 -14 100 6 V412 H470Z" fill="#eef4fa" stroke="${INK}" stroke-width="6"/>` + Array.from({ length: 9 }, (_, k) => `<path d="M${520 + k * 100} 452 v${24 + rnd(k) * 40}" stroke="#d8f0ff" stroke-width="9" stroke-linecap="round"/>`).join('');
  s += `<rect x="640" y="300" width="640" height="76" rx="8" fill="#e8dcc0" stroke="${INK}" stroke-width="8"/>` + T(960, 340, 30, 'KALLMARK SILVER MINE · 1884', '#3a2a14', 900) + T(960, 366, 19, 'MUSEUM · NIGHT ENTRANCE', '#5a4a34', 800);
  s += `<path d="M900 1000 L952 440 M1020 1000 L968 440" stroke="#7a7e88" stroke-width="7" opacity=".7"/>` + Array.from({ length: 10 }, (_, k) => { const y = 980 - k * 56, w = 110 - k * 9; return `<path d="M${960 - w} ${y} H${960 + w}" stroke="#5a4028" stroke-width="${8 - k * .5}" stroke-linecap="round"/>`; }).join('');
  if (o.miners) { for (let k = 6; k >= 0; k--) { const sc = .78 - k * .085, y = 1010 - k * 58, x = 960 + (k % 2 ? 190 : -190) * (sc / .78) + (k % 3) * 14; s += nMiner(x, y, sc, k, { frost: 1, jonas: k === 2, p: 'still' }); } s += `<path d="M960 540 L700 1000 H1220Z" fill="#fff0a0" opacity=".06"/>`; }
  const snow = o.deep ? 1 : 0;
  if (snow) s += `<path d="M500 1010 Q520 700 760 640 Q960 560 1160 640 Q1380 700 1420 1010Z" fill="#f2f8fc" stroke="${INK}" stroke-width="9"/><path d="M820 700 Q960 640 1100 700" stroke="#c8dcee" stroke-width="12" fill="none" opacity=".7"/>` + (o.deep === 2 ? `<path d="M500 1010 V420 Q640 380 760 420 Q900 380 1040 420 Q1180 384 1300 424 Q1380 400 1420 420 V1010Z" fill="#f2f8fc" stroke="${INK}" stroke-width="9"/>` + Array.from({ length: 8 }, (_, k) => `<path d="M${540 + k * 110} ${480 + rnd(k) * 360} q50 ${-20 + rnd(k + 3) * 40} 100 0" stroke="#c8dcee" stroke-width="9" fill="none" stroke-linecap="round"/>`).join('') : '') + (o.deep === 1 ? `<path d="M900 1000 Q930 880 960 860 Q990 880 1020 1000Z" fill="#05070c" stroke="${INK}" stroke-width="8"/>` : '');
  s += `<path d="M0 940 Q480 860 960 930 T1920 900 V1080 H0Z" fill="#f4f8fc" stroke="${INK}" stroke-width="9"/>`;
  if (o.storm) s += `<rect width="1920" height="1080" fill="#9fb4c8" opacity=".25"/>`;
  if (o.cat) s += `<g transform="translate(1500 800)"><rect x="-150" y="-80" width="300" height="110" rx="22" fill="#e87a1a" stroke="${INK}" stroke-width="9"/><rect x="-60" y="-150" width="150" height="80" rx="14" fill="#9fc8e8" stroke="${INK}" stroke-width="8"/><rect x="-170" y="20" width="340" height="40" rx="18" fill="#2a2e36" stroke="${INK}" stroke-width="8"/><circle cx="110" cy="-30" r="14" fill="#fff6b8"/></g>`;
  return s + `<rect width="1920" height="1080" fill="#0a1a3a" opacity="${dawn ? 0 : .14}"/>`; }
ENV.mport = L => nPortal(L, {}); ENV.mportd = L => nPortal(L, { deep: 1 }); ENV.mportx = L => nPortal(L, { deep: 2, storm: 1 }); ENV.mportm = L => nPortal(L, { miners: 1 });
ENV.mportdawn = L => nPortal(L, { dawn: 1, cat: 1 });
// ----- the lamp room (camp) -----
ENV.mcamp = L => { let s = `<rect width="1920" height="1080" fill="#3a4350"/>`;
  for (let x = 0; x < 1920; x += 140) s += `<rect x="${x}" width="70" height="900" fill="#000" opacity=".07"/>`;
  s += `<rect y="900" width="1920" height="180" fill="#262c36" stroke="${INK}" stroke-width="8"/><rect width="1920" height="80" fill="#2a303a" stroke="${INK}" stroke-width="8"/><rect x="900" y="30" width="190" height="20" rx="6" fill="#5a606a"/><circle cx="1120" cy="40" r="7" fill="#9fd8ff"/>`;
  s += `<path d="M0 220 H1920" stroke="#5a3e22" stroke-width="16"/><path d="M200 80 V900 M1000 80 V900 M1800 80 V900" stroke="#5a3e22" stroke-width="30"/>`;
  s += `<rect x="1180" y="260" width="560" height="380" fill="#e8e0c8" stroke="${INK}" stroke-width="10"/>` + T(1460, 330, 44, 'NEVER KNOCK BACK', '#8a1a14', 900) + T(1460, 400, 44, 'NEVER DIG', '#8a1a14', 900) + T(1460, 470, 24, 'O. LUND · FOREMAN · 1989', '#5a4a34', 800) + `<path d="M1210 500 H1710" stroke="#8a1a14" stroke-width="5"/>` + T(1460, 560, 26, 'KEEP THE PORTAL OPEN', '#3a2a14', 800);
  s += [0, 1].map(k => `<rect x="${80 + k * 500}" y="${660 - k * 0}" width="430" height="30" fill="#6a6e76" stroke="${INK}" stroke-width="7"/><path d="M100 ${690} V900 M${470 + k * 500} 690 V900" stroke="${INK}" stroke-width="11"/><path d="M${120 + k * 500} 660 q60 -40 130 -14 q80 -30 150 -6 q60 -16 100 10 V660Z" fill="${k ? '#b8c0c8' : '#7a9a8a'}" stroke="${INK}" stroke-width="5"/>`).join('');
  s += `<rect x="640" y="400" width="160" height="200" rx="6" fill="#4a4e56" stroke="${INK}" stroke-width="7"/>` + [0, 1, 2].map(k => `<rect x="${662 + k * 44}" y="${430}" width="30" height="64" rx="10" fill="#8ac8e8" stroke="${INK}" stroke-width="4"/>`).join('') + T(720, 550, 26, 'ICE', '#d8f0ff', 900);
  s += `<rect x="260" y="250" width="300" height="130" rx="8" fill="#2a2e36" stroke="${INK}" stroke-width="8"/>` + T(410, 310, 38, 'LAMP ROOM', '#f2c230', 900) + T(410, 355, 30, '−14°C', '#ff7a5a', 900);
  return s + `<rect width="1920" height="1080" fill="#0a1a3a" opacity=".16"/>`; };
// ----- the plug (rockfall) and what is behind it. o: hole, open, frozen -----
function nPlug(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#05070c"/>`;
  s += `<path d="M0 0 H1920 L1500 240 H420Z" fill="#232a34" stroke="${INK}" stroke-width="8"/><path d="M0 1080 H1920 L1500 840 H420Z" fill="#2e333c" stroke="${INK}" stroke-width="8"/><path d="M0 0 L420 240 V840 L0 1080Z" fill="#323944" stroke="${INK}" stroke-width="8"/><path d="M1920 0 L1500 240 V840 L1920 1080Z" fill="#323944" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="420" y="240" width="1080" height="600" fill="${o.open ? '#0a0c12' : '#3a3f48'}" stroke="${INK}" stroke-width="10"/>`;
  if (o.open || o.frozen) { for (let k = 0; k < 18; k++) { const row = Math.floor(k / 6), col = k % 6, sc = .55 - row * .1; s += nMiner(540 + col * 170 + row * 40, 760 - row * 90, sc * 1.3, k, { frost: o.frozen ? 1 : 0, p: o.frozen ? 'lunge' : 'shamble', t: o.frozen ? 0 : .9 + k * .3, off: k % 3 === 0 }); } }
  const rocks = [[560, 700, 190], [780, 760, 230], [1020, 730, 210], [1250, 770, 200], [700, 560, 170], [940, 520, 190], [1180, 580, 180], [840, 380, 150], [1060, 360, 150], [620, 400, 120], [1300, 420, 130]];
  if (!o.open) rocks.forEach((r, i) => s += `<ellipse cx="${r[0]}" cy="${r[1]}" rx="${r[2]}" ry="${r[2] * .62}" fill="${['#4a4f58', '#565c66', '#3f444d'][i % 3]}" stroke="${INK}" stroke-width="8"/>`);
  else { s += `<path d="M420 840 Q520 760 640 840Z M1500 840 Q1380 740 1260 840Z" fill="#4a4f58" stroke="${INK}" stroke-width="8"/>`; }
  if (o.hole && !o.open) s += `<ellipse cx="960" cy="640" rx="64" ry="48" fill="#020306" stroke="${INK}" stroke-width="8"/>`;
  if (!o.open && !o.frozen) { s += `<g opacity=".7"><circle cx="960" cy="600" r="6" fill="#d8d4c8"/><circle cx="1000" cy="640" r="5" fill="#d8d4c8"/></g>`; }
  if (o.hand) s += `<g transform="translate(1180 560) rotate(-12)"><rect x="-44" y="-30" width="88" height="70" rx="26" fill="#d8dde2" stroke="${INK}" stroke-width="7"/>` + [-30, -10, 10, 30].map(x => `<rect x="${x - 7}" y="-72" width="14" height="52" rx="7" fill="#d8dde2" stroke="${INK}" stroke-width="5"/>`).join('') + `</g>`;
  s += `<rect x="1480" y="620" width="260" height="120" rx="8" fill="#e8dcc0" stroke="${INK}" stroke-width="8"/>` + T(1610, 665, 26, 'NO DIGGING', '#8a1a14', 900) + T(1610, 705, 22, 'BEYOND THIS POINT', '#3a2a14', 800);
  return s + `<rect width="1920" height="1080" fill="#000" opacity=".12"/>`; }
ENV.mplug = L => nPlug(L, {}); ENV.mplugh = L => nPlug(L, { hole: 1 }); ENV.mplugo = L => nPlug(L, { open: 1 }); ENV.mplugf = L => nPlug(L, { open: 1, frozen: 1 }); ENV.mplugk = L => nPlug(L, { hand: 1 });
// ----- rescue chamber door -----
ENV.mchamb = L => { let s = `<rect width="1920" height="1080" fill="#0a0e16"/><path d="M0 0 L520 300 V820 L0 1080Z" fill="#2c3542" stroke="${INK}" stroke-width="8"/><path d="M1920 0 L1400 300 V820 L1920 1080Z" fill="#2c3542" stroke="${INK}" stroke-width="8"/><path d="M0 1080 H1920 L1400 820 H520Z" fill="#2b313c" stroke="${INK}" stroke-width="8"/>`;
  s += `<rect x="520" y="260" width="880" height="560" rx="30" fill="#6a7c8a" stroke="${INK}" stroke-width="14"/><rect x="560" y="300" width="800" height="480" rx="20" fill="#5a6c7a" stroke="${INK}" stroke-width="8"/><circle cx="960" cy="520" r="120" fill="#4a5a68" stroke="${INK}" stroke-width="12"/><circle cx="960" cy="520" r="20" fill="#8a9aa8" stroke="${INK}" stroke-width="7"/>` + [0, 1, 2, 3].map(k => `<path d="M960 520 L${960 + Math.cos(k * 1.5708) * 112} ${520 + Math.sin(k * 1.5708) * 112}" stroke="#8a9aa8" stroke-width="16" stroke-linecap="round"/>`).join('');
  s += `<rect x="840" y="330" width="240" height="90" rx="12" fill="#e8b82a" stroke="${INK}" stroke-width="8"/>` + T(960, 392, 44, 'RESCUE 2', '#222', 900) + `<circle cx="1260" cy="420" r="52" fill="#10201a" stroke="${INK}" stroke-width="8"/>` + T(1260, 435, 34, '0.4', '#e8c24a', 900) + T(1260, 520, 22, 'AIR · BAR', '#e8f0f8', 800);
  return s + `<rect width="1920" height="1080" fill="#000" opacity=".18"/>`; };
// ----- frozen miner close-up (Jonas). o: ring, finger -----
function nFace(L, o = {}) { let s = `<rect width="1920" height="1080" fill="#06080e"/><path d="M0 0 L760 400 V640 L0 1080Z" fill="#1c232e"/><path d="M1920 0 L1160 400 V640 L1920 1080Z" fill="#1c232e"/><path d="M0 1080 H1920 L1160 640 H760Z" fill="#20262f"/>`;
  const sc = o.sc || 3.3, x = o.x || 900, y = o.y || 1220;
  s += nMiner(x, y, sc, 5, { p: o.p || 'still', f: 0, frost: 1, jonas: 1, off: o.off });
  if (o.ring) s += `<g transform="translate(1380 840)"><rect x="-70" y="-30" width="140" height="80" rx="34" fill="#aeb7bf" stroke="${INK}" stroke-width="8"/><rect x="-30" y="-110" width="34" height="100" rx="16" fill="#aeb7bf" stroke="${INK}" stroke-width="8" transform="rotate(${o.finger ? -18 : 0} -13 -10)"/><ellipse cx="-13" cy="-40" rx="22" ry="8" fill="none" stroke="#f2c230" stroke-width="9"/></g>`;
  s += `<rect width="1920" height="1080" fill="#e8f6ff" opacity=".12"/>`; return s; }
ENV.mface = L => nFace(L, {}); ENV.mface2 = L => nFace(L, { ring: 1 }); ENV.mface3 = L => nFace(L, { ring: 1, finger: 1, p: 'reach' });

// ----- the pickaxe in YOU's hand (a.pick) -----
const _figP20 = figure;
figure = function (a, t, lt, light) { let r = _figP20(a, t, lt, light);
  if (a.pick && a.k === 'you') { const ps = poseOf(a.p, lt + (a.x % 7) * .37, 'you'), h = ps.arms[1][2];
    const pk = `<g transform="translate(${h[0]},${h[1]}) rotate(${a.p === 'push' ? 28 : -34})"><path d="M-10 90 L10 -120" stroke="${INK}" stroke-width="22" stroke-linecap="round"/><path d="M-10 90 L10 -120" stroke="#8a5a2e" stroke-width="13" stroke-linecap="round"/><path d="M-70 -118 Q10 -170 92 -112" stroke="${INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M-70 -118 Q10 -170 92 -112" stroke="#9aa4ae" stroke-width="12" fill="none" stroke-linecap="round"/></g>`;
    r = r.replace(/<\/g>$/, pk + '</g>'); }
  return r; };
