# BOSS RUSH – monștrii refăcuți de la zero (1 dec 2026)

Marius (1 dec): „facem boss rush”. Boss Rush = la fiecare stage câțiva minioni + un boss, HP-ul eroului rămâne între lupte (`RUSH_BOSSES`, `RUSH_MIN` în index.html). Acum toți sunt înlocuiți cu goblin/orc/boss din cap. 1 (v0.129, pozele vechi șterse; originalele pixel în `art/rush/old_*.webp`).
- 3 BOSS-I (se rotesc): **MOLTEN TITAN** (`lgolem`, skill MAGMA ERUPTION: lavă din pământ + DEF −50 % 5 s) · **MALZAREK, THE VOID LORD** (`demon`, VOID BEAM: silence 4 s + ULT −30 %) · **CAPTAIN DREADTIDE** (`pirate`, PHANTOM SHIP: șterge scutul + orbire 4 s).
- 3 MINIONI: frost wolf (`fwolf`), crystal lizard (`clizard`), void scorpion (`vscorp`).

Rețeta (ca la monștrii cap. 1, `PROMPTS_HERO.md` „Cum continuăm cu monștrii”): concept → walk 8 → attack 8 (impact cadrul 5) → skill 8 → hit 2 + death 6. Privesc spre STÂNGA, fond verde, culoarea lor nu verde.
Ordinea: #B1-#B5 Molten Titan → #B6-#B10 Malzarek → #B11-#B15 Dreadtide → minionii (#B16…). Referințe: `tools/make_ref_rush.py`.

## #B1 – MOLTEN TITAN CONCEPT (trimis 1 dec) – referință `art/ref/B1_lgolem_concept_ref.jpg`
1536x1024, fond verde, 3 poze + fața, spre STÂNGA. Boss mare (în joc ~1,6 × eroul, ca Warchief Grak).
```
#B1 – MOLTEN TITAN CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 boss and the young knight hero in the reference. A huge Boss Rush boss, the MOLTEN TITAN: a massive living lava golem made of dark volcanic rock plates with glowing orange-red magma cracks, burning eyes in a heavy rocky head, big red lava crystals growing from its shoulders and back, gold-bronze armor bands and a torn red cloth banner at the waist, giant rock fists, holding a huge molten stone hammer (idea from the old pixel golem in the reference, but redrawn in the new style, more epic). No green anywhere on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle with the hammer, 2 walking heavily, 3 slamming the hammer into the ground with a burst of lava and magma crystals (MAGMA ERUPTION); plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```
✅ #B1 primit (`art/rush/B1_lgolem_concept.png`): 1 idle cu ciocanul, 2 mers (**referința pentru walk**), 3 MAGMA ERUPTION (ciocanul în pământ, cristale de lavă).

## #B2 – MOLTEN TITAN WALK (trimis 1 dec) – referință `art/ref/B2_lgolem_walk_ref.jpg` (poza din mijloc)
1536x1024, 4×2 cadre de 384×512, spre STÂNGA, buclă (8 → 1).
```
#B2 – MOLTEN TITAN WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Molten Titan as in the reference (massive lava golem of dark volcanic rock plates with glowing orange-red magma cracks, burning eyes, red lava crystals on the shoulders and back, gold-bronze armor bands, torn red cloth banner at the waist, giant rock fists, huge molten stone hammer held low in one hand). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crystals, hammer and fists too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation: a slow, very heavy stomping walk cycle in place, facing LEFT, big heavy steps, the hammer dragging and swinging a little, the free fist swinging, magma cracks glowing, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```
✅ #B2 primit (`art/rush/B2_lgolem_walk.png` → `AX=440 MON=1 tools/cut_free.py … 2 1.0 0 grid` → `art/mon/lgolem_walk/0-7.png`, 768×640).

