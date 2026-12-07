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

> Hărțile noi (#M2…) sunt în `PROMPTS_MAPS.md`.

# MONȘTRII (aceeași metodă: concept → walk 8 → attack 8 → hit/death)
## #12 – GOBLIN CONCEPT – trimis 1 dec – referință `art/ref/12_goblin_concept_ref.jpg` (goblinul vechi + eroul nou ca stil). Privește spre STÂNGA (vine spre erou).
✅ #12 primit (`art/12_goblin_concept.png`) – piele verde-oliv (ATENȚIE la tăiere: regula „galben-verzui → transparent” din `cut_free.py` trebuie oprită pentru goblin, altfel pielea devine transparentă). Poza 3 (atacul) privește spre dreapta – în planșe cerem STÂNGA.
## #13 – GOBLIN WALK (trimis 1 dec) – referință `art/ref/13_goblin_walk_ref.jpg` (poza din mijloc), 8 cadre, spre STÂNGA.

## #14 – GOBLIN ATTACK (trimis 1 dec) – referință `art/ref/14_goblin_attack_ref.jpg`, 8 cadre, spre STÂNGA, bâta ajunge mult în față (la erou), impact la cadrul 5.
✅ #14 primit (`art/14_goblin_attack.png`, goblinul mai mic în planșă → ×1,237 ca la walk; `AX=420` ca bâta să încapă spre stânga). **v0.72.0:** goblinul NOU în joc – `assets/mon_goblin.webp` (8×2 celule 480×400: walk / attack), `ENEMY.goblin` = grid + box {w 1.89, h 1.69, x −0.5336, y −0.5891}, `noflip`, attack 8 cadre hit 4 (bâta jos).
## #15 – GOBLIN HIT + DEATH (trimis 1 dec) – referință `art/ref/15_goblin_death_ref.jpg`: cadre 1-2 lovit, 3-8 moare (cade pe spate spre dreapta).

## #16 – ORC (mini-boss, `ENEMY.orc`, h .98, are și `rage` 4 cadre) CONCEPT – trimis 1 dec – referință `art/ref/16_orc_concept_ref.jpg`
✅ #16 primit (`art/16_orc_concept.png`). Ordinea orcului: #17 walk → #18 attack → #19 RAGE (8 cadre, se înfurie) → #20 hit/death.
## #17 – ORC WALK (trimis 1 dec) – referință `art/ref/17_orc_walk_ref.jpg` (poza din mijloc), spre STÂNGA, pași grei.
✅ #17 primit (`art/17_orc_walk.png` → `art/mon/orc_walk/`, AX=420, MON=1).
## #18 – ORC ATTACK (trimis 1 dec) – referință `art/ref/18_orc_attack_ref.jpg`, 8 cadre, lovitură grea de sus în jos cu toporul, impact la cadrul 5.
✅ #18 primit (`art/18_orc_attack.png` → `art/mon/orc_attack/`, ×1,144 ca walk, grid).
## #19 – ORC RAGE (trimis 1 dec) – referință `art/ref/19_orc_rage_ref.jpg`, 8 cadre: din stance → răcnet cu venele roșii (cadrele 5-7) → înapoi în stance, ținând toporul.
✅ #19 primit (`art/19_orc_rage.png` → `art/mon/orc_rage/`, ×1,067). **v0.83.0:** orcul NOU în joc – `assets/mon_orc.webp` (8×3: walk / attack hit 4 / rage), `ENEMY.orc` h .9 (≈1,25 × eroul), grid + același box ca goblinul, `noflip`.
## #20 – ORC HIT + DEATH (trimis 1 dec) – referință `art/ref/20_orc_death_ref.jpg`
✅ #20 primit (`art/20_orc_death.png` → `art/mon/orc_die/`, ×1,14). **v0.84.0:** rândul 4 din `mon_orc.webp`: `hurt` [24,25], `die` [26-31]. ✅ ORCUL e gata.
## #21 – BOSS cap. 1 (`ENEMY.boss`: walk, idle, attack, `smash` = EARTHSPLITTER cu stun) CONCEPT – trimis 1 dec – referință `art/ref/21_boss_concept_ref.jpg`
✅ #21 primit (`art/21_boss_concept.png`, Warchief Grak). Ordinea: #22 walk → #23 attack → #24 EARTHSPLITTER (smash, 8 cadre) → #25 hit/death.
## #22 – BOSS WALK (trimis 1 dec) – referință `art/ref/22_boss_walk_ref.jpg` (poza din mijloc)
✅ #22 primit (`art/22_boss_walk.png` → `art/mon/boss_walk/`, grid – cadrele se ating între ele, separarea după spații nu merge).
## #23 – BOSS ATTACK (trimis 1 dec) – referință `art/ref/23_boss_attack_ref.jpg`: lovitură orizontală, impact cadrul 5.
✅ #23 primit (`art/23_boss_attack.png` → `art/mon/boss_attack/`, ×1,232, AX=440; walk retăiat tot cu AX=440).
## #24 – BOSS EARTHSPLITTER (smash, trimis 1 dec) – referință `art/ref/24_boss_smash_ref.jpg`: ridică toporul (telegraf), izbește pământul la cadrul 6 cu undă de șoc + crăpături de lavă (în joc: stun 2,5 s).
✅ #24 primit (`art/24_boss_smash.png` → `art/mon/boss_smash/`, ×1,287). **v0.91.0:** boss-ul NOU în joc – `assets/mon_boss1.webp` (8×3: walk / attack hit 4 / smash hit 6 = cadrul cu lava), `ENEMY.boss` h .98 (≈1,6 × eroul), noflip, fără foot.
## #25 – BOSS HIT + DEATH (trimis 1 dec) – referință `art/ref/25_boss_death_ref.jpg`
✅ #25 primit (`art/25_boss_death.png` → `art/mon/boss_die/`, ×1,179). **v0.94.0:** rândul 4 din `mon_boss1.webp`: `hurt` [24,25], `die` [26-31]. ✅ BOSS-UL e gata → **CAPITOLUL 1 COMPLET** (goblin, orc, boss noi).

## Cum continuăm cu monștrii (rețeta, pentru chatul nou)
Pentru fiecare monstru: concept (3 poze + față, privește spre STÂNGA, fond verde, piele de altă nuanță decât #00FF00) → walk 8 → attack 8 (impact cadrul 5) → skill/rage dacă are în `ENEMY` → hit 2 + death 6.
Tăiere: `AX=420 MON=1 python3 tools/cut_free.py <planșa> art/mon/<nume>_<anim> 2 <scale> 0 grid` (scale = înălțimea din walk / înălțimea din planșă; AX=440 pentru monștri cu armă mare). Planșa jocului: 8 coloane × N rânduri, celule 480×400 → `assets/mon_<nume>.webp`; în `ENEMY.<nume>`: `frames:1,noflip:true,grid:{cols:8,rows:N,box:{w:1.89,h:1.69,x:-0.5336,y:-0.5891}}`, `hurt` + `die` funcționează singure (v0.75). Testat pe 360 px cu `spawnEnemy({type:'<nume>',...})`.
Următorii: monștrii capitolului 2 (vezi `CHAPTERS` / `ENEMY` în index.html), pe rând.

# EROUL – BARA DE ULTIMATE NOUĂ + PASIVELE (1 dec, Marius: „o bară de ultimate nouă” și „nu am terminat cu eroul, are și passive skills”)
Numerotare separată `#U…` (ca să nu se bată cu monștrii #26… din celălalt chat).
Ce e acum în joc (verificat pe 360 px, 1 dec):
- Bara de ultimate = o linie de 4 px sub SHD (`#ultBar`, CSS), abia se vede.
- **Bloodfire Berserk** (pasiv, la 30 % HP o dată pe luptă: 5 lovituri, heal, scut, apoi Berserk): titlu CSS „BLOODFIRE BERSERK”, eroul doar colorat roșu cu CSS, iconița veche `ui/sk_berserk.webp` (eroul vechi), planșa veche `hero_berserk.webp` nefolosită.
- **Indomitable Shield** (pasiv, la 5-6 s un scut): scutul VECHI pixel-art `assets/shield.webp` care se rotește + cerc roz CSS, iconița veche `ui/sk_shield.webp`.
Planul (un prompt odată): #U1 bara ULT → #U2 iconița BERSERK → #U3 BERSERK activare (eroul, 8 cadre) → #U4 aura BERSERK pe erou (buclă 8 cadre, negru) → #U5 iconița SHIELD → #U6 scutul pe erou (8 cadre, negru) → iconița ULT nouă (eroul nou) pe pagina SKILLS.

## #U1 – HERO ULTIMATE BAR (trimis 1 dec) – referință `art/ref/U1_ult_bar_ref.jpg`
1536x1024, fond verde, 2 rânduri: bara GOALĂ + bara PLINĂ (aceeași ramă) → în joc rama + umplutura tăiată după procent (ca HP: `.hb2`, `--x0/--x1`).
```
#U1 – HERO ULTIMATE BAR – Eternal Ascent. Game UI asset in glossy painted dark-fantasy mobile RPG style, exactly the same style as the HP / SHD bars in the reference picture (ornate gold frame with bat-wing tips, small gem at the bottom middle, round emblem on the left).
Size 1536x1024, flat pure green #00FF00 background, no shadow on the background.
Draw the SAME horizontal bar twice, centered, same size and same position in both rows:
Row 1 (top) = EMPTY bar: ornate gold frame, round emblem on the left with a red-orange dragon head wreathed in fire, small label "ULT" in gold letters next to the emblem, the inner track dark and empty.
Row 2 (bottom) = FULL bar: exactly the same frame, emblem and label, the track filled with glowing fire energy, deep orange on the left to bright gold on the right, small flame swirls inside.
The bar is a bit thinner than the HP bar (about 70 % of its height) and about 1300 px wide. No other text, no other objects, crisp clean edges, nothing touching the picture edges.
```
✅ #U1 primit (`art/U1_ult_bar.png`): rândul 1 = rama (`assets/ui/hb_ult_frame.webp`), rândul 2 = focul tăiat doar pe interiorul barei (`hb_ult_fill.webp`, 720×125). **v0.101.0:** `#ultBar` = `.hb2.hbu` + `.hbf.ul` (`--x0 27.6`, `--x1 93.9`, `--p` = încărcarea), sub HP/SHD; `.knight .hbars` urcat la top −15 % ca bara să nu stea pe părul eroului.

## #U2 – iconița BLOODFIRE BERSERK (trimis 1 dec) – referință `art/ref/U2_berserk_icon_ref.jpg`
1024x1024, fond verde; în joc ~44 px pe pagina SKILLS (`u-sk_berserk`).
```
#U2 – BLOODFIRE BERSERK skill icon – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, same style as the hero in the reference (chibi-heroic young knight: silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, big dark greatsword with a glowing red cracked crystal core).
Size 1024x1024, flat pure green #00FF00 background around the icon.
One square skill icon with rounded corners and an ornate gold frame with a small red gem at the top. Inside: dark red background, the hero shown from the chest up, roaring in fury, eyes blazing red, wrapped in swirling crimson blood-fire flames, the greatsword raised over his shoulder with its crystal core glowing.
No text, no letters, no small extra symbols, crisp clean edges, the icon centered and about 900 px wide.
```



## PAGINA EROULUI – remake total (1 dec 2026, Marius)
Cerut: „scoate Divine, Relics, Artefacts, Enhance, păstrăm doar Bag, Pets și Drones, pagina de erou remake total” (+ Awakening scos, ales de Marius).
✅ v0.100.0: sistemele scoase (cod vechi oprit `*_old`, salvările nu se strică). Bara din dreapta = doar Pets / Drones / Bag (provizoriu, până vine pagina nouă).
Planul paginii noi (ca la DRONES #D2): #H1 fundalul paginii (plăci GOALE) → codul pune: nume + Lv + stele, POWER, XP / GOLD / PROMOTION, eroul chibi ANIMAT (idle din `hero_f1.webp`) pe piedestal, 8 sloturi de echipament (4 stânga, 4 dreapta), STATS (HP, ATK, DEF, CRIT, DOUBLE, TRIPLE), rândul SKILLS (4 sloturi rotunde: ultimate, berserk, shield, atac – apeși = detalii), butoanele PETS / DRONES / BAG, LEVEL UP + MAX. Apoi #H2 iconițele butoanelor PETS/DRONES/BAG dacă cele vechi nu se potrivesc.

### #H1 – HERO PAGE (trimis 1 dec) – referință `art/ref/H1_hero_page_ref.jpg` (`tools/make_ref_hero_page.py`)
Mărime: 1024x1536 (portret). Pagina veche: `cs_header` + `cs_lvpanel` + rama din CSS, cu portretul vechi (cavaler realist, nu chibi).
```
#H1 HERO PAGE – Eternal Ascent. Mobile game UI screen background, 1024x1536 portrait, follow the attached layout sketch exactly (same plates, same positions). Style: dark fantasy RPG UI, polished 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing gold runes, matching a chibi knight hero in black-gold armor with a red cape. Top: wide ornate title plate (dragon crest on the left), small round X close button on the right, below it a smaller POWER plate with crossed swords. Under it 3 small counter plates side by side. Center: big showcase window with a dark throne hall background and a glowing gold-red round pedestal at the bottom (no character, the hero is added by code), 4 square gear slot frames on the left and 4 on the right. Below: wide STATS plate, then a row of 4 round skill slot frames joined by a thin gold line, then 3 wide button plates side by side, at the bottom a big LEVEL UP panel with a large gold button and a smaller MAX button on its right. IMPORTANT: ALL plates, buttons and slots EMPTY – no text, no numbers, no letters, no icons, no character (the game adds them). Clean edges, high detail, no watermark.
```
✅ #U2 primit (`art/U2_berserk_icon.png` → `assets/ui/sk_berserk.webp` 256×256, verdele scos, rama umple pătratul). **v0.105.0:** iconița nouă pe pagina SKILLS.

## #U3 – BLOODFIRE BERSERK activare (eroul, 8 cadre) – trimis 1 dec – referință `art/ref/U3_berserk_activation_ref.jpg`
1536x1024, 4×2 cadre de 384×512 (ca idle #2), fond verde, spre DREAPTA. În joc: se joacă la 30 % HP înainte de cele 5 lovituri (în locul titlului CSS „BLOODFIRE BERSERK”).
```
#U3 – BLOODFIRE BERSERK ACTIVATION – Eternal Ascent. Sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, exactly the same hero as the reference idle frame: young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, the hero facing RIGHT, same size and feet on the same ground line in all 8 frames.
Animation (he enters berserk rage at low health): 1 idle stance holding the greatsword · 2 he crouches, small red sparks around him · 3 crimson blood-fire rises from the ground around his legs · 4 he throws his head back and ROARS, fire bursts outward · 5 the ROAR at its peak, biggest crimson flames, eyes blazing · 6 the fire wraps tightly around his body and the sword, the crystal core glows bright · 7 aggressive berserk battle stance, sword ready, flames still on him · 8 back to the idle stance with only small flames left on the armor.
The flames are crimson red with orange-yellow cores, like the reference icon. No text, no extra objects, no ground shadow.
```
✅ Poza #H1 primită (`art/hero_page/H1_hero_page.png` → `assets/ui/hero_pg.webp`, 1024×1536).
✅✅ **v0.107.0 (1 dec): PAGINA EROULUI NOUĂ în joc** (`.hp1`, `renderChar` + `hpExtra`): numele / Lv / stelele, X, POWER (sare când se schimbă), XP / GOLD / PROMOTION, cele 8 sloturi pe ramele pozei, eroul chibi ANIMAT (idle din `hero_f1.webp`) pe piedestal, STATS (HP, ATK, DEF, CRIT, DOUBLE, TRIPLE), cele 4 skilluri în cercuri (apeși = SKILLS), butoanele PETS / DRONES / BAG, LEVEL UP + MAX (costul în stânga). Animații din cod (Marius: „cu puține animații”): piedestalul pulsează, torțele pâlpâie, scântei urcă în vitrină, LEVEL UP strălucește când se poate, „+” pe sloturile cu item mai bun pulsează, cercul ULT strălucește. Pe telefoane înalte: fundalul = aceeași poză, blurată.
⏳ Iconițele skillurilor = cele vechi (`sk_*`) până vin cele noi din #U… (alt chat).
✅ #U3 primit (`art/U3_berserk_activation.png` → `art/hero/f1_bsk/0-7.png`, `cut_free.py … 2 auto 0 grid` = ×1,081 ca idle; bucățile de flacără din celulele vecine scoase). **v0.110.0:** rândul 6 din `assets/hero_f1.webp` (`tools/build_hero_sheet.py` are acum 6 rânduri, `HERO_SKINS[0].rows` 6, `bsk` = cadrele 40-47). La 30 % HP: întâi activarea (8 cadre × 0,11 s), apoi cele 5 lovituri / heal / scut ca înainte; titlul CSS „BLOODFIRE BERSERK” nu mai apare când există `bsk`.
⚠ Pentru pagina eroului (alt chat): `hero_f1.webp` are acum **6 rânduri** (nu 5) – background-size 800% 600%.

## #U4 – BERSERK AURA (buclă 8 cadre, fond NEGRU) – trimis 1 dec – referință `art/ref/U4_berserk_aura_ref.jpg`
1536x1024, 4×2 cadre de 384×512, doar flăcările (fără erou), în jurul eroului cât ține Berserk (8 s) – înlocuiește strălucirea roșie CSS (`.knight.berserk .body` drop-shadow).
```
#U4 – BERSERK AURA – Eternal Ascent. Visual effect sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, the same crimson blood-fire as in the reference (crimson red flames with orange-yellow cores, small embers).
Size 1536x1024, pure black #000000 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell.
Draw ONLY the fire aura, NO character: an empty space the size and shape of a small chibi knight standing in the middle-bottom of each cell (see the grey shape in the reference), and crimson flames rising around that empty space from the ground at the feet, licking up the sides to about head height, a soft red glow, a few embers floating up.
Seamless loop: the flames flicker and rise from frame 1 to frame 8, and frame 8 flows smoothly back into frame 1. Same size and position in all 8 frames. No text, no ground, no other objects.
```


### #H2 – HERO PAGE ICONS (trimis 1 dec) – referință `art/ref/H2_hero_icons_ref.jpg` (`tools/make_ref_hero_icons.py`)
Marius: „avem nevoie de icoane noi, remake”. Mărime: 1536x1024, 3×2 iconițe de 512×512 pe verde, FĂRĂ ramă (stau pe plăcile paginii): 1 PETS, 2 DRONES, 3 BAG, 4 XP, 5 GOLD, 6 PROMOTION. Înlocuiesc `mn_pets/mn_drones/mn_bag` (butoanele de jos) și `ic_xp/ic_gold/ic_stone` (plăcuțele de sus). Următoarele: #H3 iconițele statisticilor (HP, ATK, DEF, CRIT, DOUBLE, TRIPLE), #H4 sloturile goale ale echipamentului.
```
#H2 HERO PAGE ICONS – Eternal Ascent. Game icon sheet, 1536x1024, 3 columns x 2 rows, each icon centered in its own 512x512 cell, follow the attached reference sketch (same order, same cells). Pure flat green #00FF00 background, no frames, no plates, no text, no numbers, no shadows on the background. Style: dark fantasy RPG, polished 2D game art, chibi-friendly, bold clean outlines, gold trim, glossy highlights, matching a chibi knight hero in black-gold armor with a red cape. Icons: 1 PETS – head of the attached cute chibi moon wolf pup (silver-white fur, glowing blue crescent mark, gold collar with blue gem), facing right. 2 DRONES – the attached small silver-white magic drone with gold trim, glowing blue eye-lens and blue energy ring. 3 BAG – adventurer leather backpack with gold buckles and a small red gem. 4 XP – glowing purple crystal cluster on an open magic tome. 5 GOLD – pile of shiny gold coins with a dragon emblem. 6 PROMOTION – gold and blue heraldic crest with a white star and small wings. Each icon fills about 80% of its cell, readable when small.
```
✅ Poza #H2 primită (`art/hero_page/H2_hero_icons.png`) → tăiată 3×2, verdele scos → `art/hero_page/icons/*.png` + `assets/ui/hero/hi_pets|drones|bag|xp|gold|promo.webp` (192×192). ✅✅ **v0.111.0:** iconițele noi pe pagina eroului (butoanele PETS/DRONES/BAG, plăcuțele XP/GOLD/PROMOTION și costul LEVEL UP).

### #H3 – HERO STAT ICONS (trimis 1 dec) – referință `art/ref/H3_hero_stats_ref.jpg` (`tools/make_ref_hero_stats.py`)
Mărime: 1536x1024, 3×2 iconițe de 512×512 pe verde, fără ramă: 1 HP, 2 ATK, 3 DEF, 4 CRIT, 5 DOUBLE, 6 TRIPLE. Înlocuiesc SVG-urile `STAT_ICON` și „×2 / ×3” de pe placa STATS → `assets/ui/hero/hs_*.webp`.
```
#H3 HERO STAT ICONS – Eternal Ascent. Game icon sheet, 1536x1024, 3 columns x 2 rows, each icon centered in its own 512x512 cell, follow the attached reference sketch (same order, same cells). Pure flat green #00FF00 background, no frames, no plates, no text, no numbers, no shadows on the background. Style: dark fantasy RPG, polished 2D game art, chibi-friendly, bold clean outlines, gold trim, glossy highlights, same style as the attached icon set (pet, drone, backpack, crystal tome, gold coins, crest). Icons: 1 HP – glossy red heart-shaped crystal with gold frame and a small glow. 2 ATK – single steel sword with gold hilt and a red gem, diagonal. 3 DEF – round steel-and-gold shield with blue center and dragon emblem. 4 CRIT – red-gold target burst with a sharp star spark in the middle. 5 DOUBLE – two crossed swords with two bright orange slash marks. 6 TRIPLE – three swords fanned out with three bright red-orange slash marks and fire sparks. Each icon fills about 80% of its cell, readable when very small (24 px).
```

✅ #H3 primit în chatul eroului/pasivelor (`art/hero_page/H3_hero_stats.png` → `art/hero_page/stats/*.png` + `assets/ui/hero/hs_hp|atk|def|crit|dbl|tpl.webp` 128×128). **v0.116.0:** pe placa STATS a paginii eroului (`HS_IC`, `.hs-ic`), în locul SVG-urilor și al „×2 / ×3”. Rămâne la chatul paginii eroului: #H4 sloturile echipamentului.

✅ #U4 primit (`art/U4_berserk_aura.png` → `assets/fx_bskaura.webp` cu `tools/fx_black.py … 4 2 0.5`). **v0.116.0:** `BSKAURA` – buclă de 8 cadre (fd .09) în `.knight` (`.bskaura`, în spatele eroului, h 1.42 × eroul, flăcările de jos la picioare) cât timp eroul are clasa `berserk`; strălucirea roșie CSS și eticheta „BERSERK” de deasupra scoase.

## #U5 – iconița INDOMITABLE SHIELD (trimis 1 dec) – referință `art/ref/U5_shield_icon_ref.jpg`
1024x1024, fond verde, aceeași ramă ca BERSERK (#U2); în joc `assets/ui/sk_shield.webp` (pagina SKILLS + pagina eroului).
```
#U5 – INDOMITABLE SHIELD skill icon – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, exactly the same square gold frame with rounded corners and small red gem on top as the Bloodfire Berserk icon in the reference, same hero: young heroic knight, chibi-heroic proportions, silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, big dark greatsword with a glowing red cracked crystal core.
Size 1024x1024, flat pure green #00FF00 background around the icon.
Inside the frame: deep blue background, the hero from the chest up, calm and determined, holding his greatsword in front of him, protected by a glowing golden dome-shaped barrier made of dragon-scale hexagons with a golden dragon head emblem on its front, soft blue and gold light around it.
No text, no letters, no small extra symbols, crisp clean edges, the icon centered and about 900 px wide.
```
✅ #U5 primit (`art/U5_shield_icon.png` → `assets/ui/sk_shield.webp` 256×256). **v0.117.0:** iconița nouă pe pagina SKILLS / pagina eroului.

## #U6 – SCUTUL INDOMITABLE SHIELD pe erou (8 cadre, fond NEGRU) – trimis 1 dec – referință `art/ref/U6_shield_dome_ref.jpg`
1536x1024, 4×2 cadre de 384×512, doar domul (fără erou). În joc: înlocuiește scutul VECHI pixel-art care se rotește (`assets/shield.webp`, `orbitEl`) + cercul roz CSS; se joacă o dată când pasivul ridică scutul (`C.shieldCd`, `play('cast'…)` în bucla de luptă, ~linia „passive Aegis”), ca `petShFx()` (h ~1.42, gy după poză).
```
#U6 – INDOMITABLE SHIELD DOME – Eternal Ascent. Visual effect sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, the same golden dragon-scale barrier as in the reference icon (glowing golden hexagon dome, golden dragon head emblem, soft blue and gold light).
Size 1536x1024, pure black #000000 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell.
Draw ONLY the shield effect, NO character: an empty space the size and shape of a small chibi knight standing in the middle-bottom of each cell (see the grey shape in the reference), and the barrier forming around that space.
Animation: 1 golden sparks on the ground at the feet · 2 glowing golden hexagons rise from the ground · 3 the hexagons grow up and around into a half dome · 4 the dome closes over the head and a golden dragon head emblem lights up on its front (brightest flash) · 5 the full dome shines · 6 the full dome with soft blue sparkles · 7 the dome fades, hexagons dissolving · 8 only a faint golden glow at the feet. Same size and position in all 8 frames. No text, no ground, no other objects.
```
✅ #U6 primit (`art/U6_shield_dome.png` → `assets/fx_shdome.webp` cu `tools/fx_black.py … 4 2 0.5`, pământul la y 420/512). **v0.119.0:** `SHDOME` / `shDomeEl` (în `heroEl`, ca aura Berserk): la pasivul Aegis (`shDomeStart()`) cadrele 1-5 se joacă o dată, apoi cadrele 5-6 alternează la opacitate .45 cât timp eroul are scut (orice scut, și cel de la pet), la final 7-8 și dispare. Scutul vechi care se rotea (`orbitEl`) + cercul CSS (`auraEl`) apar doar pe LOW FX.

## #U7 – iconița ULT DRAGONFIRE WRATH (eroul nou) – trimis 1 dec – referință `art/ref/U7_ult_icon_ref.jpg`
1024x1024, fond verde, aceeași ramă ca #U2/#U5; în joc `assets/ui/ult_icon.webp` (acum eroul vechi) + `sk_ult` pe pagina SKILLS / butonul ULT.
```
#U7 – DRAGONFIRE WRATH ultimate skill icon – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, exactly the same square gold frame with rounded corners and small red gem on top as the shield icon in the reference, same hero: young heroic knight, chibi-heroic proportions, silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, big dark greatsword with a glowing red cracked crystal core.
Size 1024x1024, flat pure green #00FF00 background around the icon.
Inside the frame: dark crimson and black background with glowing embers, the hero from the chest up, fierce battle cry, swinging his greatsword covered in fire, a huge roaring dragon made of orange-gold flames coiling behind him and over his shoulder (the same fire dragon as in his ultimate in the reference), its open jaws above the hero's head. Strongest and most epic of his icons.
No text, no letters, no small extra symbols, crisp clean edges, the icon centered and about 900 px wide.
```

✅ #U7 primit (`art/U7_ult_icon.png`). **v0.120.0:** `assets/ui/sk_ult.webp` 256×256 (iconița întreagă cu rama, verdele scos) pe rândul SKILLS al paginii eroului + `assets/ui/ult_icon.webp` 256×256 (doar interiorul, fără ramă – pentru locurile rotunde / panoul SKILLS vechi). **Toate cele 4 iconițe de skill sunt noi** (ULT, Berserk, Shield, atacul).

## #H4 – SLOTURILE GOALE ALE ECHIPAMENTULUI – trimis 1 dec – referință `art/ref/H4_gear_slots_ref.jpg`
1536x1024, 4×2 celule de 384×512 pe verde, fără ramă (rama e pe fundalul paginii). În joc: `assets/ui/slot_weapon|helm|armor|gloves|boots|ring|amulet|cape.webp` (acum siluete gri vechi), în cele 8 sloturi goale ale paginii eroului.
```
#H4 – EMPTY GEAR SLOT ICONS – Eternal Ascent. Glossy painted dark-fantasy mobile RPG UI style, matching the hero page in the reference (deep purple-black stone and dark metal with gold trim, small red gems).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 cells, each cell 384x512, one icon centered in each cell, about 300 px wide, every icon fully inside its cell.
Each icon is a simple engraved silhouette of an empty equipment slot: dark bronze-gold metal relief with a soft warm golden glow on the edges, slightly faded (it marks an EMPTY slot), seen from the front, clean readable shape.
Order: 1 greatsword (weapon) · 2 knight helmet · 3 chest plate armor · 4 pair of armored gauntlets · 5 pair of armored boots · 6 ring with a small gem · 7 amulet on a chain · 8 cape.
NO frame, NO square plate, NO background inside the icons, no text, no numbers, no plus signs, crisp clean edges.
```

✅ #H4 primit (`art/hero_page/H4_gear_slots.png` → `art/hero_page/slots/*.png`). Pozele sunt colorate (nu siluete), așa că au înlocuit **`assets/ui/it_weapon|helm|armor|gloves|boots|ring|amulet|cape.webp`** (200×200) = iconițele itemelor peste tot (sloturi, BAG, fereastra itemului). **v0.121.0:** pe pagina eroului slotul gol arată iconița estompată (`.hp1 .slot3:not(.has) .s3art` opacitate .62, grayscale .3), slotul ocupat o arată plină. Vechile `slot_*.webp` nu mai sunt folosite.

## #11 – HERO HIT + KO (8 cadre, fond verde) – trimis 1 dec – referință `art/ref/11_hero_ko_ref.jpg`
1536x1024, 4×2 cadre de 384×512, privește spre DREAPTA, picioarele pe linia y≈466 ca la idle. În joc: cadrele 1-2 = `hurt` (`heroFlinch()`, acum doar flash CSS), 3-8 = KO când HP ajunge la 0 (`heroEl.classList.add('dead')`, acum doar CSS) → rândul 7 în `hero_f1.webp` (`tools/build_hero_sheet.py`, `rows` + `ko`), tăiat cu `tools/cut_free.py` ca celelalte.
```
#11 – HERO HIT + KO – Eternal Ascent. 2D mobile RPG character sprite sheet, glossy painted dark-fantasy style, exactly the same hero as in the reference: young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, the hero facing RIGHT, same size as the reference in every frame, every frame fully inside its own cell, feet on the same ground line.
Animation: 1 hit – flinches back, eyes shut, small red impact spark on the chest · 2 back in his fighting stance · 3 big hit – staggers backward, sword lowering · 4 knees buckle, leaning on the sword · 5 falls backward to the LEFT · 6 hits the ground, small dust puff · 7 lying on his back, sword dropped beside him · 8 lying still, knocked out (KO), cape spread on the ground.
No text, no ground, no shadow, no other objects, crisp clean edges.
```

✅ #11 primit (`art/11_hero_ko.png`; liniile grilei de pe referință au ieșit în poză → înlocuite cu verde, apoi `tools/cut_free.py … 2 auto 1 grid` → `art/hero/f1_ko/0-7.png`, scale 1,133). `tools/build_hero_sheet.py f1` → `hero_f1.webp` are acum **7 rânduri** (rândul 7 = `ko`). **v0.122.0:** `HERO_SKINS[0].hurt` = [48, 49] (`heroFlinch()`, 0,08 s/cadru, apoi idle), `HERO_SKINS[0].ko` = [50..55] (`heroKO()` la HP 0, `hold` = rămâne pe ultimul cadru, apoi se estompează ca înainte; `startBattle` îl ridică înapoi în idle).
**Formele 2-4 ale eroului nu mai trebuie refăcute:** se schimbau doar prin Awakening, care e scos (eroul rămâne mereu pe `AWK[0]` = forma 1). **Eroul (forma 1) e GATA:** idle, run, 3 atacuri, ultimate + efect + BURN, Berserk (activare + aură), domul Shield, lovit + KO, toate iconițele de skill.

## PAGINA EROULUI PE TOT ECRANUL – 2 poze lipite (1 dec 2026, Marius: „paginile pe tot ecranul de main character”)
Problema: `hero_pg.webp` e 2:3 (1024×1536, maximul ChatGPT), telefonul ~9:19,5 → sus/jos ~120 px goi. Soluția: pagina nouă din 2 poze:
- **#H5a partea de SUS** – 1024×1536 portret: titlu, POWER, 3 contoare, vitrina MARE (mai înaltă) cu 4+4 sloturi, STATS mai mare; jos o bară aurie dreaptă (îmbinarea).
- **#H5b partea de JOS** – 1536×1024 landscape (în joc micșorată la 1024×683): sus aceeași bară aurie, 4 sloturi rotunde SKILLS mari, PETS / DRONES / BAG, LEVEL UP + MAX.
- Lipite = 1024×2219 = exact telefonul 360×780. Referințe: `tools/make_ref_hero_page_tall.py` → `art/ref/H5a_hero_page_top_ref.jpg`, `art/ref/H5b_hero_page_bottom_ref.jpg`.

### #H5a – HERO PAGE TOP – 1024x1536 (trimis 1 dec)
```
#H5a HERO PAGE TOP PART – Eternal Ascent. Mobile game UI screen background, 1024x1536 portrait. This is the TOP HALF of a tall phone screen (a second picture will be glued under it), follow the attached layout sketch exactly (same plates, same positions, same sizes). Style: dark fantasy RPG UI, polished 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing gold runes, matching a chibi knight hero in black-gold armor with a red cape – same style as the current Eternal Ascent hero page. Very top strip: only dark stone with small gold ornaments (phone status bar goes there). Then: wide ornate title plate with a gold dragon crest on the left, small round red X close button on the right; below it a smaller POWER plate with crossed swords; under it 3 small counter plates side by side. Center: a BIG, TALL showcase window with a dark throne hall background and a glowing gold-red round pedestal at the bottom (no character, the hero is added by code), 4 square gear slot frames on the left and 4 on the right, evenly spaced along the full height of the showcase. Below: a big wide STATS plate (room for 2 columns x 3 rows of text). The very bottom edge: a thin straight horizontal gold divider bar across the full width (it joins the second picture). IMPORTANT: ALL plates, buttons and slots EMPTY – no text, no numbers, no letters, no icons, no character (the game adds them). Clean edges, high detail, no watermark.
```
✅ Poza #H5a primită (`art/hero_page/H5a_hero_page_top.png`, 1024×1536, se termină cu bara aurie la y≈1512).

### #H5b – HERO PAGE BOTTOM – 1536x1024 LANDSCAPE (trimis 1 dec) – referință `art/ref/H5b_hero_page_bottom_ref.jpg` + poza #H5a ca stil
```
#H5b HERO PAGE BOTTOM PART – Eternal Ascent. Mobile game UI screen background, 1536x1024 landscape. This is the BOTTOM HALF of a tall phone screen: it will be scaled down and glued UNDER the first attached picture (#H5a), so use exactly the same style, colors, stone texture, gold frames and red gems as #H5a, and follow the second attached layout sketch exactly (same plates, same positions, same sizes). Style: dark fantasy RPG UI, polished 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing gold runes, matching a chibi knight hero in black-gold armor with a red cape. The very top edge: the same thin straight horizontal gold divider bar across the full width as at the bottom of #H5a. Then: a row of 4 BIG round skill slot frames joined by a thin gold line; under it 3 wide button plates side by side (all the same size); under them a big wide LEVEL UP panel on the left with a large shiny gold button inside on its right part, and a smaller dark-gold MAX button plate on the right of the panel. The very bottom strip: only dark stone with small gold ornaments (phone navigation bar goes there). Elements must be big and bold because the picture is shown smaller on the phone. IMPORTANT: ALL plates, buttons and slots EMPTY – no text, no numbers, no letters, no icons, no character (the game adds them). Clean edges, high detail, no watermark.
```
✅ Poza #H5b primită (`art/hero_page/H5b_hero_page_bottom.png`) → ✅✅ **v0.126.0: pagina eroului pe tot ecranul în joc** (`assets/ui/hero_pg2.webp`, lipite: H5a rândurile 0-1520 + H5b micșorată de la rândul 17).

## #U8 – iconița BASIC ATTACK (PREGĂTIT 1 dec) – referință `art/ref/U8_attack_icon_ref.jpg`
1024x1024, fond verde, aceeași ramă ca #U2/#U5/#U7; în joc `assets/ui/sk_sword.webp` (al 4-lea skill de pe pagina eroului, ultima iconiță de skill veche).
```
#U8 – BASIC ATTACK skill icon – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, exactly the same square gold frame with rounded corners and small red gem on top as the shield icon in the reference, same hero: young heroic knight, chibi-heroic proportions, silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, big dark greatsword with a glowing red cracked crystal core.
Size 1024x1024, flat pure green #00FF00 background around the icon.
Inside the frame: dark steel-grey and deep red background with small sparks, the hero from the chest up, focused, swinging his greatsword in a fast horizontal slash toward the viewer, a bright red-orange curved slash trail across the icon (like his basic attack in the reference), small metal sparks at the blade tip.
No text, no letters, no small extra symbols, crisp clean edges, the icon centered and about 900 px wide.
```

## #R1 – iconițele RESURSELOR + butoanele de jos (PREGĂTIT 1 dec, în paralel cu #U8 – alt chat ChatGPT) – referință `art/ref/R1_res_icons_ref.jpg` (`tools/make_ref_res_icons.py`)
1024x1024, 2×2 iconițe de 512×512 pe verde, fără ramă, stilul iconițelor #H2. În joc: 1 PET ESSENCE (`ic_pet`, acum provizoriu `hi_pets`), 2 DRONE GEARS (`ic_gear`, acum `hi_drones`), 3 CHARACTER și 4 DUNGEONS (butoanele rotunde din stânga-jos în luptă, acum avatarul + bucată din `map_spire`).
```
#R1 RESOURCE & MENU ICONS – Eternal Ascent. Game icon sheet, 1024x1024, 2 columns x 2 rows, each icon centered in its own 512x512 cell (about 380 px big), same order as the attached sketch. Pure flat green #00FF00 background, do NOT draw the cell lines, no frames, no plates, no text, no numbers, no shadows on the background. Style: dark fantasy RPG, polished 2D game art, chibi-friendly, bold clean outlines, gold trim, glossy highlights, exactly the same style as the attached icons (moon wolf pup, drone, gold coins, crest). Icons: 1 PET ESSENCE – a glowing blue-silver crystal shard shaped like a wolf paw print, with a small crescent moon and soft blue sparkles. 2 DRONE GEARS – two interlocking silver-and-gold cog gears with glowing blue gems in the middle and small blue energy sparks. 3 CHARACTER – the attached young knight hero's head and shoulders (silver-white spiky hair, glowing red eyes, scar on the left cheek, red scarf, dark purple-black armor with gold trim), confident look, facing slightly right. 4 DUNGEONS – a dark fantasy tower floating on a rock with a glowing purple magic portal swirl above it and small golden gate at its base.
```

## #R2 – HUD-ul de luptă (PREGĂTIT 1 dec, chat ChatGPT 3) – referință `art/ref/R2_hud_ref.jpg` (`tools/make_ref_hud.py`)
1536x1024 pe verde: 1 bara de sus (avatarul = cerc VERDE, golul pentru gold), 2 placa de stage, 3 barele eroului HP + SHIELD, 4 bara HP a monstrului, 5 bara boss-ului + SHIELD. Interiorul barelor VERDE → devine transparent, umplerea o pune codul dedesubt. Înlocuiește aspectul provizoriu din cod (v0.129).
```
#R2 BATTLE HUD – Eternal Ascent. Mobile game UI parts sheet, 1536x1024, pure flat green #00FF00 background, follow the attached sketch exactly (same 5 parts, same shapes, same positions and sizes). Style: dark fantasy RPG UI, polished glossy 2D game art, dark purple-black metal with gold trim, small red gems, matching a chibi knight hero in black-gold armor with a red cape. Parts: 1 TOP BAR – a wide ornate horizontal plate, a round gold-framed avatar ring on the left (inside of the ring pure green #00FF00), an empty dark area in the middle, a small empty dark counter plate on the right. 2 STAGE PLATE – small rounded dark plate with gold rim. 3 HERO BARS – an ornate gold-framed health bar frame and a thinner silver-blue shield bar frame under it. 4 MONSTER HP BAR – a simple thin dark-metal bar frame with small gold ends. 5 BOSS HP BAR – a long ornate bar frame with gold spikes and a red gem at each end, and a thinner silver-blue shield bar frame under it.
IMPORTANT: the INSIDE of every bar frame and of the avatar ring is pure flat green #00FF00 (empty), no fill, no text, no numbers, no icons. Clean sharp edges, high detail, no watermark.
```

## #R3 – ECRANUL DE ÎNCĂRCARE pe tot ecranul (PREGĂTIT 1 dec, chat ChatGPT 4) – referință `art/ref/R3_loading_ref.jpg` (`tools/make_ref_loading.py`)
1024x1536, pagina = ecran de telefon ~708x1536 în mijloc, margini negre (ca #P24). Logo „ETERNAL ASCENT” (singurul text), eroul mare, bara de încărcare goală, 3 butoane goale (Account / Settings / Credits, textul din cod). Înlocuiește `.ld` provizoriu (map1).
```
#R3 LOADING SCREEN – Eternal Ascent. Mobile game full-screen loading screen, follow the attached layout sketch exactly. Image size 1024x1536, but the screen itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside it are plain pure black #000000 (they will be cut).
Style: dark fantasy RPG key art, polished glossy 2D game art. At the top: the game logo "ETERNAL ASCENT" in big ornate gold-and-red fantasy letters with a small dragon emblem. In the middle: exactly the same chibi-heroic young knight as in the reference (silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, red cape, big dark greatsword with a glowing red cracked crystal core), big, heroic pose, standing on a rocky cliff, behind him a dark castle, a huge red moon, embers and red-purple sky. At the bottom: an EMPTY dark loading bar with an ornate gold frame, and under it 3 small EMPTY dark buttons with gold rims side by side.
IMPORTANT: the logo is the ONLY text; the loading bar and the buttons are empty (no text, no numbers, no icons). No watermark.
```

✅ #U8 primit (`art/U8_attack_icon.png` → `assets/ui/sk_sword.webp` 256). ✅ #R1 primit (`art/res/R1_res_icons.png` → `assets/ui/ic_pet.webp`, `ic_gear.webp`, `btn_char2.webp`, `btn_dung2.webp` 192). **v0.130.0:** în joc (butoanele rotunde CHARACTER / DUNGEONS = iconița pe cerc închis cu ramă aurie).
✅ #R2 primit (`art/res/R2_hud.png` → tăiat în `assets/ui/hud_top|hud_stage|hud_hero|hud_mob|hud_boss.webp`, verdele din interior = transparent). ✅ #R3 primit (`art/res/R3_loading.png` → tăiat x 141–882 → `assets/ui/loading2.webp` 741×1536). **v0.131.0:** bara de sus (avatarul rotund `av_round.webp` sub inel, gold în placa din dreapta, `--barh` = barw×.1835), placa de stage (`.stpill`), barele HP/SHD ale eroului, monștrilor și boss-ului (rama = `::after` deasupra, umplerea din cod dedesubt, golurile închise ca fundal), ecranul de încărcare pe tot ecranul (bara și cele 3 butoane la pozițiile din poză). Blocul CSS „v0.131” de la sfârșitul stilurilor.

## #R4 – PAGINA BAG pe tot ecranul (PREGĂTIT 1 dec) – referință `art/ref/R4_bag_ref.jpg` (`tools/make_ref_pages_r.py`)
1024x1536, pagina = ecran de telefon ~708x1536 în mijloc, margini negre. Înlocuiește BAG provizoriu (v0.129): titlu, X, contor, AUTO EQUIP, 9 filtre (iconițele `it_*` puse din cod), fereastra mare cu itemele, DROP RATES, CLOSE.
```
#R4 BAG PAGE – Eternal Ascent. Mobile game UI full-screen background, follow the attached layout sketch exactly (same plates, same positions). Image size 1024x1536, but the page itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside it are plain pure black #000000 (they will be cut). The page fills its whole tall area from top to bottom.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frames with gold trim and small red gems, matching a chibi knight hero in black-gold armor with a red cape. Top: wide ornate title plate with a leather backpack emblem, small round X close button on its right. Under it: a small counter plate on the left and a wide gold button on the right. Then a row of 9 small square button frames. Then a very big dark window for the item grid (dark, almost plain inside so items are easy to see), with a small button plate in its bottom-right corner. At the very bottom: a wide button plate in the middle.
IMPORTANT: ALL plates, buttons and slots EMPTY – no text, no numbers, no letters, no icons, no items (the game adds them). Clean edges, high detail, no watermark.
```

## #R5 – FEREASTRA ITEMULUI (PREGĂTIT 1 dec) – referință `art/ref/R5_item_ref.jpg`
1024x1536, fereastră pe VERDE (în jur transparent). Înlocuiește `.is` provizoriu: titlu, slotul mare al itemului, zona nume/raritate/stat principal, BONUS STATS, INFO, buton auriu (EQUIP / UNEQUIP) + buton închis (CLOSE).
```
#R5 ITEM WINDOW – Eternal Ascent. Mobile game UI popup window, 1024x1536, follow the attached layout sketch exactly (same plates, same positions). Pure flat green #00FF00 background AROUND the window (outside it), the window itself fully opaque.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frame with gold trim and small red gems, matching a chibi knight hero in black-gold armor with a red cape. Inside the window: a small ornate title plate at the top; under it on the left a big square ornate item slot frame, on the right an empty dark area; then a big empty dark box; then a smaller empty dark box; at the bottom two big buttons side by side – the left one gold, the right one dark with a gold rim.
IMPORTANT: ALL plates, slots, boxes and buttons EMPTY – no text, no numbers, no letters, no icons, no items (the game adds them). Clean edges, high detail, no watermark.
```

## #R6 – PAGINA DUNGEONS pe tot ecranul (TRIMIS 1 dec, chatul ramelor #G1) – referință `art/ref/R6_dungeons_ref.jpg`
1024x1536, ecran de telefon în mijloc, margini negre. Înlocuiește DUNGEONS provizoriu: titlu, X, 3 file (Eternal Spire / Boss Rush / Resource Dungeon), vitrina mare cu interiorul VERDE (codul pune acolo harta dungeon-ului ales: `map_spire` / `map_rush` / `map_resdg`), placa de info, placa mică (intrări / cel mai bun etaj), butonul ENTER.
```
#R6 DUNGEONS PAGE – Eternal Ascent. Mobile game UI full-screen background, follow the attached layout sketch exactly (same plates, same positions). Image size 1024x1536, but the page itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside it are plain pure black #000000 (they will be cut). The page fills its whole tall area from top to bottom.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing purple runes, matching a chibi knight hero in black-gold armor with a red cape. Top: wide ornate title plate with a dark tower emblem, small round X close button on its right. Under it: 3 ornate tab card frames side by side. Then a BIG ornate showcase window frame whose inside is PURE FLAT GREEN #00FF00 (the dungeon picture is added by code). Under it: a wide empty info plate, then a thinner empty plate, and at the bottom a big gold button.
IMPORTANT: ALL plates, tabs and buttons EMPTY – no text, no numbers, no letters, no icons (the game adds them); the inside of the showcase window is pure green. Clean edges, high detail, no watermark.
```
⚠ 1 dec: Marius a trimis #R6 în 2 chaturi. Chatul BAG a pus prima variantă în v0.133.0 (`art/res/R6_dungeons.png` → `dg_bg3.webp`). A doua variantă (cu torțe, panglici roșii) e păstrată în `art/res/R6_dungeons_v2.png`, nefolosită – de schimbat doar dacă o vrea Marius (pozițiile din cod trebuie mutate).


✅ #R4 / #R5 / #R6 primite (`art/res/R4_bag.png`, `R5_item.png`, `R6_dungeons.png`). **v0.133.0:**
- **BAG** (`assets/ui/bag_bg.webp` 746×1536, x 139–885): `renderBag()` rescris (`.bg4`, `.b4-*`): titlu, X, contor, AUTO EQUIP, 9 filtre (ALL + iconițele `it_*`), grila cu itemele, DROP RATES, CLOSE. Pe tot ecranul.
- **Fereastra itemului** (`assets/ui/is_bg2.webp` 924×1449, verdele din jur = transparent): clasa `.is2`, titlul ITEM, un singur buton EQUIP/UNEQUIP + CLOSE (SWAP/SALVAGE scoase). `isBox` scos din `STRETCH`.
- **DUNGEONS** (`assets/ui/dg_bg3.webp` 721×1536, vitrina transparentă): `renderDungeons()` rescris (`.dg3`, `.d3-*`): 3 file, vitrina = harta dungeon-ului (`map_spire/map_rush/map_resdg` în `::before`, pagina în `::after` deasupra), numele, descrierea, placa mică (best / intrări), ENTER (ENTER FLOOR n la Spire).

# MONȘTRII CAPITOLULUI 2 – The Cursed Swamp (1 dec, Marius: „treci la monștrii capitolul 2”)
Ca la capitolul 1 (rețeta de mai sus). Vechii (`crawler`, `troll`, `bogking`) sunt șterși; acum capitolul 2 are goblin/orc/boss (v0.129). Pielea NU verde aprins (fondul e #00FF00) → la tăiere `MON=1`.
Numerotare: crawler #26 concept → #27 walk → #28 attack → #29 hit+death · troll #30 concept → #31 walk → #32 attack → #33 TOXIC SLAM → #34 hit+death · Bog King #35 concept → #36 walk → #37 attack → #38 BOG ERUPTION → #39 hit+death. Cele 3 concepte se fac în paralel (3 chaturi ChatGPT).

## #26 – SWAMP CRAWLER CONCEPT (PREGĂTIT 1 dec) – referință `art/ref/26_crawler_concept_ref.jpg`
```
#26 – SWAMP CRAWLER CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 goblin in the reference. A swamp crawler monster for chapter 2 (The Cursed Swamp): a low, four-legged swamp lizard-toad beast, big head with sharp teeth and glowing red eyes, bony spikes along the back, warty murky teal-brown skin with mud and dripping swamp slime, clawed feet (idea from the old pixel crawler in the reference, but redrawn cute-scary in the new style). Its skin must NOT be bright green.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 crawling forward, 3 lunging bite with open jaws; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #30 – SWAMP TROLL CONCEPT (mini-boss, PREGĂTIT 1 dec) – referință `art/ref/30_troll_concept_ref.jpg`
```
#30 – SWAMP TROLL CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 orc in the reference. A big swamp troll mini-boss for chapter 2 (The Cursed Swamp): hulking, hunched, long arms, grey-blue and mud-brown warty skin with moss and dripping toxic slime, matted hair with swamp weeds, tusks, glowing yellow eyes, crude bone and wood armor with skulls, a huge spiked wooden club (idea from the old pixel troll in the reference, redrawn in the new style). Its skin must NOT be bright green.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle holding the club, 2 walking, 3 raising the club for a heavy slam; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #35 – THE ANCIENT BOG KING CONCEPT (boss, PREGĂTIT 1 dec) – referință `art/ref/35_bogking_concept_ref.jpg`
```
#35 – THE ANCIENT BOG KING CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 boss in the reference. The chapter 2 boss (The Cursed Swamp): a huge ancient swamp giant made of dark rotten wood, mud and roots, big antlers of twisted branches, long beard of hanging moss, glowing toxic yellow-green core in its chest (small glow only), skulls and bones tangled in the roots, massive clawed wooden hands, a crown of bones and mushrooms (idea from the old pixel Bog King in the reference, redrawn majestic and scary in the new style). Its body must NOT be bright green.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking heavily, 3 raising both arms to make the swamp erupt; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```
✅ Conceptele primite: `art/26_crawler_concept.png` (pielea maro-turcoaz, ok), `art/30_troll_concept.png` (gri-albastru), `art/35_bogking_concept.png` (lemn maro + mușchi galben-verzui → la tăiere `MON=1`). Toți privesc spre STÂNGA.

## #27 – SWAMP CRAWLER WALK (PREGĂTIT 1 dec) – referință `art/ref/27_crawler_walk_ref.jpg` (poza din mijloc)
```
#27 – SWAMP CRAWLER WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp crawler as in the reference (low four-legged swamp lizard-toad, glowing red eyes, sharp teeth, orange bony spikes on the back, warty murky teal-brown skin with mud and dripping yellow slime, clawed feet). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size in all frames, feet on the same ground line near the bottom of each cell.
Animation: a smooth crawling walk cycle in place, facing LEFT, low to the ground, legs moving in alternating pairs, body and tail swaying a little, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #31 – SWAMP TROLL WALK (PREGĂTIT 1 dec) – referință `art/ref/31_troll_walk_ref.jpg` (poza din mijloc)
```
#31 – SWAMP TROLL WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp troll as in the reference (hulking hunched troll, grey-blue warty skin, long matted hair with swamp weeds and yellow slime, tusks, glowing yellow eyes, wooden and bone armor with skulls, red loincloth, huge spiked wooden club held in both hands). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the club too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation: a heavy slow walk cycle in place, facing LEFT, big heavy steps, body swaying, club held low in front, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #36 – BOG KING WALK (PREGĂTIT 1 dec) – referință `art/ref/36_bogking_walk_ref.jpg` (poza din mijloc)
```
#36 – THE ANCIENT BOG KING WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Bog King as in the reference (huge swamp giant of dark rotten wood and roots, antlers of twisted branches, long moss beard, red mushrooms, skulls tangled in roots, small glowing yellow-green core in the chest, massive clawed wooden hands). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (antlers and claws too), same size in all frames, feet on the same ground line near the bottom of each cell.
Animation: a slow, very heavy giant walk cycle in place, facing LEFT, big stomping steps, arms swinging, moss swaying, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```
✅ Walk primite: `art/27_crawler_walk.png`, `art/31_troll_walk.png`, `art/36_bogking_walk.png` (ChatGPT a desenat liniile albe ale grilei → margine de 8 px a fiecărei celule făcută verde, apoi `AX=420 MON=1 tools/cut_free.py … 2 1.0 0 grid`) → `art/mon/crawler_walk/`, `troll_walk/`, `bogking_walk/` (0-7, 768×640). Scale-ul final se pune în `ENEMY.<nume>.h` când intră în joc (după attack).

## #28 – SWAMP CRAWLER ATTACK (PREGĂTIT 1 dec) – referință `art/ref/28_crawler_attack_ref.jpg`
```
#28 – SWAMP CRAWLER ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp crawler as in the reference and in its walk sheet (low four-legged swamp lizard-toad, glowing red eyes, orange bony spikes, warty murky teal-brown skin, dripping yellow slime). Use the RIGHT pose of the reference for the bite.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, feet on the same ground line.
Animation facing LEFT: 1 crouch back · 2 tense, mouth opening · 3 jump forward · 4 lunging bite, jaws wide open, far to the left · 5 IMPACT: jaws snap shut far forward, slime splash · 6 pulling back · 7 landing · 8 back to the standing pose (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

## #32 – SWAMP TROLL ATTACK (PREGĂTIT 1 dec) – referință `art/ref/32_troll_attack_ref.jpg`
```
#32 – SWAMP TROLL ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp troll as in the reference and in its walk sheet (hulking grey-blue troll, tusks, glowing yellow eyes, matted hair with weeds and yellow slime, wood and bone armor with skulls, red loincloth, huge spiked wooden club). Use the RIGHT pose of the reference for the raised club.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the club too), same size as the walk, feet on the same ground line.
Animation facing LEFT: 1 stance with the club low · 2 lifting the club · 3 club high over the head · 4 swinging down, leaning forward · 5 IMPACT: the club smashes the ground far to the LEFT, mud and slime splash · 6 club on the ground · 7 lifting it back · 8 back to the stance (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

## #37 – BOG KING ATTACK (PREGĂTIT 1 dec) – referință `art/ref/37_bogking_attack_ref.jpg`
```
#37 – THE ANCIENT BOG KING ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Bog King as in the reference and in its walk sheet (huge swamp giant of dark rotten wood and roots, branch antlers, moss beard, red mushrooms, skulls, small glowing yellow-green chest core, massive clawed wooden hands). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (antlers and claws too), same size as the walk, feet on the same ground line.
Animation facing LEFT: 1 standing · 2 pulling the left claw back · 3 leaning forward, claw raised · 4 big claw swipe starting · 5 IMPACT: the claw swipes far to the LEFT with a brown-green slash trail and flying moss · 6 follow-through · 7 pulling back · 8 back to standing (same as walk frame 1). No text, no ground, no shadow, no other objects.
```
✅ Attack primite: `art/28_crawler_attack.png`, `art/32_troll_attack.png`, `art/37_bogking_attack.png` (liniile grilei scoase; scale ca walk: crawler ×1,05, troll ×1,18, Bog King ×1,05) → `art/mon/<nume>_attack/`. **v0.139.0: monștrii capitolului 2 NOI în joc** – `assets/mon_crawler.webp`, `mon_troll.webp`, `mon_bogking.webp` (8×2: walk / attack hit 4, celule 480×400), `ENEMY.crawler` h .66, `troll` h .95, `bogking` h 1.09, grid + box ca goblinul, `noflip`; TOXIC SLAM / BOG ERUPTION folosesc deocamdată cadrele atacului (`skill`). Fără `hurt`/`die` încă (dispar ca înainte). Capitolul 2 nu mai e înlocuit cu goblin/orc/boss.

## #29 – SWAMP CRAWLER HIT + DEATH (PREGĂTIT 1 dec) – referință `art/ref/29_crawler_ref.jpg`
```
#29 – SWAMP CRAWLER HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp crawler as in the reference and in its walk sheet (low four-legged swamp lizard-toad, glowing red eyes, orange bony spikes, warty murky teal-brown skin, dripping yellow slime).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, on the same ground line.
Animation facing LEFT: 1 hit – flinches back, eyes shut, small slime splash · 2 back in its standing pose · 3 big hit – knocked back, head thrown up · 4 rolling onto its side · 5 falling on its back to the RIGHT, legs up · 6 lying on its back, small mud splash · 7 legs twitching, eyes fading · 8 lying still, dead, eyes dark. No text, no ground, no shadow, no other objects.
```

## #33 – SWAMP TROLL – TOXIC SLAM (PREGĂTIT 1 dec) – referință `art/ref/33_troll_ref.jpg`
În joc: skillul la ~6 s (lovitură grea + otrăvire 4 s), lovitura la cadrul 6.
```
#33 – SWAMP TROLL TOXIC SLAM – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp troll as in the reference and in its walk sheet (hulking grey-blue troll, tusks, glowing yellow eyes, matted hair with weeds and yellow slime, wood and bone armor with skulls, red loincloth, huge spiked wooden club). Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the club and the burst too), same size as the walk, on the same ground line.
Animation facing LEFT: 1 stance · 2 the club starts glowing with toxic yellow-purple slime · 3 both arms raise the club high, roaring · 4 the club drips glowing poison · 5 slamming down · 6 IMPACT: the club smashes the ground to the LEFT, a big toxic yellow-purple poison burst and bubbles · 7 poison cloud fading, club on the ground · 8 back to the stance. The poison must be yellow and purple, NOT bright green. No text, no ground, no shadow, no other objects.
```

## #38 – BOG KING – BOG ERUPTION (PREGĂTIT 1 dec) – referință `art/ref/38_bogking_ref.jpg`
În joc: skillul la ~7 s (lovitură mare, sparge scutul eroului, se vindecă 10 %), lovitura la cadrul 6.
```
#38 – THE ANCIENT BOG KING – BOG ERUPTION – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Bog King as in the reference and in its walk sheet (huge swamp giant of dark rotten wood and roots, branch antlers, moss beard, red mushrooms, skulls, glowing yellow-green chest core, massive clawed wooden hands). Use the RIGHT pose of the reference (both arms raised).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (antlers, claws and the eruption too), same size as the walk, on the same ground line.
Animation facing LEFT: 1 standing · 2 the chest core glows brighter · 3 both arms rising, roaring · 4 arms high over the head, mud starts bubbling at its feet · 5 slamming both hands down · 6 IMPACT: the swamp erupts in front of him to the LEFT – a big wave of brown mud, roots and yellow slime bursting up · 7 the eruption falling down, the core glowing (he heals) · 8 back to standing. Mud brown and yellow, NOT bright green. No text, no ground, no shadow, no other objects.
```
✅ #29 / #33 / #38 primite (`art/29_crawler_death.png` ×1,03 → `art/mon/crawler_die/`, `art/33_troll_slam.png` ×1,1 → `troll_skill/`, `art/38_bogking_eruption.png` ×1,05 → `bogking_skill/`). **v0.140.0:** planșele au 3 rânduri: crawler walk/attack/**hurt [16,17] + die [18-23]** – ✅ CRAWLER GATA; troll și Bog King walk/attack/**skill [16-23] (impact cadrul 6)** = TOXIC SLAM și BOG ERUPTION noi.

## #34 – SWAMP TROLL HIT + DEATH (PREGĂTIT 1 dec) – referință `art/ref/34_troll_death_ref.jpg`
```
#34 – SWAMP TROLL HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same swamp troll as in the reference and in its walk sheet (hulking grey-blue troll, tusks, glowing yellow eyes, matted hair with weeds and yellow slime, wood and bone armor with skulls, red loincloth, huge spiked wooden club). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the club too), same size as the walk, on the same ground line.
Animation facing LEFT: 1 hit – flinches back, eyes shut, small slime splash · 2 back in its stance · 3 big hit – staggers backward, club slipping · 4 drops the club, falling to its knees · 5 falling backward to the RIGHT · 6 hits the ground on its back, mud splash · 7 lying on its back, the club beside it · 8 lying still, dead, eyes dark. No text, no ground, no shadow, no other objects.
```

## #39 – BOG KING HIT + DEATH (PREGĂTIT 1 dec) – referință `art/ref/39_bogking_death_ref.jpg`
```
#39 – THE ANCIENT BOG KING HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Bog King as in the reference and in its walk sheet (huge swamp giant of dark rotten wood and roots, branch antlers, moss beard, red mushrooms, skulls, glowing yellow-green chest core, massive clawed wooden hands). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (antlers and claws too), same size as the walk, on the same ground line.
Animation facing LEFT: 1 hit – recoils, wood chips flying · 2 back to standing · 3 big hit – the chest core cracks and flickers · 4 staggering, roaring, pieces of bark falling · 5 collapsing to its knees · 6 falling backward to the RIGHT, branches snapping · 7 lying on the ground, the core fading · 8 a still pile of dark wood, moss and roots, the core dark. No text, no ground, no shadow, no other objects.
```
✅ #34 / #39 primite (`art/34_troll_death.png` ×1,07, `art/39_bogking_death.png` ×1,02 – liniile grilei scoase) → `art/mon/troll_die/`, `bogking_die/`. **v0.141.0:** planșele troll / Bog King au 4 rânduri (walk / attack / skill / hurt [24,25] + die [26-31]). ✅✅ **CAPITOLUL 2 COMPLET** (crawler, Swamp Troll, The Ancient Bog King).

# MONȘTRII CAPITOLULUI 3 – The Crystal Depths (1 dec)
Vechii: `golem` (normal), `dwarf` (mini „CRYSTAL WARDEN”, skill CRYSTAL WARD), `cking` (boss „THE AMETHYST KING”, skill AMETHYST CALL – cheamă golemi). Numerotare: golem #40 concept → #41 walk → #42 attack → #43 hit+death · warden #44 → #45 → #46 → #47 CRYSTAL WARD → #48 · Amethyst King #49 → #50 → #51 → #52 AMETHYST CALL → #53. Stilul = monștrii noi din capitolul 2.

## #40 – CRYSTAL GOLEM CONCEPT (PREGĂTIT 1 dec) – referință `art/ref/40_golem_concept_ref.jpg`
```
#40 – CRYSTAL GOLEM CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 2 monsters in the reference. A crystal golem for chapter 3 (The Crystal Depths, a glowing crystal cave): a stocky, round living rock creature of dark grey stone, big heavy fists, glowing blue-purple crystal clusters growing from its shoulders and back, small glowing blue eyes, cracks with soft blue light (idea from the old pixel golem in the reference, redrawn cute-scary in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking, 3 punching forward with a big stone fist; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #44 – CRYSTAL WARDEN CONCEPT (mini-boss, PREGĂTIT 1 dec) – referință `art/ref/44_dwarf_concept_ref.jpg`
```
#44 – CRYSTAL WARDEN CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 2 mini-boss in the reference. The chapter 3 mini-boss: a big, stocky dwarf guardian of the crystal mines, heavy dark steel armor covered in glowing blue and purple crystals, a thick braided grey beard with small crystal beads, a horned helmet with a glowing crystal, glowing blue eyes, holding a huge crystal-headed war hammer and a small round shield (idea from the old pixel warden in the reference, redrawn in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle with hammer and shield, 2 walking, 3 raising the shield while a glowing blue crystal barrier forms around him; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #49 – THE AMETHYST KING CONCEPT (boss, PREGĂTIT 1 dec) – referință `art/ref/49_cking_concept_ref.jpg`
```
#49 – THE AMETHYST KING CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 2 boss in the reference. The chapter 3 boss (The Crystal Depths): a huge majestic crystal giant king, a body of dark stone and shining amethyst purple crystals, a tall crown of sharp purple crystals with gold, a long royal cape of gold and dark purple, massive crystal fists with gold rings, glowing violet eyes and a glowing purple crystal heart (idea from the old pixel Amethyst King in the reference, redrawn majestic and scary in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking heavily, 3 raising one fist high, calling crystals from the ground with purple light; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## REWORK SKILLURI EROU (1 dec 2026, Marius) – v0.142.0
Marius: „fără double/triple attack; Berserk rămâne dar atacă mai repede + crit + lifesteal; Shield o dată când scade sub 10 % HP; ULTIMATE nou: cheamă un DRAGON care suflă foc pe monștri și îi lasă cu BURN; skillul care era ultimate (DRAGONFIRE WRATH) rămâne, vine la câteva secunde, fără bară, doar damage (fără burn)”.
- Atacul: doar atacul simplu (rândurile 4-5 din `hero_f1.webp` – double/triple – nu se mai folosesc în luptă).
- BERSERK (30 % HP, o dată): activarea #U3, apoi 8 s: +50 % viteză de atac, +25 % crit, 12 % lifesteal (fără cele 5 lovituri, heal și scut).
- INDOMITABLE SHIELD: o dată pe luptă sub 10 % HP, scut 35 % Max HP (+0,1 %/level, +1 %/clasă), domul #U6.
- DRAGONFIRE WRATH = SKILL: bară invizibilă `C.skc` (lovituri date/primite ×2,5 + 6/s) → ~la 7-8 s, ATK×4 pe toți, fără BURN/RAGE.
- ULTIMATE DRAGON'S INFERNO: bara vizibilă `ultBar` (o singură încărcare), ATK×8 pe toți în 3 valuri + BURN 4 s. **PROVIZORIU** focul #9 pe fiecare monstru, până vin pozele dragonului (#U9 → #U10 zbor + suflare → #U11 iconița).
- Pe pagina eroului: DOUBLE/TRIPLE → CRIT DMG și SPEED (iconițe provizorii `hs_crit`/`hs_atk`).
- ✅ Marius: acum skill micuț (dragon mic, animație simplă); **mai târziu Awakening nou** → skilluri mai mari / dragon mare.

## #U9 – SMALL FIRE DRAGON CONCEPT (PREGĂTIT 1 dec, v2) – referință `art/ref/U9_dragon_concept_ref.jpg`
Marius (1 dec): „deocamdată skill micuț, nu așa wow; când băgăm Awakening schimbăm cu skill mai mare”. → acum un dragon MIC (cam cât eroul), animație simplă (8 cadre: vine, suflă foc scurt, pleacă). Dragonul mare / skillurile wow vin cu **Awakening-ul nou** (mai târziu).
1536x1024 landscape, fond verde.
```
#U9 – SMALL FIRE DRAGON concept sheet – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, chibi proportions, exactly the same style, colors and outline quality as the hero in the reference: young heroic knight, silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, big dark greatsword with a glowing red cracked crystal core.
The hero's small summoned fire dragon: a young dragon about the same size as the hero, dark crimson scales with a few glowing orange cracks, small gold horns, one small red gem on the forehead like the hero's armor, small bat wings with orange membranes, a little flame on the tail tip, brave cute-fierce face. Simple and clean design, not too detailed, not a giant boss.
Size 1536x1024 landscape, flat pure green #00FF00 background, no shadows on the ground.
Show 3 poses side by side, all FACING RIGHT: 1) flying, wings spread, side view; 2) breathing a short stream of fire toward the bottom-right, mouth open; 3) front 3/4 view.
No text, no letters, no hero in the picture, crisp clean edges, nothing touching the borders.
```

✅ #U9 primit (`art/U9_dragon_concept.png`) – dragon mic, roșu-auriu, 3 poze (zbor, suflă foc, 3/4).

## #U10 – SMALL FIRE DRAGON FLY + BREATH (PREGĂTIT 1 dec) – referință `art/ref/U10_dragon_anim_ref.jpg`
1536x1024, grilă 4×2 (8 cadre, 384×512 fiecare), fond verde. Plan în joc: dragonul apare în spatele eroului (z-index sub `.knight`, regula luptei clare), zboară puțin înainte, suflă foc spre monștri (cadrele 5-7 = damage + efectul de foc #9 pe fiecare monstru + BURN), apoi pleacă (codul îl mișcă).
```
#U10 – SMALL FIRE DRAGON fly + fire breath animation – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, chibi proportions, exactly the same small fire dragon as in the reference concept: dark crimson scales with glowing orange cracks, small gold horns, gold armor plates with red gems, red gem crown on the forehead, orange bat wings, flame on the tail tip, cute-fierce face.
Size 1536x1024, sprite sheet of 8 frames in a 4x2 grid (4 columns, 2 rows), each frame 384x512, flat pure green #00FF00 background, no grid lines, no numbers.
The dragon is ALWAYS FLYING in the air (never standing), FACING RIGHT, side view, exactly the same size and the same position in every frame (same head height, same body center), only the wings, head and mouth move:
1) wings up, 2) wings down, 3) wings up, 4) head pulled back, chest glowing, inhaling, 5) head forward, mouth wide open, a short burst of fire coming out of the mouth to the right, 6) fire stream stronger, 7) fire stream fading, 8) mouth closing, wings down.
The fire stays short (inside the frame, not touching the border). No text, no letters, no hero, crisp clean edges, nothing touching the frame borders.
```

✅ #U10 primit (`art/U10_dragon_anim.png` → `art/dragon/u10/`). **v0.143.0: dragonul în joc** – `assets/fx_dragon.webp` (4×2, cadre 384×310), `DRAGON_FX` + `dragonFly()`: vine din stânga, stă deasupra-în spatele eroului (z-index 61), cadrele 3-7 suflă foc → focul #9 pe fiecare monstru + damage + BURN, apoi pleacă sus-dreapta. Vine doar când monstrul e în fața eroului. Verificat cadru cu cadru pe telefon simulat.
Marius: „să facem mai multe cadre, să fie animat fain” → #U10b zborul lin (8 cadre), apoi #U10c suflarea (8 cadre) = 16 cadre.

## #U10b – SMALL FIRE DRAGON SMOOTH FLY LOOP (PREGĂTIT 1 dec) – referință `art/ref/U10b_dragon_fly_ref.jpg` + `art/U10_dragon_anim.png`
1536x1024, grilă 4×2, fond verde.
```
#U10b – SMALL FIRE DRAGON smooth fly loop – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, chibi proportions, exactly the same small fire dragon as in the reference sheet: dark crimson scales with glowing orange cracks, small gold horns, gold armor plates with red gems, red gem crown on the forehead, orange bat wings, flame on the tail tip, cute-fierce face.
Size 1536x1024, sprite sheet of 8 frames in a 4x2 grid (4 columns, 2 rows), each frame 384x512, flat pure green #00FF00 background, no grid lines, no numbers.
The dragon is FLYING, FACING RIGHT, side view, exactly the same size and the same body position in every frame as in the reference (body, head and tail stay in place, only the wings move, the body rises a tiny bit when the wings go down).
One full smooth wing flap that loops: 1) wings fully up (frame 1 of the reference), 2) wings a bit lower, 3) wings lower, 4) wings straight out to the sides, 5) wings fully down (frame 2 of the reference), 6) wings rising, 7) wings rising more, 8) wings almost fully up. Small even steps between frames so it loops smoothly from frame 8 back to frame 1. Mouth closed, the tail flame flickers a little.
No text, no letters, no hero, crisp clean edges, nothing touching the frame borders.
```

## #U10c – SMALL FIRE DRAGON SMOOTH FIRE BREATH (PREGĂTIT 1 dec, în paralel cu #U10b) – referință `art/ref/U10c_dragon_breath_ref.jpg` + `art/U10_dragon_anim.png`
1536x1024, grilă 4×2, fond verde. Aripile stau la mijloc (nu bat), doar capul, gura și focul se mișcă.
```
#U10c – SMALL FIRE DRAGON smooth fire breath – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, chibi proportions, exactly the same small fire dragon as in the reference sheet: dark crimson scales with glowing orange cracks, small gold horns, gold armor plates with red gems, red gem crown on the forehead, orange bat wings, flame on the tail tip, cute-fierce face.
Size 1536x1024, sprite sheet of 8 frames in a 4x2 grid (4 columns, 2 rows), each frame 384x512, flat pure green #00FF00 background, no grid lines, no numbers.
The dragon is FLYING in the air, FACING RIGHT, side view, exactly the same size and the same body position in every frame as in the reference, wings spread up and holding still, only the head, mouth, chest glow and fire change:
1) head pulled back, chest glowing orange, inhaling, 2) chest glowing brighter, 3) head moves forward, mouth opening, small sparks, 4) mouth wide open, fire starts coming out to the right, 5) strongest fire stream to the right, 6) fire stream still strong, 7) fire fading into sparks and smoke, 8) mouth closed, calm.
Small even steps between frames. The fire stays inside the frame (about 150 px long at the strongest), not touching the border.
No text, no letters, no hero, crisp clean edges, nothing touching the frame borders.
```

✅ #U10b primit (`art/U10b_dragon_fly.png` → `art/dragon/u10b/`). **v0.144.0:** `fx_dragon.webp` are acum 4×4 cadre (384×310): 0-7 zborul lin (#U10b, .055 s/cadru, în buclă), 8-15 suflarea (din #U10 până vine #U10c).

✅ #U10c primit (`art/U10c_dragon_breath.png` → `art/dragon/u10c/`). **v0.145.0:** cadrele 8-15 din `fx_dragon.webp` = suflarea lină, damage-ul pornește la al 4-lea cadru (`fire:3`). **Dragonul are 16 cadre.**

## #U10d – DRAGON FIRE STREAM (PREGĂTIT 1 dec, Marius: „flacără mai lungă?”) – referință `art/ref/U10d_fire_stream_ref.jpg`
Efect separat pe NEGRU (se pune cu „screen”), 1536x1024, grilă 2×4 (cadre 768×256). Codul îl întinde din gura dragonului până la monștri, în timpul cadrelor de foc.
```
#U10d – DRAGON FIRE STREAM effect – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, the same orange-gold fire as the small fire dragon's breath in the reference (bright yellow-white core, orange and red flames outside, small sparks).
Size 1536x1024, sprite sheet of 8 frames in a 2x4 grid (2 columns, 4 rows), each frame 768x256, flat pure black #000000 background, no grid lines, no numbers.
A long horizontal stream of dragon fire breath going from LEFT to RIGHT, always starting at the same point on the left edge (middle height), only fire, no dragon:
1) small burst at the left, 2) stream grows to one third, 3) stream reaches the middle, 4) full long stream reaching the right side, getting wider at the end, 5) full stream flickering, 6) full stream flickering differently, 7) stream thinning and breaking into sparks, 8) last sparks and a little smoke.
The fire stays inside each frame, not touching the top, bottom or right border. No text, no letters, crisp clean edges.
```

✅ #U10d primit (`art/U10d_fire_stream.png`). **v0.146.0:** `assets/fx_dstream.webp` (negrul scos cu `tools/fx_black.py`, 2×4 cadre), `DSTREAM` + `dragonStream()`: jetul pornește din gura dragonului (cadrul de foc) și se întinde/rotește până la monstrul din față, 8 cadre × .07 s, z-index 61 (în spatele eroului). Dragonul stă acum mai în stânga (`x1=hx-w*.95`) ca jetul să fie mai lung și mai puțin abrupt. **DRAGONUL GATA** (concept, zbor, suflare, jet).

## #U11 – iconița ULTIMATE DRAGON'S INFERNO (PREGĂTIT 1 dec) – referință `art/ref/U11_dragon_icon_ref.jpg`
1024x1024, fond verde, aceeași ramă ca #U2/#U5/#U7. În joc: butonul ULT + rândul ULTIMATE din SKILLS (`sk_ult` rămâne la DRAGONFIRE WRATH, skillul).
```
#U11 – DRAGON'S INFERNO ultimate skill icon – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, exactly the same square gold frame with rounded corners and small red gem on top as the icon in the reference.
Size 1024x1024, flat pure green #00FF00 background around the icon.
Inside the frame: dark crimson and black background with glowing embers, the small fire dragon from the reference (dark crimson scales with glowing orange cracks, small gold horns, gold armor plates with red gems, red gem crown on the forehead, orange bat wings, flame on the tail tip), flying toward the viewer at a 3/4 angle, wings spread, mouth wide open breathing a bright orange-gold stream of fire toward the bottom-right corner.
No hero, no text, no letters, no small extra symbols, crisp clean edges, the icon centered and about 900 px wide.
```

✅ #U11 primit (`art/U11_dragon_icon.png`). **v0.147.0:** `assets/ui/sk_dinf.webp` 256×256 (cu rama, verdele scos) pe pagina eroului (primul slot SKILLS = ULTIMATE) și în fereastra SKILLS; `assets/ui/ult_icon.webp` = interiorul (butonul ULT rotund). Sloturile SKILLS: Dragon's Inferno, Dragonfire Wrath, Berserk, Shield (Basic Attack rămâne doar în fereastra SKILLS). **ULTIMATE-UL NOU GATA.**

✅ **v0.157.0** (Marius: „tot nu scoate nimic”): dragonul în spatele eroului la înălțimea capului, jet lung și gros peste erou până după ultimul monstru, ~1,5 s – fără poze noi.

## #H6 – iconițele CRIT DMG + SPEED (PREGĂTIT 1 dec) – referință `art/ref/H6_stat_icons_ref.jpg`
DOUBLE / TRIPLE scoase (v0.142) → pe placa STATS acum CRIT DMG și SPEED (provizoriu cu `hs_crit` / `hs_atk`). 1536x1024, 2 iconițe (stânga / dreapta), verde. În joc → `assets/ui/hero/hs_cdmg.webp`, `hs_spd.webp` 128×128 (`HS_IC.x2/x3`).
```
#H6 HERO STAT ICONS: CRIT DMG + SPEED – Eternal Ascent. Game icon sheet, 1536x1024, 2 icons side by side: icon 1 centered in the LEFT half, icon 2 centered in the RIGHT half, follow the attached reference sketch. Pure flat green #00FF00 background, no frames, no plates, no text, no numbers, no shadows on the background. Style: dark fantasy RPG, polished 2D game art, chibi-friendly, bold clean outlines, gold trim, glossy highlights, exactly the same style as the attached stat icons (red heart crystal, sword, shield, crit target). Icons: 1 CRIT DMG – red-gold target burst like the crit icon, but with a big cracked impact star exploding out of it and sharp broken shards flying, more violent and powerful. 2 SPEED – a golden winged boot with a red gem, with bright orange wind speed lines streaking behind it. Each icon about 600 px wide, readable when very small (24 px).
```

✅ #H6 primit (`art/hero_page/H6_stat_icons.png`). **v0.149.0:** `assets/ui/hero/hs_cdmg.webp` + `hs_spd.webp` 128×128 pe placa STATS (CRIT DMG, SPEED); `hs_dbl` / `hs_tpl` șterse.

## #A1 – ICONIȚA APLICAȚIEI (PREGĂTIT 1 dec) – referință `art/ref/A1_app_icon_ref.jpg`
1024x1024, pătrat plin (Android o taie rotund / pătrat rotunjit) → `tools/android_icons.py` (+ originalul în `art/app_icon.png`). Fără text.
```
#A1 – ETERNAL ASCENT app icon. Glossy painted dark-fantasy mobile RPG style, chibi-heroic proportions, exactly the same hero and dragon as in the reference: young heroic knight, silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, big dark greatsword with a glowing red cracked crystal core; his small fire dragon (dark crimson scales with glowing orange cracks, small gold horns, red gem crown, orange bat wings, flame on the tail tip).
Size 1024x1024, the picture fills the WHOLE square edge to edge (no frame, no border, no rounded corners, no green background).
Close-up: the hero's face and shoulders big in the center, fierce confident look, greatsword raised diagonally behind him glowing red, the small fire dragon on his shoulder roaring with a little burst of fire, dark crimson and purple background with glowing embers and a bright orange rim light.
Keep the hero's face and the dragon inside the central 70% of the image (the corners get cut on phones). No text, no letters, no logo, crisp clean edges, very readable when small.
```

## #K1 – BANNERELE KILL (PREGĂTIT 1 dec) – referință `art/ref/K1_kill_banners_ref.jpg`
1536x1024, 4 rânduri de 1536×256, verde. În joc → `assets/ui/kill_double|triple|quad|penta.webp` (`killBanner()`, oprit din v0.142 până vin astea).
```
#K1 – KILL STREAK BANNERS – Eternal Ascent. Glossy painted dark-fantasy mobile RPG style, same gold, crimson and red-gem look as the hero's armor and skill icons.
Size 1536x1024, 4 banners stacked: each banner centered in its own row of 1536x256 (4 rows), follow the attached reference. Pure flat green #00FF00 background, no grid lines, no numbers.
Each banner: bold shiny 3D metallic gold letters with dark red outline and orange glow, on a short ornate dark crimson-and-gold ribbon plate with small red gems at both ends, about 1000 px wide and 170 px tall. Each one more epic than the previous:
row 1 "DOUBLE KILL" – gold letters, small sparks; row 2 "TRIPLE KILL" – gold letters with orange fire edges; row 3 "QUADRA KILL" – gold-red letters with flames and two small crossed swords behind; row 4 "PENTA KILL" – brightest, gold-red letters wrapped in fire, small fire dragon wings spreading from both ends of the plate.
Spell the text exactly. Crisp clean edges, nothing touching the row borders.
```

✅ #A1 primit (`art/app_icon.png`). **v0.152.0:** iconița aplicației Android (`tools/android_icons.py art/app_icon.png art/splash_src.png` – splash = ecranul de încărcare nou `loading2`) + `icons/icon-192/512.png` (web). APK nou pe pagina Releases.
✅ #K1 primit (`art/K1_kill_banners.png`). **v0.152.0:** `assets/ui/kill_double|triple|quad|penta.webp` (600 px lățime, tăiate pe bucăți conectate – săbiile QUADRA intrau în rândul TRIPLE), `killBanner()` pornit iar.
✅ Conceptele capitolului 3 primite: `art/40_golem_concept.png` (piatră gri + cristale albastru-violet), `art/44_dwarf_concept.png` (pitic cu ciocan de cristal + scut), `art/49_cking_concept.png` (rege de piatră, cristale ametist, coroană și mantie aurii-violet). Toți privesc spre STÂNGA, fără verde.

## #41 – CRYSTAL GOLEM WALK (PREGĂTIT 1 dec) – referință `art/ref/41_golem_walk_ref.jpg`
```
#41 – CRYSTAL GOLEM WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal golem as in the reference (stocky dark grey stone body, glowing blue-purple crystal clusters on the head, shoulders and back, glowing blue eyes and jagged glowing blue mouth, blue glowing cracks on the chest, big stone fists with crystal claws). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a heavy stomping walk cycle in place, facing LEFT, big stone steps, arms swinging, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #45 – CRYSTAL WARDEN WALK (PREGĂTIT 1 dec) – referință `art/ref/45_dwarf_walk_ref.jpg`
```
#45 – CRYSTAL WARDEN WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Crystal Warden as in the reference (stocky dwarf, horned dark steel helmet with a purple crystal, glowing blue eyes, long braided grey beard with crystal beads, dark steel and bronze armor covered in purple crystals, blue crystal war hammer in the front hand, round bronze shield with a purple crystal star in the other). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the hammer too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a determined marching walk cycle in place, facing LEFT, short heavy dwarf steps, hammer held forward, shield on the other arm, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #50 – THE AMETHYST KING WALK (PREGĂTIT 1 dec) – referință `art/ref/50_cking_walk_ref.jpg`
```
#50 – THE AMETHYST KING WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Amethyst King as in the reference (huge dark stone giant king, purple beard, glowing violet eyes, crown of gold and purple crystals, purple crystal clusters on the shoulders and back, glowing amethyst heart in the chest, gold armor plates and bracers, long purple-and-gold royal cape, massive stone fists). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crown and cape too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a slow majestic heavy walk cycle in place, facing LEFT, big stomping steps, cape swaying, fists swinging, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```
✅ Walk cap. 3 primite (`art/41_golem_walk.png`, `45_dwarf_walk.png`, `50_cking_walk.png`) → `art/mon/golem_walk/`, `dwarf_walk/`, `cking_walk/` (scale 1,0). Intră în joc după attack.

