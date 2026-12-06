// "L'homme qui a vendu le pont de Brooklyn" — test style cartoon 2D/3D (Le Savoir Facile). 30 fps, voix tight 33.92 s.
export const FPS = 30, TOTAL = 1018, DECK = 6;
export const SHOTS = [
  { id: 'hook', a: 0, b: 95, light: 'day' },
  { id: 'ny', a: 96, b: 243, light: 'day' },
  { id: 'pitch', a: 244, b: 365, light: 'day' },
  { id: 'pay', a: 366, b: 418, light: 'day' },
  { id: 'build', a: 419, b: 522, light: 'day' },
  { id: 'police', a: 523, b: 579, light: 'day' },
  { id: 'viewer', a: 580, b: 639, light: 'day' },
  { id: 'legend', a: 640, b: 717, light: 'golden' },
  { id: 'jail', a: 718, b: 840, light: 'golden' },
  { id: 'expr', a: 841, b: 956, light: 'golden' },
  { id: 'end', a: 957, b: 1017, light: 'golden' },
];
export const shotAt = (f) => SHOTS.find((s) => f >= s.a && f <= s.b) || SHOTS[SHOTS.length - 1];
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const smooth = (t) => { t = clamp(t); return t * t * t * (t * (t * 6 - 15) + 10); };
const lerp = (a, b, t) => a + (b - a) * t;
const lerp3 = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
const ramp = (f, a, b) => clamp((f - a) / (b - a));

export const LIGHTS = {
  day: { az: 140, el: 46, sky: '#c4d6f2', ground: '#8a8262', hemi: 1.2, sun: '#fff1dc', sunI: 2.5, fog: '#cadcf0', fogNear: 70, fogFar: 900,
    skyTop: '#3f80d4', skyHor: '#c3daf2', sat: 1.12, waterDeep: '#2c6c8c', waterShal: '#5aaec4', glint: '#effaff', vig: 0.2, shadowExt: 16 },
  golden: { az: 200, el: 16, sky: '#9a90c8', ground: '#6a4c40', hemi: 1.25, sun: '#ffb46c', sunI: 2.6, fog: '#f0b88c', fogNear: 60, fogFar: 760,
    skyTop: '#6f6eb0', skyHor: '#ffc27e', sunDisc: '#fff0c8', sunSize: 0.0035, sat: 1.12, gain: '#fff2e2', waterDeep: '#3d5a86', waterShal: '#d99a6e', glint: '#ffe2a8', vig: 0.24, shadowExt: 16 },
};
export const lightFor = (S, f) => ({ ...LIGHTS[S.light] });

