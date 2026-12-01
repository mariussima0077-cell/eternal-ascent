# Eroul Eternal Ascent – animații de la zero (30 nov 2026)

Metoda de la Torque Empire / Nova Loot: întâi o PREZENTARE (concept) a eroului, apoi planșele de animație pe rând (câte un prompt, cu poza de referință numerotată).
Eroul acum: 4 forme (`HERO_SKINS`, `hs0..3` + ultimate `hu0..3`), fiecare cu idle 8, walk 8, 2 atacuri × 8, ultimate 16. Stil vechi = pixel-art mic → nou = pictat lucios (ca ecranul de titlu, proporții chibi-eroice).
Ordinea (schimbată 30 nov, cerința lui Marius: trebuie DOUBLE și TRIPLE attack): #1 concept → #2 idle → #3 run → #4 atac simplu → #5 DOUBLE ATTACK (2 lovituri, 8 cadre, impact la 3 și 6) → #6 TRIPLE ATTACK (3 lovituri, 8 cadre, impact la 2, 4 și 7) → #7 ultimate → #8 efectul ultimate → #9 lovit/KO … apoi formele 2-4, monștrii, pets, drone.

## #1 – HERO CONCEPT (trimis 30 nov) – referință `art/ref/01_hero_concept_ref.jpg`
Mărime: 1536x1024 (3 poze de ~512 px lățime; în joc eroul are ~110 px pe telefon de 360 px → ×3 ≈ 330 px, deci planșele de 384x512 ajung).
✅ Poza #1 primită (`art/01_hero_concept.png`, proporții realiste) → refăcută chibi #1b ✅ (`art/01b_hero_concept_chibi.png`) = **referința pentru toate animațiile eroului (forma 1)**.

Descrierea eroului (la fel în toate prompturile): „young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core”.

## #2 – HERO IDLE (trimis 30 nov) – referință `art/ref/02_hero_idle_ref.jpg` (poza din mijloc)
1536x1024, 4×2 cadre de 384×512, fond verde, privește spre DREAPTA, buclă de respirație cu sabia în mâini.
✅ Poza #2 primită (`art/02_hero_idle.png`) → tăiată în `art/hero/f1_idle/0-7.png` (`tools/cut_sheet.py`, picioarele toate la y=466, nimic tăiat), previzualizare `art/hero/f1_idle_preview.gif`.
**Decizie:** în joc punem eroul nou abia când avem idle + run + cele 2 atacuri (altfel stă în stilul nou și merge/atacă în pixel-art vechi). Apoi o planșă nouă `hs0` (grilă) + `box` nou în `HERO_SKINS[0]`.

## #3 – HERO RUN (trimis 30 nov) – referință `art/ref/03_hero_run_ref.jpg`
1536x1024, 4×2 cadre de 384×512, aceeași mărime ca idle, spre DREAPTA, ciclu de alergare pe loc cu sabia ținută.

## #4 – HERO ATTACK 1 (trimis 30 nov, înainte de poza #3) – referință `art/ref/04_hero_attack1_ref.jpg`
Tăietură orizontală, IMPACT la cadrul 4, cadrul 8 = poziția idle. În joc: `atk[0]` (8 cadre, `hit` = cadrul impactului).

**Mecanica DOUBLE / TRIPLE attack nu există încă în joc** (doar contorul COMBO de kill-uri). De propus lui Marius cum se declanșează (ex. șansă din stat-uri / echipament) când avem animațiile.
✅ Poza #4 primită (`art/04_hero_attack1.png`). Cadrele NU stăteau în grilă (urma de la cadrul 4 trecea în celula vecină) → `tools/cut_free.py` (separă după spațiile goale, mărește ×1,305 ca să fie cât idle, picioarele la (300, 470) în celule 768×512, scoate verdele și din urmele semi-transparente). Ieșire `art/hero/f1_atk1/0-7.png`; idle refăcut la fel în `art/hero/f1_idle/`. Previzualizare `art/hero/f1_atk1_preview.gif`.

