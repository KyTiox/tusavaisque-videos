// "Le bébé pigeon" — test style cartoon 2D dans monde 3D (Le Savoir Facile). 30 fps, voix tight 34.69 s.
export const FPS = 30, TOTAL = 1041, DECK = 6;
export const SHOTS = [
  { id: 'hook', a: 0, b: 139, light: 'day' },
  { id: 'search', a: 140, b: 311, light: 'day' },
  { id: 'lookup', a: 312, b: 383, light: 'day' },
  { id: 'cliff', a: 384, b: 468, light: 'day' },
  { id: 'nest', a: 469, b: 561, light: 'day' },
  { id: 'teube', a: 562, b: 624, light: 'day' },
  { id: 'feed', a: 625, b: 747, light: 'day' },
  { id: 'grow', a: 748, b: 867, light: 'day' },
  { id: 'crowd', a: 868, b: 961, light: 'day' },
  { id: 'end', a: 962, b: 1040, light: 'golden' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const ramp = (f, a, b) => clamp((f - a) / (b - a));
const NEST = [-6, DECK - 0.95 + 0.225, 2.05];
const GER_DECK = [-17.2, DECK, 0.3], GER_BOAT = [-9.05, 0.47, 3.72];

export const LIGHTS = {
  day: { az: 140, el: 46, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.2, sun: '#fff1dc', sunI: 2.5, fog: '#cadcf0', fogNear: 70, fogFar: 900,
    skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.12, waterDeep: '#2c6c8c', waterShal: '#5aaec4', glint: '#effaff', vig: 0.2, shadowExt: 18 },
  golden: { az: 8, el: 14, sky: '#9a90c8', ground: '#6a4c40', hemi: 1.15, sun: '#ffb46c', sunI: 2.7, fog: '#f0b88c', fogNear: 60, fogFar: 760,
    skyTop: '#6f6eb0', skyHor: '#ffc27e', sunDisc: '#fff0c8', sunSize: 0.0035, sat: 1.12, gain: '#fff2e2', waterDeep: '#3d5a86', waterShal: '#d99a6e', glint: '#ffe2a8', vig: 0.24, shadowExt: 18 },
};
export const lightFor = (S, f) => {
  const L = { ...LIGHTS[S.light] };
  if (['lookup', 'nest', 'teube', 'feed', 'grow', 'end', 'cliff'].includes(S.id)) { L.shadowExt = 10; L.hemi += 0.15; }
  return L;
};

// ---------- one continuous camera flight (keys across all shots) ----------
const K = [
  { f: 0, pos: [-13.25, 6.32, 1.45], look: [-14.0, 6.12, 0.9], fov: 38 },
  { f: 10, pos: [-13.0, 6.45, 1.7], look: [-14.0, 6.15, 0.9], fov: 40 },
  { f: 40, pos: [-12.6, 7.3, 3.6], look: [-16.4, 7.0, 0.4], fov: 44, roll: -2 },
  { f: 100, pos: [-12.9, 7.5, 4.0], look: [-16.8, 7.0, 0.3], fov: 42, roll: 1 },
  { f: 117, pos: [-16.3, 8.0, 3.6], look: [-19.6, 7.95, 2.95], fov: 38 },
  { f: 139, pos: [-16.6, 7.95, 3.5], look: [-19.6, 7.95, 2.95], fov: 36, roll: -1.5 },
  { f: 150, pos: [-30.0, 7.7, 6.0], look: [-36.5, 7.0, 1.4], fov: 46 },
  { f: 200, pos: [-33.5, 7.5, 6.4], look: [-40.0, 7.0, 2.2], fov: 44, roll: 2 },
  { f: 220, pos: [-37.8, 7.6, 6.0], look: [-44.8, 7.1, -0.8], fov: 46 },
  { f: 280, pos: [-38.4, 7.5, 5.6], look: [-44.8, 7.1, -0.8], fov: 42, roll: -2 },
  { f: 292, pos: [-40.3, 7.4, 4.4], look: [-44.8, 7.2, -0.8], fov: 38 },
  { f: 311, pos: [-40.5, 7.35, 4.2], look: [-44.8, 7.2, -0.8], fov: 37 },
  { f: 322, pos: [-12.9, 1.35, 7.9], look: [-9.0, 1.3, 3.7], fov: 40 },
  { f: 345, pos: [-12.6, 1.3, 7.6], look: [-9.0, 1.4, 3.7], fov: 40 },
  { f: 375, pos: [-11.9, 1.5, 7.0], look: [-6.4, 4.9, 2.0], fov: 48, roll: 3 },
  { f: 383, pos: [-11.8, 1.5, 6.9], look: [-6.3, 5.0, 2.0], fov: 48, roll: 3 },
  { f: 396, pos: [-12.6, 3.2, 3.6], look: [-17.6, 3.4, 0.2], fov: 46 },
  { f: 440, pos: [-12.6, 3.1, -1.4], look: [-17.6, 3.4, -1.1], fov: 46, roll: -2 },
  { f: 468, pos: [-12.8, 3.1, -1.8], look: [-17.6, 3.4, -1.1], fov: 45 },
  { f: 482, pos: [-11.6, 3.0, 5.0], look: [-6.4, 5.1, 2.0], fov: 46 },
  { f: 530, pos: [-7.9, 4.75, 4.2], look: [-6.0, 5.35, 2.05], fov: 40, roll: 2 },
  { f: 561, pos: [-7.6, 4.9, 3.9], look: [-6.0, 5.37, 2.05], fov: 38 },
  { f: 572, pos: [-12.1, 1.45, 7.0], look: [-9.05, 1.55, 3.72], fov: 40 },
  { f: 596, pos: [-11.2, 1.55, 6.1], look: [-9.05, 1.7, 3.72], fov: 34 },
  { f: 624, pos: [-11.1, 1.55, 6.0], look: [-9.05, 1.72, 3.72], fov: 33, roll: -3 },
  { f: 636, pos: [-6.5, 5.45, 3.25], look: [-6.05, 5.47, 2.05], fov: 40 },
  { f: 747, pos: [-6.9, 5.48, 3.15], look: [-6.05, 5.47, 2.05], fov: 38, roll: 2 },
  { f: 760, pos: [-7.0, 5.48, 3.35], look: [-6.05, 5.47, 2.05], fov: 42 },
  { f: 850, pos: [-6.5, 5.45, 3.4], look: [-6.05, 5.47, 2.05], fov: 44, roll: -2 },
  { f: 867, pos: [-6.9, 5.2, 3.9], look: [-6.4, 5.4, 2.8], fov: 46 },
  { f: 880, pos: [-4.0, 9.4, 9.5], look: [-13.0, 6.6, 0.2], fov: 50 },
  { f: 915, pos: [-5.0, 9.0, 8.6], look: [-13.5, 6.6, 0.2], fov: 46, roll: 2 },
  { f: 930, pos: [-11.2, 7.0, 2.6], look: [-12.6, 6.25, 0.6], fov: 40 },
  { f: 961, pos: [-11.0, 7.05, 2.8], look: [-12.6, 6.25, 0.6], fov: 39 },
  { f: 972, pos: [-12.9, 1.6, 7.6], look: [-9.05, 1.5, 3.72], fov: 40 },
  { f: 1005, pos: [-12.3, 1.5, 7.0], look: [-9.05, 1.6, 3.72], fov: 38, roll: -2 },
  { f: 1040, pos: [-13.6, 1.9, 8.6], look: [-8.0, 2.6, 2.6], fov: 46, roll: 2 },
];
const KICKS = [{ f: 289, a: 0.05 }, { f: 596, a: 0.05 }, { f: 604, a: 0.04 }, { f: 849, a: 0.03 }];
export const camAt = (f) => {
  let c;
  if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else for (let i = 0; i < K.length - 1; i++) if (f >= K[i].f && f <= K[i + 1].f) {
    const t = smooth((f - K[i].f) / (K[i + 1].f - K[i].f)), a = K[i], b = K[i + 1];
    c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) };
    break;
  }
  // handheld noise
  const n = (k) => Math.sin(f * 0.07 * k + k) * 0.5 + Math.sin(f * 0.031 * k + 2 * k) * 0.5;
  c.look = [c.look[0] + n(1.3) * 0.012, c.look[1] + n(1.7) * 0.012, c.look[2] + n(2.1) * 0.012]; c.roll = (c.roll || 0) + n(0.9) * 0.4;
  for (const k of KICKS) { const d = f - k.f; if (d >= 0 && d < 7) { const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7); c.look = [c.look[0], c.look[1] + s * 2, c.look[2] + s * 1.5]; c.roll += s * 18; } }
  const S = shotAt(f);
  if (['lookup', 'teube', 'end'].includes(S.id)) c.shadowAt = GER_BOAT;
  if (['nest', 'feed', 'grow'].includes(S.id)) c.shadowAt = NEST;
  return c;
};

