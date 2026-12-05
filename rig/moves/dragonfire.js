/* dragonfire.js — SKILL DRAGONFIRE WRATH: charge with a fire swirl, jump + forward flip, slam (fire pillar on the target), recover. */
(() => { const { K, io, out, sampleK } = RIG;
const CHG = { rootY: 10, torso: 10, head: 4, upF: -150, foreF: -40, sword: 10, upB: -120, foreB: -50, thighF: -40, shinF: 50, thighB: 20, shinB: 40, wingB: -20, wingF: -24 };
const SLAM = { spin: 360, rootX: 40, rootY: 8, torso: 12, head: 6, upF: 286, foreF: -8, sword: 2, upB: 40, foreB: -20, thighF: -50, shinF: 60, thighB: 30, shinB: 30, wingB: 20, wingF: 24 };
const KS = [K(0, io, {}), K(.25, io, CHG), K(.7, io, { ...CHG, rootY: 14, torso: 12 }),
  K(.78, io, { ...CHG, rootY: -12, thighF: -10, shinF: 5, thighB: 10, shinB: 5, wingB: 18, wingF: 22 }),
  K(.95, out, { spin: 200, rootX: 20, rootY: -62, torso: 0, head: 0, upF: 160, foreF: -20, sword: -10, upB: 150, foreB: -30, thighF: -80, shinF: 110, thighB: -60, shinB: 100, wingB: -30, wingF: -34 }),
  K(1.12, io, { spin: 360, rootX: 34, rootY: -28, torso: -6, head: -4, upF: 150, foreF: -30, sword: -40, upB: 140, foreB: -40, thighF: -30, shinF: 30, thighB: 10, shinB: 30, wingB: -36, wingF: -40 }),
  K(1.24, out, SLAM), K(1.5, io, { ...SLAM, rootY: 12 }), K(2.0, io, { spin: 360 })];
const HIT = 1.24;
function swirl(A, front, k) {   // fire ribbons orbiting the hero while charging
  const c = A.c, S = A.S, cx = A.heroX + A.sx, cy = A.hipYpx + A.sy;
  c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
  for (let r = 0; r < 3; r++) { const a0 = A.clock * 7 + r * 2.1;
    for (let j = 0; j < 14; j++) { const a = a0 + j * .12; if ((Math.sin(a) > 0) !== front) continue;
      const rx = 78 * S * k, ry = 26 * S * k, yy = cy - (r * 34 - 10) * S * k + Math.sin(a * .5) * 6 * S;
      c.strokeStyle = `rgba(255,${120 + j * 9},${30 + j * 4},${(front ? .55 : .9) * (j / 14)})`; c.lineWidth = (2 + j * .7) * S;
      c.beginPath(); c.moveTo(cx + Math.cos(a) * rx, yy + Math.sin(a) * ry); c.lineTo(cx + Math.cos(a + .14) * rx, yy + Math.sin(a + .14) * ry); c.stroke(); } }
  c.restore();
}
const swk = t => t > .05 && t < .9 ? Math.min(1, (t - .05) / .3) * (t > .72 ? Math.max(0, (.9 - t) / .18) : 1) : 0;
RIG.move({ id: 'dragonfire', label: 'DRAGONFIRE WRATH', button: 'SKILL', cls: 'ult', len: 2.0,
  pose: t => { const p = sampleK(KS, t); p.spin = p.spin % 360; if (t > .25 && t < .7) p.rootY += Math.sin(t * 40) * .8; return p; },
  trail: t => t > 1.18 && t < 1.3, trailLen: 5,
  back: A => { const k = swk(A.t); if (k > 0) swirl(A, false, .6 + k * .5); },
  front: A => { const k = swk(A.t), t = A.t; if (k > 0) swirl(A, true, .6 + k * .5);
    if (t > .15 && t < 1.6) { const a = Math.min(1, (t - .15) / .3, (1.6 - t) / .3), c = A.c;   // blazing sword
      c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
      c.strokeStyle = `rgba(255,110,20,${.45 * a})`; c.lineWidth = 16 * A.S; c.beginPath(); c.moveTo(A.hilt[0], A.hilt[1]); c.lineTo(A.tip[0], A.tip[1]); c.stroke();
      c.strokeStyle = `rgba(255,220,120,${.6 * a})`; c.lineWidth = 5 * A.S; c.stroke(); } },
  overlay: A => { const t = A.t; if (t < 1.1) RIG.banner(A.c, 'DRAGONFIRE WRATH', Math.min(1, t / .15, (1.1 - t) / .25), A.H * .16, .06, '#ffc04a', '#ffc04a'); },
  tick: (t, pv, dt, A) => { if (pv < HIT && t >= HIT) {
    RIG.shake(.28); RIG.hurt(.45);
    RIG.boom({ img: RIG.FX.circle, cols: 8, rows: 3, frames: [10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23], fd: .05, x: A.tip[0], y: A.gy, w: A.W * .38 });
    RIG.boom({ img: RIG.FX.circle, cols: 8, rows: 3, frames: [8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23], fd: .055, x: A.G.x, y: A.gy, w: A.W * .5 });
    RIG.damage(36000 + Math.random() * 8000, { big: true, color: '#ffd24a' }); } }
}); })();