## #5 – HERO DOUBLE ATTACK (trimis 30 nov) – referință `art/ref/05_hero_double_ref.jpg`
8 cadre: impact 1 la cadrul 3 (tăietură în jos), impact 2 la cadrul 6 (tăietură în sus), 8 = idle. În prompt cerem explicit ca fiecare cadru să stea în celula lui (ca să nu mai iasă ca la #4).

## #6 – HERO TRIPLE ATTACK (trimis 30 nov) – referință `art/ref/06_hero_triple_ref.jpg`
8 cadre: impact 1 la cadrul 2 (orizontal), impact 2 la cadrul 4 (orizontal invers), impact 3 la cadrul 7 (lovitura grea de sus în pământ, cu crăpătură și scântei), 8 = idle.
✅ Pozele #3 run, #5 double, #6 triple primite (`art/03_…`, `05_…`, `06_…`) → tăiate cu `tools/cut_free.py` (celule 768×640, picioarele la (300, 598); run și triple în modul `grid` = păstrează săritura / balansul; scale: atk1 ×1,302, double ×1,115, triple ×1,206, run ×1,05).
✅✅ **v0.63.0 (30 nov): eroul nou forma 1 în joc** – `tools/build_hero_sheet.py f1` → `assets/hero_f1.webp` (8×5, celule 480×400: idle, run, atk1, double, triple). `HERO_SKINS[0]`: box {w 1.5844, h 1.4797, x −0.1789, y −0.4246}, `atk` = [atk1 hit 3, double hit 2, triple hit 1] – deocamdată se rotesc doar vizual (damage-ul ca înainte, o lovitură). Ultimate-ul (`hu0`) e încă cel vechi.

## Hărțile (30 nov) – eroul „nu se leagă” de hartă
Cauza: hărțile vechi (941×1672, `CHAPTERS[].img`, ex. `f_village.jpg`) au drumul în perspectivă (intră în poză), iar eroul și monștrii merg stânga→dreapta pe linia `--ground` (15 % de jos) → par că plutesc; plus stil diferit (pictură realistă vs. chibi lucios).
Decizie (Marius: „facem alta, ștergi restul, le luăm pe rând”): hartă nouă în vedere laterală, pământ plat pe toată lățimea, în stilul eroului. Harta 1 nouă se folosește la TOATE capitolele până le facem pe rând pe celelalte.
### #7 – BATTLE MAP 1 (trimis 30 nov) – referință `art/ref/07_map1_ref.jpg`
1024x1536 (portret) → în joc ca fundal (cover). Linia picioarelor la 85 % din înălțime.
✅ Poza #7 primită (`art/07_map1.png` → `assets/map1.jpg`). **v0.65.0:** harta 1 la toate capitolele (`NEW_MAPS` după `FIELDS` în index.html – efectele vechi scoase, cascada/sclipirea apei repoziționate). Drumul plat = 70-90 % din înălțime, eroul la 85 %.
Damage (cerut de Marius 30 nov): atac normal = 1× (+ **Normal ATK DMG** `normDmg`), double combo = 2 lovituri × 1 = 2× (+ **Double Combo DMG** `dblDmg`), triple combo = 3 lovituri × 2 = 6× = de 3 ori un double (+ **Triple Combo DMG** `tplDmg`). Cele 3 statistici există în cod (`v('normDmg')` etc.), dar încă nu apar în echipament / pagina de statistici.

## #8 – HERO ULTIMATE „DRAGONFIRE WRATH” (forma 1, `ULT_NAMES[0]`) – trimis 30 nov – referință `art/ref/08_hero_ult_ref.jpg`
Doar eroul (+ flăcările lipite de sabie/corp), 8 cadre: aprinde sabia → aura de dragon → saltul → rotire în aer → coboară → IMPACT (cadrul 6, sabia în pământ) → revenire. Explozia mare = separat la #9 (fond negru). În joc acum: `hu0.webp` (16 cadre, hit 11).
✅ Poza #8 primită (`art/08_hero_ult.png`) → `art/hero/f1_ult/` (grid, ×1,249) → `assets/hero_f1_ult.webp` (4×2, 480×400). **v0.66.0:** `HERO_SKINS[0].ult` = {8 cadre, fd .17, hit 5 (cadrul 6 = sabia în pământ), box = box-ul eroului}. `hu0.webp` nu mai e folosit.
### #8b – ULTIMATE IN-BETWEENS (trimis 30 nov, Marius: „mai multe cadre ca să fie lină”) – referință `art/ref/08b_hero_ult_inbetween_ref.jpg`
8 cadre noi A-H: A=1→2, B=2→3, C=3→4, D=4→5, E=5→6, F=6 mai puternic (flash), G=6→7, H=7→8. În joc ordinea: 1 A 2 B 3 C 4 D 5 E 6 F G 7 H 8 = 16 cadre, fd ~.11, hit = cadrul 6.
✖ #8b: ChatGPT a redesenat aceleași 8 cadre (`art/08b_hero_ult_variant_unused.png`) – „in-between” pe toată planșa nu merge.
### Metoda Torque (3 părți × 8 cadre = 24): fiecare prompt are START + END (cadre din `art/08_hero_ult.png`), ChatGPT desenează mișcarea dintre ele.
- ✅ #8-1 primit (`art/08_1_hero_ult_part1.png` → `art/hero/f1_ult1/`). PARTEA 1 – încărcarea (pozițiile 1, 2, 3 din planșă → 8 cadre; idee Marius: din planșa făcută, câte 3 poziții odată), referință `art/ref/08_1_ult_part1_ref.jpg` – trimis 30 nov
- ✅ #8-2 primit (`art/08_2_hero_ult_part2.png` → `art/hero/f1_ult2/`, ×1,21 ca partea 1, `ROW0=1` = rândul cu eroul în aer păstrează înălțimea). PARTEA 2 – săritura + rotirea (pozițiile 3, 4, 5 → 8 cadre), referință `art/ref/08_2_ult_part2_ref.jpg` – trimis 30 nov
- #8-3 PARTEA 3 – căderea, IMPACT, revenirea (pozițiile 5, 6, 7, 8 → 8 cadre, impact la cadrul 4), referință `art/ref/08_3_ult_part3_ref.jpg` – trimis 30 nov
Fără cadre interpolate / efecte adăugate de Claude (regula lui Marius de la Torque).
- ✅ #8-3 primit (`art/08_3_hero_ult_part3.png` → `art/hero/f1_ult3/`, auto ×1,282 pe cadrul 8 = idle).
✅✅ **v0.67.0:** ultimate DRAGONFIRE WRATH în **24 cadre** (`assets/hero_f1_ult.webp`, 8×3 celule 480×400; `ult` = frames 24, fd .085, hit 19 = cadrul 4 din partea 3). Previzualizare `art/hero/f1_ult_preview.gif`.

## Ce am folosit la Torque Empire pentru skilluri (verificat 30 nov, la cererea lui Marius) – de aplicat și aici
1. Efectul ultimate-ului desenat PE FIECARE MONSTRU (nu în gol), 24 cadre, fond negru (`fx24_hero.py`, `fx24Img` în battle.js), puțin mai mic și transparent.
2. După ultimate: un STATUS pe monștri după rol (ex. BURN 4 s), cu efect pe monstru + iconiță de status (`MST`, `burnOn` în battle.js), pozele făcute de Marius.
3. Fără efecte adăugate de Claude (cadre interpolate, flash, banner, zoom) – doar pozele lui.
4. Unelte de curățat: `fade_cell.py` (efect tăiat drept la marginea celulei → estompare ovală), `clean_bits.py` (bucăți din celula vecină), `fix_gold_halo.py` (strălucire galben-verzuie după scoaterea verdelui – rezolvat deja în `tools/cut_free.py`).
Plan Eternal Ascent: #9 efectul DRAGONFIRE pe fiecare monstru (8 cadre, apoi 3 părți = 24), #10 BURN (efect pe monstru + iconiță), apoi lovit/KO.
✅ Poza #9 primită (`art/09_ult_fx.png`). **v0.68.0:** `assets/fx_dragonfire.webp` (marginile celulelor estompate ca `fade_cell.py`, negrul → transparență în poză; `mix-blend-mode:screen` NU merge peste hartă – apare pătrat negru). `ULTFX[0]` + `ultFxOn(t)` în index.html: efectul pe FIECARE monstru (înălțime = 1,55 × monstrul, impact jos), damage-ul de la cadrul 4 al efectului. Explozia CSS veche (`fireboom`) oprită când există planșă.
### #9 în 3 părți (24 cadre) ca eroul – ✅ #9-1 primit 1 dec (`art/09_1_fx_part1.png` → `art/fx/dragonfire_p1/`, `tools/cut_fx.py` aliniază cercul pe fiecare rând) – #9-1 trimis 30 nov (pozițiile 1-3, `art/ref/09_1_fx_part1_ref.jpg`), ✅ #9-2 primit (`art/fx/dragonfire_p2/`), #9-2 trimis 1 dec (pozițiile 3-5, `art/ref/09_2_fx_part2_ref.jpg`), #9-3 trimis 1 dec (pozițiile 5-8, `art/ref/09_3_fx_part3_ref.jpg`).
- ✅ #9-3 primit ca GIF (8 cadre 380×508, `art/09_3_fx_part3.gif` → planșă `art/09_3_fx_part3.png` → `art/fx/dragonfire_p3/`).
✅✅ **v0.69.0:** efectul DRAGONFIRE în **24 cadre** pe fiecare monstru (`assets/fx_dragonfire.webp` 8×3 celule 288×384; `ULTFX[0]` frames 24, fd .055, impact 11). Previzualizare `art/fx/dragonfire_preview.gif`.

## #10 – BURN (status după ultimate, ca la Torque) – trimis 1 dec – referință `art/ref/10_burn_ref.jpg`
Flăcări mici în buclă PE monstru (8 cadre, fond negru), cât timp arde (4 s, damage în timp). Apoi iconița de status (#10b).
✅ #10 primit ca GIF (`art/10_burn.gif`, 8 cadre) → `assets/fx_burn.webp` (4×2 celule 192×256, negru → transparent). **v0.70.0:** `BURN` + `burnOn(t)` în index.html: după valul de damage al ultimate-ului, fiecare monstru rămas arde 4 s (flăcările în buclă lipite de monstru, `.burnfx`) și ia 25 % ATK pe secundă.
## #10b – iconița BURN (deasupra barei de viață a monstrului) – trimis 1 dec. 1024x1024, fond verde; în joc ~18 px.
✅ #10b iconița BURN (`art/10b_burn_icon.png` → `assets/ui/st_burn.webp`, 18 px deasupra monstrului cât arde).
**v0.71.0 (1 dec, Marius):** eroul ~12 % mai mic (box {w 1.392, h 1.30, x −0.1037, y −0.2567}, și la ult; `.hbars` top 11 %), **bara de ultimate** sub viața eroului (`#ultBar`, se umple cu încărcarea, aurie când e gata).
Marius (1 dec): monștrii „nu au legătură” cu eroul când atacă → trebuie refăcuți. Încep cu GOBLIN (capitolul 1: goblin 4+4 cadre, orc mini-boss, boss cu toporul).

# MONȘTRII (aceeași metodă: concept → walk 8 → attack 8 → hit/death)
## #12 – GOBLIN CONCEPT – trimis 1 dec – referință `art/ref/12_goblin_concept_ref.jpg` (goblinul vechi + eroul nou ca stil). Privește spre STÂNGA (vine spre erou).
✅ #12 primit (`art/12_goblin_concept.png`) – piele verde-oliv (ATENȚIE la tăiere: regula „galben-verzui → transparent” din `cut_free.py` trebuie oprită pentru goblin, altfel pielea devine transparentă). Poza 3 (atacul) privește spre dreapta – în planșe cerem STÂNGA.
## #13 – GOBLIN WALK (trimis 1 dec) – referință `art/ref/13_goblin_walk_ref.jpg` (poza din mijloc), 8 cadre, spre STÂNGA.

## HĂRȚI NOI (1 dec 2026, Marius: „mai adăugăm fundale de battle și scoatem cele vechi care nu au legătură”)
**v0.72.0:** șterse cele 22 de hărți vechi ale capitolelor (`f_village/mine/arena/autumn`, `f_swamp1-3`, `f_cave1-3`, `f_lava1-3`, `f_ice1-3`, `f_gem1-3`, `f_sea1-3`, ~11 MB mai puțin la descărcare). Toate capitolele folosesc `map1.jpg` până vin cele noi. Rămân (încă vechi) doar dungeon-urile: `f_spire`, `f_rush`, `f_resdg`.
Plan: O hartă nouă pe capitol (aceeași așezare ca harta 1: vedere laterală, pământ plat jos 30 %, picioarele la 85 %), câte un prompt (numerotate #M…, separat de monștri):
- #M2 MAP 2 – Cursed Swamp (cap. 2) ✅ primit 1 dec (`art/M2_map2_swamp.png` → `assets/map2.jpg`, v0.73.0: `swamp1..3`; scândurile la 61-81 % din poză → `bgs:"100% 112%"` aliniat sus, ca picioarele să stea pe scânduri) – ref `art/ref/M2_map2_swamp_ref.jpg`
- #M3 MAP 3 – Crystal Depths (cap. 3) ✅ primit 1 dec (`art/M3_map3_crystal.png` → `assets/map3.jpg`, v0.74.0: `cave1..3`, `bgs:"100% 104%"`) · #M4 MAP 4 – Burning Wastes (cap. 4) · #M5 MAP 5 – Frozen Throne (cap. 6) · #M6 MAP 6 – Crystal Mines (cap. 7) · #M7 MAP 7 – Sunken Ruins (cap. 8)
- apoi dungeon-urile: Eternal Spire, Boss Rush, Resource Dungeon (înlocuiesc `f_spire/f_rush/f_resdg`). Capitolele 5, 10… (Gauntlet) amestecă hărțile capitolelor de dinainte.
În cod: poza → `assets/mapN.jpg` + `NEW_MAPS` (`swamp1..3`, `cave1..3` etc. → aceeași hartă) în index.html.

### #M2 – BATTLE MAP 2 „CURSED SWAMP” – 1024x1536 (portret) ✅
Lecție pentru următoarele hărți: în prompt cerem clar „the flat walkable ground must cover 70-90 % of the height (feet line at 85 %)”, ca să nu mai trebuiască întinsă poza.
```
#M2 BATTLE MAP 2 – CURSED SWAMP. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft lighting, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the ground is a FLAT horizontal strip across the WHOLE width in the bottom 30% of the image (heroes and monsters will walk left-right on it, feet at 85% from the top). Theme: a cursed swamp at dusk – an old wooden boardwalk as the flat ground, murky green glowing water behind it, twisted dead trees with hanging moss, small glowing lanterns on poles, fireflies, mist, a ruined shrine and a purple-green sky in the distance. Keep the top 12% (sky) and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```
✅ #13 primit (`art/13_goblin_walk.png` → `art/mon/goblin_walk/`, `MON=1` + separare după spații – piciorul din cadrul 1 trecea în celula vecină). Previzualizare `art/mon/goblin_walk_preview.gif`.
## #14 – GOBLIN ATTACK (trimis 1 dec) – referință `art/ref/14_goblin_attack_ref.jpg`, 8 cadre, spre STÂNGA, bâta ajunge mult în față (la erou), impact la cadrul 5.
✅ #14 primit (`art/14_goblin_attack.png`, goblinul mai mic în planșă → ×1,237 ca la walk; `AX=420` ca bâta să încapă spre stânga). **v0.72.0:** goblinul NOU în joc – `assets/mon_goblin.webp` (8×2 celule 480×400: walk / attack), `ENEMY.goblin` = grid + box {w 1.89, h 1.69, x −0.5336, y −0.5891}, `noflip`, attack 8 cadre hit 4 (bâta jos).
## #15 – GOBLIN HIT + DEATH (trimis 1 dec) – referință `art/ref/15_goblin_death_ref.jpg`: cadre 1-2 lovit, 3-8 moare (cade pe spate spre dreapta).

### #M3 – BATTLE MAP 3 „CRYSTAL DEPTHS” (cap. 3: `cave1..3`) – 1024x1536 (portret) – ✅ primit 1 dec – ref `art/ref/M3_map3_crystal_ref.jpg`
```
#M3 BATTLE MAP 3 – CRYSTAL DEPTHS. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1 and MAP 2 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (rocks, small crystals). Theme: a crystal cave deep under the mountain – dark blue-purple cavern, big glowing amethyst and blue crystals growing from the walls, old mine lanterns and wooden beams, a small underground waterfall into a glowing pool in the background, smooth grey stone floor as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```

### #M4 – BATTLE MAP 4 „BURNING WASTES” (cap. 4: `lava1..3`) – 1024x1536 (portret) – trimis 1 dec – ref `art/ref/M4_map4_lava_ref.jpg`
```
#M4 BATTLE MAP 4 – BURNING WASTES. Game battle background for a mobile fantasy RPG, portrait 1024x1536. Style: exactly like the attached MAP 1, MAP 2 and MAP 3 – bright, glossy, hand-painted chibi-fantasy mobile game art, rich colors, soft glowing light, clean shapes, high detail. SIDE VIEW (like a 2D side-scroller), NOT perspective: the walkable ground is a FLAT horizontal strip across the WHOLE width from 70% to 90% of the image height (heroes and monsters walk left-right on it, feet at 85% from the top); below 90% only a little foreground (rocks, small embers). Theme: a volcanic wasteland – dark red-orange sky full of ash and floating embers, a black volcano with glowing lava in the distance, lava rivers and small lava falls in the background, giant dragon bones (ribs and a skull) half buried, dark cracked stone floor with thin glowing orange cracks as the flat ground. Keep the top 12% and the left/right edges calm and simple (menu icons go there). No characters, no monsters, no text, no UI.
```
✅ #15 primit (`art/15_goblin_death.png`; cadrul 1 privea spre dreapta → oglindit, cadrul 8 verzui → copia cadrului 7) → `art/mon/goblin_die/` (×1,22). **v0.75.0** (v0.73/0.74 = hărțile din alt chat): rândul 3 din `mon_goblin.webp`: `hurt` [16,17] când e lovit și stă (nu-i schimbă ritmul de atac), `die` [18-23] la moarte, apoi se estompează. ✅ GOBLINUL e gata.
## #16 – ORC (mini-boss, `ENEMY.orc`, h .98, are și `rage` 4 cadre) CONCEPT – trimis 1 dec – referință `art/ref/16_orc_concept_ref.jpg`