const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  const tgt = { hook: f < 30 ? [-14, 6.15, 0.9] : f < 110 ? [GER_DECK[0], 7.1, GER_DECK[2]] : [-19.6, 8.0, 2.95], search: f < 210 ? [-37, 7.1, 2.0] : [-44.8, 7.1, -0.6],
    lookup: [-9.05, 1.6, 3.72], cliff: [-17.5, 3.0, 0.4], nest: NEST, teube: [-9.05, 1.7, 3.72], feed: NEST, grow: NEST, crowd: f < 925 ? [-13, 6.4, 0.3] : [-12.6, 6.25, 0.6], end: [-9.05, 1.6, 3.72] }[S.id];
  const macro = ['feed', 'grow'].includes(S.id) || f < 25;
  return { focus: dist(C.pos, tgt), cinf: macro ? 9 : S.id === 'crowd' && f < 925 ? 3 : 7 };
};

// ---------- pigeons ----------
const rng = (s) => () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
const deckFlock = (f, n, seed, cx, spread, opt = {}) => {
  const r = rng(seed), out = [];
  for (let i = 0; i < n; i++) {
    const x = cx + (r() - 0.5) * spread, z = (r() - 0.5) * 3.8, mode = ['peck', 'walk', 'coo', 'peck'][i % 4], ry = r() * 6.28;
    const wx = mode === 'walk' ? Math.cos(ry) * ((f * 0.012) % 1.2) : 0, wz = mode === 'walk' ? -Math.sin(ry) * ((f * 0.012) % 1.2) : 0;
    out.push({ x: x + wx, y: DECK, z: Math.max(-2.1, Math.min(2.1, z + wz)), ry, mode, ph: i });
  }
  if (opt.rail) for (let i = 0; i < opt.rail; i++) out.push({ x: cx - 4 + i * 1.7, y: DECK + 1.2, z: i % 2 ? 2.18 : -2.18, ry: i % 2 ? -1.57 : 1.57, mode: 'coo', ph: i + 9 });
  return out;
};
const flyArc = (f, f0, from, to, h, ph = 0) => { const t = clamp((f - f0) / 28); return { x: lerp(from[0], to[0], t), y: lerp(from[1], to[1], t) + Math.sin(t * Math.PI) * h, z: lerp(from[2], to[2], t), ry: Math.atan2(-(to[2] - from[2]), to[0] - from[0]), mode: t < 1 ? 'fly' : 'stand', ph }; };
const nestBirds = (f, grow = 0.0, mode = 'feed') => {
  const sq = { x: NEST[0], y: NEST[1] + 0.03, z: NEST[2], ry: 1.2, s: lerp(0.62, 1.0, grow), mode: 'beg', ph: 3 };
  return [sq,
    { x: NEST[0] + 0.25, y: NEST[1], z: NEST[2] + 0.04, ry: Math.PI - 0.3, mode, ph: 1 },
    { x: NEST[0] - 0.25, y: NEST[1], z: NEST[2] - 0.03, ry: 0.25, mode, ph: 7 }];
};