## #42 – CRYSTAL GOLEM ATTACK (PREGĂTIT 1 dec) – referință `art/ref/42_golem_attack_ref.jpg`
```
#42 – CRYSTAL GOLEM ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal golem as in the reference and in its walk sheet (stocky dark grey stone body, glowing blue-purple crystal clusters, glowing blue eyes and jagged glowing mouth, blue glowing cracks, big stone fists). Use the RIGHT pose of the reference for the punch.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, feet on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 pulling the right fist back · 3 leaning forward · 4 punch starting · 5 IMPACT: huge stone fist punch far to the LEFT, blue crystal shards and sparks flying · 6 fist still forward · 7 pulling back · 8 back to standing (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

## #46 – CRYSTAL WARDEN ATTACK (PREGĂTIT 1 dec) – referință `art/ref/46_dwarf_attack_ref.jpg`
```
#46 – CRYSTAL WARDEN ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Crystal Warden as in the reference and in its walk sheet (stocky dwarf, horned steel helmet with a purple crystal, glowing blue eyes, braided grey beard, dark steel and bronze armor with purple crystals, blue crystal war hammer, round bronze shield with a purple crystal star). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the hammer too), same size as the walk, feet on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 stance · 2 raising the hammer · 3 hammer high over the head · 4 swinging down · 5 IMPACT: the crystal hammer smashes down far to the LEFT, blue crystal shards bursting · 6 hammer on the ground · 7 lifting it back · 8 back to the stance (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

