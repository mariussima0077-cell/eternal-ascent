# Petul de suport LUMI + drona BLADE DASH + culoarea dragonului (v0.197, 2 dec 2026)

Marius (2 dec): „creează petul, animațiile, tot, culoarea dragonului, dar NU bagi pe live până nu văd”.
→ Lucrul se face pe ramura **`preview-companions`** (nu pe `main`); Marius primește poze / filmulețe de pe telefonul simulat și dă OK înainte de `main`.
Prompturile le trimite Claude direct în ChatGPT (contul lui Marius); pozele intră în repo prin GitHub „Upload files”.

Decizii (propuse de Claude, de confirmat de Marius):
- **Pet de suport = „Lumi, the Star Owl”** – bufniță chibi cerească (tema lunii, ca petul), stă în SPATELE eroului, plutește și aruncă **STAR ORB** de la distanță.
- **Drona care atacă de aproape** = skill nou pe drona actuală: **BLADE DASH** – zboară până la monstru, taie (efect #DM1), se întoarce. Merge la toate cele 4 forme (mișcarea din cod).
- **Dragonul crește** – culoarea dragonului și a focului se schimbă pe niveluri (din cod, fără poze noi).

Descrierea lui Lumi (la fel în toate prompturile): „small cute chibi celestial owl, round fluffy silver-white body with pale lavender-blue feather tips, big glowing light-blue eyes, a glowing blue crescent-moon mark on the forehead, small gold crown-like feather tuft, wings with glowing blue star patterns, tiny gold talons, a small gold collar with a blue star crystal”.

## #SP1 – LUMI CONCEPT – 1536x1024, 3 poze – referință `art/ref/SP1_lumi_concept_ref.jpg` (+ stilul: conceptul petului `art/pet/P1_pet_concept.png`)
```
#SP1 SUPPORT PET CONCEPT – Lumi the Star Owl – Eternal Ascent. Mobile game character sheet, glossy painted chibi dark-fantasy RPG style, exactly the same style, line work and colors as the attached moon-wolf pet concept (same game). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch: 3 poses side by side, the same character at the same size in every pose, every pose fully inside its cell, nothing touching the edges. Do NOT draw the cell lines, numbers or labels.
The character: small cute chibi celestial owl, round fluffy silver-white body with pale lavender-blue feather tips, big glowing light-blue eyes, a glowing blue crescent-moon mark on the forehead, small gold crown-like feather tuft, wings with glowing blue star patterns, tiny gold talons, a small gold collar with a blue star crystal. It is a flying support pet that attacks from far away by throwing glowing stars.
1 READY – hovering in the air, wings half open, body turned to the RIGHT (side 3/4 view), looking right. This pose is the reference for all animations.
2 WINGS OPEN – hovering, both wings fully spread, happy.
3 CASTING – wings raised, a small glowing blue-white star forming in front of it on the right.
No text, no letters, no ground, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## #DM1 – DRONE BLADE DASH FX – 1536x1024, 4×2 cadre de 384×512, pe NEGRU – referință `art/ref/DM1_blade_fx_ref.jpg`
```
#DM1 DRONE BLADE DASH slash effect – Eternal Ascent. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, arcane blue-white energy with gold sparks (same magic as a gold-and-blue arcane drone). Size 1536x1024, flat pure black #000000 background, follow the attached sketch exactly: 4 columns x 2 rows = 8 frames of 384x512, the effect centered in every cell and fully inside it. Do NOT draw the cell lines, numbers or labels.
An energy blade slash that cuts an enemy, from upper-left to lower-right:
1 a small bright spark, 2 a thin blue energy blade line appears, 3 SLASH – a wide bright crescent cut of blue-white light, 4 SLASH MAX – the brightest, widest cut with gold sparks, 5 a second short cross cut, 6 the cuts fade and break into light, 7 small sparks and shards, 8 almost gone, a few faint sparks.
Only the effect – no drone, no character, no monster. No text, no letters, no watermark.
```

✅ #SP1 și #DM1 primite din prima (`art/sp/SP1_lumi_concept.png`, `art/sp/DM1_blade_fx.png`). Poza 1 din concept = `art/sp/lumi_pose1.png` (referința animațiilor).

## #SP2 – LUMI IDLE (plutire) – 1536x1024, 4×2 cadre de 384×512 – referință `art/ref/SP2_lumi_idle_ref.jpg` + `art/sp/SP1_lumi_concept.png`
```
#SP2 LUMI IDLE (hover loop) – Eternal Ascent. Mobile game sprite sheet, glossy painted chibi dark-fantasy RPG style, exactly the same character as the attached concept, pose 1 (Lumi the Star Owl: small cute chibi celestial owl, round fluffy silver-white body with pale lavender-blue feather tips, big glowing light-blue eyes, glowing blue crescent-moon mark on the forehead, small gold crown-like feather tuft, wings with glowing blue star patterns, tiny gold talons, small gold collar with a blue star crystal). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch exactly: 4 columns x 2 rows = 8 frames of 384x512, facing RIGHT, the owl hovering in the air at the SAME size and the SAME height in every frame, every frame fully inside its cell. Do NOT draw the cell lines, numbers or labels.
A smooth hovering loop: 1 wings up, 2 wings mid, 3 wings down, 4 wings mid, 5 wings up, 6 wings mid, 7 wings down, 8 = same as frame 1. The body bobs very slightly. No text, no ground, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## #SP3 – LUMI ATTACK „STAR ORB” – 1536x1024, 4×2 cadre – referință `art/ref/SP3_lumi_attack_ref.jpg` + conceptul
```
#SP3 LUMI ATTACK "STAR ORB" – Eternal Ascent. Mobile game sprite sheet, glossy painted chibi dark-fantasy RPG style, exactly the same character as the attached concept (Lumi the Star Owl: small cute chibi celestial owl, round fluffy silver-white body with pale lavender-blue feather tips, big glowing light-blue eyes, glowing blue crescent-moon mark on the forehead, small gold crown-like feather tuft, wings with glowing blue star patterns, tiny gold talons, small gold collar with a blue star crystal). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch exactly: 4 columns x 2 rows = 8 frames of 384x512, facing RIGHT, hovering, the SAME size as the concept in every frame, every frame fully inside its cell. Do NOT draw the cell lines, numbers or labels.
It throws a glowing star at an enemy far to the right: 1 ready (like pose 1), 2 wings pull back, 3 a small blue-white star grows between the wings, 4 THROW – wings swing forward and the small star flies off to the right (still near the owl, inside the cell), 5 follow-through, 6 wings back, 7 recover, 8 = ready again. No text, no ground, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## #SP4 – STAR ORB proiectil + impact – 1536x1024, 4×2 cadre, pe NEGRU – referință `art/ref/SP4_star_orb_ref.jpg`
```
#SP4 STAR ORB projectile and impact – Eternal Ascent. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, glowing blue-white starlight with a few gold sparkles (the magic of a celestial moon owl). Size 1536x1024, flat pure black #000000 background, follow the attached sketch exactly: 4 columns x 2 rows = 8 frames of 384x512, every frame centered in its cell and fully inside it. Do NOT draw the cell lines, numbers or labels.
Frames 1-4: the flying STAR ORB – a small bright five-pointed star inside a soft blue glow, flying to the RIGHT with a short sparkling trail to the LEFT, slightly rotating from frame to frame (a loop).
Frames 5-8: the IMPACT on an enemy – 5 a bright starburst flash, 6 a bigger ring of blue-white light with small stars, 7 sparkles spreading out, 8 fading sparkles.
Only the effect – no owl, no character, no monster. No text, no letters, no watermark.
```

✅ #SP2-#SP4 primite din prima → `tools/cut_lumi.py` → `assets/sp_lumi.webp` (16 cadre 233×200: idle 0-7, atac 8-15, aruncă la cadrul 4) + `assets/fx_star.webp` (4×2: zborul 0-3, impactul 4-7). #DM1 → `assets/fx_blade.webp` (4×2, negru → transparent).

## Stadiul pe ramura `preview-companions` (2 dec, NU e pe main – așteaptă OK-ul lui Marius)
- **Lumi** (`LUMI`, `lumiStep`, `lumiStar`): se deblochează la Pet Lv.50; plutește în spatele eroului, sus; la 2,6 s aruncă STAR ORB (55 % din damage-ul petului, sursa 'pet' → primește și PET DMG din Companion Gear). Încă fără pagină proprie (apare singur în luptă).
- **BLADE DASH** (`BLADE`, `bladeStart`, `bladeTick`, `bladeFx`): la 7 s drona zboară la primul monstru, taie (2,2× damage-ul dronei), se întoarce. Toate formele.
- **Dragonul** (`DRG_COL`, `openDragon`, `drgFeed`, `drgDrop`): Dragon Lv.1-60 hrănit cu Dragon Embers din boși; +3 % foc pe nivel; 7 culori la Lv.1/10/20/30/40/50/60 (filtru CSS pe dragon, jet, flăcări, burn); pagina se deschide din cercul DRAGON'S INFERNO de pe pagina eroului; culoarea se poate alege dintre cele deblocate.
- Previzualizări trimise lui Marius: `preview_lupta.mp4`, `preview_dragon_culori.png`, `preview_dragon_pagina.png`.

Marius (2 dec, 11:03): „totul îmi place – la dragon mai fă poze de ce ai nevoie și bagă pe live”.

## #SP5 – ICONIȚE (Dragon Ember, Blade Dash, Star Orb, portretul lui Lumi, emblema dragonului, insigna SUPPORT) – 1536x1024, 3×2 de 512×512 – referință `art/ref/SP5_icons_ref.jpg` + `art/ref/CG_style_ref.jpg` + conceptele
```
#SP5 ICONS – Eternal Ascent. Mobile game icon sheet, glossy painted dark-fantasy RPG style, exactly the same style as the attached STYLE REFERENCE icons (rich gold metal, glowing magic, crystals, thick clean outlines, soft highlights). Size 1536x1024, flat pure green #00FF00 background, 3 columns x 2 rows = 6 cells of 512x512, follow the attached numbered sketch exactly: ONE icon per cell, centered, about 380x380 px, every icon fully inside its cell. Do NOT draw the cell lines, the white boxes, the numbers or the labels.
1 DRAGON EMBER – a glowing fiery ember crystal shaped like a small dragon scale, orange-red fire inside, small sparks.
2 BLADE DASH – round gold skill badge: a small gold-and-blue arcane drone dashing forward with a bright blue energy blade slash.
3 STAR ORB – round gold skill badge: a glowing blue-white five-pointed star with a sparkling trail.
4 LUMI – round gold portrait badge with the face and shoulders of the attached cute chibi celestial owl (silver-white feathers, big glowing blue eyes, blue crescent-moon mark, small gold crown tuft).
5 DRAGON EMBLEM – a fierce red dragon head in profile inside an ornate round gold crest, small flames.
6 SUPPORT – a small gold shield-shaped badge with a blue star and a tiny wing.
No text, no letters, no numbers, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## 7 dec 2026 – LUMI la 60 fps (Marius: „pet helper trebuie și lui animații 60 fps”) – planșe 4×4 dintr-o generare, 1024x1024, verde. Referință `art/ref/LU_lumi_ref.jpg` (din #SP1, celula 2). Steaua (fx_star) și lumina de heal rămân efecte din cod.

### #LU1 – LUMI – IDLE (plutire, buclă)
```
#LU1 – LUMI, the Star Owl – IDLE (hover loop), 16 frames
Style: glossy painted chibi dark-fantasy mobile RPG art, clean dark outlines, soft cel shading – exactly like the attached image #LU.
Use the attached image as the exact character reference. Do NOT redesign her: same small celestial owl, big blue eyes, gold crown with the blue crescent moon, lavender-white feathers, deep blue wings full of glowing star sparkles, gold collar with the blue star gem, small gold talons, same proportions in every frame.
Create ONE sprite sheet: 1024x1024, a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: Lumi hovers in the air facing RIGHT (3/4 view), flapping her wings softly – one full, smooth wing beat per loop.
1-4: wings go up slowly (the body sinks a tiny bit)
5-8: wings beat down (the body rises a tiny bit), tail feathers sway
9-12: wings go up again, she blinks once (frames 10-11 eyes closed)
13-16: wings come back to the exact pose of frame 1 (seamless loop)
Soft, small movement; the head and body stay in the same place, only the wings, tail and a tiny up/down bob move.
Rules for every cell: same camera, same scale, same center point (the body in the middle of each cell); the whole owl and both wing tips inside the cell, nothing cut off; plain flat pure green background (#00FF00), identical in all cells; no grid lines, no text, no numbers, no shadows, no ground, no extra effects.
```

### #LU2 – LUMI – STAR ORB (aruncare, steaua pleacă pe cadrul 9)
```
#LU2 – LUMI, the Star Owl – STAR ORB ATTACK, 16 frames
Style: glossy painted chibi dark-fantasy mobile RPG art, clean dark outlines, soft cel shading – exactly like the attached image #LU.
Use the attached image as the exact character reference. Do NOT redesign her: same small celestial owl, big blue eyes, gold crown with the blue crescent moon, lavender-white feathers, deep blue starry wings, gold collar with the blue star gem, small gold talons, same proportions in every frame.
Create ONE sprite sheet: 1024x1024, a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: hovering and facing RIGHT, Lumi throws a magic star toward the enemies on the RIGHT.
1-2: hover pose (same as the reference)
3-6: wind-up (slow) – she leans back, both wings sweep back and up, a small glowing blue star forms between her wing tips in front of her chest, focused eyes
7-8: the star glows brightest, wings ready to push forward
9: THROW – both wings snap forward, body leaning forward, beak open, the star leaves her (only a small flash right in front of her, the flying star is added separately)
10-12: follow-through – wings stay forward, a few tiny sparkles, happy face
13-16: recovery – she returns smoothly to the hover pose of frame 1
Slow wind-up, very fast throw on frame 9. Do NOT draw the flying star.
Rules for every cell: same camera, same scale, same center point; the whole owl and both wing tips inside the cell, nothing cut off; plain flat pure green background (#00FF00); no grid lines, no text, no numbers, no shadows, no ground.
```

### #LU3 – LUMI – HEAL LIGHT (lumina pleacă pe cadrul 9)
```
#LU3 – LUMI, the Star Owl – HEAL LIGHT, 16 frames
Style: glossy painted chibi dark-fantasy mobile RPG art, clean dark outlines, soft cel shading – exactly like the attached image #LU.
Use the attached image as the exact character reference. Do NOT redesign her: same small celestial owl, big blue eyes, gold crown with the blue crescent moon, lavender-white feathers, deep blue starry wings, gold collar with the blue star gem, small gold talons, same proportions in every frame.
Create ONE sprite sheet: 1024x1024, a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: hovering and facing RIGHT, Lumi sends a healing light down to her hero (in front of her, lower RIGHT).
1-2: hover pose (same as the reference)
3-6: she closes her eyes calmly, spreads both wings wide and high, the stars in her wings and the gem on her collar glow brighter and brighter (soft blue-white glow)
7-8: wings fully open, the glow at its brightest
9: RELEASE – she opens her eyes and bows her head toward the lower right, wings fold half forward, a small soft flash at her collar gem (the healing light itself is added separately)
10-12: gentle smile, the glow in the wings fades slowly
13-16: back smoothly to the hover pose of frame 1
Calm and graceful movement, release on frame 9.
Rules for every cell: same camera, same scale, same center point; the whole owl and both wing tips inside the cell, nothing cut off; plain flat pure green background (#00FF00); no grid lines, no text, no numbers, no shadows, no ground.
```
