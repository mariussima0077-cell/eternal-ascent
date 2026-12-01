# Eternal Ascent – hărțile de battle (din 1 dec 2026)

Mutat din `PROMPTS_HERO.md` ca să nu se amestece cu monștrii. Regulile prompturilor: `CLAUDE.md`. Harta 1 (#7) e descrisă în `PROMPTS_HERO.md`.

## HĂRȚI NOI (1 dec 2026, Marius: „mai adăugăm fundale de battle și scoatem cele vechi care nu au legătură”)
**v0.72.0:** șterse cele 22 de hărți vechi ale capitolelor (`f_village/mine/arena/autumn`, `f_swamp1-3`, `f_cave1-3`, `f_lava1-3`, `f_ice1-3`, `f_gem1-3`, `f_sea1-3`, ~11 MB mai puțin la descărcare). Toate capitolele folosesc `map1.jpg` până vin cele noi. Rămân (încă vechi) doar dungeon-urile: `f_spire`, `f_rush`, `f_resdg`.
Plan: O hartă nouă pe capitol (aceeași așezare ca harta 1: vedere laterală, pământ plat jos 30 %, picioarele la 85 %), câte un prompt (numerotate #M…, separat de monștri):
- #M2 MAP 2 – Cursed Swamp (cap. 2) ✅ primit 1 dec (`art/M2_map2_swamp.png` → `assets/map2.jpg`, v0.73.0: `swamp1..3`; scândurile la 61-81 % din poză → `bgs:"100% 112%"` aliniat sus, ca picioarele să stea pe scânduri) – ref `art/ref/M2_map2_swamp_ref.jpg`
- #M3 MAP 3 – Crystal Depths (cap. 3) ✅ primit 1 dec (`art/M3_map3_crystal.png` → `assets/map3.jpg`, v0.74.0: `cave1..3`, `bgs:"100% 104%"`) · #M4 MAP 4 – Burning Wastes (cap. 4) · #M5 MAP 5 – Frozen Throne (cap. 6) · #M6 MAP 6 – Crystal Mines (cap. 7) · #M7 MAP 7 – Sunken Ruins (cap. 8) ⏳ trimis 1 dec
- apoi dungeon-urile: Eternal Spire, Boss Rush, Resource Dungeon (înlocuiesc `f_spire/f_rush/f_resdg`). Capitolele 5, 10… (Gauntlet) amestecă hărțile capitolelor de dinainte.
În cod: poza → `assets/mapN.jpg` + `NEW_MAPS` (`swamp1..3`, `cave1..3` etc. → aceeași hartă) în index.html.

### #M2 – BATTLE MAP 2 „CURSED SWAMP” – 1024x1536 (portret) ✅
Lecție pentru următoarele hărți: în prompt cerem clar „the flat walkable ground must cover 70-90 % of the height (feet line at 85 %)”, ca să nu mai trebuiască întinsă poza.
```
#M2 BATTLE MAP 2 – CURSED SWAMP. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft lighting, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the ground is a FLAT horizontal strip across the WHOLE width in the bottom 30% of the image (heroes and monsters will walk left-right on it, feet at 85% from the top). Theme: a cursed swamp at dusk – an old wooden boardwalk as the flat ground, murky green glowing water behind it, twisted dead trees with hanging moss, small glowing lanterns on poles, fireflies, mist, a ruined shrine and a purple-green sky in the distance. Keep the top 12% (sky) and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```
✅ #13 primit (`art/13_goblin_walk.png` → `art/mon/goblin_walk/`, `MON=1` + separare după spații – piciorul din cadrul 1 trecea în celula vecină). Previzualizare `art/mon/goblin_walk_preview.gif`.
### #M3 – BATTLE MAP 3 „CRYSTAL DEPTHS” (cap. 3: `cave1..3`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M3_map3_crystal_ref.jpg`
```
#M3 BATTLE MAP 3 – CRYSTAL DEPTHS. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1 and MAP 2 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (rocks, small crystals). Theme: a crystal cave deep under the mountain – dark blue-purple cavern, big glowing amethyst and blue crystals growing from the walls, old mine lanterns and wooden beams, a small underground waterfall into a glowing pool in the background, smooth grey stone floor as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

### #M4 – BATTLE MAP 4 „BURNING WASTES” (cap. 4: `lava1..3`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M4_map4_lava_ref.jpg`
```
#M4 BATTLE MAP 4 – BURNING WASTES. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 2 and MAP 3 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (rocks, small embers). Theme: a volcanic wasteland – dark red-orange sky full of ash and floating embers, a black volcano with glowing lava in the distance, lava rivers and small lava falls in the background, giant dragon bones (ribs and a skull) half buried, dark cracked stone floor with thin glowing orange cracks as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```
✅ #15 primit (`art/15_goblin_death.png`; cadrul 1 privea spre dreapta → oglindit, cadrul 8 verzui → copia cadrului 7) → `art/mon/goblin_die/` (×1,22). **v0.75.0** (v0.73/0.74 = hărțile din alt chat): rândul 3 din `mon_goblin.webp`: `hurt` [16,17] când e lovit și stă (nu-i schimbă ritmul de atac), `die` [18-23] la moarte, apoi se estompează. ✅ GOBLINUL e gata.

v0.76.0: efectele vechi `rays` / `ring` / `lava` (puse pe pozele vechi) se șterg acum și ele la hărțile noi – apăreau încă peste harta 1 (ex. inelul de la Blood Moon Arena).

### #M5 – BATTLE MAP 5 „FROZEN THRONE” (cap. 6: `ice1..3`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M5_map5_ice_ref.jpg`
```
#M5 BATTLE MAP 5 – FROZEN THRONE. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 3 and MAP 4 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (snowy rocks, small ice crystals). Theme: the frozen kingdom of the Frost Queen – a night sky with a green-blue aurora, a tall ice castle with a glowing throne tower in the distance, frozen waterfalls, snowy pine trees, big blue ice crystals, gentle falling snow, packed snow and smooth blue ice floor as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

v0.78.0: `ownAir` = harta nouă păstrează aerul capitolului (zăpadă la gheață, scântei la lavă etc.); celelalte iau aerul satului.
⚠ în v0.76.0 (commit-ul cu petul) `index.html` avea rămas un conflict git (`<<<<<<< Updated upstream` la `EA_ASSETS`) → jocul nu pornea. Reparat. Înainte de push: `grep -n "^<<<<<<<" index.html` trebuie să nu dea nimic.

### #M6 – BATTLE MAP 6 „CRYSTAL MINES” (cap. 7: `gem1..3`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M6_map6_mines_ref.jpg`
Diferit de #M3 (peștera albastru-mov): aici minele abandonate, cristale verzi-aurii și roz, șine, vagonete, schele.
```
#M6 BATTLE MAP 6 – CRYSTAL MINES. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 4 and MAP 5 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (rocks, small gems). Theme: an abandoned dwarven gem mine – a huge warm-lit cavern with tall wooden scaffolds and ladders, mine rails and old minecarts full of gems on upper ledges, big glowing emerald-green, golden and pink crystals, hanging oil lamps, gold dust in the air, a giant geode glowing in the far background, flat wooden planks over packed earth as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

### #M7 – BATTLE MAP 7 „SUNKEN RUINS” (cap. 8: `sea1..3`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M7_map7_sea_ref.jpg`
```
#M7 BATTLE MAP 7 – SUNKEN RUINS. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 5 and MAP 6 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (shells, corals, small rocks). Theme: an ancient temple city at the bottom of the sea – deep teal and turquoise water, god rays of light from the surface above, broken marble columns and arches covered with coral and seaweed, a drowned citadel with a glowing blue gate in the distance, floating bubbles, small fish silhouettes, glowing jellyfish, a flat road of old sandy marble tiles as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

**Toate capitolele au acum hărți noi** (v0.80.0). Gauntlet-urile (cap. 5, 10, …) le amestecă singure.

## DUNGEON-URILE (înlocuiesc `f_spire.jpg`, `f_rush.jpg`, `f_resdg.jpg` – câmpurile `spire` / `rush` / `resdg` cu `dg:1` din `FIELDS`)
Atenție: `f_spire.jpg` e folosit și în panoul Spire (`spBox`) – acolo îl lăsăm, schimbăm doar fundalul de luptă.
- #M8 Eternal Spire ✅ primit 1 dec (`art/M8_spire.png` → `assets/map_spire.jpg`, v0.82.0; cercul magic = `ring`, flăcările = `glow`; dungeon-urile din `NEW_MAPS` nu mai sunt sărite) · #M9 Boss Rush ✅ primit 1 dec (`art/M9_rush.png` → `assets/map_rush.jpg`, v0.83.0: focul = `emit fire` + `glow`, poarta/luna pulsează, cercul de rune = `ring`) · #M10 Resource Dungeon ✅ primit 1 dec (`art/M10_resdg.png` → `assets/map_resdg.jpg`, v0.84.0)

### #M8 – DUNGEON „THE ETERNAL SPIRE” (`spire`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M8_spire_ref.jpg`
```
#M8 DUNGEON MAP – THE ETERNAL SPIRE. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 5 and MAP 7 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (stone edge, small purple crystals). Theme: a floor inside an infinite magic tower high above the clouds – a wide purple-and-gold stone hall open to the night sky, huge arched windows showing floating islands and a glowing spiral of stars, purple magic flames in golden braziers, floating runes and glowing violet crystals, a big glowing magic circle drawn on the flat stone floor (seen from the side, thin), the endless tower continuing up into the sky. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

### #M9 – DUNGEON „BOSS RUSH” (`rush`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M9_rush_ref.jpg`
```
#M9 DUNGEON MAP – BOSS RUSH, ARENA OF CHAMPIONS. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 4 and the SPIRE map – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (stone edge, small embers). Theme: an epic demon champions' arena – a huge dark red and gold colosseum with a giant horned demon statue and a glowing red portal gate in the middle of the back wall, crowds of tiny shadow spectators on the stands, red war banners with gold trims, fire braziers, a blood-red moon in a dark crimson sky, glowing red rune lines on the dark stone arena floor as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

### #M10 – DUNGEON „RESOURCE DUNGEON – THE TREASURE MINE” (`resdg`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M10_resdg_ref.jpg`
Boss-ul de aici = Treasure Golem care trage un vagonet (`cart`), deci șinele pe podea se potrivesc.
```
#M10 DUNGEON MAP – RESOURCE DUNGEON, THE TREASURE MINE. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 6 and the SPIRE map – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (gold coins, gems, small rocks). Theme: a royal treasure vault deep in a mine – a big cave hall full of mountains of gold coins, open treasure chests overflowing with jewels, golden statues, huge glowing blue and purple crystals, wooden mine beams with warm lanterns, a giant round golden vault door in the back wall, sparkling gold dust in the air, a flat stone floor with a straight mine rail track running left-right as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

## ✅ GATA (1 dec, v0.84.0): toate hărțile de battle sunt noi
Capitole: `map1` sat (cap. 1), `map2` mlaștină (2), `map3` peșteră de cristal (3), `map4` vulcan (4), `map5` gheață (6), `map6` mina de cristale (7), `map7` ruinele scufundate (8); Gauntlet (5, 10…) le amestecă. Dungeon-uri: `map_spire`, `map_rush`, `map_resdg`.
Șterse: toate `f_*.jpg` în afară de `f_spire.jpg` (folosit doar în panoul Spire – `spBox`; se poate înlocui cu `map_spire.jpg` dacă Marius vrea).
Idei pentru mai târziu (doar dacă cere Marius): câte 2-3 variante pe capitol (acum `swamp1..3` etc. folosesc aceeași hartă), hărți pentru capitolele noi.
