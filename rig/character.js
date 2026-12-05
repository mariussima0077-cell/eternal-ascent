/* hero.js — Eternal Ascent hero (★1), parts from the RIG1 sheet. Character config only: parts, joints, wings, target, FX images. */
RIG.character({
  partsDir: 'parts/',
  // pivot / end = joint points inside each PNG (px); dir = where pivot->end points on the rig; s = scale [sx, sy]
  parts: {
    head:  { pivot: [160, 292], end: [160, 0],   dir: 'up',   s: [.265, .265] },
    torso: { pivot: [140, 250], end: [140, 15],  dir: 'up',   s: [.26, .26] },
    scarf: { pivot: [180, 45],  end: [180, 300], dir: 'down', s: [.22, .22] },
    cape:  { pivot: [215, 22],  end: [215, 360], dir: 'down', s: [.27, .27] },
    upF:   { pivot: [88, 55],   end: [100, 225], dir: 'down', s: [.18, .18] },
    foreF: { pivot: [25, 62],   end: [172, 62],  dir: 'down', s: [.18, .18] },
    fistF: { pivot: [18, 62],   end: [122, 62],  dir: 'down', s: [.18, .18] },
    upB:   { pivot: [88, 55],   end: [100, 225], dir: 'down', s: [.18, .18] },
    foreB: { pivot: [25, 62],   end: [172, 62],  dir: 'down', s: [.18, .18] },
    fistB: { pivot: [18, 62],   end: [122, 62],  dir: 'down', s: [.18, .18] },
    thigh: { pivot: [80, 28],   end: [84, 262],  dir: 'down', s: [.17, .14] },
    shin:  { pivot: [76, 26],   end: [76, 284],  dir: 'down', s: [.17, .14] },
    boot:  { pivot: [68, 16],   end: [68, 178],  dir: 'down', s: [.16, .16] },
    sword: { pivot: [111, 660], end: [111, 0],   dir: 'down', s: [.2, .2] }
  },
  darkBack: ['thigh', 'shin', 'boot'],
  // points on the TORSO png (px): where the neck, shoulders, hips, cape and wings attach
  torsoPoints: { neck: [150, 8], shF: [62, 88], shB: [196, 76], hipF: [170, 245], hipB: [108, 245], cape: [110, 30], wing: [95, 70] },
  // Awakening wings: 8-frame flap strips from the game (assets/aw_wings_*.webp); ax/ay = wing root inside a frame
  wings: {
    small: { file: '../assets/aw_wings_small.webp', h: 165, ax: .79, ay: .88 },
    fire:  { file: '../assets/aw_wings_fire.webp',  h: 190, ax: .79, ay: .86 },
    gold:  { file: '../assets/aw_wings_gold.webp',  h: 215, ax: .79, ay: .86 }
  },
  wingDefault: 'small'
});
// test target: the game's goblin sheet (8x3, idle 8, hurt 16-17), flipped to face the hero
RIG.targetSheet({ file: '../assets/mon_goblin.webp', cols: 8, rows: 3, fw: 480, fh: 400, idle: 8, hurt: [16, 17], flip: true });
RIG.burnImg = RIG.LOADI('../assets/fx_burn.webp');
// shared FX images used by the moves (all are the game's own sprite sheets)
RIG.FX = {
  dragon: RIG.LOADI('../assets/fx_dragon.webp'),        // 4x4: 0-7 fly, 8-10 open, 11-12 hold, 13-15 close
  stream: RIG.LOADI('../assets/fx_dstream.webp'),       // 2x4 fire jet
  circle: RIG.LOADI('../assets/fx_dragonfire.webp'),    // 8x3: 0-3 magic circle, 8-23 fire pillar
  blade:  RIG.LOADI('../assets/fx_phxblade.webp'),      // 4x2 golden fire blade
  impact: RIG.LOADI('../assets/fx_phximpact.webp')      // 4x2 golden explosion
};