## #51 – THE AMETHYST KING ATTACK (PREGĂTIT 1 dec) – referință `art/ref/51_cking_attack_ref.jpg`
```
#51 – THE AMETHYST KING ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Amethyst King as in the reference and in its walk sheet (huge dark stone giant king, purple beard, glowing violet eyes, crown of gold and purple crystals, purple crystal clusters, glowing amethyst heart, gold armor and bracers, purple-and-gold royal cape, massive stone fists).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crown and cape too), same size as the walk, feet on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the front fist glows purple · 3 pulling the fist back · 4 lunging forward · 5 IMPACT: a huge glowing amethyst punch far to the LEFT, purple crystal shards exploding · 6 follow-through · 7 pulling back · 8 back to standing (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

(1 dec, Marius: „next” fără poze → pregătite în avans prompturile care nu depind de attack.)

## #43 – CRYSTAL GOLEM HIT + DEATH (PREGĂTIT 1 dec) – referință `art/ref/43_golem_ref.jpg`
```
#43 – CRYSTAL GOLEM HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same crystal golem as in the reference and in its walk sheet (stocky dark grey stone body, glowing blue-purple crystal clusters, glowing blue eyes and jagged glowing mouth, blue glowing cracks, big stone fists).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – flinches back, small stone chips flying · 2 back to standing · 3 big hit – the chest cracks glow brighter, staggering · 4 falling to its knees, crystals cracking · 5 breaking apart, falling backward to the RIGHT · 6 crashing down, stones and crystal shards scattering · 7 a pile of broken stones, the blue glow fading · 8 a still pile of dark rocks and dull crystals, no glow. No text, no ground, no shadow, no other objects.
```

## #47 – CRYSTAL WARDEN – CRYSTAL WARD (PREGĂTIT 1 dec) – referință `art/ref/47_dwarf_ref.jpg`
În joc: la ~7 s lovește cristalele din pământ (lovitură grea) și 5 s are o armură de cristal care întoarce damage-ul; impactul la cadrul 6.
```
#47 – CRYSTAL WARDEN – CRYSTAL WARD – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Crystal Warden as in the reference and in its walk sheet (stocky dwarf, horned steel helmet with a purple crystal, glowing blue eyes, braided grey beard, dark steel and bronze armor with purple crystals, blue crystal war hammer, round bronze shield with a purple crystal star). Use the RIGHT pose of the reference (the crystal barrier).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (hammer and barrier too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 stance · 2 raising the hammer, the crystals on his armor glow · 3 hammer high · 4 slamming the hammer into the ground · 5 blue crystal spikes burst from the ground in front of him to the LEFT · 6 IMPACT: big crystal spikes at full height, crystal shards flying · 7 he raises the shield and a glowing blue crystal barrier forms around him · 8 standing in the stance, surrounded by a soft glowing blue crystal barrier. Crystals blue and purple, NOT green. No text, no ground, no shadow, no other objects.
```

## #52 – THE AMETHYST KING – AMETHYST CALL (PREGĂTIT 1 dec) – referință `art/ref/52_cking_ref.jpg`
În joc: la ~8 s cristalele erup și se ridică 2 golemi de cristal în fața lui; impactul la cadrul 6.
```
#52 – THE AMETHYST KING – AMETHYST CALL – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Amethyst King as in the reference and in its walk sheet (huge dark stone giant king, purple beard, glowing violet eyes, crown of gold and purple crystals, purple crystal clusters, glowing amethyst heart, gold armor and bracers, purple-and-gold royal cape, massive stone fists). Use the RIGHT pose of the reference (fist raised, crystals rising).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crown, cape and crystals too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the amethyst heart glows brighter · 3 raising one fist high, purple energy around it · 4 fist high, roaring, purple light swirling · 5 slamming the fist down · 6 IMPACT: big purple amethyst crystals erupt from the ground all around him, purple light burst · 7 the crystals glowing and fading, purple sparks · 8 back to standing. Purple and gold, NOT green. No text, no ground, no shadow, no other objects.
```

## #48 – CRYSTAL WARDEN HIT + DEATH (PREGĂTIT 1 dec, în avans) – referință `art/ref/48_dwarf_death_ref.jpg`
```
#48 – CRYSTAL WARDEN HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Crystal Warden as in the reference and in its walk sheet (stocky dwarf, horned steel helmet with a purple crystal, glowing blue eyes, braided grey beard, dark steel and bronze armor with purple crystals, blue crystal war hammer, round bronze shield with a purple crystal star). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (hammer and shield too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – flinches behind the shield, small crystal sparks · 2 back in the stance · 3 big hit – the shield is knocked aside, staggering back · 4 dropping the hammer, falling to his knees · 5 falling backward to the RIGHT · 6 hits the ground on his back, crystal shards scattering · 7 lying on his back, hammer and shield beside him, eyes fading · 8 lying still, dead, the crystals on his armor dark. No text, no ground, no shadow, no other objects.
```

## #53 – THE AMETHYST KING HIT + DEATH (PREGĂTIT 1 dec, în avans) – referință `art/ref/53_cking_death_ref.jpg`
```
#53 – THE AMETHYST KING HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same Amethyst King as in the reference and in its walk sheet (huge dark stone giant king, purple beard, glowing violet eyes, crown of gold and purple crystals, purple crystal clusters, glowing amethyst heart, gold armor and bracers, purple-and-gold royal cape, massive stone fists). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (crown and cape too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, purple crystal chips flying · 2 back to standing · 3 big hit – the amethyst heart cracks and flickers · 4 staggering, roaring, crystals breaking off his shoulders · 5 collapsing to his knees, the crown tilting · 6 falling backward to the RIGHT, crystals shattering · 7 lying on the ground under his cape, the heart fading · 8 a still heap of dark stone, cape and dull broken crystals, the crown fallen beside him, no glow. No text, no ground, no shadow, no other objects.
```
✅ Primite: #46 dwarf attack (×1,27), #51 cking attack (×1,06), #47 CRYSTAL WARD (×1,2), #52 AMETHYST CALL (×0,95), #48 dwarf death (×1,13), #53 cking death (×0,95), #43 golem death (×1,15) → `art/mon/<nume>_<anim>/`. **v0.154.0:** ✅✅ **CRYSTAL WARDEN și THE AMETHYST KING NOI, complete** (`assets/mon_dwarf.webp`, `mon_cking.webp`, 4 rânduri walk/attack/skill [16-23, impact 6]/hurt [24,25]+die [26-31]; `dwarf` h .9, `cking` h 1.1). Golemul: walk + death tăiate, **lipsește doar #42 attack** – până atunci capitolul 3 are goblin în loc de golem (și golemii chemați de AMETHYST CALL).
✅ #42 primit (`art/42_golem_attack.png` ×1,24). **v0.155.0:** Crystal Golem NOU complet (`assets/mon_golem.webp` walk/attack/hurt+die, h .72). ✅✅ **CAPITOLUL 3 COMPLET** (Crystal Golem, Crystal Warden, The Amethyst King).

# MONȘTRII CAPITOLULUI 4 – The Burning Wastes (1 dec)
Vechii: `scorp` (normal), `magma` (mini „MAGMA COLOSSUS”, skill MELTDOWN – topește armura eroului), `phoenix` (boss „IGNIS, THE UNDYING PHOENIX”, skill SOLAR FLARE + pasiv REBIRTH – renaște o dată din cenușă). Numerotare: scorpion #54 concept → #55 walk → #56 attack → #57 hit+death · Magma Colossus #58 → #59 → #60 → #61 MELTDOWN → #62 · Ignis #63 → #64 walk (zbor) → #65 attack → #66 SOLAR FLARE → #67 hit+death+rebirth.

## #54 – LAVA SCORPION CONCEPT (PREGĂTIT 1 dec) – referință `art/ref/54_scorp_concept_ref.jpg`
```
#54 – LAVA SCORPION CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 3 monsters in the reference. A lava scorpion for chapter 4 (The Burning Wastes, a volcanic land): a big armored scorpion with a black volcanic rock shell, glowing orange lava cracks between the plates, two big pincers, a curled tail with a glowing molten stinger, small glowing yellow eyes, little embers around it (idea from the old pixel scorpion in the reference, redrawn cute-scary in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking, 3 striking forward with the stinger; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #58 – MAGMA COLOSSUS CONCEPT (mini-boss, PREGĂTIT 1 dec) – referință `art/ref/58_magma_concept_ref.jpg`
```
#58 – MAGMA COLOSSUS CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 3 mini-boss in the reference. The chapter 4 mini-boss: a big hulking giant of black volcanic rock with glowing orange-yellow magma flowing through deep cracks, a molten glowing core in the chest, huge rock fists dripping lava, small horns of obsidian, glowing yellow eyes, smoke and embers rising from its shoulders (idea from the old pixel Magma Colossus in the reference, redrawn in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking heavily, 3 raising both fists to slam the ground; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #63 – IGNIS, THE UNDYING PHOENIX CONCEPT (boss, PREGĂTIT 1 dec) – referință `art/ref/63_phoenix_concept_ref.jpg`
```
#63 – IGNIS, THE UNDYING PHOENIX CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 3 boss in the reference. The chapter 4 boss (The Burning Wastes): a huge majestic phoenix made of living fire, big wide wings of red, orange and gold flames, long flaming tail feathers, a proud head with a golden crest and glowing white-gold eyes, golden talons, a bright burning core in its chest (idea from the old pixel phoenix in the reference, redrawn majestic and scary in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 hovering idle with wings open, 2 flying forward, 3 wings spread wide releasing a burst of solar fire; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image (wings too), all at the same height. No text, no ground, no shadow, no other objects.
```
✅ Conceptele capitolului 4 primite: `art/54_scorp_concept.png`, `art/58_magma_concept.png`, `art/63_phoenix_concept.png` (phoenixul: poza 1 și 3 sunt din față → în prompturi cerem mereu profil spre STÂNGA ca poza din mijloc).

## #55 – LAVA SCORPION WALK (PREGĂTIT 1 dec) – referință `art/ref/55_scorp_walk_ref.jpg`
```
#55 – LAVA SCORPION WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same lava scorpion as in the reference (black volcanic rock shell, glowing orange lava cracks, orange crystal spikes on the back, two big pincers, curled segmented tail with a glowing molten stinger, glowing yellow eyes). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the tail too), same size in all frames, legs on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a fast scuttling walk cycle in place, facing LEFT, the legs moving in alternating waves, pincers bobbing, tail swaying a little, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #59 – MAGMA COLOSSUS WALK (PREGĂTIT 1 dec) – referință `art/ref/59_magma_walk_ref.jpg`
```
#59 – MAGMA COLOSSUS WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Magma Colossus as in the reference (hulking giant of dark volcanic rock, glowing orange magma cracks, bright molten core in the chest, obsidian horns, glowing eyes and mouth, bronze bands on the huge rock fists, orange crystals, smoke and fire on the shoulders). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (smoke too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a slow, very heavy stomping walk cycle in place, facing LEFT, big rock steps, fists swinging, smoke rising, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #64 – IGNIS PHOENIX FLY (PREGĂTIT 1 dec) – referință `art/ref/64_phoenix_walk_ref.jpg`
În joc: phoenixul zboară (nu merge) – acesta e „walk”-ul lui.
```
#64 – IGNIS, THE UNDYING PHOENIX FLY – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same fire phoenix as in the reference (body of living fire, wings of red, orange and gold flame feathers, golden spiked halo above its head, golden armor on the chest and wings, golden talons, long flaming tail). Use the MIDDLE pose of the reference: side view, facing LEFT.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, halo and tail too), same size in all frames, the bird at the same height in every frame.
Animation: a smooth flying loop in place, facing LEFT, side view in every frame, the wings flapping down and up, tail flames waving, frame 8 leads back to frame 1. Fire red, orange and gold, NOT green. Do NOT draw lines between the cells. No text, no ground, no shadow, no other objects.
```
✅ Walk cap. 4 primite (`art/55_scorp_walk.png`, `59_magma_walk.png`, `64_phoenix_walk.png`) → `art/mon/scorp_walk/`, `magma_walk/`, `phoenix_walk/`.

## #56 – LAVA SCORPION ATTACK (PREGĂTIT 1 dec) – referință `art/ref/56_scorp_attack_ref.jpg`
```
#56 – LAVA SCORPION ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same lava scorpion as in the reference and in its walk sheet (black volcanic rock shell, glowing orange lava cracks, orange crystal spikes, two big pincers, curled tail with a glowing molten stinger, glowing yellow eyes). Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the tail too), same size as the walk, legs on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 pincers raised, tail pulling back · 3 the stinger glowing brighter · 4 tail swinging forward · 5 IMPACT: the molten stinger strikes far to the LEFT over its head, orange fire sparks and a lava splash · 6 stinger still forward · 7 tail pulling back · 8 back to standing (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