const K = [
  { f: 0, pos: [-16.1, 7.3, 2.0], look: [-17.05, 7.35, -0.6], fov: 38 },
  { f: 12, pos: [-16.3, 7.35, 2.05], look: [-17.4, 7.3, -0.4], fov: 40 },
  { f: 45, pos: [-15.2, 7.6, 1.6], look: [-11.0, 13.5, 0], fov: 56, roll: 2 },
  { f: 95, pos: [-15.8, 7.7, 1.4], look: [-10.3, 15.5, 0], fov: 58, roll: -1 },
  { f: 104, pos: [-27.0, 8.2, 1.5], look: [-8.0, 3.0, 15.0], fov: 48 },
  { f: 150, pos: [-26.6, 7.6, 1.6], look: [-22.5, 7.0, 4.6], fov: 42, roll: 2 },
  { f: 190, pos: [-25.0, 7.6, 1.0], look: [-27.4, 7.0, 7.0], fov: 46 },
  { f: 243, pos: [-25.2, 7.5, 1.2], look: [-24.6, 7.0, 6.0], fov: 44, roll: -2 },
  { f: 252, pos: [-13.6, 7.6, 1.6], look: [-17.6, 7.1, -0.1], fov: 42 },
  { f: 282, pos: [-15.0, 8.0, 1.9], look: [-11.0, 14.0, 0.0], fov: 52, roll: 2 },
  { f: 300, pos: [-13.8, 7.6, 1.6], look: [-17.6, 7.1, -0.1], fov: 40 },
  { f: 365, pos: [-14.1, 7.5, 1.5], look: [-17.6, 7.1, -0.1], fov: 39, roll: -1 },
  { f: 374, pos: [-14.8, 7.4, 1.5], look: [-17.6, 7.05, -0.1], fov: 38 },
  { f: 418, pos: [-15.0, 7.35, 1.5], look: [-17.6, 7.05, -0.1], fov: 36, roll: 2 },
  { f: 428, pos: [-11.8, 7.8, 3.9], look: [-14.6, 7.0, -0.8], fov: 44 },
  { f: 522, pos: [-12.3, 7.6, 3.3], look: [-14.6, 7.1, -0.8], fov: 42, roll: -2 },
  { f: 530, pos: [-10.8, 8.4, 4.8], look: [-13.4, 7.0, -0.4], fov: 48 },
  { f: 579, pos: [-11.2, 8.3, 4.6], look: [-13.8, 7.0, -0.6], fov: 47, roll: 2 },
  { f: 588, pos: [-17.4, 7.35, 1.8], look: [-17.75, 7.3, -0.3], fov: 38 },
  { f: 639, pos: [-17.3, 7.3, 2.0], look: [-17.75, 7.25, -0.3], fov: 36, roll: -2 },
  { f: 648, pos: [-14.4, 7.5, 1.3], look: [-19.0, 7.0, 0.3], fov: 46 },
  { f: 717, pos: [-14.8, 7.7, 1.5], look: [-19.0, 7.0, 0.3], fov: 48, roll: 2 },
  { f: 728, pos: [-25.5, 7.4, 0.8], look: [-25.5, 7.1, -4.0], fov: 42 },
  { f: 790, pos: [-25.5, 7.3, -1.5], look: [-25.5, 7.15, -4.0], fov: 38 },
  { f: 840, pos: [-25.3, 7.45, -1.2], look: [-25.5, 7.4, -4.0], fov: 40, roll: -2 },
  { f: 864, pos: [-20.4, 15.0, 2.0], look: [-10.7, 15.9, 0.0], fov: 46 },
  { f: 900, pos: [-18.6, 15.7, 0.8], look: [-10.7, 15.9, 0.0], fov: 40 },
  { f: 956, pos: [-18.0, 15.8, 0.5], look: [-10.7, 15.9, 0.0], fov: 38, roll: 1 },
  { f: 966, pos: [-25.4, 7.3, -1.5], look: [-25.4, 7.2, -4.0], fov: 38 },
  { f: 1017, pos: [-25.3, 7.7, 0.4], look: [-25.4, 7.4, -4.0], fov: 46, roll: 2 },
];
const KICKS = [{ f: 31, a: 0.04 }, { f: 402, a: 0.05 }, { f: 561, a: 0.06 }, { f: 615, a: 0.04 }, { f: 790, a: 0.05 }, { f: 1001, a: 0.04 }];
export const camAt = (f) => {
  let c;
  if (f <= K[0].f) c = { ...K[0] };
  else if (f >= K[K.length - 1].f) c = { ...K[K.length - 1] };
  else for (let i = 0; i < K.length - 1; i++) if (f >= K[i].f && f <= K[i + 1].f) {
    const t = smooth((f - K[i].f) / (K[i + 1].f - K[i].f)), a = K[i], b = K[i + 1];
    c = { pos: lerp3(a.pos, b.pos, t), look: lerp3(a.look, b.look, t), fov: lerp(a.fov, b.fov, t), roll: lerp(a.roll || 0, b.roll || 0, t) }; break;
  }
  const n = (k) => Math.sin(f * 0.07 * k + k) * 0.5 + Math.sin(f * 0.031 * k + 2 * k) * 0.5;
  c.look = [c.look[0] + n(1.3) * 0.012, c.look[1] + n(1.7) * 0.012, c.look[2] + n(2.1) * 0.012]; c.roll = (c.roll || 0) + n(0.9) * 0.4;
  for (const k of KICKS) { const d = f - k.f; if (d >= 0 && d < 7) { const s = (d % 2 ? -1 : 1) * k.a * (1 - d / 7); c.look = [c.look[0], c.look[1] + s * 2, c.look[2] + s * 1.5]; c.roll += s * 18; } }
  const S = shotAt(f);
  if (['jail', 'end'].includes(S.id)) c.shadowAt = [-25.5, 6, -4];
  if (S.id === 'expr') c.shadowAt = [-12, 9, 0];
  if (S.id === 'ny') c.shadowAt = [-22, 6, 0];
  return c;
};
const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
export const dofAt = (f) => {
  const S = shotAt(f), C = camAt(f);
  const tgt = { hook: f < 30 ? [-17.6, 7.3, -0.4] : [-11, 13, 0], ny: f < 130 ? [-8, 3, 15] : f < 175 ? [-22.5, 7, 4.6] : [-26.5, 7, 6.5], pitch: [-18, 7.1, 0.1], pay: [-18, 7.05, 0.1], build: [-14.6, 7, -0.8],
    police: [-13.5, 7, -0.4], viewer: [-17.75, 7.3, -0.3], legend: [-17.75, 7, 0.9], jail: [-25.5, 7.2, -4.0], expr: [-10.7, 15.9, 0], end: [-25.4, 7.2, -4.0] }[S.id];
  return { focus: dist(C.pos, tgt), cinf: ['hook', 'ny', 'expr'].includes(S.id) ? 3 : 7 };
};