## #B3 – MOLTEN TITAN ATTACK (trimis 1 dec) – referință `art/ref/B3_lgolem_attack_ref.jpg` (poza din stânga)
1536x1024, 4×2 cadre de 384×512, spre STÂNGA, lovitură orizontală cu ciocanul, IMPACT la cadrul 5 (în joc `attack.hit`).
```
#B3 – MOLTEN TITAN ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Molten Titan as in the reference (massive lava golem of dark volcanic rock plates with glowing orange-red magma cracks, burning eyes, red lava crystals on the shoulders and back, gold-bronze armor bands, torn red cloth banner at the waist, giant rock fists, huge molten stone hammer). Same size as the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crystals and hammer too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation, facing LEFT: 1 ready stance holding the hammer · 2 pulls the hammer back over his right shoulder · 3 winds up, body twisting, magma cracks glowing brighter · 4 starts a big horizontal swing toward the LEFT · 5 IMPACT – the hammer fully forward at the LEFT edge of the cell with a burst of lava sparks and a fiery swing trail · 6 follow-through, small embers · 7 pulls the hammer back · 8 back in the ready stance like frame 1. No text, no ground, no shadow, no other objects.
```
✅ #B3 primit (`art/rush/B3_lgolem_attack.png` → `art/mon/lgolem_attack/0-7.png`, scale 1,0 = cât walk). IMPACT = cadrul 5 (index 4).

## #B4 – MOLTEN TITAN „MAGMA ERUPTION” (skill, trimis 1 dec) – referință `art/ref/B4_lgolem_skill_ref.jpg` (poza din dreapta)
1536x1024, 4×2 cadre de 384×512, spre STÂNGA. Telegraf (ridică ciocanul, lava strălucește) → IZBEȘTE pământul la cadrul 6 (în joc: lovitură grea + DEF erou −50 % 5 s + ecranul tremură).
```
#B4 – MOLTEN TITAN MAGMA ERUPTION – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Molten Titan as in the reference (massive lava golem of dark volcanic rock plates with glowing orange-red magma cracks, burning eyes, red lava crystals on the shoulders and back, gold-bronze armor bands, torn red cloth banner at the waist, giant rock fists, huge molten stone hammer). Same size as in the reference, the RIGHT pose shows the impact.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crystals, hammer and lava too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation, facing LEFT: 1 ready stance · 2 grips the hammer with both hands, magma cracks start glowing brighter · 3 lifts the hammer high above his head, lava dripping, the crystals on his back glow · 4 hammer at the top, body full of glowing magma (charging) · 5 starts slamming down · 6 IMPACT – the hammer hits the ground in front of him (LEFT), a big burst of lava, fire and red magma crystals erupting from the ground · 7 lava crystals still sticking out of the ground, embers flying · 8 lifts the hammer back, the eruption fading. No text, no ground line, no shadow, no other objects.
```
✅ #B4 primit (`art/rush/B4_lgolem_skill.png` → `art/mon/lgolem_skill/0-7.png`, scale 1,0). IMPACT = cadrul 6 (index 5).

## #B5 – MOLTEN TITAN HIT + DEATH (trimis 1 dec, retrimis de Claude 2 dec – ✅ primit `art/rush/B5_lgolem_death.png` → `art/mon/lgolem_die/`; v0.205.0: MOLTEN TITAN NOU ÎN JOC, `assets/mon_lgolem.webp`) – referință `art/ref/B5_lgolem_death_ref.jpg`
1536x1024, 4×2 cadre de 384×512, spre STÂNGA: cadrele 1-2 = lovit (`hurt`), 3-8 = moare (`die`): cade pe spate spre DREAPTA și se sfărâmă în pietre răcite.
```
#B5 – MOLTEN TITAN HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Molten Titan as in the reference (massive lava golem of dark volcanic rock plates with glowing orange-red magma cracks, burning eyes, red lava crystals on the shoulders and back, gold-bronze armor bands, torn red cloth banner at the waist, giant rock fists, huge molten stone hammer). Same size as the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation, facing LEFT: 1 hit – flinches back, small burst of rock chips and sparks on the chest · 2 back in his stance · 3 big hit – staggers backward, the hammer slipping · 4 drops to one knee, the hammer falling, magma cracks flickering · 5 falls backward to the RIGHT · 6 crashes to the ground, rocks breaking off, dust and embers · 7 lying broken in pieces, the magma glow fading to dark red · 8 a pile of cold dark rocks and cracked crystals with the hammer beside it, the glow almost gone. No text, no ground line, no shadow, no other objects.
```