## #60 – MAGMA COLOSSUS ATTACK (PREGĂTIT 1 dec) – referință `art/ref/60_magma_attack_ref.jpg`
```
#60 – MAGMA COLOSSUS ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Magma Colossus as in the reference and in its walk sheet (hulking giant of dark volcanic rock, glowing orange magma cracks, bright molten core, obsidian horns, glowing eyes and mouth, bronze bands on the huge rock fists, smoke and fire on the shoulders). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (smoke too), same size as the walk, feet on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the front fist starts glowing with magma · 3 pulling the fist back · 4 leaning forward · 5 IMPACT: a huge burning rock punch far to the LEFT, lava splash and fire sparks · 6 fist still forward · 7 pulling back · 8 back to standing (same as walk frame 1). No text, no ground, no shadow, no other objects.
```

## #65 – IGNIS PHOENIX ATTACK (PREGĂTIT 1 dec) – referință `art/ref/65_phoenix_attack_ref.jpg`
```
#65 – IGNIS, THE UNDYING PHOENIX ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same fire phoenix as in the reference and in its fly sheet (body of living fire, wings of red, orange and gold flame feathers, golden spiked halo, golden armor, golden talons, long flaming tail). Side view, facing LEFT in every frame, like the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, halo and tail too), same size as the fly sheet, the bird at the same height.
Animation: 1 flying · 2 wings pulling up high, head back · 3 beak opening, fire gathering in the throat · 4 wings beating down · 5 IMPACT: it spits a big fireball / blast of flame far to the LEFT · 6 the flame fading · 7 wings rising again · 8 back to flying (same as fly frame 1). Fire red, orange and gold, NOT green. Do NOT draw lines between the cells. No text, no ground, no shadow, no other objects.
```
✅ Attack cap. 4 primite (#56 ×1,13, #60 ×1,07, #65 ×1,08). Loviturile ieșeau în celula vecină → **`tools/regrid.py`** (mută bucățile în celule mai late după poziția picioarelor; la colos granițele puse de mână: rândul 2 = 0/440/832/1179) apoi `cut_free … grid`. **v0.158.0: scorpionul, Magma Colossus și Ignis NOI în joc** (walk + attack; MELTDOWN / SOLAR FLARE folosesc deocamdată atacul; phoenixul zboară: `foot:-.14`).

## #57 – LAVA SCORPION HIT + DEATH – referință `art/ref/57_scorp_ref.jpg`
```
#57 – LAVA SCORPION HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same lava scorpion as in the reference and in its walk sheet (black volcanic rock shell, glowing orange lava cracks, orange crystal spikes, two big pincers, curled tail with a glowing molten stinger, glowing yellow eyes).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the tail too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – flinches back, small sparks · 2 back to standing · 3 big hit – knocked back, pincers up · 4 flipping onto its side · 5 falling on its back, legs up · 6 lying on its back, small lava splash · 7 legs curling, the lava glow fading · 8 lying still, dead, dark rock with no glow. No text, no ground, no shadow, no other objects.
```

## #61 – MAGMA COLOSSUS – MELTDOWN – referință `art/ref/61_magma_ref.jpg`
În joc: la ~7 s lovește pământul, lovitură grea + topește armura eroului 6 s; impactul la cadrul 6.
```
#61 – MAGMA COLOSSUS – MELTDOWN – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Magma Colossus as in the reference and in its walk sheet (hulking giant of dark volcanic rock, glowing orange magma cracks, bright molten core, obsidian horns, glowing eyes and mouth, bronze bands on the huge rock fists, smoke and fire on the shoulders). Use the RIGHT pose of the reference (both fists raised).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (smoke and lava too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the core glows brighter, lava dripping from the fists · 3 raising both fists high · 4 fists high over the head, roaring, fire bursting from the shoulders · 5 slamming both fists down · 6 IMPACT: the ground explodes in front of him to the LEFT – a big wave of molten lava and fire · 7 lava splashes falling, smoke · 8 back to standing. Orange, red and yellow lava, NOT green. No text, no ground, no shadow, no other objects.
```

## #62 – MAGMA COLOSSUS HIT + DEATH – referință `art/ref/62_magma_death_ref.jpg`
```
#62 – MAGMA COLOSSUS HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same Magma Colossus as in the reference and in its walk sheet (hulking giant of dark volcanic rock, glowing orange magma cracks, bright molten core, obsidian horns, bronze bands on the huge rock fists, smoke and fire on the shoulders).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, rock chips and sparks · 2 back to standing · 3 big hit – the core cracks and flickers · 4 staggering, lava spilling out of the cracks · 5 falling to its knees · 6 collapsing backward to the RIGHT, breaking apart · 7 a pile of rocks with lava cooling · 8 a still pile of dark cold rocks, no glow, a little smoke. No text, no ground, no shadow, no other objects.
```

## #66 – IGNIS – SOLAR FLARE – referință `art/ref/66_phoenix_ref.jpg`
În joc: la ~7 s lovitură grea + eroul atacă 40 % mai încet 5 s; impactul la cadrul 6.
```
#66 – IGNIS, THE UNDYING PHOENIX – SOLAR FLARE – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same fire phoenix as in the reference and in its fly sheet (body of living fire, wings of red, orange and gold flame feathers, golden spiked halo, golden armor, golden talons, long flaming tail). Side view, facing LEFT in every frame.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, halo, tail and flare too), same size as the fly sheet, the bird at the same height.
Animation: 1 flying · 2 wings rising, the chest core glowing white-gold · 3 wings spread wide, a small sun forming in front of its chest · 4 the sun growing, golden rays · 5 the sun at full size, blinding · 6 IMPACT: a huge solar flare blast of white-gold fire shoots far to the LEFT · 7 the flare fading, sparks · 8 back to flying. Gold, white and orange, NOT green. No text, no ground, no shadow, no other objects.
```

## #67 – IGNIS – DEATH + REBIRTH – referință `art/ref/67_phoenix_death_ref.jpg`
În joc: prima dată când moare renaște din cenușă cu 50 % HP (cadrele 1-8), a doua oară moare de tot (cadrele 1-5).
```
#67 – IGNIS, THE UNDYING PHOENIX – DEATH + REBIRTH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same fire phoenix as in the reference and in its fly sheet (body of living fire, wings of red, orange and gold flame feathers, golden spiked halo, golden armor, golden talons, long flaming tail). Side view, facing LEFT.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell.
Animation: 1 hit – recoils in the air, feathers of fire flying · 2 big hit – wings folding, falling · 3 falling down, the flames dimming · 4 crashing into a heap of embers · 5 a small pile of grey ashes with a few red embers (lowest point of the frame) · 6 a small flame bursts up from the ashes · 7 a pillar of fire rising, the phoenix shape reforming inside it · 8 the phoenix reborn, wings spread wide, flying again. Fire red, orange and gold, grey ashes, NOT green. Do NOT draw lines between the cells. No text, no ground, no shadow, no other objects.
```
✅ Primite: #61 MELTDOWN (×1,17), #62 colos moarte (×1,07), #66 SOLAR FLARE (×1,12, cu linii de grilă → 3 px șterși la granițe, tăiat fără regrid), #67 phoenix moarte+renaștere (×1,0). **v0.160.0:** colosul complet (skill [16-23] impact 6, hurt [24,25], die [26-31]); phoenixul: skill = SOLAR FLARE, `die` [24-28] (cade în cenușă), **`rebirth` [24-31]** (cade în cenușă și renaște – prima moarte; animația nu e întreruptă de atac / skill / mers). ⏳ Lipsește doar #57 scorpion lovit+moarte.
✅ #57 primit (`art/57_scorp_death.png`, regrid, ×1,0) → `art/mon/scorp_die/`. **v0.162.0:** scorpionul complet (hurt [16,17], die [18-23]). ✅✅ **CAPITOLUL 4 COMPLET** (Lava Scorpion, Magma Colossus, Ignis Phoenix cu REBIRTH). Următorul: capitolul 5 (Marius: „deocamdată atât”, 1 dec 14:23).

# CAPITOLUL 5 = GAUNTLET (fără monștri noi) → CAPITOLUL 6 – THE FROZEN THRONE (1 dec, Marius: „ne apucăm de ceilalți monștri”)
Capitolul 5 e un amestec din capitolele 1-4 (`mixOf` în index.html) → nu are monștri proprii, e deja gata.
Capitolul 6: `wolf` (normal), `igolem` GLACIAL SENTINEL (mini, skill GLACIAL ARMOR), `queen` ISOLDE, THE FROST QUEEN (boss, skill BLIZZARD + ICE BARRIER). Acum în joc apar ca goblin/orc/boss (v0.129).
Numerotare: lup #68 concept → #69 walk → #70 attack → #71 hit+death; Sentinel #72 → #73 walk → #74 attack → #75 GLACIAL ARMOR → #76 hit+death; Isolde #77 → #78 walk → #79 attack → #80 BLIZZARD → #81 hit+death.
Monștrii vechi (pixel, idee) salvați în `art/ch6/old_*.webp`; referințele cu `tools/make_ref_ch6.py`. ⚠ Lupul nu trebuie să semene cu petul (Moonlight Pup / lupii lunari): lup sălbatic, de gheață, ochi roșii-albaștri, dușman.

## #68 – FROST WOLF CONCEPT – referință `art/ref/68_wolf_concept_ref.jpg`
```
#68 – FROST WOLF CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 4 monster in the reference. The normal monster of chapter 6 (The Frozen Throne, a land of ice and snow): a savage feral frost wolf, thick white-and-pale-blue fur, sharp blue ice crystals growing along its back and tail, frost-covered paws with dark claws, snarling jaws with icy fangs, glowing cold blue eyes, small frost mist around it (idea from the old pixel wolf in the reference, redrawn cute-scary in the new style). It must look wild and hostile, not like a cute pet. No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle and growling, 2 running, 3 lunging forward to bite; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, paws on the same ground line. No text, no ground, no shadow, no other objects.
```

## #72 – GLACIAL SENTINEL CONCEPT (mini-boss) – referință `art/ref/72_igolem_concept_ref.jpg`
```
#72 – GLACIAL SENTINEL CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 4 mini-boss in the reference. The chapter 6 mini-boss: a big hulking ice golem guardian, body of dark blue stone and clear glowing blue ice, heavy silver-steel armor plates with glowing blue runes, a chest plate with a glowing rune diamond, one huge fist encased in a giant ice crystal, jagged ice spikes on the shoulders and head, small glowing white-blue eyes, cold mist around it (idea from the old pixel ice golem in the reference, redrawn in the new style). No green on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle, 2 walking heavily, 3 raising the ice fist to slam the ground; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```

## #77 – ISOLDE, THE FROST QUEEN CONCEPT (boss) – referință `art/ref/77_queen_concept_ref.jpg`
```
#77 – ISOLDE, THE FROST QUEEN CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 4 boss in the reference. The chapter 6 boss (The Frozen Throne): a beautiful but cold and menacing ice queen, long silver-white hair, pale blue skin, glowing icy blue eyes, a tall crown of ice crystals, a long flowing royal gown of deep blue and white with white fur trim and ice crystal shards, large wings of sharp ice crystals on her back, holding a tall silver staff topped with a big glowing snowflake crystal, snowflakes floating around her (idea from the old pixel frost queen in the reference, redrawn majestic and scary in the new style). No green on her.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all in side view facing LEFT: 1 standing idle holding the staff, 2 gliding forward, 3 raising the staff to summon a blizzard; plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image (wings and staff too), feet on the same ground line. No text, no ground, no shadow, no other objects.
```

✅ Conceptele cap. 6 primite (1 dec): `art/68_wolf_concept.png`, `art/72_igolem_concept.png`, `art/77_queen_concept.png` (Isolde privea spre DREAPTA → oglindită pentru referințe; originalul `77_queen_concept_orig.png`). Marius a cerut toate prompturile deodată (walk, attack, skill, hit+death) → referințele cu `tools/make_ref_pose.py`.

## #69 – FROST WOLF WALK – referință `art/ref/69_wolf_walk_ref.jpg`
```
#69 – FROST WOLF WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same frost wolf as in the reference (thick white and pale-blue fur, sharp blue ice crystals along its back and tail, glowing blue rune diamond on the shoulder, dark claws, icy fangs, glowing cold blue eyes). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the tail and ice spikes too), same size in all frames, paws on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a fast aggressive running cycle in place, facing LEFT, legs stretching and gathering like a real wolf gallop, head low and snarling, tail flowing, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #70 – FROST WOLF ATTACK – referință `art/ref/70_wolf_attack_ref.jpg`
```
#70 – FROST WOLF ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same frost wolf as in the reference and in its walk sheet (thick white and pale-blue fur, sharp blue ice crystals along its back and tail, glowing blue rune diamond on the shoulder, dark claws, icy fangs, glowing cold blue eyes). Use the RIGHT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, paws on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing, growling · 2 crouching low, ready to jump · 3 jumping forward · 4 in the air, jaws wide open, claws out · 5 IMPACT: a savage bite far to the LEFT, a burst of white-blue frost shards from the jaws · 6 landing, jaws closing · 7 stepping back · 8 back to standing (same as walk frame 1). Ice white and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #71 – FROST WOLF HIT + DEATH – referință `art/ref/71_wolf_death_ref.jpg`
```
#71 – FROST WOLF HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same frost wolf as in the reference and in its walk sheet (thick white and pale-blue fur, sharp blue ice crystals along its back and tail, glowing blue rune diamond on the shoulder, dark claws, glowing cold blue eyes). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – flinches back, yelping, small ice chips · 2 back to standing · 3 big hit – knocked back, head thrown up · 4 staggering, legs buckling · 5 falling on its side · 6 lying on its side, the ice crystals cracking · 7 the ice crystals shattering into small pieces, the eyes fading · 8 lying still, dead, no glow in the eyes, a little frost mist. No text, no ground, no shadow, no other objects.
```

## #73 – GLACIAL SENTINEL WALK – referință `art/ref/73_igolem_walk_ref.jpg`
```
#73 – GLACIAL SENTINEL WALK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same ice golem as in the reference (body of dark blue stone with glowing blue ice cracks, heavy silver-steel armor plates with rivets, glowing blue rune diamond on the chest and belt, one huge fist encased in a giant clear-blue ice crystal, jagged ice spikes on the shoulders and head, glowing white-blue eyes). Use the MIDDLE pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (ice spikes too), same size in all frames, feet on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a slow, very heavy stomping walk cycle in place, facing LEFT, big steps, the ice fist swinging, cold white-blue mist rising, frame 8 leads back to frame 1. Mist white and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #74 – GLACIAL SENTINEL ATTACK – referință `art/ref/74_igolem_attack_ref.jpg`
```
#74 – GLACIAL SENTINEL ATTACK – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same ice golem as in the reference and in its walk sheet (dark blue stone body with glowing blue ice cracks, heavy silver-steel armor plates with rivets, glowing blue rune diamond on the chest, one huge fist encased in a giant clear-blue ice crystal, ice spikes on the shoulders and head, glowing white-blue eyes). Start from the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, feet on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the ice fist starts glowing brighter · 3 pulling the ice fist back · 4 leaning forward · 5 IMPACT: a huge ice-fist punch far to the LEFT, a burst of white-blue ice shards and frost · 6 fist still forward · 7 pulling back · 8 back to standing (same as walk frame 1). Ice white and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #75 – GLACIAL SENTINEL – GLACIAL ARMOR – referință `art/ref/75_igolem_skill_ref.jpg`
În joc: la ~7 s lovește pământul (lovitură grea), apoi se acoperă cu gheață și primește 60 % mai puțin damage 5 s; impactul la cadrul 5.
```
#75 – GLACIAL SENTINEL – GLACIAL ARMOR – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same ice golem as in the reference and in its walk sheet (dark blue stone body with glowing blue ice cracks, heavy silver-steel armor plates with rivets, glowing blue rune diamond on the chest, one huge fist encased in a giant clear-blue ice crystal, ice spikes on the shoulders and head, glowing white-blue eyes). Use the RIGHT pose of the reference (ice fist raised).
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (ice too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the chest rune glows bright blue · 3 raising the ice fist high · 4 fist high over the head, roaring · 5 IMPACT: slamming the ice fist into the ground in front of him to the LEFT – sharp ice spikes burst up and a ring of frost · 6 thick clear-blue ice armor starts growing over his body · 7 his whole body covered in shining ice armor plates, frost sparkles · 8 standing tall in the full ice armor. Ice white and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #76 – GLACIAL SENTINEL HIT + DEATH – referință `art/ref/76_igolem_death_ref.jpg`
```
#76 – GLACIAL SENTINEL HIT + DEATH – Eternal Ascent. 2D mobile RPG monster sprite sheet, glossy painted dark-fantasy style, exactly the same ice golem as in the reference and in its walk sheet (dark blue stone body with glowing blue ice cracks, heavy silver-steel armor plates with rivets, glowing blue rune diamond on the chest, one huge fist encased in a giant clear-blue ice crystal, ice spikes on the shoulders and head). Use the LEFT pose of the reference.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, stone chips and ice sparks · 2 back to standing · 3 big hit – the chest rune cracks and flickers · 4 staggering, the ice fist cracking · 5 falling to its knees · 6 collapsing backward to the RIGHT, the body breaking apart · 7 a pile of dark stones, armor plates and broken ice · 8 a still pile of stones and ice shards, no glow, a little frost mist. No text, no ground, no shadow, no other objects.
```

## #78 – ISOLDE WALK (glide) – referință `art/ref/78_queen_walk_ref.jpg`
```
#78 – ISOLDE, THE FROST QUEEN WALK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same frost queen as in the reference (long silver-white hair, pale skin, glowing icy blue eyes, tall crown of blue ice crystals, long royal gown of deep blue and white with white fur trim and snowflake patterns, large wings of sharp blue ice crystals, tall silver staff topped with a big glowing snowflake crystal). Use the MIDDLE pose of the reference: side view, facing LEFT.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, staff and gown too), same size in all frames, the bottom of the gown on the same ground line near the bottom of each cell. Do NOT draw lines between the cells.
Animation: a slow elegant gliding walk cycle in place, facing LEFT, the gown and fur flowing, hair waving, the staff moving a little with each step, small snowflakes, frame 8 leads back to frame 1. No text, no ground, no shadow, no other objects.
```

## #79 – ISOLDE ATTACK – referință `art/ref/79_queen_attack_ref.jpg`
```
#79 – ISOLDE, THE FROST QUEEN ATTACK – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same frost queen as in the reference and in her walk sheet (long silver-white hair, pale skin, glowing icy blue eyes, tall crown of blue ice crystals, long royal gown of deep blue and white with white fur trim, large wings of sharp blue ice crystals, tall silver staff topped with a big glowing snowflake crystal). Start from the RIGHT pose of the reference. Side view, facing LEFT.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings and staff too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the snowflake on the staff glows brighter · 3 pulling the staff back · 4 swinging the staff forward · 5 IMPACT: the staff points to the LEFT and shoots a sharp burst of ice shards and frost · 6 the staff still forward, frost sparkles · 7 pulling the staff back · 8 back to standing (same as walk frame 1). Ice white and blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #80 – ISOLDE – BLIZZARD – referință `art/ref/80_queen_skill_ref.jpg`
În joc: la ~8 s lovitură grea, eroul ÎNGHEȚAT 2 s și ultimate-ul pierde 50 % din încărcare; impactul la cadrul 6.
```
#80 – ISOLDE, THE FROST QUEEN – BLIZZARD – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same frost queen as in the reference and in her walk sheet (long silver-white hair, pale skin, glowing icy blue eyes, tall crown of blue ice crystals, long royal gown of deep blue and white with white fur trim, large wings of sharp blue ice crystals, tall silver staff topped with a big glowing snowflake crystal). Use the LEFT pose of the reference (staff raised). Side view, facing LEFT.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (wings, staff and the storm too), same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 standing · 2 the ice wings spread wide, the crown glows · 3 raising the staff high, snowflakes gathering · 4 the staff over her head, a swirling ring of snow and ice around her · 5 the storm grows bigger, her hair and gown blown by the wind · 6 IMPACT: she thrusts the staff to the LEFT and a huge blizzard wave of snow and ice shards blasts forward · 7 the snow settling, sparkles · 8 back to standing. Snow white and ice blue, NOT green. No text, no ground, no shadow, no other objects.
```

## #81 – ISOLDE HIT + DEATH – referință `art/ref/81_queen_death_ref.jpg`
```
#81 – ISOLDE, THE FROST QUEEN HIT + DEATH – Eternal Ascent. 2D mobile RPG boss sprite sheet, glossy painted dark-fantasy style, exactly the same frost queen as in the reference and in her walk sheet (long silver-white hair, pale skin, glowing icy blue eyes, tall crown of blue ice crystals, long royal gown of deep blue and white with white fur trim, large wings of sharp blue ice crystals, tall silver staff topped with a big glowing snowflake crystal). Start from the RIGHT pose of the reference. Side view, facing LEFT.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell, same size as the walk, on the same ground line. Do NOT draw lines between the cells.
Animation facing LEFT: 1 hit – recoils, ice sparks · 2 back to standing · 3 big hit – the crown cracks, she clutches her chest · 4 staggering, the ice wings cracking, the staff falling · 5 falling to her knees · 6 her body turning into ice, cracks spreading · 7 shattering into a burst of ice shards and snowflakes · 8 only a small pile of ice shards, the crown and the snowflake staff on the ground, a little frost mist. No text, no ground, no shadow, no other objects.
```

✅ Toate 11 planșele cap. 6 primite (1 dec, `art/69…81_*.png`). Scale față de walk: lup attack/death ×0,91; Sentinel attack ×1,11, armor ×1,0, death ×0,99; Isolde attack ×1,08, BLIZZARD ×1,17, death ×1,0. **v0.164.0:** `ENEMY.wolf` (h .66, 3 rânduri, hurt [16,17], die [18-23]), `igolem` (h 1, 4 rânduri, skill [16-23] impact cadrul 5), `queen` (h 1,18, barrier .2, skill impact cadrul 6) – **CAPITOLUL 6 COMPLET**. ⚠ #79 cadrele 5-6: spatele Isoldei tăiat drept de ChatGPT.

# ATACUL DE BAZĂ ÎN 16 CADRE (2 dec 2026, Marius: „mai multe cadre să fie mai smooth”)
Verificat: idle (8) și run (8) sunt line; **atacul de bază are doar 8 cadre, cu salturi mari** – poza 1→2 (sabia sare din față peste cap), 2→3 și mai ales 3→4 (tăietura apare dintr-un cadru în altul). Double / triple nu se mai folosesc în luptă (v0.142), rămân doar pentru BERSERK.
Metoda Torque (ca la ultimate): 2 părți × 8 cadre = 16, fiecare prompt are pozițiile START…END din `art/04_hero_attack1.png` (tăiate în `art/hero/f1_atk1/`), ChatGPT desenează mișcarea dintre ele. Referințe: `tools/make_ref_atk16.py`. Fără cadre interpolate de Claude.
În joc după: `atk[0]` = 16 cadre (A1 0-7 + A2 0-7, cadrul 1 din A2 = HIT dublat → se poate sări), `d` ≈ .035, `hit` = cadrul 8 din A1 (index 7). Rândurile din `hero_f1.webp` cresc (8 coloane → 2 rânduri noi pentru atac) – `tools/build_hero_sheet.py`.

## #A1 – BASIC ATTACK PART 1 (pregătirea + lovitura) – trimis 2 dec – referință `art/ref/A1_atk_part1_ref.jpg`
1536x1024, 4×2 cadre de 384×512 (ca idle #2 / #U3), fond verde, spre DREAPTA.
```
#A1 – HERO BASIC ATTACK PART 1 – Eternal Ascent. Sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, exactly the same hero as in the reference #A1 picture: young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the slash trail must NOT cross into the next cell), the hero facing RIGHT, same size and feet on the same ground line in all 8 frames.
Smooth in-between animation that goes through POSE 1 → POSE 2 → POSE 3 → POSE 4 of the reference #A1, small change from one frame to the next: frame 1 = POSE 1 (idle stance, sword up in front) · frame 2 he starts lifting the sword back · frame 3 = POSE 2 (sword raised high behind his head) · frame 4 he leans back, cape lifts · frame 5 = POSE 3 (deep wind-up, sword cocked behind, weight on the back leg) · frame 6 he steps forward, the sword starts to swing down-forward, a thin orange trail begins · frame 7 the sword is halfway, longer fire trail · frame 8 = POSE 4 = HIT (arm fully extended forward, big orange-red crescent slash in front).
No text, no numbers, no extra objects, no ground shadow.
```

✅ #A1 primit 2 dec (`art/A1_atk_part1.png`; liniile negre ale grilei făcute verzi, apoi `cut_free.py … 2 auto 0 grid` = ×1,343 → `art/hero/f1_atkA1/0-7.png`). De aliniat la integrare: cadrul 0 e cu ~19 px mai la stânga decât idle (de mutat tot setul ca picioarele să cadă pe idle). Cadrele 4-5 aproape la fel = pregătirea ținută (bine).

## #A2 – BASIC ATTACK PART 2 (urmarea + revenirea) – trimis 2 dec – referință `art/ref/A2_atk_part2_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond verde, spre DREAPTA. Cadrul 8 trebuie să fie exact idle-ul (bucla se leagă).
```
#A2 – HERO BASIC ATTACK PART 2 – Eternal Ascent. Sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, exactly the same hero as in the reference #A2 picture: young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the slash trail must NOT cross into the next cell), the hero facing RIGHT, same size and feet on the same ground line in all 8 frames.
Smooth in-between animation that goes through POSE 4 → POSE 5 → POSE 6 → POSE 7 → POSE 8 of the reference #A2, small change from one frame to the next: frame 1 = POSE 4 (just after the hit, the crescent slash starts fading) · frame 2 the slash trail fades, sword follows through downward · frame 3 = POSE 5 (sword low in front, small fading trail) · frame 4 = POSE 6 (sword pointing down-forward, no trail, cape settling) · frame 5 he pulls the sword back up · frame 6 = POSE 7 (sword at chest height, pointing forward) · frame 7 almost back to the idle stance · frame 8 = POSE 8 (exactly the idle stance, sword up in front).
No text, no numbers, no extra objects, no ground shadow.
```

### Cercetare online (2 dec, Marius: „cum se face profesionist”) – de aplicat la atacul de 16 cadre
1. **Timpul pe cadru, nu doar numărul de cadre**: fiecare cadru cu durata lui (pregătire ținută mai mult, tăietura foarte rapidă, impact ținut, revenire mai lentă). Acum toate cadrele au aceeași durată (`d`). → `d` pe cadru (`ds:[...]`) în `HERO_SKINS`.
2. **Hit-stop**: la impact eroul ȘI monstrul îngheață ~60-80 ms (nu doar monstrul).
3. **Knockback mic**: monstrul împins puțin înapoi și revine în ~200-300 ms (nu teleport).
4. **Scântei / impact în punctul de contact** (din pozele lui Marius, nu desenate din cod).
5. **Smear**: tăietura de foc din cadrele lui ține deja loc de smear – în #A1/#A2 1-2 cadre cu dâră, nu mai multe.
6. Screen shake doar la crit / ultimate / boss, nu la fiecare lovitură.
⏳ De confirmat cu Marius ce aplicăm (regula Torque: la ultimate fără efecte adăugate din cod).

✅ #A2 primit 2 dec (`art/A2_atk_part2.png` → grila făcută verde, `cut_free.py … 2 1.343 0 grid` → `art/hero/f1_atkA2/`). Aliniere: `tools/align_atk16.py` (O SINGURĂ DATĂ după tăiere: A1 +12 px pe idle, A2 de la −33 la −8 px = se întoarce lin în stance).
✅✅ **v0.167.0: ATACUL DE BAZĂ ÎN 16 CADRE în joc.** `hero_f1.webp` are acum **9 rânduri** (7 = A1, 8 = A2; `tools/build_hero_sheet.py`), `atk[0].f` = 56-71, `hit` 7, `ds` = timpul fiecărui cadru (pregătirea ținută la cadrul 5, tăietura .024, impactul ținut .06, revenirea ~.034) – total ~.62 s de joc. Dacă cooldown-ul (viteza de atac) e mai scurt, animația se joacă mai repede (`ak`, `fdur`, `animLen`). **HIT-STOP**: `C.hstop` .055 s (crit .085) – bucla nu mai rulează lupta cât ține. **Knockback** mai mare de la erou (13 / crit 20 px) cu întoarcere lină (`exp(-14·dt)`). Împingerea din cod a eroului .06→.03 (pasul e desenat). AFK: `background-size:800% 900%`. Rândul 2 (atacul vechi de 8 cadre) a rămas în planșă, nefolosit.

# SKILLURILE EROULUI – mai line (2 dec, Marius: „îmi place, poți face și skillurile?”)
✅✅ **v0.169.0 (din cod, fără efecte noi):** DRAGONFIRE WRATH cu timp pe fiecare cadru (`ult.ds` în `HERO_SKINS[0]`, `ultLen`/`ultFrame`): dragonul ținut la vârf (.09), saltul rapid (.035-.04), impactul ținut (.12) + hit-stop .09 s când sabia lovește pământul. BERSERK: activarea cu timp pe cadru (`BSK.actDs`, urletul .14) și **reparat**: după activare apăreau 1-2 cadre din vechiul double/triple înainte de atac (`C.bsk.n` = 0 → berserk se termină imediat după activare, apoi atacul nou de 16 cadre). Verificate cadru cu cadru pe 360 px.
⏳ Rămân 2 salturi în desenul ultimate-ului (granițele dintre planșe): cadrul 9→10 (dragonul dispare, eroul ghemuit) și 18→19 (din aer → aterizare). Le reparăm cu cadre de legătură (`tools/make_ref_ultbridge.py`).

## #W1 – DRAGONFIRE WRATH BRIDGE 1 – trimis 2 dec – referință `art/ref/W1_ult_bridge1_ref.jpg` (START = cadrul 9, END = cadrul 10 din `hero_f1_ult.webp`)
1536x1024, 4×2 cadre de 384×512, fond verde, spre DREAPTA. În joc: cadrele 2-7 intră între 9 și 10 (cele 2 capete există deja).
```
#W1 – DRAGONFIRE WRATH BRIDGE 1 – Eternal Ascent. Sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, exactly the same hero as in the reference #W1 picture: young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core, golden-orange fire.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (flames must NOT cross into the next cell), the hero facing RIGHT, same size and feet on the same ground line in all 8 frames.
Smooth in-between animation from START to END of the reference #W1, small change from one frame to the next: frame 1 = START (standing, the big fire dragon spirit curled above and behind him) · frames 2-4 the fire dragon breaks apart into swirling fire ribbons that spiral down around his body and the sword, he starts to bend his knees · frames 5-7 he crouches lower, ready to jump, the fire ribbons get thinner and wrap around him · frame 8 = END (deep crouch, sword held forward, only thin fire swirls around him).
No text, no numbers, no extra objects, no ground shadow.
```
✅ #W1 primit 2 dec (`art/W1_ult_bridge1.png` → `tools/cut_ultbridge.py <planșa> art/hero/f1_ultW1 8 9`: grila → verde, scale/poziție găsite potrivind cadrul 1 pe cadrul 9 al ultimate-ului (IoU .87, ×.74), picioarele pe linia 373). Cele 24 de cadre vechi salvate în `art/hero/f1_ult24/`; **`tools/build_ult_sheet.py`** face `hero_f1_ult.webp` = 0-8 + W1[1-6] + 9-23 (+ W2 când vine). **v0.172.0:** ultimate 30 cadre, 8×4, `hit` 25, `ds` refăcut.

## #W2 – DRAGONFIRE WRATH BRIDGE 2 – trimis 2 dec – referință `art/ref/W2_ult_bridge2_ref.jpg` (START = cadrul vechi 18, END = 19: din aer → aterizare)
```
#W2 – DRAGONFIRE WRATH BRIDGE 2 – Eternal Ascent. Sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, exactly the same hero as in the reference #W2 picture: young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core, golden-orange fire.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (flames must NOT cross into the next cell), the hero facing RIGHT, the same size in all 8 frames, the ground line at the same height in all 8 frames.
Smooth in-between animation from START to END of the reference #W2, small change from one frame to the next: frame 1 = START (high in the air, sword raised over his head with a fire arc) · frames 2-4 he falls down, the sword swings from over his head down in front of him, the fire arc follows the blade · frames 5-7 his feet reach the ground, knees bend, the sword point goes down toward the ground, fire gathers on the blade · frame 8 = END (landed in a low crouch, both hands on the sword driven point-down into the ground, flames around the blade).
No text, no numbers, no extra objects, no ground shadow.
```
✅ #W2 primit 2 dec (`art/W2_ult_bridge2.png` → `AIR=1 tools/cut_ultbridge.py <planșa> art/hero/f1_ultW2 23 24` – ATENȚIE: START/END = indicii din planșa CURENTĂ a jocului (după W1 cadrele vechi 17/18 sunt 23/24); AIR = scale/poziție trec lin de la START la END, fără lipit de pământ). `tools/build_ult_sheet.py` → **36 cadre**, 8×5. **v0.173.0:** `ult` frames 36, rows 5, `hit` 31, `ds` cu W2 (.035-.045). DRAGONFIRE WRATH fără salturi – verificat pe 360 px.

# MONȘTRII – cercetare online (2 dec, Marius: „mai verifică online tips and tricks”) – încă neaplicat, de ales cu Marius
Atacurile monștrilor = 8 cadre cu salturi (ca atacul vechi al eroului) + rulate ×1,45. Trucuri fără poze noi:
1. **Telegraf**: ridicarea armei ținută mai mult (~.2-.3 s) ca să se vadă că vine lovitura; la boss mai lung.
2. **Lovitura rapidă + impactul ținut** (timp pe cadru `ds`, ca la erou).
3. **Hit-stop** și când monstrul lovește eroul (mai lung la armele grele: orc, boss).
4. **Squash & stretch mic** din cod (se ghemuiește la ridicare, se întinde la lovitură) – „se citește adesea mai bine decât cadre în plus”.
5. **Reacția monstrului lovit**: se apleacă / se rotește puțin înapoi cu easing (NU flash alb – regula lui Marius: monstrul își păstrează culorile).
6. Eroul lovit: împins puțin înapoi și revine lin.
7. Screen shake doar la lovituri mari (boss smash), nu la fiecare.
✅✅ **v0.175.0: toate cele 7 aplicate la TOȚI monștrii (fără poze noi)** – `monDur(A,i,n)`: telegraful = cadrul hit-2 ×2,6 (smash/skill ×3,4), lovitura ×.55, impactul ×1,8, revenirea ×1,05 (`A.ds` are prioritate); squash la telegraf / stretch + avânt la lovitură (pe faze, în locul sinusului vechi); `g.lean` = monstrul lovit se apleacă înapoi (rotate, exp(-12·dt)), fără flash alb; în `goblinHit`: `C.hstop` .035 (normal) / .06 (mini, boss) / .1 (smash) + `C.hk` = eroul împins înapoi 6 / 11 / 16 px, revine lin; screen shake rămâne doar la smash / ultimate / crit mic. Verificat pe 360 px: goblin și BLOODAXE WARLORD.

✅✅ **v0.176.0:** monștrii mai aproape (Marius: „câteodată stau fix la colțul hărții”) – `slotX`: primul la heroX + .36 cellW (înainte .42), coada strânsă (pas ≤ .2 w) și TOATĂ pe ecran (înainte al 2-lea/3-lea stăteau pe jumătate afară, la margine); perechea de boss: al 2-lea lângă primul, nu la margine. DRAGON'S INFERNO: inspirarea ținută (`openDs` .09/.13/.22 – burta se aprinde) + hit-stop .09 când pornește focul (dragonul are bucla lui, nu îngheață).

## #A3 – tăietura de SUS ÎN JOS (Discord, 2 dec: „taie în jos, dar efectul arată ca o împunsătură înainte”) – trimis 2 dec – referință `art/ref/A3_slash_ref.jpg` (`tools/make_ref_slash.py`)
Cadrele 1-8 = A1 5-8 + A2 1-4; aceleași poze, doar DÂRA de foc refăcută ca un arc de deasupra capului în jos în fața lui (linia albă pe referință). În joc: înlocuiesc A1[4-7] + A2[0-3] (aceeași tăiere `cut_free … 2 1.343 0 grid`, aliniere ca A1/A2).
```
#A3 – HERO BASIC ATTACK DOWNWARD SLASH – Eternal Ascent. Sprite sheet for a 2D mobile RPG, glossy painted dark-fantasy style, exactly the same hero and exactly the same 8 poses as in the reference #A3 picture (frames 1-8, same order): young heroic knight, chibi-heroic proportions (head about 1/4 of the body), silver-white spiky hair, glowing red eyes, scar on the left cheek, long red scarf, dark purple-black plate armor with gold trim and red diamond gems, gold shoulder guards, red cape with gold pattern, black gauntlets, armored boots with gold toes, big dark greatsword with gold guard and a glowing red cracked crystal core.
Size 1536x1024, flat pure green #00FF00 background, 4 columns × 2 rows = 8 frames, each frame 384x512, every frame fully inside its own cell (the slash trail must NOT cross into the next cell), the hero facing RIGHT, same size and feet on the same ground line in all 8 frames. Do NOT draw the white guide lines or the numbers.
Change ONLY the fire slash trail: it is a DOWNWARD cut, the blade travels in a big curved arc from high above and behind his head, over his shoulder, down to the front at hip height. The orange-red fire trail follows exactly that curved path (like the white guide line in the reference): frame 1 no trail · frame 2 a thin trail starts above his head · frame 3 the trail curves over the top · frame 4 = the HIT, a wide bright crescent from above his head down to the sword tip in front · frame 5 the crescent continues down in front of him · frames 6-7 the trail fades and gets thinner, low in front · frame 8 no trail. Never a horizontal forward thrust shape.
No text, no numbers, no extra objects, no ground shadow.
```
✅ #A3 primit 2 dec (`art/A3_slash.png` → `cut_free … 2 1.343 0 grid` → `tools/place_a3.py` potrivește corpul (fără flacără) pe vechile A1[4] / A2[3]). **v0.178.0:** tăietura de sus în jos în joc (A1 5-8 + A2 1-4 înlocuite; vechile în `art/hero/f1_atkA1_v167`, `f1_atkA2_v167`). Verificat pe 360 px.


## #S1 – DRAGONFIRE WRATH, planșă 4×4 dintr-o singură generare (6 dec 2026) – referință `art/01b_hero_concept_chibi.png` – primit: `art/sheets/S1_dragonfire_wrath_16.png` ✅
```
Use the attached image as the exact character reference (use the middle side-view pose). Do NOT redesign the character: same face, scar, silver hair, dark purple and gold armor, red scarf, red cape, same crimson sword, same chibi proportions in every frame. No wings.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: sword skill "DRAGONFIRE WRATH", facing RIGHT, side view.

Frames:
1-2: ready stance, sword in both hands
3-5: anticipation – hero crouches, pulls the sword back behind him, fire starts to wrap around the blade
6-8: power up – flames grow along the blade and swirl around the hero, cape and hair lifted by the heat
9-10: fast forward lunge, sword swinging from high-back to low-front
11: IMPACT – sword fully extended forward, biggest fire slash in front of the hero
12-13: follow-through, flames trailing behind the blade, hero leaning forward
14-16: recovery back to the ready stance of frame 1, flames fading out

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body and flames inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows on the background
- fire stays close to the sword and the hero (no huge explosions filling the cell)

Keep the motion readable: slow build-up, very fast strike, clear impact pose on frame 11, smooth return. Normalize style, size and consistency across all 16 frames while keeping the poses.
```

## #B1 – HERO BASE ★1 (eroul refăcut, armură ușoară) – CONCEPT (6 dec 2026) – referință `art/ref/B1_hero_base_ref.jpg`
Marius: „refacem caracterul principal după noua metodă – întâi basic, nu așa echipat, puțină armură”. Mărime: **1536x1024** (landscape), fond verde. Din poza primită fac apoi planșele 4×4 (idle, walk, attack…) după metoda nouă.
```
#B1 – HERO BASE ★1 – CHARACTER CONCEPT SHEET
Style: polished painted 2D mobile RPG art, chibi-heroic proportions (head about 1/4 of the body), clean dark outlines, soft cel shading, glossy highlights, dark fantasy.

Use the attached image ONLY for the character's identity: same face, same scar on the left cheek, same silver-white spiky hair, same glowing red eyes, same red scarf, same chibi proportions and same art style.
Do NOT copy his heavy armor, cape or big sword – this is the SAME hero at the very beginning of his journey, a young adventurer with LIGHT, simple gear:
- dark brown leather jerkin over a dark purple cloth tunic, simple leather belt with a small iron buckle
- ONE plain iron shoulder guard (left shoulder only), worn leather bracers, fingerless dark gloves
- dark trousers, simple brown leather boots with small iron toe caps
- short, slightly torn dark red cloak (only to the waist), no gold pattern
- a plain steel longsword with a simple iron cross-guard and leather grip, no gems, no glow, no fire
- very little gold: only one small gold clasp on the scarf
- no crown, no wings, no helmet, no gems

Layout (same as the reference): 3 full-body poses side by side – front 3/4 view, SIDE view facing RIGHT holding the sword in a ready fighting stance (this is the main pose for the animations), back view with the sword on his back – plus a small face portrait in the top-right corner.
All three poses at the same scale, feet on the same baseline, full body inside the image, nothing cut off.
Background: plain flat pure green (#00FF00), no shadows, no text, no numbers, no grid lines.
```

## #B2 / #B3 / #B4 – planșele eroului ★1 basic (6 dec 2026) – referință = poza **#B1** primită (pose-ul din mijloc, din profil spre dreapta)
Mărime: **1024x1024** (pătrat, 4×4 = 16 cadre de 256 px). Fiecare prompt în alt chat ChatGPT (sau unul după altul), cu poza #B1 atașată. După primire: `tools/sheet_anim.py` → check.png + MP4.

### #B2 – HERO BASE IDLE (buclă)
```
#B2 – HERO BASE ★1 – IDLE (loop), 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference (use the middle side-view pose). Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, leather armor, one iron shoulder guard, short red cloak, plain steel longsword, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: IDLE battle stance, facing RIGHT, side view, sword held in both hands in front, ready to fight.
Frames:
1-4: slow breath in – chest and shoulders rise slightly, sword tip lifts a little
5-8: top of the breath – hair, scarf and cloak drift gently backwards
9-12: slow breath out – shoulders lower, sword tip lowers a little
13-16: back to the exact pose of frame 1 (the loop must be seamless: frame 16 flows into frame 1)
Movement is SMALL and soft (a few pixels), feet do NOT move.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, no glow, no fire
```

### #B3 – HERO BASE WALK (buclă, pe loc)
```
#B3 – HERO BASE ★1 – WALK (loop), 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference (use the middle side-view pose). Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, leather armor, one iron shoulder guard, short red cloak, plain steel longsword, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: determined WALK cycle IN PLACE (no forward travel), facing RIGHT, side view, sword held low in the right hand, pointing forward-down.
Frames (one full cycle = 2 steps):
1: contact – right foot forward touching the ground, left foot back
2-4: right foot takes the weight, body dips down, then passes over it
5: passing – left leg swings past the right leg, body at its highest
6-8: left foot reaches forward
9: contact – left foot forward touching the ground, right foot back (mirror of frame 1)
10-12: left foot takes the weight, body dips, then passes over it
13: passing – right leg swings past, body at its highest
14-16: right foot reaches forward, back to frame 1 (seamless loop)
Arms swing opposite to the legs, cloak, scarf and hair bounce slightly with each step.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point (the body does NOT travel across the cell)
- the foot on the ground always touches the same baseline at the bottom of each cell, full body and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, no dust, no glow
```

### #B4 – HERO BASE BASIC ATTACK (impact pe cadrul 9)
```
#B4 – HERO BASE ★1 – BASIC ATTACK, 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference (use the middle side-view pose). Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, leather armor, one iron shoulder guard, short red cloak, plain steel longsword, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: one strong diagonal sword SLASH, facing RIGHT, side view.
Frames:
1-2: ready stance, sword in both hands in front (same as the idle pose)
3-6: anticipation (slow) – hero steps back a little, raises the sword high over his right shoulder, body twisted back, knees bent
7-8: fast swing – big step forward with the front foot, sword cuts from high-back down to low-front
9: IMPACT – sword fully extended forward and down, body leaning into the hit, cloak and scarf flying forward
10-12: follow-through – sword continues low behind the front leg, hero holds the pose for a moment
13-16: recovery – hero steps back and returns smoothly to the ready stance of frame 1
Keep the motion readable: slow wind-up, very fast strike, clear impact pose on frame 9, smooth return.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body and the whole sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- NO slash trail, no sparks, no glow (the effect is added separately in the game)
```

### #B3b – HERO BASE WALK refăcut cu AMBELE picioare (6 dec 2026)
Marius: „nici în poză nu am văzut piciorul din spatele lui, de aceea nu umbla cum trebuie”. În #B3 piciorul din partea cealaltă e ascuns aproape în toate cadrele. Atașezi **2 poze**: (1) poza #B1 (eroul) și (2) `art/ref/B3b_walk_pose_guide.png` (ghid de poziții: albastru = piciorul din față, gri = piciorul din spate, VIZIBIL). Sabia pe umăr, ca să nu acopere picioarele. Mărime: **1024x1024**.
```
#B3b – HERO BASE ★1 – WALK (loop), 16 frames, BOTH LEGS VISIBLE
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the first attached image.

Image 1 = the character. Do NOT redesign him: same face, scar, silver hair, red eyes, red scarf, leather armor, one iron shoulder guard, short red cloak, plain steel longsword, same chibi proportions in every frame.
Image 2 = POSE GUIDE for the legs and arms, frame by frame (blue = near leg and arm, dark gray = far leg and arm). Copy the leg and arm positions of each numbered cell exactly. Do not copy its colors or shapes – draw the real character.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: calm, confident WALK cycle IN PLACE (no forward travel), facing RIGHT, pure side view.
- The sword rests on his RIGHT shoulder (blade pointing up-back), held by one hand, so it never covers the legs.
- The FAR leg (the other side of the body) must be CLEARLY VISIBLE in EVERY frame: draw it slightly darker (in shadow) and behind the near leg, but never hidden behind the near leg or the cloak.
- The two legs move in opposite directions: when the near leg is forward, the far leg is back, and they cross each other in frames 1 and 9.
- The free arm swings opposite to the near leg. The body bobs slightly: lowest when both feet touch the ground, highest when one leg passes the other.
- Every frame is a different pose: no two frames are the same. Frame 16 flows smoothly into frame 1 (seamless loop).

Rules for every cell:
- same camera, same scale, the body (head and torso) stays on the same spot in every cell, it does NOT travel
- the foot on the ground always touches the same baseline at the bottom of each cell, full body and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, no dust, no glow
```

### #B5 – HERO BASE HIT + KO (6 dec 2026) – referință = poza #B1 (sau un cadru din #B2 idle)
Mărime **1024x1024**, 4×4. Cadrele 1-4 = lovit (în joc când îl lovește un monstru), 5-16 = KO (cade pe spate, spre STÂNGA, departe de monștri; ultimul cadru rămâne pe ecran).
```
#B5 – HERO BASE ★1 – HIT + KO, 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference (use the side-view pose). Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, leather armor, one iron shoulder guard, short red cloak, plain steel longsword, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Facing RIGHT, side view (the enemy is on the right).
Frames:
1: ready stance with the sword in both hands in front (same as idle)
2: HIT – head and upper body snap backwards, eyes squeezed shut in pain, sword pushed back, cloak and scarf flying forward
3: recoil – small step back with one foot, body still leaning back
4: recovering – back to the ready stance of frame 1, gritting his teeth
5-6: heavy hit – he staggers backwards, knees bending, sword dropping low
7-8: he loses balance, falls backwards to the LEFT, one hand reaching back, sword slipping from his hand
9-10: back hits the ground, small bounce, legs lifted
11-12: lying on his back on the ground (head on the LEFT, feet on the RIGHT), sword on the ground next to him
13-16: lying still, eyes closed, only the cloak and scarf settle slowly (frame 16 = final pose that stays on screen)

Rules for every cell:
- same camera, same scale, the character's feet / body always touch the same baseline at the bottom of each cell
- the fallen body in frames 9-16 stays INSIDE the cell (lying flat, not cut off), centered on the same spot as the standing pose
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no blood, no effects, no glow, no stars
```

## #B6 – skill-ul eroului ★1 basic: WHIRLWIND SLASH (6 dec 2026) – 2 planșe (metoda: eroul pe verde, efectul pe negru)
Marius: „un mic skill de basic erou, ceva standard, ușor și fain”. Înlocuiește skill-ul care vine singur la câteva secunde (acum animația veche cu armura grea). 2 lovituri: cadrul 8 și cadrul 12. Referință: poza #B1 (eroul de bază). Mărime: **1024x1024** fiecare.

### #B6 – HERO BASE WHIRLWIND SLASH (eroul, verde)
```
#B6 – HERO BASE ★1 – SKILL "WHIRLWIND SLASH", 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference (use the side-view pose). Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, leather armor, one iron shoulder guard, short red cloak, plain steel longsword, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Facing RIGHT, side view (the enemy is on the right). One quick spinning sword combo with TWO hits.
Frames:
1-2: ready stance, sword in both hands in front (same as idle)
3-4: anticipation – he crouches low, twists his body back, sword held flat behind him at waist height
5-6: he steps forward and starts to spin, cloak and scarf swirling around him
7: mid-spin – we briefly see his back, sword flat and fully extended
8: HIT 1 – facing right again, sword sweeping horizontally in front of him at chest height, arm fully extended
9-10: he keeps turning, raises the sword high above his head with both hands
11: fast downward swing
12: HIT 2 – sword slammed down in front of him, body leaning forward, knees bent, cloak flying forward
13-14: he holds the pose for a moment, then straightens up
15-16: back to the ready stance of frame 1
Keep the motion readable: slow crouch, fast spin, clear poses on frames 8 and 12, smooth return.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body and the whole sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- NO slash trails, no wind, no sparks, no glow (the effect is a separate sheet)
```

### #B6-FX – WHIRLWIND SLASH efect (negru)
```
#B6-FX – WHIRLWIND SLASH – EFFECT SHEET, 16 frames
Style: polished painted 2D mobile RPG effect, glossy, bright, clean shapes, dark fantasy, matches a chibi-heroic sword fighter.

Create ONE effect sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom. ONLY the effect – no character, no sword.
Frames 1-8: a wide horizontal CRESCENT SLASH of steel-white light with a pale icy-blue edge, moving from left to right:
  1-2 thin sharp line appears on the left, 3-4 it grows into a big glowing crescent arc, 5 brightest and widest, 6-8 it breaks into small white wind streaks and fades out
Frames 9-16: a VERTICAL downward slash wave that hits the ground:
  9-10 thin bright line from top to bottom, 11-12 thick glowing arc + a small white shockwave on the ground with a few sparks and dust, 13-14 the shockwave spreads left and right, 15-16 fades out completely
Rules: effect centered in each cell, same scale, nothing cut off; pure flat black background (#000000), identical in all cells, no grid lines, no text, no numbers; no fire, no smoke clouds, no character.
```

## #C1 – HERO ★2 (noul Awakening) – CONCEPT (7 dec 2026) – referință `art/ref/C1_hero_s2_ref.jpg`
Marius: „trecem la eroul de 2 stele pentru Awakening”. Noul sistem Awakening (v0.290 l-a șters pe cel vechi): fiecare stea = altă înfățișare, refăcută după metoda nouă (concept → planșe 4×4). ★2 = un pas peste ★1 (piele) – oțel, încă FĂRĂ dragon / foc / aripi (rămân pentru ★3-★5). Mărime: **1536x1024**, fond verde. Din poza primită (→ `art/C1_hero_s2_concept.png`) fac apoi planșele #C2 idle, #C3 walk, #C4 attack, #C5 hit/KO, skill.
```
#C1 – HERO ★2 AWAKENING – CHARACTER CONCEPT SHEET
Style: polished painted 2D mobile RPG art, chibi-heroic proportions (head about 1/4 of the body), clean dark outlines, soft cel shading, glossy highlights, dark fantasy – exactly the same art style as the attached image.

Use the attached image for the character's identity: same face, same scar on the left cheek, same silver-white spiky hair, same glowing red eyes, same red scarf, same chibi proportions, same body size.
This is the SAME young hero one step stronger (★2 Awakening) – a trained knight, no longer a beginner. Upgrade his gear, keep it clean and readable:
- polished dark steel breastplate with thin silver trim, worn over the dark purple tunic
- TWO steel shoulder guards (left one a bit bigger), small red gem on each
- steel vambraces over dark gloves, a wide leather belt with a silver buckle
- dark trousers, steel knee guards, steel-plated boots
- red cloak to the knees, slightly torn at the bottom, thin silver edge
- a better longsword: bright steel blade with faint glowing red runes along the middle, silver cross-guard with one red gem, wrapped dark grip
- small amount of silver, very little gold
- NO helmet, NO crown, NO wings, NO fire, NO big aura, NO dragon parts

Layout: 3 full-body poses side by side – front 3/4 view, SIDE view facing RIGHT holding the sword in a ready fighting stance with both hands (this is the main pose for the animations, same stance as the attached image), back view with the sword on his back – plus a small face portrait in the top-right corner.
All three poses at the same scale, feet on the same baseline, full body inside the image, nothing cut off.
Background: plain flat pure green (#00FF00), no shadows, no text, no numbers, no grid lines.
```

## ✅ #C1 primit (7 dec 2026) → `art/C1_hero_s2_concept.png`

## #C2 – HERO ★2 IDLE (buclă) – referință `art/ref/C2_hero_s2_side_ref.jpg` (poza din mijloc din #C1) – 1024x1024
```
#C2 – HERO ★2 AWAKENING – IDLE (loop), 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference. Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: IDLE battle stance, facing RIGHT, side view, sword held in both hands in front, ready to fight (same stance as the attached image).
Frames:
1-4: slow breath in – chest and shoulders rise slightly, sword tip lifts a little
5-8: top of the breath – hair, scarf and cloak drift gently backwards
9-12: slow breath out – shoulders lower, sword tip lowers a little
13-16: back to the exact pose of frame 1 (the loop must be seamless: frame 16 flows into frame 1)
Movement is SMALL and soft (a few pixels), feet do NOT move.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body, cloak and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, only the soft red glow of the sword runes
```

## ✅ #C2 primit (7 dec 2026) → `art/sheets/C2_hero_s2_idle_16.png`

## #C3 – HERO ★2 WALK (buclă, pe loc, AMBELE picioare) – 1024x1024 – atașezi 2 poze: (1) `art/ref/C3_hero_s2_ref.jpg`, (2) `art/ref/C3_walk_pose_guide.png`
```
#C3 – HERO ★2 AWAKENING – WALK (loop), 16 frames, BOTH LEGS VISIBLE
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the first attached image.

Image 1 = the character. Do NOT redesign him: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.
Image 2 = POSE GUIDE for the legs and arms, frame by frame (blue = near leg and arm, dark gray = far leg and arm). Copy the leg and arm positions of each numbered cell exactly. Do not copy its colors or shapes – draw the real character.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: calm, confident WALK cycle IN PLACE (no forward travel), facing RIGHT, pure side view.
- The sword rests on his RIGHT shoulder (blade pointing up-back), held by one hand, so it never covers the legs.
- The FAR leg (the other side of the body) must be CLEARLY VISIBLE in EVERY frame: draw it slightly darker (in shadow) and behind the near leg, but never hidden behind the near leg or the cloak.
- The long cloak flows behind him and sways with each step, but it never covers the legs.
- The two legs move in opposite directions: when the near leg is forward, the far leg is back, and they cross each other in frames 1 and 9.
- The free arm swings opposite to the near leg. The body bobs slightly: lowest when both feet touch the ground, highest when one leg passes the other.
- Every frame is a different pose: no two frames are the same. Frame 16 flows smoothly into frame 1 (seamless loop).

Rules for every cell:
- same camera, same scale, the body (head and torso) stays on the same spot in every cell, it does NOT travel
- the foot on the ground always touches the same baseline at the bottom of each cell, full body, cloak and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, no dust, only the soft red glow of the sword runes
```

## #C4 – HERO ★2 BASIC ATTACK (impact pe cadrul 9) – referință `art/ref/C4_hero_s2_ref.jpg` – 1024x1024 (Marius: „trimite direct attack” – walk #C3 lăsat pentru mai târziu)
```
#C4 – HERO ★2 AWAKENING – BASIC ATTACK, 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference. Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: one strong diagonal sword SLASH, facing RIGHT, side view.
Frames:
1-2: ready stance, sword in both hands in front (same as the attached image)
3-6: anticipation (slow) – hero steps back a little, raises the sword high over his right shoulder, body twisted back, knees bent
7-8: fast swing – big step forward with the front foot, sword cuts from high-back down to low-front
9: IMPACT – sword fully extended forward and down, body leaning into the hit, cloak and scarf flying forward
10-12: follow-through – sword continues low behind the front leg, hero holds the pose for a moment
13-16: recovery – hero steps back and returns smoothly to the ready stance of frame 1
Keep the motion readable: slow wind-up, very fast strike, clear impact pose on frame 9, smooth return.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body, cloak and the whole sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- NO slash trail, no sparks, no big glow (only the soft red glow of the sword runes – the effect is added separately in the game)
```

## ✅ #C4 primit (7 dec 2026) → `art/sheets/C4_hero_s2_attack_16.png` (impact real pe cadrul 8-9). #C3 primit → `art/sheets/C3_hero_s2_walk_16.png` – Marius: „nu merge bine cu sabia” (sabia pe umăr arată ciudat) → #C3b.

## #C3b – HERO ★2 WALK cu sabia ca la idle – 1024x1024 – atașezi 2 poze: (1) `art/ref/C3_hero_s2_ref.jpg`, (2) `art/ref/C3_walk_pose_guide.png`
```
#C3b – HERO ★2 AWAKENING – WALK (loop), 16 frames, SWORD HELD LIKE IN IDLE
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the first attached image.

Image 1 = the character. Do NOT redesign him: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.
Image 2 = POSE GUIDE for the LEGS ONLY, frame by frame (blue = near leg, dark gray = far leg). Copy the leg positions of each numbered cell exactly. Ignore the arms of the guide. Do not copy its colors or shapes – draw the real character.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: steady, ready-to-fight WALK cycle IN PLACE (no forward travel), facing RIGHT, side view.
- He holds the sword EXACTLY like in image 1: both hands on the grip in front of his chest, blade pointing up and forward. The sword and hands stay in this grip in every frame and only move a little with the steps. The sword never goes on the shoulder or behind the head.
- The FAR leg must be CLEARLY VISIBLE in EVERY frame: slightly darker (in shadow) and behind the near leg, never hidden behind the near leg or the cloak.
- The two legs move in opposite directions and cross each other in frames 1 and 9.
- The long cloak flows behind him and sways with each step, but it never covers the legs.
- The body bobs slightly: lowest when both feet touch the ground, highest when one leg passes the other.
- Every frame is a different pose: no two frames are the same. Frame 16 flows smoothly into frame 1 (seamless loop).

Rules for every cell:
- same camera, same scale, the body (head and torso) stays on the same spot in every cell, it does NOT travel
- the foot on the ground always touches the same baseline at the bottom of each cell, full body, cloak and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, no dust, only the soft red glow of the sword runes
```

## #C6 – HERO ★2 skill CRIMSON WAVE (eroul, verde; unda vine separat pe negru, #C6-FX) – referință `art/ref/C4_hero_s2_ref.jpg` – 1024x1024 – unda pleacă pe cadrul 9
```
#C6 – HERO ★2 AWAKENING – SKILL "CRIMSON WAVE", 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference. Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: one wide HORIZONTAL sword sweep that releases a wave, facing RIGHT, side view.
Frames:
1-2: ready stance, sword in both hands in front (same as the attached image)
3-6: charge (slow) – he steps back with the back foot, lowers his body, pulls the sword back low behind his hip with both hands, blade pointing backwards; the red runes on the blade glow brighter frame by frame
7-8: fast sweep – big step forward with the front foot, the sword swings horizontally from behind to the front at chest height
9: RELEASE – sword fully extended straight forward at chest height, arms stretched, body leaning forward, cloak and scarf flying backwards (the wave leaves the blade here – it is drawn separately)
10-12: follow-through – he holds the extended pose, the rune glow on the blade slowly fades back to normal
13-16: recovery – he steps back and returns smoothly to the ready stance of frame 1
Keep the motion readable: slow charge, very fast sweep, clear release pose on frame 9, smooth return.

Rules for every cell:
- same camera, same scale, character centered on the same pivot point
- feet on the same baseline at the bottom of each cell, full body, cloak and the whole sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- NO wave, NO slash trail, no sparks: only the red glow of the sword runes (the wave is added separately in the game)
```

## ✅ #C6 primit (7 dec 2026) → `art/sheets/C6_hero_s2_crimson_wave_16.png` (unda pleacă pe cadrul 9). ✅ #C3b primit → `art/sheets/C3b_hero_s2_walk_16.png` (sabia ca la idle).

## #C6-FX – CRIMSON WAVE efectul (negru) – referință `art/ref/C6FX_glow_ref.jpg` (doar culoarea) – 1024x1024
Unda stă pe loc în celulă; jocul o mută spre dreapta peste monștri (pornește la cadrul 9 al eroului din vârful sabiei).
```
#C6-FX – CRIMSON WAVE – EFFECT ONLY, 16 frames
Style: polished painted 2D mobile RPG effect, glossy dark-fantasy magic, soft glow, clean shapes – the same red rune glow color as the sword in the attached image.

Draw ONLY the magic effect: NO character, NO sword, NO hands.
The effect: a tall crescent-shaped wave of crimson energy (like a big sword slash turned into a flying wave), curved like ")" and facing RIGHT, bright white-pink core, crimson-red edges, small glowing red rune symbols floating inside the wave, a few tiny red sparks trailing behind it on the left.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
The wave stays in the CENTER of each cell (it does NOT travel inside the sheet – the game moves it).
Frames:
1-3: birth – a thin bright horizontal slash line appears and quickly opens into the crescent
4: the crescent is fully formed (full size)
5-12: flying loop – the same crescent at the same size, the energy ripples, the runes flicker and the sparks behind it change a little each frame (frame 12 flows into frame 5)
13-16: fade – the wave breaks into red sparks and small rune pieces and disappears (frame 16 almost empty)

Rules for every cell:
- same camera, same scale, the wave centered on the same point in every cell, the full wave inside the cell, nothing cut off
- the wave is about 70% of the cell height, thin (about 25% of the cell width)
- plain flat pure black background (#000000), identical in all cells (the effect will be drawn with light blending), no grid lines, no text, no numbers
```

## #C3c – HERO ★2 WALK (Marius: „tot nu vedem piciorul din spate așa bine” la #C3b) – 1024x1024 – atașezi 2 poze: (1) `art/ref/C3_hero_s2_ref.jpg`, (2) `art/ref/C3c_walk_motion_ref.jpg` (mersul ★1 #B3b, unde ambele picioare se văd)
```
#C3c – HERO ★2 AWAKENING – WALK (loop), 16 frames, BOTH LEGS ALWAYS SEPARATE
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the first attached image.

Image 1 = the character. Do NOT redesign him: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.
Image 2 = MOTION REFERENCE: a walk sheet of the same hero in lighter armor where BOTH legs are clearly visible in every frame. Copy its LEG motion frame by frame (same leg positions, same stride length, same rhythm). Do NOT copy its armor, cloak or sword pose.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Animation: steady, ready-to-fight WALK cycle IN PLACE (no forward travel), facing RIGHT, side view turned very slightly toward the viewer so both legs are seen.
- He holds the sword like in image 1: both hands on the grip in front of his chest, blade pointing up and forward. The sword never goes on the shoulder.
- THE FAR LEG (behind) MUST BE CLEARLY VISIBLE IN ALL 16 FRAMES: draw it a bit darker (in shadow), with its boot and knee guard fully visible. The two legs are apart (one forward, one back) in every frame and only cross briefly in frames 1 and 9. Never stack the two legs on top of each other.
- Long, even strides in BOTH halves of the cycle: frames 1-8 = step with the near leg, frames 9-16 = the same step with the far leg, same stride length (no small steps, no limping).
- The cloak stays BEHIND his back and above the knees of the far leg, it never covers the legs.
- The body bobs slightly. Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).

Rules for every cell:
- same camera, same scale, the head and torso stay on the same spot in every cell, it does NOT travel
- the foot on the ground always touches the same baseline at the bottom of each cell, full body, cloak and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no effects, no dust, only the soft red glow of the sword runes
```

## ✅ #C6-FX primit (7 dec 2026) ca GIF → `art/sheets/C6FX_crimson_wave_16.gif` / `.png`

## #C5 – HERO ★2 HIT + KO – referință `art/ref/C5_hero_s2_ref.jpg` – 1024x1024
```
#C5 – HERO ★2 AWAKENING – HIT + KO, 16 frames
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the attached image.

Use the attached image as the exact character reference. Do NOT redesign the character: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards and boots, long torn red cloak, steel longsword with glowing red runes, same chibi proportions in every frame.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom.
Facing RIGHT, side view (the enemy is on the right).
Frames:
1: ready stance with the sword in both hands in front (same as the attached image)
2: HIT – head and upper body snap backwards, eyes squeezed shut in pain, sword pushed back, cloak and scarf flying forward
3: recoil – small step back with one foot, body still leaning back
4: recovering – back to the ready stance of frame 1, gritting his teeth
5-6: heavy hit – he staggers backwards, knees bending, sword dropping low
7-8: he loses balance, falls backwards to the LEFT, one hand reaching back, sword slipping from his hand
9-10: back hits the ground, small bounce, legs lifted
11-12: lying on his back on the ground (head on the LEFT, feet on the RIGHT), sword on the ground next to him, the rune glow fades out
13-16: lying still, eyes closed, only the cloak and scarf settle slowly (frame 16 = final pose that stays on screen)

Rules for every cell:
- same camera, same scale, the character's feet / body always touch the same baseline at the bottom of each cell
- the fallen body in frames 9-16 stays INSIDE the cell (lying flat, not cut off), centered on the same spot as the standing pose
- plain flat pure green background (#00FF00), identical in all cells, no grid lines, no text, no numbers, no shadows
- no blood, no effects, no stars, only the soft red glow of the sword runes (fading out after the fall)
```

## #C3d – HERO ★2 WALK cu ghid nou (Marius: „alt prompt cu altă poză de referință, nu reușește”) – 1024x1024 – atașezi: (1) `art/ref/C3_hero_s2_ref.jpg`, (2) `art/ref/C3d_walk_pose_guide.jpg` (eroul ★2 real cu picioare desenate: deschis = piciorul din față, ÎNCHIS = cel din spate; generat cu `tools/make_walk_guide_c3d.py`)
```
#C3d – HERO ★2 AWAKENING – WALK (loop), 16 frames – FOLLOW THE POSE GUIDE
Style: polished painted 2D mobile RPG art, chibi-heroic proportions, clean dark outlines, soft cel shading, dark fantasy – exactly like the first attached image.

Image 1 = the real character. Do NOT redesign him: same face, scar, silver hair, red eyes, red scarf, steel breastplate, two steel shoulder guards with red gems, steel knee guards with red gems, steel-plated boots, long torn red cloak, steel longsword with glowing red runes.
Image 2 = POSE GUIDE, 16 numbered cells. The upper body is already the real hero. The legs are simple shapes: the LIGHT GRAY leg is his near leg, the DARK GRAY leg is his far leg. Redraw each cell as the real hero with his real armored legs in EXACTLY the leg positions of the guide: same angles, same knee bends, same feet positions, same order 1 to 16. Draw the far leg in his real armor but a bit darker (in shadow) – it must stay visible like in the guide.

Create ONE sprite sheet: a 4x4 grid (16 frames), all cells the same size, read left to right, top to bottom, facing RIGHT, side view, walking IN PLACE.
- Upper body, head and sword grip like in the guide in every frame (both hands on the grip in front of the chest, blade up). Only a small bob.
- The cloak hangs behind his back and sways a little; it must NOT cover the legs.
- Frame 16 flows smoothly into frame 1 (seamless loop).

Rules for every cell:
- same camera, same scale, the head and torso on the same spot in every cell
- the foot on the ground touches the same baseline at the bottom of each cell, full body, cloak and sword inside the cell, nothing cut off
- plain flat pure green background (#00FF00), no grid lines, no text, no numbers, no shadows, no simple shapes left from the guide
- no effects, no dust, only the soft red glow of the sword runes
```

## ✅ #C5 primit (7 dec 2026) → `art/sheets/C5_hero_s2_hit_ko_16.png` (cadrul 1 cu sabia orizontală ≠ idle → în joc pornește de la cadrul 2; căderea și KO bune, corpul întreg în celulă).

## #C6-FX (v2) – CRIMSON WAVE efectul, PNG mare (prima dată ChatGPT a dat GIF de 309 px) – referință `art/ref/C6FX_glow_ref.jpg` – 1024x1024
```
#C6-FX – CRIMSON WAVE – EFFECT ONLY – ONE still PNG image (a sprite sheet), NOT a GIF, NOT an animation, NOT a video
Make ONE single still image of 1024x1024 pixels that shows all 16 frames at once, side by side, in a 4x4 grid. Do NOT animate it and do NOT export a GIF.

Style: polished painted 2D mobile RPG effect, glossy dark-fantasy magic, soft glow, clean shapes – the same red rune glow color as the sword in the attached image.

Draw ONLY the magic effect: NO character, NO sword, NO hands.
The effect: a tall crescent-shaped wave of crimson energy (like a big sword slash turned into a flying wave), curved like ")" and facing RIGHT, bright white-pink core, crimson-red edges, small glowing red rune symbols floating inside the wave, a few tiny red sparks trailing behind it on the left.

The 16 cells, read left to right, top to bottom. The wave stays in the CENTER of each cell (it does NOT travel inside the sheet – the game moves it).
1-3: birth – a thin bright horizontal slash line appears and quickly opens into the crescent
4: the crescent is fully formed (full size)
5-12: flying loop – the same crescent at the same size, the energy ripples, the runes flicker and the sparks behind it change a little each frame (frame 12 flows into frame 5)
13-16: fade – the wave breaks into red sparks and small rune pieces and disappears (frame 16 almost empty)

Rules for every cell:
- all 16 cells the same size (256x256), same camera, same scale, the wave centered on the same point in every cell, the full wave inside its cell, nothing cut off
- the wave is about 70% of the cell height, thin (about 25% of the cell width)
- plain flat pure black background (#000000), identical in all cells (the effect will be drawn with light blending), no grid lines, no text, no numbers
```