export const worldAt = (f) => {
  const S = shotAt(f), W = { pigeons: [], hide: ['jabot', 'cal'], grow: 0 };
  const P = W.pigeons; P[0] = null;
  const put = (arr) => arr.forEach((p) => P.push(p));
  switch (S.id) {
    case 'hook': {
      put([{ x: -14, y: DECK, z: 0.9, ry: Math.PI, mode: 'peck', ph: 0 }, { x: -15.3 + Math.min(0.9, f * 0.01), y: DECK, z: -0.7, ry: -0.2, mode: 'walk', ph: 2 },
        { x: -13.1, y: DECK, z: -0.4, ry: 2.2, mode: 'coo', ph: 4 }, { x: -16.6, y: DECK, z: 1.4, ry: 1.0, mode: 'peck', ph: 5 },
        { x: -12.6, y: DECK + 1.2, z: 2.18, ry: -1.57, mode: 'coo', ph: 6 }, { x: -18.6, y: DECK + 1.2, z: -2.18, ry: 1.57, mode: 'coo', ph: 8 }]);
      if (f > 60) P.push(flyArc(f, 60, [-14.5, DECK, 0.6], [-6, DECK + 3, 6], 1.2, 9));
      break; }
    case 'search': {
      put([{ x: -43.0, y: DECK, z: 1.8, ry: 0.5, mode: 'peck', ph: 1 }, { x: -43.6, y: DECK, z: 2.4, ry: 2.4, mode: 'peck', ph: 3 }, { x: -42.2, y: DECK, z: -1.6, ry: 4.0, mode: 'walk', ph: 4 },
        { x: -34.5, y: DECK, z: -1.5, ry: 1.2, mode: 'peck', ph: 6 }, { x: -37.8, y: DECK, z: 2.6, ry: 3.0, mode: 'coo', ph: 7 }]);
      P.push(flyArc(f, 175, [-30, DECK + 4, -4], [-46, DECK + 5, 8], 2, 2));
      break; }
    case 'lookup': case 'teube': {
      put(nestBirds(f, 0, 'stand').slice(1)); put([{ x: -12, y: DECK - 0.95 + 0.225, z: 1.2, ry: 2, mode: 'coo', ph: 3 }, { x: 0, y: DECK - 0.95 + 0.225, z: -0.8, ry: 1, mode: 'coo', ph: 5 }]);
      break; }
    case 'cliff': {
      put([{ x: -17.45, y: 2.47, z: 0.5, ry: 0, mode: 'coo', ph: 1 }, { x: -17.45, y: 2.47, z: 1.0, ry: 0.2, mode: 'peck', ph: 2 },
        { x: -17.45, y: 4.27, z: -0.6, ry: -0.2, mode: 'coo', ph: 3 }, { x: -17.45, y: 3.17, z: 2.3, ry: 0.4, mode: 'stand', ph: 4 }]);
      P.push(flyArc(f, 400, [-8, 5, 5], [-17.45, 4.27, -0.1], 1.5, 5));
      P.push(flyArc(f, 425, [-17.45, 3.17, 1.7], [-6, 7, -6], 1.0, 6));
      break; }
    case 'nest': {
      put(nestBirds(f).slice(1)); P[0] = nestBirds(f)[0];
      put([{ x: -12, y: DECK - 0.95 + 0.225, z: 1.2, ry: 2, mode: 'coo', ph: 3 }]);
      P.push(flyArc(f, 500, [-11, 3, 5], [-6.0, NEST[1] + 0.4, 3.6], 0.6, 8));
      break; }
    case 'feed': {
      const nb = nestBirds(f); P[0] = nb[0]; put(nb.slice(1)); W.hide = ['cal'];
      break; }
    case 'grow': {
      const g = smooth(ramp(f, 765, 845)); W.grow = g; W.day = Math.max(1, Math.min(30, Math.round(1 + 29 * ramp(f, 760, 845))));
      const nb = nestBirds(f, g, f > 845 ? 'stand' : 'feed'); P[0] = nb[0]; put(nb.slice(1)); W.hide = ['jabot'];
      if (f > 850) { P[0] = { ...flyArc(f, 850, [NEST[0], NEST[1] + 0.03, NEST[2]], [-7.8, 4.4, 5.5], 0.3, 3), s: 1 }; }
      break; }
    case 'crowd': {
      W.grow = 1; P[0] = { x: -12.6, y: DECK, z: 0.6, ry: 0.9, mode: 'coo', ph: 3 };
      put(deckFlock(f, 18, 11, -12, 12, { rail: 6 }));
      break; }
    case 'end': {
      W.grow = 1; P[0] = null;
      P.push({ x: GER_BOAT[0] + 0.02, y: GER_BOAT[1] + 1.62, z: GER_BOAT[2] + 0.05, ry: 1.4, mode: f > 1000 ? 'sleep' : 'coo', ph: 2 });
      for (let i = 0; i < 14; i++) { const f0 = 990 + i * 2; P.push(flyArc(f, f0, [-6 + (i % 4) * 0.8, 4.8, -1 + (i % 3)], [-16 - (i % 5) * 2, 6 + (i % 3) * 2, 10 + (i % 4) * 2], 1.5, i)); }
      break; }
  }
  return W;
};