## #B6 – MALZAREK, THE VOID LORD CONCEPT (trimis de Claude 2 dec) – referință `art/ref/B6_demon_concept_ref.jpg`
În joc: VOID BEAM la ~9 s (lovitură grea, eroul SILENCED 4 s, ultimate −30 %).
```
#B6 – MALZAREK, THE VOID LORD CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 boss and the young knight hero in the reference. A huge Boss Rush boss, MALZAREK, THE VOID LORD: a tall demon lord in dark black and gold spiked armor with glowing violet runes, big curved horns, long white-violet hair, a cruel face with glowing purple eyes, large torn purple-black bat wings, a flowing dark cape, one clawed hand holding a swirling orb of purple void energy (idea from the old pixel demon in the reference, redrawn in the new style, more epic). No green anywhere on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, the void orb glowing, 2 walking forward, wings half open, 3 casting a beam of purple void energy forward from the orb (VOID BEAM); plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #B11 – CAPTAIN DREADTIDE CONCEPT (trimis de Claude 2 dec) – referință `art/ref/B11_pirate_concept_ref.jpg`
În joc: PHANTOM SHIP la ~8 s (corabia fantomă trece prin erou, îi ia scutul, eroul ORBIT 4 s).
```
#B11 – CAPTAIN DREADTIDE CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 boss and the young knight hero in the reference. A huge Boss Rush boss, CAPTAIN DREADTIDE: a big undead ghost pirate captain, a black tricorn hat with a skull emblem, a long pale-blue ghostly beard, glowing cyan eyes, dark rotten captain's coat with gold trim and skull decorations, a heavy cutlass blade glowing with cyan ghost fire, spectral cyan flames and sea mist swirling around him (idea from the old pixel ghost pirate in the reference, redrawn in the new style, more epic). Ghost fire cyan and blue, NO green anywhere on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle with the cutlass, 2 walking forward, coat and mist flowing, 3 raising the cutlass to summon a ghostly cyan wave (PHANTOM SHIP); plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #B7 – MALZAREK WALK (trimis de Claude 2 dec) – referință `art/ref/B7_demon_ref.jpg`
```
#B7 – MALZAREK, THE VOID LORD WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Malzarek as in the reference (a tall demon lord in dark black and gold spiked armor with glowing violet runes, big curved horns, long white-violet hair, glowing purple eyes, large torn purple-black bat wings, a flowing dark cape, one clawed hand holding a swirling purple void orb). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, horns and cape too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation: a slow menacing walk cycle in place, facing LEFT, heavy armored steps, wings half open and moving a little, cape and hair flowing, the void orb glowing in his hand, frame 8 leads back to frame 1. Void energy purple and violet, NOT green. No text, no ground, no shadow, no other objects.
```

## #B8 – MALZAREK ATTACK (trimis de Claude 2 dec) – referință `art/ref/B8_demon_ref.jpg`
```
#B8 – MALZAREK, THE VOID LORD ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Malzarek as in the reference (a tall demon lord in dark black and gold spiked armor with glowing violet runes, big curved horns, long white-violet hair, glowing purple eyes, large torn purple-black bat wings, a flowing dark cape, one clawed hand holding a swirling purple void orb) and in his walk sheet. Start from the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings and the slash too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation facing LEFT: 1 standing · 2 raising the clawed hand, the orb glowing brighter · 3 pulling the arm back, purple energy around the claws · 4 lunging forward · 5 IMPACT: a big claw slash far to the LEFT with a burst of purple void energy · 6 arm still forward · 7 pulling back · 8 back to standing (same as walk frame 1). Void energy purple and violet, NOT green. No text, no ground, no shadow, no other objects.
```

## #B9 – MALZAREK VOID BEAM (trimis de Claude 2 dec) – referință `art/ref/B9_demon_ref.jpg`
```
#B9 – MALZAREK, THE VOID LORD – VOID BEAM – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Malzarek as in the reference (a tall demon lord in dark black and gold spiked armor with glowing violet runes, big curved horns, long white-violet hair, glowing purple eyes, large torn purple-black bat wings, a flowing dark cape, one clawed hand holding a swirling purple void orb) and in his walk sheet. Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, magic circle and beam too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation facing LEFT: 1 standing · 2 the wings spread wide, the runes on the armor glow · 3 raising the void orb, a purple magic circle forms in front of him · 4 the orb blazing, purple lightning around him · 5 pointing the orb forward to the LEFT, energy gathering · 6 IMPACT: a thick purple void beam fires far to the LEFT out of the cell edge · 7 the beam fading, sparks · 8 back to standing. Void energy purple and violet, NOT green. No text, no ground, no shadow, no other objects.
```

