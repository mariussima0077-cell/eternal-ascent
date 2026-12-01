# Petul Eternal Ascent – refăcut de la zero (1 dec 2026)

Cerut de Marius (1 dec): „trebuie refăcut petul – ca la Torque Empire: pagină, animații, atac, tot”.
Metoda de la Torque / eroul nostru (`PROMPTS_HERO.md`): întâi CONCEPT, apoi planșele pe rând, un prompt odată, poza de referință numerotată în `art/ref/`, pozele lui în `art/pet/`.

## Acum în joc (vechi, pixel-art mic)
- 4 forme (`PET_FORMS` în index.html): Moonlight Pup (Lv.1) → Lunar Wolf (Lv.50) → Moon Guardian (Lv.100) → Celestial Moon Wolf (Lv.150), max Lv.300.
- Planșe `assets/pet1..4_sheet.webp` = 16 cadre pe un rând (idle 2-4, walk 2-4, attack 4, skill 4-7).
- Skilluri: MOON CLAW (zgârie monstrul din față, % din ATK), LUNAR BARRIER (urlă la lună → scut % din HP), BOND (+ATK/HP erou), + pasive la forma 2/3/4 (lovește și al 2-lea monstru, vindecare, 20 % lovitură ×3).
- Pagina PETS (`renderPets`, poza `u-pet…`), pagina PET SKILLS (`openPetSkills`), fereastra NEW PET (`pet_poster`).

## Planul (forma 1 întâi, apoi formele 2-4 la fel)
#P1 concept → #P2 idle → #P3 run → #P4 atac MOON CLAW → #P5 skill LUNAR BARRIER (urletul) → #P6 efectul gheare pe monstru (negru) → #P7 efectul scutului pe erou (negru) → #P8 iconițe skilluri → #P9 pagina PETS nouă → #P10 pagina PET SKILLS → #P11 poster NEW PET → apoi forma 2, 3, 4.
Mecanica (damage, scut, niveluri) rămâne; se schimbă desenul, animațiile, efectele și paginile.

## #P1 – PET CONCEPT Moonlight Pup (trimis 1 dec) – referință `art/ref/P1_pet_concept_ref.jpg`
Mărime: 1536x1024 (3 poze). În joc petul are ~60 % din înălțimea eroului.
✅ Poza #P1 primită (`art/pet/P1_pet_concept.png`): poza 1 = stă gata de luptă spre dreapta (**referința pentru toate animațiile formei 1**), 2 = așezat, 3 = urlă la lună (bun pentru skill).

Descrierea petului (la fel în toate prompturile): „small cute but brave chibi wolf pup, silver-white and pale lavender-grey fur, big glowing light-blue eyes, glowing blue crescent-moon mark on the forehead, blue glowing swirl marks on the body, big fluffy tail with glowing blue tips, ears with blue glowing inside, gold ornate collar with a big blue diamond crystal”.

## #P2 – PET IDLE (trimis 1 dec) – referință `art/ref/P2_pet_idle_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond verde, spre DREAPTA, poza 1 din concept, buclă de respirație (8 = ca 1), picioarele pe aceeași linie.
✅ Poza #P2 primită ca GIF animat 380×508, 8 cadre (`art/pet/P2_pet_idle.gif`) → cadrele în `art/pet/f1_idle/0-7.png` (picioarele la y≈406, calitatea bună).

## #P3 – PET RUN (trimis 1 dec) – referință `art/ref/P3_pet_run_ref.jpg`
1536x1024, 4×2 cadre de 384×512, spre DREAPTA, galop pe loc (buclă), aceeași mărime ca idle.
✅ Poza #P3 primită (`art/pet/P3_pet_run.png`) → `tools/cut_sheet.py` 4×2 → ×1,06 (cât idle) → `art/pet/f1_run/0-7.png` (celule 384×512, picioarele la y=407, nasul la x≈346 ca la idle), previzualizare `art/pet/f1_run_preview.gif`. Idle: verdele scos cu `tools/key_green.py`, cadrele puse în celule 384×512.

