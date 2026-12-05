/* phoenix.js — PHOENIX JUDGEMENT: gather, wing-beat liftoff, hover with aura, 3 slashes x 3 fire blades, giant blade + flash, glide down and land. */
(() => { const { K, io, out, sampleK } = RIG;
const GATH = { rootY: 12, torso: 14, head: 6, upF: -40, foreF: -70, sword: -40, upB: -20, foreB: -50, thighF: -40, shinF: 56, thighB: 24, shinB: 44, wingB: -40, wingF: -44 };
const HOV = { rootX: -10, rootY: -104, torso: -6, head: -4, upF: 150, foreF: -30, sword: -20, upB: -40, foreB: -60, thighF: -34, shinF: 46, thighB: -12, shinB: 58, wingB: -26, wingF: -30 };
const SLD = { ...HOV, torso: 10, head: 4, upF: 292, foreF: -6, sword: -6, upB: 30, foreB: -30, wingB: 10, wingF: 14 };
const SLU = { ...HOV, torso: -10, head: -6, upF: 170, foreF: -14, sword: -8, upB: -60, foreB: -40, wingB: -20, wingF: -24 };
const KS = [K(0, io, {}), K(.35, io, GATH), K(.52, io, { ...GATH, rootY: 15, torso: 16 }),
  K(.64, out, { rootY: -30, torso: -8, head: -10, upF: 160, foreF: -20, sword: -10, upB: -50, foreB: -40, thighF: -6, shinF: 6, thighB: 8, shinB: 10, wingB: 32, wingF: 36 }),
  K(1.05, out, HOV), K(1.22, io, { ...HOV, upF: 160 }),
  K(1.36, out, SLD), K(1.6, io, { ...SLD, rootY: -100 }),
  K(1.74, out, SLU), K(2.0, io, { ...SLU, rootY: -108 }),
  K(2.14, out, SLD), K(2.4, io, { ...SLD, rootY: -102 }),
  K(2.68, io, { ...HOV, rootY: -116, rootX: -18, torso: -18, head: -10, upF: 128, foreF: -30, sword: -30, wingB: -42, wingF: -46 }),
  K(2.8, out, { ...SLD, rootX: 10, torso: 22, head: 6, upF: 298 }),
  K(3.15, io, { ...SLD, rootX: 6, rootY: -88, torso: 16 }),
  K(3.72, io, { rootY: 11, rootX: 2, torso: 9, head: 2, upF: -20, foreF: -50, sword: -50, thighF: -38, shinF: 54, thighB: 22, shinB: 46, wingB: 12, wingF: 14 }),
  K(4.25, io, {})];
const LEN = 4.25;
const SHOTS = [[1.29, 3, 0], [1.68, 3, 1], [2.08, 3, 0], [2.76, 1, 2]];   // [time, blades, kind: 0 down-fan, 1 up-fan, 2 giant]
let blades = [];
const bez = (b, k) => { const u = 1 - k; return [u * u * b.x0 + 2 * u * k * b.cx + k * k * b.x1, u * u * b.y0 + 2 * u * k * b.cy + k * k * b.y1]; };
function launch(kind, j, A) {
  const W = A.W, H = A.H, big = kind === 2, x1 = A.G.x - (big ? 0 : W * .02) + (Math.random() - .5) * W * .04, y1 = A.G.y + (big ? 0 : (j - 1) * H * .035);
  const x0 = A.bpt[0], y0 = A.bpt[1], lift = (kind === 1 ? -1 : 1) * (j - 1) * H * .06 - H * .05;
  blades.push({ x0, y0, cx: (x0 + x1) / 2, cy: Math.min(y0, y1) + lift, x1, y1, t: 0, dur: big ? .42 : .3, big, hit: false, hist: [] });
  for (let i = 0; i < 6; i++) RIG.spark(x0, y0, (Math.random() - .2) * W * .5, (Math.random() - .5) * H * .3, .5, 0, 1);
}
function drawBlades(A) {
  const img = RIG.FX.blade; if (!RIG.ok(img)) return; const c = A.c, fw = img.naturalWidth / 4, fh = img.naturalHeight / 2;
  c.save(); c.globalCompositeOperation = 'lighter';
  for (const b of blades) { const w = A.W * (b.big ? .48 : .25), h = w * fh / fw;
    const put = (x, y, a, f, al, sc) => { c.save(); c.globalAlpha = al; c.translate(x, y); c.rotate(a); c.scale(sc, sc); c.drawImage(img, (f % 4) * fw, Math.floor(f / 4) * fh, fw, fh, -w * .62, -h / 2, w, h); c.restore(); };
    b.hist.forEach((q, i) => put(q[0], q[1], q[2], 4, .1 + i * .06, .75 + i * .04));
    if (!b.hit) { const k = Math.min(1, b.t / b.dur), e = Math.pow(k, 1.45), [x, y] = bez(b, e), [x2, y2] = bez(b, Math.min(1, e + .02));
      put(x, y, Math.atan2(y2 - y, x2 - x), 1 + Math.min(4, Math.floor(k * 5)), 1, b.big ? .9 + k * .3 : .8 + k * .3); }
    else { const k = (b.t - b.dur) / .14; put(b.x1, b.y1, b.ang || 0, k < .5 ? 6 : 7, Math.max(0, 1 - k), 1.2); } }
  c.restore();
}
RIG.move({ id: 'phoenix', label: 'PHOENIX JUDGEMENT', button: 'PHOENIX', cls: 'ult', len: LEN, forceWing: 'gold',
  done: t => t > LEN + .3 && !blades.length,
  onStart: () => { blades = []; },
  pose: t => { const p = sampleK(KS, t); if (t > 1.0 && t < 3.3) { const h = Math.min(1, (t - 1) / .3, (3.3 - t) / .3); p.rootY += Math.sin(t * 5.5) * 4 * h; p.torso += Math.sin(t * 5.5 + 1) * 1.5 * h; } return p; },
  zoom: t => { const a = io(RIG.clamp01((t - .3) / .7)), b = io(RIG.clamp01((t - 3.45) / .7)); return a * (1 - b); },
  wingFps: t => t > .55 && t < 3.5 ? 19 : 11,
  wingMul: t => 1 + .06 * RIG.clamp01((t - .55) / .3) * RIG.clamp01((3.6 - t) / .4),
  capeExtra: (t, clock) => t > .6 && t < 3.5 ? 22 + Math.sin(clock * 9) * 5 : 0,
  back: A => { const c = A.c, u = A.t, W = A.W, H = A.H, S = A.S, gy = A.gy, sy = A.sy, fx0 = A.heroX + A.sx, hy = A.hipYpx;
    const dk = Math.min(1, u / .3, Math.max(0, (4.1 - u) / .5)); c.fillStyle = `rgba(10,5,2,${.4 * dk})`; c.fillRect(0, 0, W, H);
    c.globalCompositeOperation = 'lighter';
    if (u > .05 && u < .75) { const k = Math.min(1, (u - .05) / .45), a = Math.min(1, (.75 - u) / .15);   // gathering ring
      c.strokeStyle = `rgba(255,200,90,${.8 * a})`; c.lineWidth = 3 * S; c.beginPath(); c.ellipse(fx0, gy + sy, 95 * S * k, 18 * S * k, 0, 0, 7); c.stroke();
      const g = c.createRadialGradient(fx0, gy, 0, fx0, gy, 110 * S * k); g.addColorStop(0, `rgba(255,170,60,${.35 * a})`); g.addColorStop(1, 'rgba(255,120,20,0)'); c.fillStyle = g; c.beginPath(); c.ellipse(fx0, gy + sy, 110 * S * k, 26 * S * k, 0, 0, 7); c.fill(); }
    if (u > .6 && u < 1.15) { const k = out((u - .6) / .55), a = 1 - k;   // liftoff shockwave
      c.strokeStyle = `rgba(255,210,120,${.9 * a})`; c.lineWidth = 6 * S * a + 1; c.beginPath(); c.ellipse(fx0, gy + sy, 40 * S + 170 * S * k, 10 * S + 30 * S * k, 0, 0, 7); c.stroke(); }
    if (u > .7 && u < 3.5) { const a = Math.min(1, (u - .7) / .3, (3.5 - u) / .3) * (.75 + Math.sin(u * 12) * .08);   // golden aura behind the hero
      const g = c.createRadialGradient(fx0, hy - 30 * S, 10 * S, fx0, hy - 30 * S, 170 * S); g.addColorStop(0, `rgba(255,200,90,${.45 * a})`); g.addColorStop(.5, `rgba(255,120,30,${.18 * a})`); g.addColorStop(1, 'rgba(255,80,0,0)');
      c.fillStyle = g; c.fillRect(fx0 - 180 * S, hy - 220 * S, 360 * S, 380 * S); }
    c.globalCompositeOperation = 'source-over';
    drawBlades(A); },   // blades stay BEHIND the hero (combat rule 1)
  overlay: A => { const t = A.t; if (t >= 1.3) return; const a = Math.min(1, (t - .05) / .2, (1.3 - t) / .3), k = out(RIG.clamp01((t - .05) / .4));
    RIG.banner(A.c, 'PHOENIX JUDGEMENT', a, A.H * .13 + (1 - k) * A.H * .03, .078, '#fff3c0', '#ffae2a'); },
  tick: (t, pv, dt, A) => {
    const S = A.S, hx = A.heroX, hy = A.gy + (-RIG.LEG_H() + A.P.rootY - 40) * S, gy = A.gy, W = A.W, H = A.H;
    if (t > .08 && t < .62) for (let i = 0; i < 2; i++) { const a = Math.random() * 6.28, r = (60 + Math.random() * 60) * S; RIG.spark(hx + Math.cos(a) * r, gy - Math.random() * 20 * S, -Math.cos(a) * r * 1.6, -(40 + Math.random() * 80) * S, .55, 0, .8); }
    if (pv < .62 && t >= .62) { RIG.shake(.18);
      for (let i = 0; i < 18; i++) RIG.spark(hx - 30 * S + (Math.random() - .5) * 90 * S, hy - 40 * S + (Math.random() - .5) * 70 * S, (Math.random() - .6) * 260 * S, (Math.random() * .4 + .1) * 200 * S, 1.6, 1, .9 + Math.random() * .6);
      for (let i = 0; i < 14; i++) RIG.spark(hx + (Math.random() - .5) * 120 * S, gy, (Math.random() - .5) * 300 * S, -Math.random() * 120 * S, .6, 0, 1); }
    if (t > .9 && t < 3.4 && Math.random() < dt * 9) RIG.spark(hx - 40 * S + (Math.random() - .5) * 80 * S, hy - 60 * S, (Math.random() - .7) * 80 * S, 40 * S + Math.random() * 60 * S, 1.8, 1, .7 + Math.random() * .5);
    if (t > .9 && t < 3.4 && Math.random() < dt * 14) RIG.spark(hx + (Math.random() - .5) * 60 * S, hy + 20 * S, (Math.random() - .5) * 40 * S, -(30 + Math.random() * 50) * S, .8, 0, .7);
    for (const [st0, n, kind] of SHOTS) for (let j = 0; j < n; j++) { const tt = st0 + j * .05; if (pv < tt && t >= tt) launch(kind, j, A); }
    for (const b of blades) { b.t += dt; if (b.hit) continue;
      const k = Math.min(1, b.t / b.dur), e = Math.pow(k, 1.45), q = bez(b, e), q2 = bez(b, Math.min(1, e + .02)); b.ang = Math.atan2(q2[1] - q[1], q2[0] - q[0]);
      b.hist.push([q[0], q[1], b.ang]); if (b.hist.length > 5) b.hist.shift();
      if (Math.random() < .6) RIG.spark(q[0], q[1], (Math.random() - .5) * 60, (Math.random() - .5) * 60, .35, 0, .6);
      if (b.t >= b.dur) { b.hit = true; b.hist = []; const crit = !b.big && Math.random() < .3;
        RIG.boom({ img: RIG.FX.impact, cols: 4, rows: 2, frames: [0, 1, 2, 3, 4, 5, 6, 7], fd: b.big ? .07 : .055, x: b.x1, y: gy, w: W * (b.big ? .44 : .2), ay: .84 });
        RIG.shake(b.big ? .38 : .1); RIG.hurt(b.big ? .5 : .22); if (b.big) RIG.flash(.3);
        RIG.damage(b.big ? 46000 + Math.random() * 9000 : (crit ? 11000 : 4200) + Math.random() * 1500, { big: b.big, crit });
        for (let i = 0; i < (b.big ? 22 : 7); i++) RIG.spark(b.x1, b.y1, (Math.random() - .5) * 420, -Math.random() * 300, .7, Math.random() < .3 ? 1 : 0, 1); } }
    blades = blades.filter(b => b.t < b.dur + .14);
  }
}); })();
