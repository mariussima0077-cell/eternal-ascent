/* rig-core.js — bone rig engine (FIXED: agents never edit this file; only the chief does, and only for a reported engine bug).
 * Draws a character made of painted parts on bones, blends moves, and runs shared effects
 * (camera shake / zoom, flash, damage numbers, sprite-sheet FX, particles, burn, sword trail).
 * A character = RIG.character({...}) in its own file. A move = RIG.move({...}) in moves/<id>.js.
 */
(function (global) {
'use strict';
const D = Math.PI / 180;
const lerp = (a, b, t) => a + (b - a) * t;
const lerpA = (a, b, t) => a + ((((b - a) % 360) + 540) % 360 - 180) * t;
const io = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
const out = t => 1 - Math.pow(1 - t, 3);
const LIN = ['rootX', 'rootY', 'spin', 'breath'];
const BASE = { spin: 0, rootX: 0, rootY: 0, breath: 0, torso: 0, head: 0, thighB: -2, shinB: 4, thighF: 4, shinF: 2, upB: 8, foreB: -15, upF: -20, foreF: -60, sword: -55, wingB: 0, wingF: 0 };
const K = (t, e, o) => [t, e, Object.assign({}, BASE, o)];
function mix(a, b, k) { const r = {}; for (const n in a) r[n] = LIN.includes(n) ? lerp(a[n], b[n], k) : lerpA(a[n], b[n], k); return r; }
function sampleK(KS, u) {
  let i = 1; while (i < KS.length - 1 && KS[i][0] < u) i++;
  const [t0, , a] = KS[i - 1], [t1, e, b] = KS[i], k = e(Math.min(1, Math.max(0, (u - t0) / (t1 - t0))));
  return mix(a, b, k);
}
const clamp01 = v => Math.max(0, Math.min(1, v));
const LOADI = f => { const i = new Image(); i.src = f; return i; };
const ok = i => i && (i.width || i.naturalWidth) && (i.complete !== false);

/* ---------- base loops ---------- */
function idle(t) {
  const b = Math.sin(t * 2 * Math.PI / 1.6), w = t * 2 * Math.PI / 1.3, y = 1.6 + 1.6 * b;
  return Object.assign({}, BASE, { rootY: y, breath: b * .014, torso: b * 1.2, head: Math.sin(t * 2 * Math.PI / 1.6 + .7) * 2.2,
    thighB: -2 - y * 2, shinB: 4 + y * 4, thighF: 4 - y * 2, shinF: 2 + y * 4,
    upB: 8 + b * 2, upF: -20 + b * 3, wingB: Math.sin(w) * 9, wingF: Math.sin(w + .3) * 11 });
}
function walk(t) {
  const p = t * 2 * Math.PI / .72, s = Math.sin(p), co = Math.cos(p), w = t * 2 * Math.PI / .9;
  return Object.assign({}, BASE, { rootY: 60 * (1 - Math.cos(26 * D * Math.abs(s))) + 1,
    torso: 5 + Math.sin(2 * p) * 1.2, head: -3 + Math.sin(2 * p + 1) * 1.5,
    thighF: -s * 26, shinF: 34 * Math.pow(Math.max(0, co), 1.3), thighB: s * 26, shinB: 34 * Math.pow(Math.max(0, -co), 1.3),
    upB: -s * 22, foreB: -20 - Math.max(0, -s) * 18, upF: -20 + s * 14, foreF: -60, sword: -55,
    wingB: Math.sin(w) * 14, wingF: Math.sin(w + .3) * 16 });
}

/* ---------- engine state ---------- */
const R = {
  D, lerp, lerpA, io, out, mix, sampleK, K, BASE, clamp01, LOADI, ok,
  moves: {}, order: [], char: null, target: null,
  speed: 1, base: 'idle', baseT: 0, active: null, activeT: -1, queue: null, clock: 0, ground: 0,
  wingSel: 'small', wingMul: 1, capeA: 6, capeV: 0, prevX: 0, fromPose: null, fadeT: 1, current: null,
  shakeT: 0, flashT: 0, hurtT: 0, burnT: -1, pops: [], fxs: [], parts: [], trail: [], popN: 0,
  tip: [0, 0], mid: [0, 0], hilt: [0, 0], bpt: [0, 0], G: { x: 0, y: 0, top: 0, gy: 0, w: 0, h: 0 },
  last: { W: 1, H: 1, S: 1, z: 1, HX: 0, gy: 0 }, onFrame: null, ONLY: null
};
R.current = idle(0);

/* ---------- character ---------- */
R.character = function (cfg) {
  const ch = { cfg, img: {}, ready: 0, total: 0 };
  for (const k in cfg.parts) {
    const P = cfg.parts[k]; ch.total++;
    const vx = P.end[0] - P.pivot[0], vy = P.end[1] - P.pivot[1];
    P.rot = (P.dir === 'down' ? Math.PI / 2 : -Math.PI / 2) - Math.atan2(vy * P.s[1], vx * P.s[0]);
    P.len = Math.hypot(vx * P.s[0], vy * P.s[1]);
    const im = new Image(); im.onload = () => { ch.img[k] = im; ch.ready++; if (cfg.darkBack && cfg.darkBack.includes(k)) ch.img[k + 'D'] = darken(im); };
    im.src = (cfg.partsDir || 'parts/') + k + '.png';
  }
  const T = (px, py) => { const P = cfg.parts.torso; return [(px - P.pivot[0]) * P.s[0], (py - P.pivot[1]) * P.s[1]]; };
  ch.pt = {}; for (const k in cfg.torsoPoints) ch.pt[k] = T(cfg.torsoPoints[k][0], cfg.torsoPoints[k][1]);
  ch.wings = {}; for (const k in (cfg.wings || {})) { const w = cfg.wings[k]; ch.wings[k] = { img: LOADI(w.file), h: w.h, ax: w.ax, ay: w.ay }; }
  if (cfg.wingDefault) R.wingSel = cfg.wingDefault;
  R.char = ch; return ch;
};
function darken(im) { const o = document.createElement('canvas'); o.width = im.width; o.height = im.height; const x = o.getContext('2d'); x.drawImage(im, 0, 0); x.globalCompositeOperation = 'source-atop'; x.fillStyle = 'rgba(20,8,20,.38)'; x.fillRect(0, 0, o.width, o.height); return o; }
const LEG_H = () => { const p = R.char.cfg.parts; return p.thigh.len * .9 + p.shin.len * .9 + p.boot.len * .95; };
R.LEG_H = LEG_H;

/* target dummy (a monster sprite sheet) */
R.targetSheet = function (cfg) { R.target = Object.assign({ img: LOADI(cfg.file) }, cfg); };

/* ---------- moves ---------- */
/* RIG.move({ id, label, button, cls, len, pose(t)->partial pose, tick(t, prev, dt, A), back(A), front(A),
              zoom(t)->0..1, wingFps(t), forceWing, capeExtra(t), trail(t)->bool, blendIn, blendOut, done(t)->bool }) */
R.move = function (m) { R.moves[m.id] = Object.assign({ blendIn: .1, blendOut: .15 }, m); if (!R.order.includes(m.id)) R.order.push(m.id); if (R.onRegister) R.onRegister(m); };
R.start = function (id) {
  const m = R.moves[id]; if (!m) return false;
  if (R.active && R.activeT >= 0) { if (R.active.id === id && id === 'attack' && R.activeT > m.len - .1) { /* chain attack */ } else return false; }
  R.trail = []; R.active = m; R.activeT = 0; if (m.onStart) m.onStart(api()); return true;
};
R.setBase = function (s) { if (s === R.base) return; R.fromPose = R.current; R.fadeT = 0; R.base = s; R.baseT = 0; };
R.state = () => ({ id: R.active ? R.active.id : null, t: R.activeT, pose: R.current, z: R.last.z });

/* ---------- shared effects API ---------- */
R.pop = (txt, x, y, col, big) => { R.pops.push({ txt, x, y, col, big, t: 0 }); if (R.pops.length > 14) R.pops.shift(); };
R.spark = (x, y, vx, vy, life, kind, size) => { if (R.parts.length > 140) R.parts.shift(); R.parts.push({ x, y, vx, vy, life, t: 0, kind, size, rot: Math.random() * 6, vr: (Math.random() - .5) * 6 }); };
/* sprite-sheet effect: { img, cols, rows, frames:[...], fd, x, y (bottom anchor), w, ay (0..1 where y sits in a frame), add (glow), layer: 'back'|'front' } */
R.boom = o => R.fxs.push(Object.assign({ t: 0, ay: .82, add: true, layer: 'front' }, o));
R.shake = t => { R.shakeT = Math.max(R.shakeT, t); };
R.hurt = t => { R.hurtT = Math.max(R.hurtT, t); };
R.flash = a => { R.flashT = Math.max(R.flashT, a); };
R.burn = () => { if (R.burnT < 0 || R.burnT > 3) R.burnT = 0; };
R.damage = (n, opts) => { // stacked column above the target, readable
  opts = opts || {}; const W = R.last.W, H = R.last.H; R.popN++;
  const big = !!opts.big, x = R.G.x + (big ? 0 : ((R.popN % 2) - .5) * W * .1), y = big ? H * .27 : R.G.top - H * (.01 + (R.popN % 4) * .042);
  R.pop(Math.round(n).toLocaleString('en-US') + (opts.crit ? '!' : ''), x, y, opts.color || (big ? '#ffe07a' : opts.crit ? '#ffcf3a' : '#fff1d0'), big);
};
function api(ctx) { return Object.assign({ R, c: ctx || R.ctx, P: R.current, t: R.activeT, tip: R.tip, mid: R.mid, hilt: R.hilt, bpt: R.bpt, G: R.G, clock: R.clock }, R.last); }

/* ---------- drawing helpers ---------- */
function cell(c, img, cols, rows, i, x, y, w, h, flip) {
  if (!ok(img)) return; const iw = img.naturalWidth || img.width, ih = img.naturalHeight || img.height;
  const fw = iw / cols, fh = ih / rows, cx = i % cols, cy = Math.floor(i / cols);
  if (flip) { c.save(); c.translate(x + w, y); c.scale(-1, 1); c.drawImage(img, cx * fw, cy * fh, fw, fh, 0, 0, w, h); c.restore(); }
  else c.drawImage(img, cx * fw, cy * fh, fw, fh, x, y, w, h);
}
R.cell = cell;
R.banner = function (c, text, a, y, size, colA, colB) {
  if (a <= 0) return; const W = R.last.W; c.save(); c.globalAlpha = Math.min(1, a); c.textAlign = 'center'; c.font = `700 ${Math.round(W * size)}px Cinzel, serif`;
  c.lineWidth = W * .012; c.strokeStyle = '#2a0805'; c.strokeText(text, W * .5, y);
  const g = c.createLinearGradient(0, y - W * size * .8, 0, y); g.addColorStop(0, colA || '#ffe08a'); g.addColorStop(1, colB || '#ff7a1a'); c.fillStyle = g; c.fillText(text, W * .5, y); c.restore();
};

function drawHero(c, P, S, HX, gy, sx, sy) {
  const ch = R.char, cfg = ch.cfg, parts = cfg.parts, pt = ch.pt;
  const part = (k, img) => { const Pp = parts[k], im = img || ch.img[k]; if (!im || (R.ONLY && !R.ONLY.includes(k))) return;
    c.save(); c.rotate(Pp.rot); c.scale(Pp.s[0], Pp.s[1]); c.drawImage(im, -Pp.pivot[0], -Pp.pivot[1]); c.restore(); };
  const armChain = back => {
    const u = back ? 'upB' : 'upF', f = back ? 'foreB' : 'foreF', h = back ? 'fistB' : 'fistF';
    c.rotate((back ? P.upB : P.upF) * D); part(u); c.translate(0, parts[u].len * .92);
    c.rotate((back ? P.foreB : P.foreF) * D); part(f); c.translate(0, parts[f].len * .9);
    if (!back && parts.sword) {
      c.save(); c.translate(0, parts[h].len * .55); c.rotate(P.sword * D); part('sword');
      const m = c.getTransform(), L = parts.sword.len, at = k => [m.e + m.c * L * k, m.f + m.d * L * k];
      R.tip = at(1); R.mid = at(.62); R.hilt = at(.18); R.bpt = at(.3);
      c.restore();
    }
    part(h);
  };
  const legChain = (th, sh, back) => {
    c.rotate(th * D); part('thigh', back ? ch.img.thighD : null); c.translate(0, parts.thigh.len * .9);
    c.rotate(sh * D); part('shin', back ? ch.img.shinD : null); c.translate(0, parts.shin.len * .9);
    c.rotate(-(th + sh) * D * .7); part('boot', back ? ch.img.bootD : null);
  };
  const wing = () => {
    const sel = (R.active && R.active.forceWing && R.wingSel === 'off') ? R.active.forceWing : R.wingSel, w = ch.wings[sel]; if (!w || !ok(w.img)) return;
    const fw = w.img.naturalWidth / 8, fh = w.img.naturalHeight, H = w.h * R.wingMul, Wd = H * fw / fh;
    const fps = (R.active && R.active.wingFps) ? R.active.wingFps(R.activeT) : 11, i = Math.floor(R.clock * fps) % 8;
    c.rotate(P.wingB * .5 * D); c.drawImage(w.img, i * fw, 0, fw, fh, -w.ax * Wd, -w.ay * H, Wd, H);
  };
  c.setTransform(S, 0, 0, S, HX + sx, gy + sy);
  { const sh = Math.max(.45, 1 + Math.min(0, P.rootY) / 140); c.fillStyle = `rgba(0,0,0,${.4 * sh})`; c.beginPath(); c.ellipse(P.rootX + 4, 2, 50 * sh, 8 * sh, 0, 0, 7); c.fill(); }
  const hipY = -LEG_H();
  const hip = () => { c.translate(P.rootX, hipY + P.rootY); if (P.spin) { c.translate(0, -18); c.rotate(P.spin * D); c.translate(0, 18); } };
  const torso = () => { hip(); c.rotate(P.torso * D); };
  const grp = f => { c.save(); f(); c.restore(); };
  grp(() => { torso(); c.translate(pt.wing[0], pt.wing[1]); wing(); });
  if (parts.cape) grp(() => { torso(); c.translate(pt.cape[0], pt.cape[1]); c.rotate(R.capeA * .7 * D); part('cape'); });
  grp(() => { torso(); c.translate(pt.shB[0], pt.shB[1]); armChain(true); });
  grp(() => { hip(); c.translate(pt.hipB[0], pt.hipB[1]); legChain(P.thighB, P.shinB, true); });
  grp(() => { hip(); c.translate(pt.hipF[0], pt.hipF[1]); legChain(P.thighF, P.shinF, false); });
  grp(() => { torso(); c.scale(1 - P.breath * .4, 1 + P.breath); part('torso'); });
  const a = ((P.upF % 360) + 360) % 360, raised = a > 100 && a < 268;   // arm over the head -> behind the head
  if (raised) grp(() => { torso(); c.translate(pt.shF[0], pt.shF[1]); armChain(false); });
  grp(() => { torso(); c.translate(pt.neck[0], pt.neck[1]); c.rotate(P.head * D); part('head'); });
  if (parts.scarf) grp(() => { torso(); c.translate(pt.neck[0] + 2, pt.neck[1] + 6); c.rotate(R.capeA * .25 * D); part('scarf'); });
  if (!raised) grp(() => { torso(); c.translate(pt.shF[0], pt.shF[1]); armChain(false); });
  c.setTransform(1, 0, 0, 1, 0, 0);
}

function drawFx(c, layer, sx, sy) {
  for (const f of R.fxs) { if (f.layer !== layer) continue;
    const i = Math.min(f.frames.length - 1, Math.floor(f.t / f.fd)), iw = f.img.naturalWidth || 1, ih = f.img.naturalHeight || 1, h = f.w * (ih / f.rows) / (iw / f.cols);
    c.save(); if (f.add) c.globalCompositeOperation = 'lighter'; if (f.alpha != null) c.globalAlpha = f.alpha;
    cell(c, f.img, f.cols, f.rows, f.frames[i], f.x - f.w / 2 + sx, f.y - h * f.ay + sy, f.w, h); c.restore(); }
}
function drawParticles(c, S) {
  c.save(); c.globalCompositeOperation = 'lighter';
  for (const p of R.parts) { const a = Math.max(0, 1 - p.t / p.life);
    if (p.kind === 1) { c.save(); c.translate(p.x, p.y); c.rotate(p.rot); const g = c.createLinearGradient(-9 * S, 0, 9 * S, 0); g.addColorStop(0, 'rgba(255,170,40,0)'); g.addColorStop(.5, `rgba(255,220,120,${a})`); g.addColorStop(1, `rgba(255,140,30,${a * .6})`);
      c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 10 * S * p.size, 3 * S * p.size, 0, 0, 7); c.fill(); c.restore(); }
    else { c.fillStyle = `rgba(255,${180 + Math.random() * 60 | 0},80,${a})`; c.beginPath(); c.arc(p.x, p.y, (1.5 + p.size * 1.5) * S * (1 - p.t / p.life * .5), 0, 7); c.fill(); }
  }
  c.restore();
}

function draw(c, P, W, H) {
  c.setTransform(1, 0, 0, 1, 0, 0); c.clearRect(0, 0, W, H);
  const gy = H * .74, S0 = Math.min(H * .56 / 260, W / 360);
  c.fillStyle = '#231e2c'; c.fillRect(0, gy, W, H - gy); c.fillStyle = '#463d55'; c.fillRect(0, gy, W, 3 * S0);
  c.fillStyle = '#2e2839'; const step = 70 * S0;
  for (let x = -((R.ground * S0) % step); x < W; x += step) { c.beginPath(); c.roundRect(x, gy + 12 * S0, step * .7, 10 * S0, 4 * S0); c.fill(); }
  if (!R.char || R.char.ready < R.char.total) return;
  const zk = R.active && R.active.zoom ? clamp01(R.active.zoom(R.activeT)) : 0, z = 1 - .28 * zk, S = S0 * z;
  const HX = W * .5 - W * .16 * z + W * .07 * zk, GX = W * .5 + W * .3 * z + W * .07 * zk;
  const sx = R.shakeT > 0 ? (Math.random() - .5) * 8 * S : 0, sy = R.shakeT > 0 ? (Math.random() - .5) * 6 * S : 0;
  const T = R.target, gh = H * .3 * z, gw = T ? gh * T.fw / T.fh : 0;
  R.G = { x: GX, y: gy - gh * .5, top: gy - gh * .93, gy, w: gw, h: gh };
  R.last = { W, H, S, z, HX, gy, sx, sy, hipYpx: gy + (-LEG_H() + P.rootY - 30) * S, heroX: HX + P.rootX * S };
  const A = api(c);
  if (R.active && R.active.back) { c.save(); R.active.back(A); c.restore(); }
  drawFx(c, 'back', sx, sy);
  drawHero(c, P, S, HX, gy, sx, sy);
  const A2 = api(c);
  if (R.active && R.active.front) { c.save(); R.active.front(A2); c.restore(); }
  if (T) {
    const f = R.hurtT > 0 ? T.hurt[Math.floor(R.clock / .09) % T.hurt.length] : T.idle;
    c.fillStyle = '#0006'; c.beginPath(); c.ellipse(GX + sx, gy + 2 * S, gw * .26, 7 * S, 0, 0, 7); c.fill();
    cell(c, T.img, T.cols, T.rows, f, GX - gw / 2 + sx + (R.hurtT > 0 ? 6 * S : 0), gy - gh * .93 + sy + Math.sin(R.clock * 3) * 1.5 * S, gw, gh, T.flip);
    if (R.burnT >= 0 && R.burnImg) { const a = Math.min(1, R.burnT / .2, Math.max(0, (4 - R.burnT) / .5)), bw = gw * .55, bh = bw * 256 / 192;
      c.save(); c.globalAlpha = a; c.globalCompositeOperation = 'lighter'; cell(c, R.burnImg, 4, 2, Math.floor(R.burnT / .09) % 8, GX - bw / 2 + sx, gy - bh * .95 + sy, bw, bh); c.restore(); }
  }
  drawFx(c, 'front', sx, sy);
  drawParticles(c, S);
  if (R.flashT > 0) { c.fillStyle = `rgba(255,236,190,${R.flashT * 1.4})`; c.fillRect(0, 0, W, H); }
  for (const p of R.pops) { const k = p.t / .9; c.globalAlpha = Math.max(0, 1 - Math.max(0, k - .6) / .4);
    c.font = `800 ${Math.round(W * (p.big ? .07 : .042))}px Inter, sans-serif`; c.textAlign = 'center'; c.lineWidth = W * .01; c.strokeStyle = '#1a0a06';
    const yy = p.y - k * H * .06; c.strokeText(p.txt, p.x, yy); c.fillStyle = p.col; c.fillText(p.txt, p.x, yy); c.globalAlpha = 1; }
  if (R.active && R.active.overlay) { c.save(); R.active.overlay(api(c)); c.restore(); }
  c.textAlign = 'start';
  if (R.trail.length > 2) {
    c.beginPath(); c.moveTo(R.trail[0][0][0], R.trail[0][0][1]);
    R.trail.forEach(p => c.lineTo(p[0][0], p[0][1])); for (let i = R.trail.length - 1; i >= 0; i--) c.lineTo(R.trail[i][1][0], R.trail[i][1][1]);
    const g = c.createLinearGradient(R.trail[0][0][0], R.trail[0][0][1], R.tip[0], R.tip[1]);
    g.addColorStop(0, '#ff5a1e00'); g.addColorStop(.6, '#ff7a1acc'); g.addColorStop(1, '#ffe08aee'); c.fillStyle = g; c.fill();
  }
}

/* ---------- follow-through (secondary motion) ---------- */
// each channel chases its target like a spring: k = stiffness, z = damping (<1 overshoots a little)
R.follow = { head: [140, .55], torso: [420, .7], upB: [260, .55], foreB: [200, .5], foreF: [520, .5], sword: [700, .48], shinF: [500, .7], shinB: [500, .7] };
const SPR = {};
function follow(pose, dt) {
  const o = Object.assign({}, pose);
  for (const n in R.follow) {
    const [k, z] = R.follow[n], tg = pose[n]; let s = SPR[n];
    if (!s || dt <= 0) { if (!s) SPR[n] = { x: tg, v: 0 }; continue; }
    let d = ((((tg - s.x) % 360) + 540) % 360) - 180; s.x = tg - d;           // unwrap
    const steps = Math.max(1, Math.ceil(dt / .004)), h = dt / steps, c = 2 * z * Math.sqrt(k);
    for (let i = 0; i < steps; i++) { s.v += (k * (tg - s.x) - c * s.v) * h; s.x += s.v * h; }
    o[n] = s.x;
  }
  return o;
}

/* ---------- main loop ---------- */
R.mount = function (canvas) {
  R.cv = canvas; R.ctx = canvas.getContext('2d'); let lastT = performance.now(); const fr = [];
  const frame = now => {
    const real = Math.min(.05, (now - lastT) / 1000); lastT = now; const dt = real * R.speed;
    fr.push(now); while (fr.length && now - fr[0] > 1000) fr.shift(); R.fps = fr.length;
    R.baseT += dt; if (R.base === 'walk') R.ground += dt * 95;
    let pose = R.base === 'walk' ? walk(R.baseT) : idle(R.baseT), label = R.base.toUpperCase();
    const m = R.active;
    if (m && R.activeT >= 0) {
      const pv = R.activeT; R.activeT += dt; const t = R.activeT; label = m.label || m.id.toUpperCase();
      const k = clamp01(Math.min(t / m.blendIn, (m.len - t) / m.blendOut));
      pose = mix(pose, Object.assign({}, BASE, m.pose(Math.min(t, m.len))), t < m.len ? k : 0);
      if (m.tick) m.tick(t, pv, dt, api());
      if (m.trail && m.trail(t)) { R.trail.push([R.tip.slice(), R.mid.slice()]); if (R.trail.length > (m.trailLen || 9)) R.trail.shift(); } else if (R.trail.length) R.trail.shift();
      const finished = m.done ? m.done(t) : t >= m.len;
      if (finished) { R.active = null; R.activeT = -1; R.wingMul = 1; if (m.after) m.after(); }
    } else if (R.trail.length) R.trail.shift();
    R.wingMul = m && R.activeT >= 0 && m.wingMul ? m.wingMul(R.activeT) : 1;
    if (R.burnT >= 0) { const pb = R.burnT; R.burnT += dt; if (Math.floor(pb / .5) !== Math.floor(R.burnT / .5) && R.burnT > .4) R.pop('BURN ' + (1200 + Math.round(Math.random() * 300)).toLocaleString('en-US'), R.last.W * (.76 + Math.random() * .08), R.last.H * .48, '#ff6a3a', false); if (R.burnT > 4) R.burnT = -1; }
    R.shakeT = Math.max(0, R.shakeT - real); R.hurtT = Math.max(0, R.hurtT - dt); R.flashT = Math.max(0, R.flashT - real * 1.2);
    for (const p of R.pops) p.t += dt; R.pops = R.pops.filter(p => p.t < .9);
    for (const f of R.fxs) f.t += dt; R.fxs = R.fxs.filter(f => f.t < f.frames.length * f.fd);
    for (const p of R.parts) { p.t += dt; p.x += p.vx * dt; p.y += p.vy * dt; p.rot += p.vr * dt; if (p.kind === 1) { p.vy += 25 * dt; p.vx *= .99; p.x += Math.sin(p.t * 5 + p.rot) * .6; } else { p.vx *= .97; p.vy *= .97; } }
    R.parts = R.parts.filter(p => p.t < p.life);
    if (R.fromPose && R.fadeT < 1) { R.fadeT = Math.min(1, R.fadeT + dt / .18); pose = mix(R.fromPose, pose, io(R.fadeT)); }
    if (R.follow) pose = follow(pose, dt);
    R.current = pose; R.clock += dt;
    const vx = dt > 0 ? (pose.rootX - R.prevX) / dt : 0; R.prevX = pose.rootX;
    const extra = R.active && R.active.capeExtra ? R.active.capeExtra(R.activeT, R.clock) : 0;
    const tgt = Math.max(-6, Math.min(40, (R.base === 'walk' ? 16 : 5) + extra + Math.sin(R.clock * 2.2) * 3 + vx * .35));
    R.capeV += ((tgt - R.capeA) * 90 - R.capeV * 12) * dt; R.capeA += R.capeV * dt;
    const dpr = Math.min(devicePixelRatio || 1, 2), W = Math.round(canvas.clientWidth * dpr), H = Math.round(canvas.clientHeight * dpr);
    if (canvas.width !== W || canvas.height !== H) { canvas.width = W; canvas.height = H; }
    draw(R.ctx, pose, W, H);
    R.label = label; if (R.onFrame) R.onFrame(R);
    requestAnimationFrame(frame);
  };
  requestAnimationFrame(frame);
};

global.RIG = R;
})(window);