## #B10 – MALZAREK HIT + DEATH (trimis de Claude 2 dec) – referință `art/ref/B10_demon_ref.jpg`
```
#B10 – MALZAREK, THE VOID LORD HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Malzarek as in the reference (a tall demon lord in dark black and gold spiked armor with glowing violet runes, big curved horns, long white-violet hair, glowing purple eyes, large torn purple-black bat wings, a flowing dark cape, one clawed hand holding a swirling purple void orb) and in his walk sheet. Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation facing LEFT: 1 hit – recoils, purple sparks on the armor · 2 back to standing · 3 big hit – the void orb cracks, he clutches his chest · 4 staggering, wings drooping · 5 falling to his knees · 6 his body cracking with purple light, dissolving into void smoke · 7 exploding into purple smoke and shards · 8 only his broken horned helmet and a fading purple wisp on the ground. Void energy purple and violet, NOT green. No text, no ground, no shadow, no other objects.
```

## #B12 – DREADTIDE WALK (trimis de Claude 2 dec) – referință `art/ref/B12_pirate_ref.jpg`
```
#B12 – CAPTAIN DREADTIDE WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Captain Dreadtide as in the reference (a big undead ghost pirate captain, black tricorn hat with a skull emblem, long pale-blue ghostly beard, glowing cyan eyes, dark rotten captain's coat with gold trim and skull decorations, a heavy cutlass glowing with cyan ghost fire, cyan spectral flames and sea mist around him). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (hat, coat and cutlass too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation: a heavy swaggering walk cycle in place, facing LEFT, the coat and beard flowing like underwater, the glowing cutlass swinging a little, cyan ghost flames and mist around his feet, frame 8 leads back to frame 1. Ghost fire cyan and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #B13 – DREADTIDE ATTACK (trimis de Claude 2 dec) – referință `art/ref/B13_pirate_ref.jpg`
```
#B13 – CAPTAIN DREADTIDE ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Captain Dreadtide as in the reference (a big undead ghost pirate captain, black tricorn hat with a skull emblem, long pale-blue ghostly beard, glowing cyan eyes, dark rotten captain's coat with gold trim and skull decorations, a heavy cutlass glowing with cyan ghost fire, cyan spectral flames and sea mist around him) and in his walk sheet. Start from the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (cutlass and the slash too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation facing LEFT: 1 standing with the cutlass · 2 raising the cutlass, the blade blazing cyan · 3 cutlass high over the shoulder · 4 starting a big swing · 5 IMPACT: a huge cutlass slash far to the LEFT with an arc of cyan ghost fire · 6 blade still forward · 7 pulling back · 8 back to standing (same as walk frame 1). Ghost fire cyan and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #B14 – DREADTIDE PHANTOM SHIP (trimis de Claude 2 dec) – referință `art/ref/B14_pirate_ref.jpg`
```
#B14 – CAPTAIN DREADTIDE – PHANTOM SHIP – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Captain Dreadtide as in the reference (a big undead ghost pirate captain, black tricorn hat with a skull emblem, long pale-blue ghostly beard, glowing cyan eyes, dark rotten captain's coat with gold trim and skull decorations, a heavy cutlass glowing with cyan ghost fire, cyan spectral flames and sea mist around him) and in his walk sheet. Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (cutlass, wave and ship too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation facing LEFT: 1 standing · 2 raising the cutlass high, ghost mist swirling · 3 a ghostly cyan wave rising behind him · 4 a small translucent ghost ship appearing in the cyan wave above him · 5 pointing the cutlass forward to the LEFT, the ghost ship and wave surging forward · 6 IMPACT: the ghost ship and a big cyan wave crash far to the LEFT out of the cell edge · 7 cyan mist and sparkles fading · 8 back to standing. Ghost fire cyan and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #B15 – DREADTIDE HIT + DEATH (trimis de Claude 2 dec) – referință `art/ref/B15_pirate_ref.jpg`
```
#B15 – CAPTAIN DREADTIDE HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Captain Dreadtide as in the reference (a big undead ghost pirate captain, black tricorn hat with a skull emblem, long pale-blue ghostly beard, glowing cyan eyes, dark rotten captain's coat with gold trim and skull decorations, a heavy cutlass glowing with cyan ghost fire, cyan spectral flames and sea mist around him) and in his walk sheet. Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (cutlass too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw the cell lines.
Animation facing LEFT: 1 hit – recoils, cyan sparks · 2 back to standing · 3 big hit – his hat flies back, ghost fire flickering · 4 staggering, the cutlass falling · 5 falling to his knees · 6 his body turning transparent, dissolving into cyan mist · 7 only a ghostly wisp, the coat and hat collapsing · 8 his empty coat, skull hat and cutlass on the ground with a little fading cyan mist. Ghost fire cyan and blue, NOT green. No text, no ground, no shadow, no other objects.
```
