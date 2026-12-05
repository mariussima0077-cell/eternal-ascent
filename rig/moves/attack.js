/* attack.js — basic attack: raise sword overhead, short hold, fast strike with trail + tiny hit-stop, recover. */
(() => { const { K, io, out, sampleK } = RIG;
const KS = [K(0, io, {}),
  K(.10, io, { rootX: -2, rootY: 2, torso: -4, head: -3, upF: -110, foreF: -50, sword: -60, upB: -10, foreB: -25, thighF: -6, shinF: 8, thighB: 4, shinB: 8, wingB: -10, wingF: -12 }),
  K(.20, io, { rootX: -5, rootY: 4, torso: -10, head: -6, upF: 150, foreF: -35, sword: -80, upB: -30, foreB: -40, thighF: -18, shinF: 22, thighB: 12, shinB: 18, wingB: -24, wingF: -28 }),
  K(.26, io, { rootX: -6, rootY: 5, torso: -12, head: -7, upF: 156, foreF: -38, sword: -86, upB: -32, foreB: -42, thighF: -18, shinF: 24, thighB: 12, shinB: 20, wingB: -28, wingF: -32 }),
  K(.35, out, { rootX: 16, rootY: 4, torso: 12, head: 4, upF: 288, foreF: -8, sword: -28, upB: 25, foreB: -20, thighF: -34, shinF: 12, thighB: 22, shinB: 8, wingB: 20, wingF: 24 }),
  K(.46, io, { rootX: 18, rootY: 3, torso: 14, head: 5, upF: 308, foreF: -6, sword: -18, upB: 28, foreB: -18, thighF: -34, shinF: 12, thighB: 22, shinB: 8, wingB: 12, wingF: 14 }),
  K(.68, io, {})];
const HOLD_AT = .35, HOLD = .06;   // hit-stop
RIG.move({ id: 'attack', label: 'ATTACK', button: 'Attack', len: .74, blendIn: .08, blendOut: .14,
  pose: t => { const u = t < HOLD_AT ? t : t < HOLD_AT + HOLD ? HOLD_AT : t - HOLD; return sampleK(KS, Math.min(u, .68)); },
  wingFps: () => 16, trail: t => t > .3 && t < .5,
  tick: (t, pv) => { if (pv < .3 && t >= .3) { RIG.hurt(.2); RIG.damage(3000 + Math.random() * 900); } }
}); })();
