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