const flyArc = (f, f0, from, to, h, ph = 0, dur = 28) => { const t = clamp((f - f0) / dur); return { x: lerp(from[0], to[0], t), y: lerp(from[1], to[1], t) + Math.sin(t * Math.PI) * h, z: lerp(from[2], to[2], t), ry: Math.atan2(-(to[2] - from[2]), to[0] - from[0]), mode: t < 1 ? 'fly' : 'stand', ph }; };
export const worldAt = (f) => {
  const S = shotAt(f), W = { pigeons: [null], show: [], booth: 0, planks: 0, cash: 0 };
  const P = W.pigeons;
  const deckBirds = () => P.push({ x: -16.2, y: DECK + 1.2, z: -2.18, ry: 1.57, mode: 'coo', ph: 2 }, { x: -13.1, y: DECK, z: 1.6, ry: 2.5, mode: 'peck', ph: 4 }, { x: -21.6, y: DECK + 6.35, z: 1.8, ry: 0.3, mode: 'coo', ph: 6 });
  switch (S.id) {
    case 'hook': W.show = ['avendre']; W.cash = 3; deckBirds(); for (let i = 0; i < 6; i++) P.push(flyArc(f, 34 + i * 3, [-16 + i * 0.3, DECK + 1.5, 1 - i * 0.3], [-6 + i, DECK + 9 + (i % 3), -6 + i * 0.5], 2, i, 40)); break;
    case 'ny': case 'pitch': W.show = ['avendre']; deckBirds(); break;
    case 'pay': W.show = ['avendre']; W.cash = Math.round(lerp(3, 12, ramp(f, 380, 405))); break;
    case 'build': W.booth = smooth(ramp(f, 440, 512)); W.planks = Math.round(lerp(6, 1, ramp(f, 440, 512))); deckBirds(); break;
    case 'police': W.booth = 1; W.planks = 1; W.knock = ramp(f, 556, 570); deckBirds(); break;
    case 'viewer': W.show = ['avendre']; W.cash = 12; break;
    case 'legend': W.show = ['avendre', 'ventes']; W.cash = Math.round(lerp(12, 36, ramp(f, 650, 712))); W.ventes = Math.round(lerp(1, 40, smooth(ramp(f, 650, 712)))); break;
    case 'jail': break;
    case 'expr': W.show = f >= 893 ? ['expr'] : []; deckBirds(); for (let i = 0; i < 8; i++) P.push(flyArc(f, 895 + i * 2, [-11, DECK + 9.5, -2 + i * 0.5], [-24, DECK + 14 + (i % 3), -10 + i * 2], 1.5, i, 40)); break;
    case 'end': W.show = ['avendre2', 'expr']; for (let i = 0; i < 10; i++) P.push(flyArc(f, 975 + i * 2, [-22 + i * 0.4, DECK + 0.1, -2.2], [-14 - i, DECK + 8 + (i % 3), 6 + i], 2, i, 40)); break;
  }
  return W;
};

