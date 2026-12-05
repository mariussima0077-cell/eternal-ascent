/* inferno.js — ULTIMATE DRAGON'S INFERNO: sword to the sky, the game's dragon flies in behind the hero, hero commands, fire jet over the hero, 3 hits + BURN. */
(() => { const { K, io, out, sampleK, lerp } = RIG;
const UP = { rootY: 5, torso: -8, head: -12, upF: 190, foreF: -8, sword: -4, upB: -50, foreB: -70, thighF: -10, shinF: 14, thighB: 8, shinB: 12, wingB: -30, wingF: -34 };
const CMD = { rootX: 6, rootY: 5, torso: 8, head: 2, upF: 268, foreF: -4, sword: 0, upB: 20, foreB: -30, thighF: -26, shinF: 14, thighB: 18, shinB: 10, wingB: -10, wingF: -12 };
const KS = [K(0, io, {}), K(.35, io, UP), K(1.2, io, { ...UP, rootY: 3, torso: -6, head: -10, upF: 186, wingB: -26, wingF: -30 }),
  K(1.45, out, CMD), K(2.75, io, { ...CMD, rootY: 4, torso: 7, upF: 266 }), K(3.15, io, {})];
const DR = { mx: 313 / 384, my: 148 / 310 };
function dragonFrame(t) {
  if (t < 1.0) return [Math.floor(t / .055) % 8, 'in'];
  if (t < 1.44) return [t < 1.09 ? 8 : t < 1.22 ? 9 : 10, 'open'];
  if (t < 2.55) return [Math.floor((t - 1.44) / .09) % 2 ? 12 : 11, 'hold'];
  if (t < 2.82) return [13 + Math.min(2, Math.floor((t - 2.55) / .09)), 'close'];
  return [Math.floor(t / .055) % 8, 'out'];
}
function streamFrame(t) { const s = t - 1.3; if (s < 0 || t > 2.62) return -1;
  if (s < .225) return Math.floor(s / .075); if (t < 2.47) return [3, 4, 5, 4][Math.floor((s - .225) / .075) % 4]; return 6 + Math.min(1, Math.floor((t - 2.47) / .075)); }
RIG.move({ id: 'inferno', label: "DRAGON'S INFERNO", button: 'ULTIMATE', cls: 'ult', len: 3.15, done: t => t > 3.6,
  pose: t => { const p = sampleK(KS, t); if (t > .4 && t < 2.8) { p.torso += Math.sin(t * 9) * .8; p.head += Math.sin(t * 9 + 1); } return p; },
  back: A => { const c = A.c, u = A.t, W = A.W, H = A.H, S = A.S, sx = A.sx, sy = A.sy, gy = A.gy, HX = A.HX, F = RIG.FX;
    const mouth = [HX - 22 * S + sx, gy - 215 * S + sy];
    const dk = Math.min(1, u / .3, Math.max(0, (3.3 - u) / .4)); c.fillStyle = `rgba(8,4,12,${.42 * dk})`; c.fillRect(0, 0, W, H);
    if (u > .1 && u < 1.5) { const f = u < .42 ? Math.min(3, Math.floor((u - .1) / .08)) : 2 + Math.floor(u / .1) % 2, cw = 230 * S, a = Math.min(1, (1.5 - u) / .3);
      c.globalAlpha = a; RIG.cell(c, F.circle, 8, 3, f, HX - cw / 2 + sx, gy - cw * 384 / 288 * .8 + sy, cw, cw * 384 / 288); c.globalAlpha = 1; }
    if (u > .35 && u < 3.6) { const [f, ph] = dragonFrame(u), dw = W * .56, dh = dw * 310 / 384; let x = mouth[0] - dw * DR.mx, y = mouth[1] - dh * DR.my, a = 1;
      if (ph === 'in') { const k = RIG.out(Math.min(1, (u - .35) / .65)); x = lerp(-dw, x, k); y = lerp(y - 50 * S, y, k); }
      if (ph === 'out') { const k = RIG.io(Math.min(1, (u - 2.82) / .7)); x += k * W * .9; y -= k * H * .35; a = 1 - k * .6; }
      c.globalAlpha = a; RIG.cell(c, F.dragon, 4, 4, f, x, y, dw, dh); c.globalAlpha = 1; }
    const sf = streamFrame(u);
    if (sf >= 0) { const gm = [A.G.x, A.gy - A.G.h * .45], L = gm[0] + A.G.w * .25 - mouth[0], dwj = L * 1.04, dhj = dwj * 256 / 768 * .85;
      c.save(); c.translate(mouth[0], mouth[1]); c.rotate(Math.atan2(gm[1] - mouth[1], L)); c.globalCompositeOperation = 'lighter'; RIG.cell(c, F.stream, 2, 4, sf, -dwj * 10 / 768, -dhj / 2, dwj, dhj); c.restore(); } },
  overlay: A => { const u = A.t; if (u >= 1.6) return; const a = Math.min(1, (u - .1) / .2, (1.6 - u) / .3); if (a <= 0) return;
    const c = A.c, W = A.W, k = RIG.out(Math.min(1, Math.max(0, (u - .1) / .35))), tx = lerp(W * .2, W * .5, k), ty = A.H * .2;
    c.globalAlpha = a; c.textAlign = 'center'; c.font = `700 ${Math.round(W * .085)}px Cinzel, serif`; c.lineWidth = W * .012; c.strokeStyle = '#2a0805'; c.strokeText("DRAGON'S INFERNO", tx, ty);
    const g = c.createLinearGradient(0, ty - W * .06, 0, ty); g.addColorStop(0, '#ffe08a'); g.addColorStop(1, '#ff7a1a'); c.fillStyle = g; c.fillText("DRAGON'S INFERNO", tx, ty); c.globalAlpha = 1; },
  tick: (t, pv) => { for (const ht of [1.55, 1.95, 2.35]) if (pv < ht && t >= ht) { RIG.shake(.16); RIG.hurt(.3); RIG.damage(18000 + Math.random() * 6000, { big: true, color: '#ffb347' }); RIG.burn(); } }
}); })();