## #P4 – PET ATTACK „MOON CLAW” (trimis 1 dec) – referință `art/ref/P4_pet_attack_ref.jpg`
1536x1024, 4×2 cadre de 384×512, spre DREAPTA: ghemuit → trage înapoi → SALT → ZGÂRIETURA (IMPACT cadrul 4) → continuă → aterizează → pas înapoi → 8 = idle. Urmele albastre ale ghearelor doar lângă labă, în celula lui (efectul mare pe monstru = #P6, separat pe negru). În joc: `A.attack`, `hit` = cadrul 4.
✅ Poza #P4 primită (`art/pet/P4_pet_attack.png`) → 4×2, ×1,04 (cadrul 8 = cât idle) → `art/pet/f1_atk/0-7.png`, previzualizare `art/pet/f1_atk_preview.gif`. IMPACT = cadrul 4 (index 3, ghearele albastre lângă labă).

## #P5 – PET SKILL „LUNAR BARRIER” (urletul) (trimis 1 dec) – referință `art/ref/P5_pet_skill_ref.jpg`
1536x1024, 4×2 cadre de 384×512, spre DREAPTA: gata → se lasă pe spate → capul sus → urlet → URLET MAX (cadrul 5 = scutul pe erou) → lumina scade → capul jos → 8 = idle. Lumina albastră a lunii doar lângă pui (scutul mare pe erou = #P7 separat pe negru). În joc: `A.skill`, `sk` = cadrul 5.
✅ Poza #P5 primită (`art/pet/P5_pet_skill.png`) → 4×2, ×1,04 → `art/pet/f1_skill/0-7.png`.

## ✅✅ v0.77.0 (1 dec): Moonlight Pup NOU în joc
`assets/pet1_f1.webp` = 32 cadre pe un rând (celule 230×262 = celula 384×436 ×0,6): idle 0-7, run 8-15, atac 16-23 (hit = cadrul 4), skill 24-31 (scutul la cadrul 5). `PET_FORMS[0]`: `nf:32`, `foot:.094`, `D` = durate proprii (idle .14, walk .07, attack .07, skill .11), `pv` = cadrele arătate pe pagina PETS (idle + urlet). Codul citește acum numărul de cadre al fiecărei forme (`petNF`, `petDur`) – formele 2-4 merg cu planșele vechi (16 cadre) până le refacem.
Testat pe telefon 360 px: petul lângă erou (~65 % din înălțimea lui), merge, atacă, urlă; pagina PETS îl arată animat. 0 erori.
De reparat la pagina nouă (#P9): textul de jos zice „Lv.30, Lv.60, Lv.100”, dar formele sunt la Lv.50/100/150.

## Urmează: #P6 efectul MOON CLAW pe monstru (fond negru)
⚠️ v0.76.0 a ieșit cu un conflict (2 chaturi au urcat în același timp) → reparat în **v0.77.0** câteva minute mai târziu. Regula: `git pull` imediat înainte de `tools/build.py` și se ia versiunea următoare celei de pe `main`.

## #P6 – PET FX „MOON CLAW” pe monstru (trimis 1 dec) – referință `art/ref/P6_pet_clawfx_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond NEGRU, doar lumină: scânteie → prima zgârietură → 3 zgârieturi → FLASH (cadrul 4 = damage) → se sparg în cioburi → dispar. Culoarea = ghearele din atac (albastru-alb). În joc: desenat PE MONSTRU la fiecare MOON CLAW (ca efectul ultimate-ului eroului), negru → transparent.
✅ Poza #P6 primită (`art/pet/P6_pet_clawfx.png`; rândul de jos coborât 40 px ca să stea pe același centru → `P6_pet_clawfx_aligned.png`) → `tools/fx_black.py` (negru → transparent, ×0,5) → `assets/fx_petclaw.webp` (4×2, 192×256).
✅✅ **v0.80.0:** MOON CLAW desenat PE fiecare monstru lovit de pet (`PETFX`, `petFxOn`, centrul monstrului, înălțime 1,05× monstrul), damage-ul apare la flash (cadrul 4). Grafică LOW = fără efect. Formele 2-4 fără efect până le refacem.

## #P7 – PET FX „LUNAR BARRIER” scutul pe EROU (trimis 1 dec) – referință `art/ref/P7_pet_barrierfx_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond NEGRU, doar lumină: luna apare → lumina cade → cerc de rune pe jos → DOMUL se formează → DOM MAX (cadrul 5 = scutul pornește) → strălucește → se stinge → scântei. Pe erou, la fiecare LUNAR BARRIER.
✅ Poza #P7 primită (`art/pet/P7_pet_barrierfx.png`; rândul de jos coborât 62 px pe linia pământului → `_aligned`) → `assets/fx_petbarrier.webp` (4×2, 192×256).
✅✅ **v0.81.0:** LUNAR BARRIER – domul pe erou (`PETSH`, `petShFx`: centrul eroului, înălțime 1,42× eroul, pământul domului la picioarele lui), scutul (+ vindecarea) pornește la cadrul 5 (`petBarrier0`). Efectele petului cu `mix-blend-mode:screen` (lumină, nu întunecă eroul). ⚠️ Celălalt chat a urcat și el un „v0.80.0” după al meu → v0.81.0 le conține pe amândouă.

## #P8 – PET SKILL ICONS (trimis 1 dec) – referință `art/ref/P8_pet_icons_ref.jpg`
1536x1024, 3×2 iconițe de 512×512 pe verde, ramă rotundă aurie: 1 MOON CLAW, 2 LUNAR BARRIER, 3 MOON BOND (+ATK/HP), 4 TWIN CLAW (lovește și al 2-lea monstru, forma 2), 5 MOONLIGHT HEAL (vindecare, forma 3), 6 STAR CLAW (20 % ×3, forma 4). Pentru pagina PET SKILLS nouă și pagina PETS.
✅ Poza #P8 primită (`art/pet/P8_pet_icons.png`) → verdele scos doar în jurul ramelor (lumina verde de la HEAL rămâne) → `assets/ui/pet/psk_claw|barrier|bond|twin|heal|star.webp` (160×160). Numele din joc rămân: MOON CLAW, LUNAR BARRIER, MOONBOND, TWIN FANG, GUARDIAN LIGHT, CELESTIAL JUDGMENT.
Pagina PET SKILLS de acum = o poză veche cu rânduri desenate (nume + „LV.30/60/100” greșite, spații mari) → o refacem.

## #P9 – PET SKILLS page, fundal (trimis 1 dec) – referință `art/ref/P9_pet_skills_page_ref.jpg`
1024x1536 portret, stilul paginii PETS (cristale albastru-mov, rame aurii): titlu „PET SKILLS” sus, loc pentru X roșu dreapta sus, 6 rânduri GOALE identice, egal distanțate, fiecare cu un loc rotund gol în stânga (acolo pun iconițele #P8); numele, textul, nivelul și lacătul le scrie jocul.
✅ Poza #P9 primită (`art/pet/P9_pet_skills_page.png` → `assets/ui/pet/psk_page.webp`, 1024×1536).
✅✅ **v0.87.0 (1 dec): PET SKILLS nouă** – fundalul lui Marius + cele 6 iconițe #P8 în locurile rotunde; jocul scrie numele, eticheta (BASIC / SKILL / PASSIVE), textul cu cifrele reale și lacătul LV.50/100/150 (rândurile închise gri). Centrele rândurilor: 333/514/696/877/1059/1240 din 1536. Pagina nu se mai „întinde” (scoasă din `STRETCH`). Clase `psk-*` noi (atenție: `.lock`, `.ps`, `small` au deja stiluri globale în joc).
**Pagina PETS:** textul din bannerul de jos era desenat greșit („Lv.30, Lv.60, Lv.100”) → șters din poză (`assets/ui/pet_bg2.webp`, originalul în `art/ui_orig/pet_bg2_orig.webp`) și scris de joc cu nivelurile reale (`pz-tip`: Lv.50, Lv.100, Lv.150).

## Urmează: formele 2-4 (Lunar Wolf Lv.50, Moon Guardian Lv.100, Celestial Moon Wolf Lv.150) – #P10 concept, apoi idle/run/atac/skill pentru fiecare, ca la forma 1. Apoi posterul NEW PET.

## #P10 – PET EVOLUTIONS concept, formele 2-4 (trimis 1 dec) – referință `art/ref/P10_pet_forms_ref.jpg`
1536x1024, 3 lupi unul lângă altul spre DREAPTA, gata de luptă, pe verde: 2 LUNAR WOLF (Lv.50, lup tânăr), 3 MOON GUARDIAN (Lv.100, mare, aripi), 4 CELESTIAL MOON WOLF (Lv.150, final, aureolă). Același stil ca forma 1, fiecare mai mare și mai impresionant.
✅ Poza #P10 primită (`art/pet/P10_pet_forms_concept.png`): stânga = forma 2 LUNAR WOLF (fără aripi, umeri aurii), mijloc = forma 3 MOON GUARDIAN (aripi de cristal, coroniță), dreapta = forma 4 CELESTIAL MOON WOLF (aureolă cu lună, aripi mari, coada ca o cometă).

## Forma 2 LUNAR WOLF – aceeași ordine ca la forma 1: #P11 idle → #P12 run → #P13 atac → #P14 urlet (efectele #P6/#P7 și iconițele rămân aceleași)
Descriere: „young silver-white wolf (taller and leaner than the pup), glowing light-blue eyes, glowing blue crescent-moon mark on the forehead, blue glowing swirl marks, big fluffy tail with glowing blue tips, gold shoulder armor with a big blue diamond crystal on the chest”.
### #P11 – LUNAR WOLF IDLE (trimis 1 dec) – referință `art/ref/P11_wolf_idle_ref.jpg`
1536x1024, 4×2 cadre de 384×512, spre DREAPTA, buclă de respirație.
✅ Poza #P11 primită (`art/pet/P11_wolf_idle.png`) → `art/pet/f2_idle/0-7.png` (`tools/pet_place.py`, mărime 1:1, picioarele la 407; lupul e ~4 % mai înalt decât puiul în celulă, în joc îl facem mai mare cu `h`).
### #P12 – LUNAR WOLF RUN (trimis 1 dec) – referință `art/ref/P12_wolf_run_ref.jpg`
1536x1024, 4×2 cadre de 384×512, galop pe loc spre DREAPTA (ca #P3 la pui).
✅ Poza #P12 primită (`art/pet/P12_wolf_run.png`) → ×1,04 → `art/pet/f2_run/0-7.png` (lupul din run e desenat puțin mai scund/chibi, capul cât la idle).
### #P13 – LUNAR WOLF ATTACK (trimis 1 dec) – referință `art/ref/P13_wolf_attack_ref.jpg`
Ca #P4: ghemuit → înapoi → SALT → ZGÂRIETURA (cadrul 4) → … → 8 = idle.
✅ Poza #P13 primită (`art/pet/P13_wolf_attack.png`) → ×1,06, mutat 10 px spre stânga ca saltul și ghearele să încapă → `art/pet/f2_atk/0-7.png`. IMPACT = cadrul 4.
### #P14 – LUNAR WOLF SKILL „LUNAR BARRIER” (trimis 1 dec) – referință `art/ref/P14_wolf_skill_ref.jpg`
Ca #P5: urlet, URLET MAX la cadrul 5, 8 = idle.
✅ Poza #P14 primită (`art/pet/P14_wolf_skill.png`) → ×1,03 → `art/pet/f2_skill/0-7.png`.
✅✅ **v0.95.0 (1 dec): LUNAR WOLF nou în joc (forma 2, Lv.50)** – `assets/pet2_f2.webp` (32 cadre, ca la forma 1), `PET_FORMS[1]`: `h:.74` (mai mare decât puiul .66), aceleași durate; efectele MOON CLAW + domul LUNAR BARRIER și pentru forma 2 (`PETFX[1]`, `PETSH[1]`). Testat cu Lv.60 forma 2: luptă + pagina PETS (Lunar Wolf animat, miniatura Lv.50 nouă) – 0 erori.

## Forma 3 MOON GUARDIAN – #P15 idle → #P16 run → #P17 atac → #P18 urlet
Descriere: „big proud silver-white wolf with two large glowing crystal-blue feather wings, gold chest armor with a large blue crystal, small gold crown-like crest on the head, glowing light-blue eyes, blue crescent-moon mark on the forehead, blue glowing swirl marks, long flowing tail with glowing blue tips”. Aripile sunt late → celule tot 384×512, dar lupul puțin mai mic în celulă ca aripile să încapă.
✅ Poza #P15 primită (`art/pet/P15_guardian_idle.png`) → 1:1 → `art/pet/f3_idle/0-7.png` (corpul ~283 px cu aripi, mai mic în celulă – în joc îl mărim cu `h`).
### #P16 – MOON GUARDIAN RUN (trimis 1 dec) – referință `art/ref/P16_guardian_run_ref.jpg`
✅ Poza #P16 primită (`art/pet/P16_guardian_run.png`) → 1:1 → `art/pet/f3_run/0-7.png`.
### #P17 – MOON GUARDIAN ATTACK (trimis 1 dec) – referință `art/ref/P17_guardian_attack_ref.jpg`
✅ Poza #P17 primită (`art/pet/P17_guardian_attack.png`) → ×0,97 → `art/pet/f3_atk/0-7.png`.
### #P18 – MOON GUARDIAN SKILL „LUNAR BARRIER” (trimis 1 dec) – referință `art/ref/P18_guardian_skill_ref.jpg`
Ca #P5/#P14 + aripile larg deschise la URLET MAX și o strălucire albastru-verde (de la forma 3 scutul și vindecă – GUARDIAN LIGHT).
✅ Poza #P18 primită (`art/pet/P18_guardian_skill.png`) → 1:1 → `art/pet/f3_skill/0-7.png`.
✅✅ **v0.103.0 (1 dec): MOON GUARDIAN nou în joc (forma 3, Lv.100)** – `assets/pet3_f3.webp` (32 cadre), `PET_FORMS[2]` `h:.95` (aripile îl fac mai mic în celulă), efectele și pentru forma 3 (`PETFX[2]`, `PETSH[2]`). Testat Lv.110 forma 3: luptă + pagina PETS – 0 erori.

## Forma 4 CELESTIAL MOON WOLF – #P19 idle → #P20 run → #P21 atac → #P22 urlet
Descriere: „majestic silver-white wolf, final form: large crystal-blue and purple feather wings, a floating golden halo ring with a glowing crescent moon behind its head, starlight sparkles in its fur, rich gold armor with blue gems on chest, shoulders and legs, glowing light-blue eyes, blue crescent-moon mark on the forehead, long glowing comet-like tail”. Cel mai lat → lupul și mai mic în celulă.
✅ Poza #P19 primită (`art/pet/P19_celestial_idle.png`) → 1:1 → `art/pet/f4_idle/0-7.png`.
### #P20 – CELESTIAL MOON WOLF RUN (trimis 1 dec) – referință `art/ref/P20_celestial_run_ref.jpg`
✅ Poza #P20 primită (`art/pet/P20_celestial_run.png`) → ×0,96 → `art/pet/f4_run/0-7.png`.
### #P21 – CELESTIAL ATTACK (trimis 1 dec) – referință `art/ref/P21_celestial_attack_ref.jpg`
Ca #P17 + o stea aurie mică la impact (forma 4 are STAR CLAW / CELESTIAL JUDGMENT: 20 % lovitură ×3).
✅ Poza #P21 primită (`art/pet/P21_celestial_attack.png`; rândurile planșei aveau linii de pământ diferite: sus 420, jos 391 → aliniate separat) → `art/pet/f4_atk/0-7.png`.
### #P22 – CELESTIAL SKILL „LUNAR BARRIER” (trimis 1 dec) – referință `art/ref/P22_celestial_skill_ref.jpg`
✅ Poza #P22 primită (`art/pet/P22_celestial_skill.png`; rândurile cu pământ diferit + lupul așezat din rândul 2 mutat ~25 px spre dreapta → aliniate) → ×0,92 → `art/pet/f4_skill/0-7.png`.
✅✅ **v0.112.0 (1 dec): CELESTIAL MOON WOLF nou în joc (forma 4, Lv.150)** – `assets/pet4_f4.webp`, `PET_FORMS[3]` `h:1.08`, efectele `PETFX[3]`/`PETSH[3]`. **Toate cele 4 forme ale petului sunt acum pozele lui Marius.** Planșele vechi `assets/pet1..4_sheet.webp` nu mai sunt folosite.

## Urmează: #P23 posterul NEW PET (fereastra la deblocarea petului, `u-pet_poster`) – ultimul pas al petului.
### #P23 – NEW PET poster (trimis 1 dec) – referință `art/ref/P23_pet_poster_ref.jpg`
1536x1024. Același aranjament ca posterul vechi (`assets/ui/pet_poster.webp`, 1152×768: puiul mare + „Moonlight Pup / First Pet” + rândul Evolution), dar cu lupii noi și nivelurile corecte Lv.1 / Lv.50 / Lv.100 / Lv.150 (posterul vechi zice greșit Lv.30/60/100).
✅ Poza #P23 primită (`art/pet/P23_pet_poster.png`, texte corecte Lv.1/50/100/150) → `assets/ui/pet_poster.webp` (1152×768, originalul vechi în `art/ui_orig/pet_poster_orig.webp`).
✅✅ **v0.114.0 (1 dec): posterul NEW PET nou. PETUL E GATA COMPLET** – 4 forme (idle/run/atac/urlet, câte 8 cadre), efectul MOON CLAW pe monștri, domul LUNAR BARRIER pe erou, iconițele skillurilor, pagina PET SKILLS nouă, textul corect pe pagina PETS, posterul NEW PET.
Ce mai rămâne vechi pe pagina PETS: fundalul paginii (`pet_bg2`, poza veche dar corectă) – de refăcut doar dacă Marius vrea.

## PAGINA PETS – remake total (1 dec, Marius: „scoate amândouă și vezi dacă putem reface mai fain pagina”)
✅ **v0.125.0:** **PET COLLECTION scos** cu tot sistemul (ca DRONE HANGAR în v0.124.0): `openCp`/`cpTeaser` nu mai fac nimic, `cpActive` = null (niciun însoțitor de colecție în luptă), `cpBonus` = fără bonus, `cpAlert` = false, butonul `.cpopen` nu mai apare. Codul rămâne (oprit), salvările nu se strică.
Coloana **MY PETS (1/10) / MORE PETS SOON / UNLOCK SLOT** și filele INFO/UPGRADE/EVOLVE/SKILLS sunt DESENATE în fundalul vechi `pet_bg2` → dispar abia cu fundalul nou (#P24).
Planul paginii noi (ca pagina DRONES #D2, aceeași structură): titlu + X, vitrina mare cu petul pe piedestal (săgeți < > pentru forme, placa nume + stele), rândul EVOLUȚIEI (4 sloturi rotunde), bara de nivel + statistici, UPGRADE (stânga) + EVOLVE (dreapta), buton lat PET SKILLS (deschide pagina PET SKILLS) + contorul PET ESSENCE. Fără file, fără coloana MY PETS.

### #P24 – PET PAGE nouă PE TOT ECRANUL (trimis 1 dec) – referință `art/ref/P24_pet_page_ref.jpg` (`tools/make_ref_pet_page.py`)
Marius: „să iasă pe toată pagina”. ChatGPT dă doar 1024x1536, telefonul e ~9:19.5 → cerem pagina desenată ca un ecran de telefon înalt de ~708x1536 în mijlocul pozei, marginile stânga/dreapta negre (le tăiem). În joc: tăiat la ~708×1536 → `assets/ui/pet_bg3.webp`, întins pe tot ecranul (lățime 100 %, înălțime 100 %), `renderPets()` rescris pe noile plăci. Înlocuiește `pet_bg2` (cu MY PETS și filele desenate în el).
```
#P24 PET PAGE – Eternal Ascent. Mobile game UI full-screen background, follow the attached layout sketch exactly (same plates, same positions). Image size 1024x1536, but the page itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside the page are plain pure black #000000 (they will be cut). The page fills its whole tall area from top to bottom, no empty space above or below.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep midnight-blue and purple stone frames with silver and gold trim, small glowing blue moon crystals and crescent moon ornaments, matching a celestial moon wolf pet. Top: wide ornate title plate with a wolf paw and crescent moon emblem, small round X close button on its right. Center: big tall showcase window – moonlit night sky with a huge glowing full moon, a forest of glowing blue crystals, and a glowing silver-blue round pedestal at the bottom (no animal, the pet is added by code); a small name plate at the top of the showcase; small round arrow buttons < and > on the left and right sides. Below: an evolution row of 4 round slot frames joined by a thin gold line, then a wide level bar plate, then 2 panels side by side (left UPGRADE panel with a large gold button and a small MAX button at its bottom, right EVOLVE panel with a large button at its bottom), at the very bottom a wide button plate on the left and a smaller counter plate on the right.
IMPORTANT: ALL plates, buttons and slots EMPTY – no text, no numbers, no letters, no icons, no animals (the game adds them). Clean edges, high detail, no watermark.
```

✅ #P24 primit (`art/pet/P24_pet_page.png`, pagina între x 148–876) → tăiat → `assets/ui/pet_bg3.webp` 728×1536. **v0.127.0: pagina PETS nouă pe tot ecranul** – `renderPets()` rescris (clasa `.ps3`, elementele `.p3-*`, pozițiile în % din poză): titlul PETS, X, numele + stelele, petul animat pe piedestal (săgeți < >, formele blocate negre cu „EVOLVES AT LV.x”), rândul EVOLUȚIEI în cele 4 cercuri (apeși = vezi forma), bara Lv / ATK % / SHIELD %, UPGRADE (Lv » Lv, cost, UPGRADE + MAX), EVOLVE (cele 4 rânduri + butonul), PET SKILLS (deschide pagina skillurilor) și contorul PET ESSENCE. Fără file, fără MY PETS, fără sfatul de jos. `psBox` scos din `STRETCH`. `pet_bg2` nu mai e folosit.