const blinkAt = (f, seed) => { const per = 38 + (seed * 17) % 31, ph = (f + seed * 13) % per; return ph < 2 ? 0.5 : ph < 4 ? 1 : 0; };
const q = (x, n = 2) => Math.round(x * 10 ** n) / 10 ** n;
const PARKER = { outfit: 'suit', top: '#3b2f4a', shirt: '#f4f0e6', hat: 'bowler', moustache: true };
const N1 = { outfit: 'vest', top: '#7a5a3a', hat: 'flatcap' };
const N2 = { outfit: 'overalls', top: '#d9433a', hat: 'beanie', hatCol: '#2f6db5' };
const COP = { outfit: 'uniform', top: '#1f2d5a', hat: 'gendarme' };
const PASS = { outfit: 'dress', top: '#8c5a7a', hairStyle: 'bun', hair: '#2b211c' };
const R = (T, who, o, opts, pos, extra = {}) => ({
  key: who + JSON.stringify(opts), x: pos[0], y: pos[1], z: pos[2], ...extra,
  draw: (p) => { const g = p.g; g.save(); g.translate(300, 975); g.scale(1.25, 1.25); T.rick(g, o, opts); g.restore(); },
});
export const actorsAt = (f, T) => {
  const S = shotAt(f), out = [];
  const tint = S.light === 'golden' ? '#ffe9d4' : '#ffffff';
  const A = (who, o, opts, pos, extra = {}) => out.push(R(T, who, o, { blink: blinkAt(f, who.length * 3), ...opts }, pos, { tint, ...extra }));
  const talk = (a, b) => (f >= a && f < b && f % 6 < 3 ? 1 : 0);
  switch (S.id) {
    case 'hook':
      A('parker', PARKER, { expr: f < 31 ? 'smirk' : 'grin', L: 'hold', propL: 'cash', R: f < 31 ? 'hip' : 'thumb', look: 0.4 }, [-17.6, DECK, -0.4]);
      break;
    case 'ny': {
      A('parker', PARKER, { expr: f < 178 ? 'sly' : 'smirk', L: 'cross', R: 'cross', look: f < 178 ? 0.5 : -0.6 }, [-22.5, DECK, 4.6]);
      const w = ramp(f, 150, 243);
      A('n1', N1, { expr: 'smile', L: 'hold', propL: 'briefcase', R: 'hang', walk: f < 243 ? q((f % 22) / 22) : null, look: -0.4 }, [lerp(-30.5, -25.2, w), DECK, lerp(9.5, 6.2, w)]);
      A('n2', N2, { expr: 'beam', L: 'wave', R: 'hold', propR: 'briefcase', walk: f < 243 ? q(((f + 11) % 22) / 22) : null, look: -0.4 }, [lerp(-31.6, -26.4, w), DECK, lerp(10.4, 7.0, w)]);
      break; }
    case 'pitch': case 'pay': {
      const pay = S.id === 'pay';
      A('parker', PARKER, { expr: pay ? (f > 402 ? 'beam' : 'grin') : f < 297 ? 'smile' : 'sly', talk: talk(244, 350), L: pay ? 'hold' : f < 297 ? 'point' : 'wave', propL: pay ? 'cash' : null, R: f >= 268 && f < 297 ? 'up' : 'hip', look: 0.6 }, [-18.6, DECK, 0.2]);
      A('n1', N1, { expr: pay ? 'smile' : f < 300 ? 'shock' : 'think', L: pay ? 'point' : 'hold', propL: pay ? null : 'briefcase', R: pay ? 'hold' : 'chin', propR: pay ? 'cash' : null, look: -0.6 }, [-17.2, DECK, -0.6]);
      A('n2', N2, { expr: pay ? 'beam' : f > 297 ? 'beam' : 'shock', L: 'hold', propL: 'briefcase', R: pay ? 'thumb' : 'hang', look: -0.7 }, [-16.3, DECK, 0.5]);
      if (!pay) A('pass', PASS, { expr: 'bored', walk: q((f % 24) / 24), look: 0.4 }, [-10 - (f - 244) * 0.03, DECK, -1.7]);
      break; }
    case 'build': {
      const ham = (f % 10) < 5;
      A('n1', N1, { expr: 'beam', L: ham ? 'up' : 'hold', propL: 'wrench', R: 'hip', look: 0.6 }, [-15.8, DECK, 0.0]);
      A('n2', N2, { expr: 'grin', L: 'hold', R: 'hold', look: -0.5, squash: ham ? 0.02 : 0 }, [-13.3, DECK, 0.3]);
      break; }
    case 'police': {
      const w = ramp(f, 523, 552);
      A('cop1', COP, { expr: f > 552 ? 'angry' : 'stern', L: f > 552 ? 'point' : 'hang', R: 'hang', walk: f < 552 ? q((f % 18) / 18) : null, look: -0.6 }, [lerp(-7, -12.6, w), DECK, 0.6]);
      A('cop2', COP, { expr: 'stern', L: 'hang', R: f > 556 ? 'up' : 'hang', walk: f < 552 ? q(((f + 7) % 18) / 18) : null, look: -0.6 }, [lerp(-6.2, -13.0, w), DECK, -1.9]);
      A('n1', N1, { expr: f > 560 ? 'shock' : 'nervous', L: 'hang', R: 'hang', look: 0.6 }, [-15.8, DECK, 0.2]);
      A('n2', N2, { expr: f > 560 ? 'shock' : 'nervous', L: 'up', R: 'up', look: 0.6 }, [-16.6, DECK, 1.0]);
      break; }
    case 'viewer':
      A('parker', PARKER, { expr: f > 615 ? 'laugh' : 'sly', L: 'point', R: 'hold', propR: 'cash', look: 0, headTilt: f > 615 ? q(4 * Math.sin(f * 0.5), 1) : 0 }, [-17.75, DECK, -0.3]);
      break;
    case 'legend':
      A('parker', PARKER, { expr: 'beam', L: 'hold', propL: 'cash', R: (f % 16) < 8 ? 'up' : 'hip', look: 0.3 }, [-17.75, DECK, 0.9]);
      for (let i = 0; i < 3; i++) { const t = (f - 650 - i * 22) / 30; if (t > 0) A('buyer' + i, i % 2 ? N2 : N1, { expr: 'smile', L: 'hold', propL: 'cash', walk: t < 1 ? q((f % 20) / 20) : null, look: -0.5 }, [lerp(-26, -19.4 - i * 0.9, Math.min(1, t)), DECK, -0.8 + i * 0.45]); }
      break;
    case 'jail': case 'end': {
      const end = S.id === 'end';
      A('parker', PARKER, { expr: end ? (f > 995 ? 'wink' : 'smirk') : f > 790 ? 'nervous' : 'shock', L: end ? 'point' : 'hold', R: end ? 'thumb' : 'hold', look: 0, headTilt: end ? 0 : q(3 * Math.sin(f * 0.2), 1) }, [-25.5, DECK, -4.05]);
      if (!end && f < 800) A('cop1', COP, { expr: 'stern', L: 'cross', R: 'cross', look: -0.4 }, [-23.6, DECK, -3.0]);
      break; }
    case 'expr':
      A('n1', N1, { expr: 'laugh', L: 'point', R: 'hip', look: 0.6 }, [-14.5, DECK, 1.6]);
      break;
  }
  return out;
};
export const fxAt = () => [];
