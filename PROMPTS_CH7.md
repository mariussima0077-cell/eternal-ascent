# Capitolul 7 – The Crystal Mines (monștrii noi) – ✅ COMPLET v0.206-v0.207 (lizard, stalker, maw, geode în joc)

Rețeta ca la cap. 6: concept → walk → attack → (skill) → hit+death. Trimise de Claude direct în ChatGPT (Chrome-ul lui Marius), pozele urcate pe GitHub prin „Upload files”.
Numerotare: lizard #82 concept → #83 walk → #84 attack → #85 hit+death; stalker #86 → #87 → #88 → #89; Resonance Maw (mini) #90 → #91 walk → #92 attack → #93 skill → #94 hit+death; Hollow Geode (boss) #95 → #96 walk → #97 attack → #98 skill → #99 hit+death.
Referințele conceptelor: `tools/make_ref_ch78.py` (monstrul vechi din istoria git `art/ch7/old_*.webp` + stilul cap. 6 + harta `map6.jpg`) → `art/ref/NN_key_concept_ref.jpg`. Mărime: 1536x1024.

## #82 – CRYSTAL LIZARD CONCEPT – referință `art/ref/82_lizard_concept_ref.jpg`
```
#82 – CRYSTAL LIZARD CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 6 monster in the reference. The normal monster of chapter 7 (The Crystal Mines, a deep mine full of glowing purple and pink crystals): a fierce crystal lizard, dark violet stone-like scales, sharp glowing purple amethyst crystals growing along its spine and tail, strong clawed legs, a snarling jaw with sharp teeth, glowing magenta eyes, small crystal dust sparkles around it (idea from the old pixel lizard in the reference, redrawn cute-scary in the new style). It must look wild and hostile, not like a cute pet. No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle and hissing, 2 running, 3 lunging forward to bite; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #86 – CRYSTAL STALKER CONCEPT – referință `art/ref/86_stalker_concept_ref.jpg`
```
#86 – CRYSTAL STALKER CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 6 monster in the reference. The second normal monster of chapter 7 (The Crystal Mines): a creepy giant crystal spider, dark blue-violet armored body covered with sharp glowing blue and purple crystal shards, long pointed crystal legs, small fangs, several small glowing blue eyes (idea from the old pixel crystal spider in the reference, redrawn cute-scary in the new style). It must look hostile and dangerous. No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, legs ready, 2 skittering forward, 3 rearing up to strike with the front crystal legs; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, legs on the same ground line. No text, no ground, no shadow, no other objects.
```

## #90 – THE RESONANCE MAW CONCEPT (mini-boss) – referință `art/ref/90_maw_concept_ref.jpg`
```
#90 – THE RESONANCE MAW CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 6 mini-boss in the reference. The chapter 7 mini-boss: a big floating crystal creature, a round armored body of dark bronze-gold metal and violet rock with a huge glowing purple crystal core in the middle like an eye, a wide jagged mouth under the core full of crystal teeth, six long curved purple crystal claws around it like legs, small crystals orbiting it, a faint purple resonance glow (idea from the old pixel crystal orb in the reference, redrawn in the new style). It hovers a little above the ground. No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 hovering idle, 2 moving forward, 3 core flaring bright, claws spread to strike; plus a small face close-up of the core and mouth in the top-left corner. Same size in all poses, every pose fully inside the image, same height above the ground in all poses. No text, no ground, no shadow, no other objects.
```

## #95 – THE HOLLOW GEODE CONCEPT (boss) – referință `art/ref/95_geode_concept_ref.jpg`
```
#95 – THE HOLLOW GEODE CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 6 boss in the reference. The chapter 7 mega boss: a colossal crystal worm rising from a pile of broken rock, its body made of dark grey-violet geode rock segments, the inside of its open mouth a glowing hollow geode full of purple and pink amethyst crystals, huge crystal spikes along its back, small glowing magenta eyes, purple crystal light and dust around it (idea from the old pixel crystal worm in the reference, redrawn in the new style). Majestic and scary, clearly a final boss. No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 risen idle, 2 sliding forward, 3 rearing up with the crystal mouth wide open to strike; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, the base of the body on the same ground line. No text, no ground, no shadow, no other objects.
```

# Animațiile cap. 7 (2 dec, trimise toate deodată de Claude)
Referințele: `tools/make_ref_pose.py` → `art/ref/NN_key_ref.jpg`. Tăiere ca la cap. 6: `cut_free.py … grid` → `art/mon/<nume>_<anim>/` → `tools/build_mon_sheet.py`.

## #83 – referință `art/ref/83_lizard_walk_ref.jpg`
```
#83 – CRYSTAL LIZARD WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal lizard as in the reference (dark violet stone-like scales, sharp glowing purple amethyst crystals along its spine and tail, strong clawed legs, snarling jaws with sharp teeth, glowing magenta eyes). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crystals too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a fast aggressive scuttling run cycle in place, facing LEFT, legs moving like a real lizard, body twisting, tail swinging, head low and hissing, frame 8 leads back to frame 1. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #84 – referință `art/ref/84_lizard_attack_ref.jpg`
```
#84 – CRYSTAL LIZARD ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal lizard as in the reference (dark violet stone-like scales, sharp glowing purple amethyst crystals along its spine and tail, strong clawed legs, snarling jaws with sharp teeth, glowing magenta eyes) and in its walk sheet. Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crystals too), same size as the walk, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing, hissing · 2 crouching low, crystals on the back glowing · 3 lunging forward · 4 jaws wide open · 5 IMPACT: a savage bite far to the LEFT, a burst of purple crystal shards from the jaws · 6 jaws closing · 7 stepping back · 8 back to standing (same as walk frame 1). Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #85 – referință `art/ref/85_lizard_death_ref.jpg`
```
#85 – CRYSTAL LIZARD HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal lizard as in the reference (dark violet stone-like scales, sharp glowing purple amethyst crystals along its spine and tail, strong clawed legs, snarling jaws with sharp teeth, glowing magenta eyes) and in its walk sheet. Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crystals too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – flinches back, small crystal chips · 2 back to standing · 3 big hit – knocked back, head thrown up · 4 staggering, legs buckling · 5 falling on its side · 6 lying on its side, the crystals cracking · 7 the crystals shattering into small pieces, the eyes fading · 8 lying still, dead, no glow, a little crystal dust. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #87 – referință `art/ref/87_stalker_walk_ref.jpg`
```
#87 – CRYSTAL STALKER WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal spider as in the reference (dark blue-violet armored body covered with sharp glowing blue and purple crystal shards, long pointed crystal legs, small fangs, small glowing blue eyes). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (legs and crystals too), same size in all frames, legs on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a creepy fast skittering walk cycle in place, facing LEFT, the crystal legs stepping one after another like a real spider, body bobbing a little, frame 8 leads back to frame 1. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #88 – referință `art/ref/88_stalker_attack_ref.jpg`
```
#88 – CRYSTAL STALKER ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal spider as in the reference (dark blue-violet armored body covered with sharp glowing blue and purple crystal shards, long pointed crystal legs, small fangs, small glowing blue eyes) and in its walk sheet. Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (legs too), same size as the walk, legs on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing on its legs · 2 rearing up, front legs raised, eyes glowing · 3 front crystal legs pulled back · 4 lunging forward · 5 IMPACT: both front crystal legs stab down far to the LEFT, a burst of blue-purple crystal shards · 6 legs still forward · 7 pulling back · 8 back to standing (same as walk frame 1). Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #89 – referință `art/ref/89_stalker_death_ref.jpg`
```
#89 – CRYSTAL STALKER HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal spider as in the reference (dark blue-violet armored body covered with sharp glowing blue and purple crystal shards, long pointed crystal legs, small fangs, small glowing blue eyes) and in its walk sheet. Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (legs too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, crystal chips · 2 back to standing · 3 big hit – knocked back, legs flailing · 4 legs buckling · 5 flipping over on its back · 6 on its back, legs curling up · 7 the crystal shards cracking and falling off, eyes fading · 8 a still curled-up dead spider, no glow, a little crystal dust. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #91 – referință `art/ref/91_maw_walk_ref.jpg`
```
#91 – THE RESONANCE MAW WALK (hover) – Eternal Ascent. 2D mobile RPG mini-boss sprite sheet, glossy painted dark-fantasy style, exactly the same Resonance Maw as in the reference (a floating round armored body of dark bronze-gold metal and violet rock, a huge glowing purple crystal core in the middle like an eye, a jagged mouth full of crystal teeth under it, six long curved purple crystal claws around it, small crystals orbiting it). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (claws and orbiting crystals too), same size in all frames, the same height above the bottom of each cell. Do NOT draw lines between the cells.
Animation: a slow menacing hovering move cycle in place, facing LEFT, bobbing up and down a little, the six claws moving like legs in the air, the orbiting crystals circling, the core pulsing, frame 8 leads back to frame 1. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #92 – referință `art/ref/92_maw_attack_ref.jpg`
```
#92 – THE RESONANCE MAW ATTACK – Eternal Ascent. 2D mobile RPG mini-boss sprite sheet, glossy painted dark-fantasy style, exactly the same Resonance Maw as in the reference (a floating round armored body of dark bronze-gold metal and violet rock, a huge glowing purple crystal core in the middle like an eye, a jagged mouth full of crystal teeth under it, six long curved purple crystal claws around it, small crystals orbiting it) and in its walk sheet. Start from the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (claws too), same size as the walk, the same height above the bottom of each cell. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hovering · 2 the front claws pulling back, core glowing brighter · 3 leaning forward, mouth opening · 4 rushing forward · 5 IMPACT: the front crystal claws slash far to the LEFT, a burst of purple crystal shards and sparks · 6 claws still forward · 7 pulling back · 8 back to hovering (same as walk frame 1). Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #93 – referință `art/ref/93_maw_skill_ref.jpg`
```
#93 – THE RESONANCE MAW – RESONANT SHRIEK – Eternal Ascent. 2D mobile RPG mini-boss sprite sheet, glossy painted dark-fantasy style, exactly the same Resonance Maw as in the reference (a floating round armored body of dark bronze-gold metal and violet rock, a huge glowing purple crystal core in the middle like an eye, a jagged mouth full of crystal teeth under it, six long curved purple crystal claws around it, small crystals orbiting it) and in its walk sheet. Use the RIGHT pose of the reference (core flaring).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (claws and the sound waves too), same size as the walk, the same height above the bottom of each cell. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hovering · 2 the claws spreading wide · 3 the core glowing bright purple, the orbiting crystals spinning faster · 4 the mouth opening wide, purple rings of energy forming around the core · 5 the core blazing, the whole body shaking · 6 IMPACT: a huge shriek – big purple and pink sound-wave rings and crystal shards blast far to the LEFT from the mouth · 7 the rings fading, sparkles · 8 back to hovering. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #94 – referință `art/ref/94_maw_death_ref.jpg`
```
#94 – THE RESONANCE MAW HIT + DEATH – Eternal Ascent. 2D mobile RPG mini-boss sprite sheet, glossy painted dark-fantasy style, exactly the same Resonance Maw as in the reference (a floating round armored body of dark bronze-gold metal and violet rock, a huge glowing purple crystal core in the middle like an eye, a jagged mouth full of crystal teeth under it, six long curved purple crystal claws around it, small crystals orbiting it) and in its walk sheet. Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (claws too), same size as the walk, the last frames on the ground near the bottom of each cell. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, crystal chips and sparks · 2 back to hovering · 3 big hit – the core cracks and flickers · 4 tilting, the claws drooping, sinking down · 5 crashing onto the ground · 6 the metal shell breaking open, crystals cracking · 7 the core shattering into pieces, purple sparks · 8 a still pile of broken bronze plates, dark rock and dull crystals on the ground, no glow. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #96 – referință `art/ref/96_geode_walk_ref.jpg`
```
#96 – THE HOLLOW GEODE WALK (slither) – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Hollow Geode as in the reference (a colossal crystal worm of dark grey-violet geode rock segments, huge purple crystal spikes along its back, a glowing hollow geode mouth full of purple and pink amethyst crystals, small glowing magenta eyes, rising from a pile of broken rock and crystals). Use the LEFT pose of the reference (risen, upright).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (spikes and the rock base too), same size in all frames, the rock base on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a slow heavy slithering move cycle in place, facing LEFT, staying upright like the LEFT pose, the body segments rippling and swaying, the rock pile at its base grinding, crystal dust, the mouth glowing, frame 8 leads back to frame 1. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #97 – referință `art/ref/97_geode_attack_ref.jpg`
```
#97 – THE HOLLOW GEODE ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Hollow Geode as in the reference (a colossal crystal worm of dark grey-violet geode rock segments, huge purple crystal spikes along its back, a glowing hollow geode mouth full of purple and pink amethyst crystals, small glowing magenta eyes, rising from a pile of broken rock and crystals) and in its walk sheet. Start from the LEFT pose of the reference, then the RIGHT pose (mouth open).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (spikes and the rock base too), same size as the walk, the rock base on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 risen · 2 pulling the head back, mouth glowing · 3 rearing up high, mouth opening wide · 4 diving forward · 5 IMPACT: a huge bite far to the LEFT, crystal teeth snapping, a burst of purple crystal shards · 6 head still forward · 7 pulling back · 8 back to risen (same as walk frame 1). Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #98 – referință `art/ref/98_geode_skill_ref.jpg`
```
#98 – THE HOLLOW GEODE – CRYSTAL ERUPTION – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Hollow Geode as in the reference (a colossal crystal worm of dark grey-violet geode rock segments, huge purple crystal spikes along its back, a glowing hollow geode mouth full of purple and pink amethyst crystals, small glowing magenta eyes, rising from a pile of broken rock and crystals) and in its walk sheet. Use the RIGHT pose of the reference (rearing up, mouth open).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (spikes, rock base and the crystal eruption too), same size as the walk, the rock base on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 risen · 2 rearing up, the crystals on its back glowing brighter · 3 rising high, mouth wide open, glowing purple · 4 roaring, purple light pulsing, the ground shaking · 5 slamming its head down into the ground in front of it · 6 IMPACT: huge sharp purple and pink crystal spikes erupt from the ground far to the LEFT, rock chunks flying · 7 the crystal spikes still standing, sparkles · 8 back to risen. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #99 – referință `art/ref/99_geode_death_ref.jpg`
```
#99 – THE HOLLOW GEODE HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Hollow Geode as in the reference (a colossal crystal worm of dark grey-violet geode rock segments, huge purple crystal spikes along its back, a glowing hollow geode mouth full of purple and pink amethyst crystals, small glowing magenta eyes, rising from a pile of broken rock and crystals) and in its walk sheet. Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (spikes and rock base too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, crystal chips · 2 back to risen · 3 big hit – the geode mouth cracks, the glow flickering · 4 swaying, segments cracking · 5 collapsing backward to the RIGHT · 6 crashing down onto the rock pile, crystals breaking off · 7 the body crumbling into rock pieces, the glow fading · 8 a still pile of dark geode rocks and dull broken crystals, no glow, a little dust. Crystals purple, pink and blue, NOT green. No text, no ground, no shadow, no other objects.
```
