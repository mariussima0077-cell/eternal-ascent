# ETERNAL SPIRE (și Boss Rush) – refacere (1 dec 2026)

Marius (1 dec): „treci la spire”. Pagina DUNGEONS e gata (v0.133.0, #R6). Pagina veche a Spire-ului (`openSpire`, `spire_bg`) nu mai e folosită: ENTER de pe DUNGEONS pornește direct lupta.
Ce se vede în Spire: harta `map_spire` (nouă), monștrii (încă goblin/orc/boss din cap. 1), bara cu etajul, butonul LEAVE, fereastra de rezultat la ieșire.

- ✅ **v0.135.0:** bara cu etajul („Spire · Floor 1/500”, „Floor 10/500 · Boss”) și butonul **‹ LEAVE DUNGEON** se văd iar în Spire / Boss Rush (erau ascunse de tot – nu puteai ieși din Spire). Aspect provizoriu din cod (blocul CSS „v0.135”).

## Planul
#S1 fereastra de REZULTAT (Spire + Boss Rush) → #S2 butonul LEAVE + bannerul FLOOR CLEARED → monștrii Spire-ului (gardieni ai turnului, ca la cap. 1: concept, walk, attack, hit/death; boss la fiecare 10 etaje, mega boss la 50).

## #S1 – DUNGEON RESULT WINDOW (trimis 1 dec) – referință `art/ref/S1_dg_result_ref.jpg` (`tools/make_ref_spire.py`)
1024x1024, fereastra pe VERDE. Înlocuiește panoul `dgres` (fond albastru-maro estompat, din cod). Codul scrie: titlul (THE ETERNAL SPIRE / BOSS RUSH), rândul „Cleared! Highest floor …”, până la 5 recompense (XP, Gold, Promotion, Pet Essence, Drone Gears), itemele primite, butonul CONTINUE.
```
#S1 DUNGEON RESULT WINDOW – Eternal Ascent. Mobile game UI popup window, 1024x1024, follow the attached layout sketch exactly (same plates, same positions, same sizes). Pure flat green #00FF00 background AROUND the window (outside it), the window itself fully opaque.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frame with gold trim, small red gems and glowing purple runes, matching a chibi knight hero in black-gold armor with a red cape and the Eternal Spire (a magic tower floating among purple clouds). At the top center, sticking out above the window: an ornate gold crest with a small dark tower and a purple glowing crystal. Inside the window: a big ornate title plate; under it a thin plate; then a row of 5 equal small vertical reward card frames (dark inside, gold rim); then a wide dark plate; at the bottom a big shiny gold button.
IMPORTANT: ALL plates, cards and buttons EMPTY – no text, no numbers, no letters, no icons (the game adds them). Clean edges, high detail, no watermark.
```

✅ Poza #S1 primită (`art/res/S1_dg_result.png`, 1254×1254) → `assets/ui/dg_res.webp` (crop 59,6 → 1136×1232, verdele scos, 852×924).
✅✅ **v0.136.0: fereastra de REZULTAT nouă** (Spire + Boss Rush): `openDgResult()` în `#dgrscreen` (în loc de panoul vechi `dgres`). Sus titlul (ETERNAL SPIRE / BOSS RUSH), placa mare: CLEARED! / DEFEATED / YOU LEFT THE DUNGEON, rândul „Highest floor X / 500” (sau Bosses defeated), 5 cartonașe XP · GOLD · PROMOTION · ESSENCE · GEARS (cele fără câștig estompate), placa lată: itemele primite, butonul CONTINUE. Pozițiile = pixelii pozei originale (funcția `P(x0,y0,x1,y1)`).

## Urmează: #S2 butonul LEAVE + bannerul FLOOR CLEARED, apoi monștrii Spire-ului.

## #S2 – LEAVE BUTTON + FLOOR CLEARED BANNER (trimis 1 dec) – referință `art/ref/S2_leave_banner_ref.jpg` (`tools/make_ref_spire.py`)
1536x1024 pe verde. 1 = butonul ‹ LEAVE DUNGEON (acum din cod, blocul „v0.135”), 2 = bannerul care apare în mijlocul luptei la fiecare etaj câștigat (acum doar textul mic „FLOOR CLEARED”). Textele le scrie codul.
```
#S2 LEAVE BUTTON + FLOOR CLEARED BANNER – Eternal Ascent. Mobile game UI parts sheet, 1536x1024, pure flat green #00FF00 background, follow the attached sketch exactly (same 2 parts, same shapes, same positions and sizes), do NOT draw the labels.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal with gold trim, small red gems and glowing purple runes, matching a chibi knight hero in black-gold armor with a red cape and the Eternal Spire (a magic tower floating among purple clouds).
1 LEAVE BUTTON – a horizontal rounded button plate, dark red-purple with a gold rim; on its left a small square gold-framed icon: an open dark doorway with a glowing arrow pointing out to the left; the rest of the plate empty and dark.
2 FLOOR CLEARED BANNER – a wide triumphant horizontal banner: a dark purple ornate plate with gold wings/flourishes on both ends, a small gold crest with a glowing purple tower sticking out at the top center, soft purple light rays and sparkles behind it; the wide center empty and dark.
IMPORTANT: no text, no numbers, no letters; the center of both parts empty. Everything outside the 2 parts pure green. Clean edges, high detail, no watermark.
```

✅ Poza #S2 primită (`art/res/S2_leave_banner.png`) → `tools/cut_spire_s2.py` → `assets/ui/dg_leave.webp` (360×128) + `assets/ui/dg_floor.webp` (900×324; verdele scos și din razele mov).
✅✅ **v0.137.0:** butonul **LEAVE** desenat (Spire / Boss Rush, textul din cod lângă ușă) + bannerul **FLOOR X · CLEARED / BOSS DEFEATED / MEGA BOSS DEFEATED** la fiecare etaj câștigat (`floorBanner(f)`, 1,7 s, în locul textului mic „FLOOR CLEARED”).

## Urmează: monștrii Spire-ului (acum goblin/orc/boss din cap. 1). Pe rând: concept gardian normal → walk → attack → hit/death, apoi boss-ul de la 10 etaje, apoi mega boss-ul de la 50.

## Notă (1 dec): pagina veche ETERNAL SPIRE (`openSpire`) NU mai e folosită – ENTER de pe DUNGEONS pornește direct lupta. Ce mai e vechi la Spire = monștrii.
Marius (1 dec): „trimite prompt eternal spire” → începem monștrii Spire-ului (numerotare #S3…, separat de capitolele din celălalt chat). Rețeta ca la cap. 1 (`PROMPTS_HERO.md`, „Cum continuăm cu monștrii”): concept → walk 8 → attack 8 → hit 2 + death 6. În cod: `spire` în `dgStart` (lista `normals`) → tipul nou `sentinel`.

## #S3 – SPIRE SENTINEL CONCEPT (PREGĂTIT 1 dec) – referință `art/ref/S3_sentinel_concept_ref.jpg`
1536x1024, fond verde, privește spre STÂNGA.
```
#S3 – SPIRE SENTINEL CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the chapter 1 goblin in the reference. A Spire Sentinel, the normal monster guarding the Eternal Spire (the magic tower floating among purple clouds in the reference): a living suit of ancient dark purple-black stone armor with gold trim, no body inside, only a glowing purple crystal core in the chest and two glowing purple eyes in the empty helmet, floating purple rune stones around the shoulders, holding a short gold-and-stone halberd. About the same height as the hero. Cute-scary, sturdy, readable when small. Nothing bright green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking forward, 3 swinging the halberd; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

✅ #S3 primit (`art/S3_sentinel_concept.png`) – armură vie din piatră mov-neagră cu auriu, cristal mov în piept, halebardă, pietre-rune mov care plutesc.

## #S4 – SPIRE SENTINEL WALK (PREGĂTIT 1 dec) – referință `art/ref/S4_sentinel_walk_ref.jpg` (poza din mijloc)
1536x1024, 4×2 = 8 cadre (384×512), verde, spre STÂNGA.
```
#S4 – SPIRE SENTINEL WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Sentinel as in the reference (living suit of dark purple-black cracked stone armor with gold trim, empty helmet with two glowing purple eyes, glowing purple crystal core in the chest, purple gems on the armor, floating purple rune crystals behind the shoulder, gold-and-stone halberd held in front). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the halberd too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation: a smooth heavy marching walk cycle in place, facing LEFT, legs stepping, armor bobbing a little, the halberd swaying slightly, the floating rune crystals bobbing, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #S5 – SPIRE SENTINEL ATTACK (PREGĂTIT 1 dec, în paralel cu #S4) – referință `art/ref/S5_sentinel_attack_ref.jpg` (poza din dreapta)
1536x1024, 4×2 = 8 cadre (384×512), verde, spre STÂNGA, impact la cadrul 5.
```
#S5 – SPIRE SENTINEL ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Sentinel as in the reference (living suit of dark purple-black cracked stone armor with gold trim, empty helmet with two glowing purple eyes, glowing purple crystal core in the chest, purple gems on the armor, floating purple rune crystals behind the shoulder, gold-and-stone halberd). Use the RIGHT pose of the reference for the swing.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the halberd too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 standing ready, halberd in front · 2 lifting the halberd · 3 halberd raised high over the head (like the RIGHT pose), chest crystal glowing brighter · 4 starting the swing down to the left · 5 IMPACT: heavy overhead chop far forward to the left, blade low in front, purple sparks at the blade · 6 holding the hit · 7 pulling the halberd back · 8 back to the standing pose (same as frame 1). No text, no ground, no shadow, no other objects.
```

## #S6 – SPIRE SENTINEL HIT + DEATH (PREGĂTIT 1 dec, în paralel cu #S4/#S5) – referință `art/ref/S6_sentinel_death_ref.jpg` (poza din stânga)
1536x1024, 4×2 = 8 cadre (384×512), verde, spre STÂNGA: 1-2 lovit, 3-8 moare (armura se prăbușește în bucăți spre dreapta, cristalul se stinge).
```
#S6 – SPIRE SENTINEL HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Sentinel as in the reference (living suit of dark purple-black cracked stone armor with gold trim, empty helmet with two glowing purple eyes, glowing purple crystal core in the chest, purple gems on the armor, floating purple rune crystals behind the shoulder, gold-and-stone halberd). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the halberd too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 hit – staggers back, small purple sparks from the chest, eyes flicker · 2 back in its standing pose · 3 big hit – knocked back, cracks glowing purple all over the armor · 4 the floating rune crystals drop, halberd slipping from the hand · 5 the armor starts to break apart, helmet tilting · 6 collapsing backwards to the RIGHT into a pile of armor pieces · 7 the chest crystal flickering out in a small purple puff · 8 a still pile of dark stone armor pieces and the halberd on the ground, eyes and crystal dark. No text, no ground, no shadow, no other objects.
```

## #S7 – SPIRE SENTINEL SKILL „RUNE BARRAGE” (PREGĂTIT 1 dec, Marius: „ceva skill pentru el?”) – referință `art/ref/S7_sentinel_skill_ref.jpg` (poza din stânga)
1536x1024, 4×2 = 8 cadre (384×512), verde, spre STÂNGA. În joc: la ~8 s, cristalele-rune zboară spre erou (cadrul 6 = lansare) → damage ×1.5 + mic knockback. Ca skill-urile monștrilor din cap. 2 (`ENEMY.<tip>.skill`).
```
#S7 – SPIRE SENTINEL SKILL RUNE BARRAGE – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Sentinel as in the reference (living suit of dark purple-black cracked stone armor with gold trim, empty helmet with two glowing purple eyes, glowing purple crystal core in the chest, purple gems on the armor, floating purple rune crystals behind the shoulder, gold-and-stone halberd). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the halberd too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 standing ready · 2 plants the halberd on the ground, chest crystal starts glowing · 3 the floating rune crystals rise up and glow bright purple · 4 the rune crystals spin around its head, purple light swirling · 5 points the halberd forward to the left, crystals lining up in front of it · 6 LAUNCH: the rune crystals shoot forward to the left with purple light trails (still inside the frame) · 7 recovering, a few purple sparks left · 8 back to the standing pose (same as frame 1), the rune crystals back behind its shoulder. No text, no ground, no shadow, no other objects.
```

✅ #S4 walk, #S5 attack, #S6 hit+death, #S7 skill primite (`art/spire/S4..S7_*.png`; liniile grilei vopsite verde înainte de tăiere). Tăiate cu `AX=440 MON=1 tools/cut_free.py … grid` (scale walk .939 = înălțimea eroului, attack 1.05, skill/death 1.008) → `art/mon/sentinel_*` → `assets/mon_sentinel.webp` (8×4, celule 480×400: walk 0-7, attack 8-15, skill 16-23, hurt 24-25, die 26-31).
**v0.153.0: SPIRE SENTINEL în joc** – `ENEMY.sentinel` (h .86), skill **RUNE BARRAGE** la 8 s: lovitură ×1.3 + **cheamă 2 monștri mici fără skill** (goblin + crawler, `summoned`, max 2) – Marius: „cei mici fără skill, el invocă”. Etajele normale: în față goblin / crawler (hp/atk .8), în spate 1-3 Sentinel (hp 1.6, atk 1.1; +1 la 100 / 200 etaje). Boss-ii de la 10 / 50 etaje încă orc / boss din cap. 1.
Urmează: #S8 boss-ul Spire-ului (la fiecare 10 etaje).

## #S8 – SPIRE WARDEN CONCEPT (boss la fiecare 10 etaje, PREGĂTIT 1 dec) – referință `art/ref/S8_warden_concept_ref.jpg`
1536x1024, verde, spre STÂNGA. Același material ca Sentinel-ul, dar boss: mai mare (cât boss-ul cap. 1), coroană de cristale, sabie-runică uriașă.
```
#S8 – SPIRE WARDEN CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, materials and colors as the Spire Sentinel in the reference. The Spire Warden, the boss guarding every 10th floor of the Eternal Spire: a huge commander version of the Sentinel – massive living armor of dark purple-black cracked stone with thick ornate gold trim, a tall horned helmet with a crown of floating purple crystals, two glowing purple eyes in the dark helmet, a big glowing purple crystal heart in the chest with purple energy cracks spreading out, a torn royal purple cape, floating purple rune stones orbiting around it, holding a giant two-handed rune greatsword of stone and gold with a glowing purple edge. About as big as the chapter 1 boss in the reference, clearly a boss. Nothing bright green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, greatsword planted in front; 2 walking forward; 3 raising the greatsword high above its head, crystals blazing; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

✅ #S8 primit în 2 variante – Marius: „îi păstrăm pe amândoi, să putem combina mai departe”:
- **SPIRE WARDEN** (mov, sabie-runică, coroană de cristale) – `art/spire/S8_warden_concept.png` → **boss la fiecare 10 etaje**.
- **SPIRE ARCHON** (albastru-gheață, mag cu glugă și craniu, toiag cu cristal și inel, haină ruptă) – `art/spire/S8b_archon_concept.png` → **mega boss la fiecare 50 de etaje**.
Plan: Warden #S9 walk → #S10 attack → #S11 skill → #S12 hit+death; Archon #S14 walk → #S15 attack → #S16 skill → #S17 hit+death.

## #S9 – SPIRE WARDEN WALK (PREGĂTIT 1 dec) – referință `art/ref/S9_warden_walk_ref.jpg` (poza din mijloc)
```
#S9 – SPIRE WARDEN WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Warden as in the reference (huge living armor of dark purple-black cracked stone with thick gold trim, glowing purple energy cracks, horned helmet with a crown of purple crystals and two glowing purple eyes, glowing purple crystal heart in the chest, torn royal purple cape, floating purple rune stones, giant stone-and-gold rune greatsword with a glowing purple edge). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the greatsword and the floating runes too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation: a slow, heavy, powerful walk cycle in place, facing LEFT, big stomping steps, the cape swaying, the greatsword held low in one hand, the floating rune stones bobbing, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #S14 – SPIRE ARCHON WALK (PREGĂTIT 1 dec, în paralel) – referință `art/ref/S14_archon_walk_ref.jpg` (poza din mijloc)
```
#S14 – SPIRE ARCHON WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Archon as in the reference (tall undead crystal sorcerer in dark stone armor with ornate gold trim, dark hood with a skull face and glowing ice-blue eyes, glowing ice-blue crystals on the chest and belt, long torn dark blue-purple robe with glowing blue runes, crown of gold spikes and ice-blue crystal shards, floating ice-blue crystal shards around it, gold staff topped with a spiked ring and a big glowing ice-blue crystal). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the staff and the floating crystals too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation: a slow, menacing walk cycle in place, facing LEFT, steady steps, the robe and cape flowing, the staff held forward and tapping the ground, the floating crystals bobbing and glowing, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

✅ #S9 Warden walk (`art/spire/S9_warden_walk.png`) + #S14 Archon walk (`art/spire/S14_archon_walk.png`) primite.

## #S10 – SPIRE WARDEN ATTACK (PREGĂTIT 1 dec) – referință `art/ref/S10_warden_attack_ref.jpg` (poza din dreapta), impact cadrul 5
```
#S10 – SPIRE WARDEN ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Warden as in the reference and in its walk sheet (huge living armor of dark purple-black cracked stone with thick gold trim, glowing purple energy cracks, horned helmet with a crown of purple crystals and two glowing purple eyes, glowing purple crystal heart in the chest, torn royal purple cape, floating purple rune stones, giant stone-and-gold rune greatsword with a glowing purple edge). Use the RIGHT pose of the reference for the raised sword.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the greatsword too), same size as the walk, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 standing ready, greatsword low in front · 2 lifting the greatsword with both hands · 3 greatsword raised high above the head, crystals blazing · 4 starting the huge swing down to the left · 5 IMPACT: massive overhead slash far forward to the left, blade low in front, purple energy arc and sparks · 6 holding the hit, purple shockwave at the blade · 7 pulling the greatsword back · 8 back to the standing pose (same as frame 1). No text, no ground, no shadow, no other objects.
```

## #S15 – SPIRE ARCHON ATTACK (PREGĂTIT 1 dec, în paralel) – referință `art/ref/S15_archon_attack_ref.jpg` (poza din dreapta), impact cadrul 5
```
#S15 – SPIRE ARCHON ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Archon as in the reference and in its walk sheet (tall undead crystal sorcerer in dark stone armor with ornate gold trim, dark hood with a skull face and glowing ice-blue eyes, glowing ice-blue crystals on the chest and belt, long torn dark blue-purple robe with glowing blue runes, crown of gold spikes and ice-blue crystal shards, floating ice-blue crystal shards, gold staff topped with a spiked ring and a big glowing ice-blue crystal). Use the RIGHT pose of the reference for the raised staff.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the staff too), same size as the walk, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 standing ready, staff in front · 2 raising the staff · 3 staff high above the head, ice-blue energy swirling around the crystal · 4 swinging the staff forward and down to the left · 5 IMPACT: the staff crystal strikes far forward to the left, a burst of ice-blue shards and frost at the tip · 6 holding, frost mist fading · 7 pulling the staff back · 8 back to the standing pose (same as frame 1). No text, no ground, no shadow, no other objects.
```

✅ #S10 Warden attack (`art/spire/S10_warden_attack.png`) + #S15 Archon attack (`art/spire/S15_archon_attack.png`) primite.

## #S11 – SPIRE WARDEN SKILL „CRYSTAL CATACLYSM” (PREGĂTIT 1 dec) – referință `art/ref/S11_warden_skill_ref.jpg` (poza din stânga), impact cadrul 6
În joc (plan): la ~7 s înfige sabia în pământ → țepi de cristal mov țâșnesc spre erou: lovitură grea ×1.6 + stun 1,5 s.
```
#S11 – SPIRE WARDEN SKILL CRYSTAL CATACLYSM – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Warden as in the reference and in its walk and attack sheets (huge living armor of dark purple-black cracked stone with thick gold trim, glowing purple energy cracks, horned helmet with a crown of purple crystals and two glowing purple eyes, glowing purple crystal heart in the chest, torn royal purple cape, floating purple rune stones, giant stone-and-gold rune greatsword with a glowing purple edge). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (sword and effects too), same size as the walk, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 standing ready · 2 lifting the greatsword point-down with both hands, the floating rune stones gathering · 3 greatsword raised high point-down, chest crystal blazing, purple energy swirling · 4 plunging the greatsword into the ground in front · 5 the ground in front cracks with glowing purple light · 6 IMPACT: a row of sharp purple crystal spikes erupts from the ground in front of it, going to the left (inside the frame) · 7 the crystal spikes shattering into sparkles · 8 pulling the greatsword out, back to the standing pose. No text, no ground, no shadow, no other objects.
```

## #S16 – SPIRE ARCHON SKILL „GLACIAL STORM” (PREGĂTIT 1 dec, în paralel) – referință `art/ref/S16_archon_skill_ref.jpg` (poza din dreapta), lansare cadrul 6
În joc (plan): la ~8 s ridică toiagul → furtună de cristale de gheață peste erou: lovitură ×1.5 + FROZEN 2 s; sub 50 % HP cheamă și 2 Spire Sentinels.
```
#S16 – SPIRE ARCHON SKILL GLACIAL STORM – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Archon as in the reference and in its walk and attack sheets (tall undead crystal sorcerer in dark stone armor with ornate gold trim, dark hood with a skull face and glowing ice-blue eyes, glowing ice-blue crystals on the chest and belt, long torn dark blue-purple robe with glowing blue runes, crown of gold spikes and ice-blue crystal shards, floating ice-blue crystal shards, gold staff topped with a spiked ring and a big glowing ice-blue crystal). Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (staff and effects too), same size as the walk, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 standing ready · 2 raising the staff, the free hand opening, frost mist rising · 3 staff high above the head, a swirling ring of ice-blue light around the crystal · 4 the floating crystal shards fly up and orbit around it, eyes blazing · 5 ice-blue energy gathering into a bright orb at the staff top · 6 LAUNCH: points the staff forward to the left, a burst of many ice crystal shards shoots forward to the left (inside the frame) · 7 frost mist and small shards fading · 8 back to the standing pose (same as frame 1). No text, no ground, no shadow, no other objects.
```

✅ #S11 Warden skill (`art/spire/S11_warden_skill.png`) + #S16 Archon skill (`art/spire/S16_archon_skill.png`) primite.

## #S12 – SPIRE WARDEN HIT + DEATH (PREGĂTIT 1 dec) – referință `art/ref/S12_warden_death_ref.jpg` (poza din stânga)
```
#S12 – SPIRE WARDEN HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Warden as in the reference and in its other sheets (huge living armor of dark purple-black cracked stone with thick gold trim, glowing purple energy cracks, horned helmet with a crown of purple crystals and two glowing purple eyes, glowing purple crystal heart in the chest, torn royal purple cape, floating purple rune stones, giant stone-and-gold rune greatsword with a glowing purple edge). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (sword too), same size as the walk, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 hit – staggers back, purple sparks from the chest · 2 back in its standing pose · 3 big hit – falls to one knee, leaning on the greatsword, cracks glowing all over · 4 the crown crystals and floating rune stones fall down · 5 the armor cracks open, purple light bursting from the cracks · 6 the armor collapses backwards to the RIGHT into a big pile of stone and gold pieces, the greatsword falling · 7 the chest crystal shatters in a small purple flash · 8 a still pile of dark stone armor, the torn cape and the greatsword on the ground, all lights out. No text, no ground, no shadow, no other objects.
```

## #S17 – SPIRE ARCHON HIT + DEATH (PREGĂTIT 1 dec, în paralel) – referință `art/ref/S17_archon_death_ref.jpg` (poza din stânga)
```
#S17 – SPIRE ARCHON HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Spire Archon as in the reference and in its other sheets (tall undead crystal sorcerer in dark stone armor with ornate gold trim, dark hood with a skull face and glowing ice-blue eyes, glowing ice-blue crystals on the chest and belt, long torn dark blue-purple robe with glowing blue runes, crown of gold spikes and ice-blue crystal shards, floating ice-blue crystal shards, gold staff topped with a spiked ring and a big glowing ice-blue crystal). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (staff too), same size as the walk, feet on the same ground line near the bottom of each cell.
Animation facing LEFT: 1 hit – recoils back, ice shards cracking off · 2 back in its standing pose · 3 big hit – staggers, the floating crystals flicker and drop · 4 the staff crystal cracks, eyes flickering · 5 frost spreading over its body, it freezes solid in a block of ice · 6 the ice body cracks all over · 7 it shatters backwards to the RIGHT into many ice shards and robe pieces · 8 a still pile of ice shards, the empty torn robe and the broken staff on the ground, all lights out. No text, no ground, no shadow, no other objects.
```

✅ #S12 Warden hit+death + #S17 Archon hit+death primite (`art/spire/`). Toate planșele boșilor: liniile grilei vopsite verde, tăiate cu `AX=440 MON=1 tools/cut_free.py … grid` (înălțimea din walk ~420 px în celula 768×640; scale-uri: Warden walk .986, attack 1.141, skill 1.06, death .917; Archon walk .948, attack 1.117, skill .988, death .929) → `art/mon/warden_*`, `art/mon/archon_*` → `assets/mon_warden.webp`, `assets/mon_archon.webp` (8×4, ca Sentinel-ul).
**v0.154.0: BOȘII SPIRE-ULUI în joc** – `ENEMY.warden` (h 1.0) la fiecare 10 etaje (CRYSTAL CATACLYSM la 7 s: ×1.6 + stun 1,5 s), `ENEMY.archon` (h 1.05) la fiecare 50 (GLACIAL STORM la 8 s: ×1.5 + FROZEN 2 s, sub 50 % HP cheamă 2 Spire Sentinels). Testat pe telefon simulat (etajele 10 și 50: skill, stun/freeze, summon, moarte).
**SPIRE GATA deocamdată** (Marius, 1 dec: „gata cu spire deocamdată”) – Sentinel + Warden + Archon; se pot combina mai departe.