// ---------- actors (2D cards, Ricks-style renderer) ----------
const blinkAt = (f, seed) => { const per = 38 + (seed * 17) % 31, ph = (f + seed * 13) % per; return ph < 2 ? 0.5 : ph < 4 ? 1 : 0; };
const q = (x, n = 2) => Math.round(x * 10 ** n) / 10 ** n;
const GERARD = { outfit: 'trench', top: '#c09257', hat: 'beanie', hatCol: '#2f6db5', moustache: true, glasses: 'round' };
const V1 = { outfit: 'overalls', top: '#f2b733', hat: 'straw' };
const V2 = { outfit: 'apron', top: '#d9433a', hairStyle: 'bun', hair: '#6b4226' };
const V3 = { outfit: 'vest', top: '#2b6f5e', hat: 'flatcap' };
const R = (T, who, o, opts, pos, extra = {}) => ({
  key: who + JSON.stringify(opts), x: pos[0], y: pos[1], z: pos[2], ...extra,
  draw: (p) => { const g = p.g; g.save(); g.translate(300, 975); g.scale(1.25, 1.25); T.rick(g, o, opts); g.restore(); },
});
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = S.light === 'golden' ? '#ffe7d0' : '#ffffff';
  const ger = (opts, pos, extra = {}) => out.push(R(T, 'ger', GERARD, { blink: blinkAt(f, 3), ...opts }, pos, { tint, ...extra }));
  const laugh = (s) => q(Math.abs(Math.sin((f + s) * 0.55)) * 0.03, 3);
  switch (S.id) {
    case 'hook': {
      const look = q(Math.sin(f * 0.06), 1);
      ger({ expr: f < 117 ? 'think' : 'stern', L: 'hold', propL: 'magnifier', R: f > 117 ? 'point' : 'hip', look, headTilt: q(4 * Math.sin(f * 0.05), 1), squash: f > 117 && f < 122 ? 0.03 : 0 }, [GER_DECK[0] + Math.sin(f * 0.02) * 0.4, DECK, GER_DECK[2]]);
      out.push(R(T, 'v3', V3, { expr: 'bored', L: 'hang', R: 'hold', propR: 'coffee', walk: q((f % 24) / 24), blink: blinkAt(f, 9) }, [-24 + f * 0.04, DECK, -1.4], { tint }));
      break; }
    case 'search': {
      const walking = f < 205, wk = ramp(f, 140, 205), gx = lerp(-31.5, -40.5, wk), gz = lerp(0.5, 3.2, wk);
      const exprG = f < 214 ? 'think' : f < 289 ? 'nervous' : 'shock';
      ger({ expr: exprG, L: 'hold', propL: 'magnifier', R: f > 172 && f < 186 ? 'up' : 'hang', walk: walking ? q((f % 20) / 20) : null, look: f > 214 ? 0.7 : -0.3, headTilt: f > 172 && f < 186 ? -8 : 0 }, [gx, DECK, gz]);
      const talking = f >= 243 && f < 300;
      const lt = f >= 214;
      out.push(R(T, 'v1', V1, { expr: lt ? 'laugh' : 'smile', L: lt ? 'point' : 'hang', R: lt ? 'hip' : 'hang', blink: blinkAt(f, 4), headTilt: lt ? q(5 * Math.sin(f * 0.5), 1) : 0 }, [-44.2, DECK, -0.4], { tint, s: 1, y: DECK + laugh(0) }));
      out.push(R(T, 'v2', V2, { expr: talking ? (f > 285 ? 'laugh' : 'grin') : lt ? 'laugh' : 'smile', talk: talking && f < 289 ? (f % 6 < 3 ? 1 : 0) : 0, L: talking ? 'point' : 'hip', R: 'hip', look: -0.6, blink: blinkAt(f, 5) }, [-45.8, DECK, -1.0], { tint, y: DECK + laugh(4) }));
      out.push(R(T, 'v3', V3, { expr: lt ? 'laugh' : 'bored', L: lt ? 'cross' : 'hang', R: lt ? 'cross' : 'hold', propR: lt ? null : 'coffee', blink: blinkAt(f, 6) }, [-45.0, DECK, 1.3], { tint, y: DECK + laugh(9) }));
      break; }
    case 'lookup': case 'teube': {
      const up = S.id === 'lookup' ? f >= 341 : true;
      const expr = S.id === 'teube' ? (f > 596 ? 'nervous' : 'shock') : up ? 'shock' : 'sleepy';
      ger({ pose: 'sit', expr, L: up ? 'hold' : 'hang', R: 'hang', propL: up ? 'jumelles' : null, look: up ? 0.2 : -0.2, headTilt: up ? -6 : 4 }, GER_BOAT, { blob: false });
      break; }
    case 'crowd': {
      out.push(R(T, 'v1', V1, { expr: 'beam', L: 'wave', R: 'hang', blink: blinkAt(f, 4), walk: q((f % 24) / 24) }, [-16 + (f - 868) * 0.02, DECK, -1.1], { tint }));
      out.push(R(T, 'v2', V2, { expr: 'smile', L: 'hip', R: 'hang', blink: blinkAt(f, 5) }, [-9.5, DECK, 1.3], { tint }));
      break; }
    case 'end': {
      ger({ pose: 'sit', expr: 'sleepy', L: 'hold', propL: 'jumelles', R: 'hang', blink: 1, headTilt: q(10 + 3 * Math.sin(f * 0.08), 1) }, GER_BOAT, { blob: false });
      break; }
  }
  return out;
};

// ---------- 2D fx: none (rule: only characters are cards). Z marks are drawn on a card attached to Gérard. ----------
export const fxAt = (f, T) => {
  const S = shotAt(f), out = [];
  if (S.id === 'end') {
    const k = (f % 40) / 40;
    out.push({ key: 'zzz' + Math.round(k * 20), x: GER_BOAT[0] + 0.25, y: GER_BOAT[1] + 1.55 + k * 0.5, z: GER_BOAT[2], s: 0.35, blob: false, shadow: false, order: 5, alpha: 1 - k,
      draw: (p) => { const g = p.g; g.font = '220px Lilita, sans-serif'; g.fillStyle = '#ffffff'; g.strokeStyle = '#2e211d'; g.lineWidth = 18; g.strokeText('Z', 300, 600); g.fillText('Z', 300, 600); } });
  }
  return out;
};
