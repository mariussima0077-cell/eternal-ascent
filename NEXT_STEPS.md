## ✅ 7 dec 2026 – v0.293.0 LIVE pe `main` (Marius: „rămâne vechiul sistem de Awakening, doar că acum avem alți eroi refăcuți – go live”)
- Awakening cu stele REPUS (ce scosese v0.290): stelele ★1-★5, quests, SOUL TRIAL, bonusurile HP/ATK/DEF, efectele (bleed/burn, Wrath +25 %, Berserk +3 s, Indomitable), pagina AWAKENING din CHARACTER, aura. Hunk-urile din v0.290 care nu țin de Awakening (LOADING la dungeons, închiderea paginilor mari, `dgWarm`) au rămas.
- Înfățișarea = eroii refăcuți (`AWN_NEW`): ★0-★1 = eroul ★1 (`HERO_B1`), ★2-★5 = eroul ★2 (`HERO_S2`, skill CRIMSON WAVE) până vin planșele ★3-★5. Aripile vechi și PHOENIX JUDGEMENT (desenate pe eroul vechi) OPRITE (`awWingKind` → null, `phxOn` → false), textul ★5 fără Phoenix.
- SOUL TRIAL: umbra = eroul de acum în mov (`tools/make_shadow.py` → `assets/shadow_hero_b1t.webp` / `shadow_hero_s2t.webp`); `rivalT` merge și cu un singur atac. Pozele paginii `assets/ui/awn/hero_s1..5.webp` refăcute din foile noi (★3-★5 = ★2 deocamdată).
- Testat (emulare 360 px): cont nou (★1, 0 erori), salvare avansată: pagina AWAKENING, Soul Trial ★2 câștigat → eroul ★2 cu CRIMSON WAVE, ★5 vechi în save → eroul ★2, fără Phoenix, 0 erori JS; `lag_audit.py 12`: max 119 MB, 0 erori. (404 vechi `assets/ui/sh_brute.webp` – exista și înainte.)
- 🖼 Lipsesc: eroii ★3, ★4, ★5 (concept + planșe, ca la ★2), aripile noi (opțional), skill nou ★5.

## ✅ 7 dec 2026 – v0.292.0 LIVE pe `main` (Marius: „verifică la erou toate cadrele, câteodată mai mic, câteodată mai mare – ★1 și ★2 – refă și bagă pe live”)
- `tools/fix_hero_scale.py` (SIFT față de idle cadrul 1, ca `fixscale` de la golem): ★1 – mersul era desenat +4 % (×0,96), atacul −9 % (×1,10), WHIRLWIND −6 % (×1,065) + cadre izolate; ★2 – mers ×1,03, atac ×1,07 (cadrul 6 era −11 %), CRIMSON WAVE cadrele 10-12 (până la −13 %), hit/KO ×0,966. După corectare toate cadrele în ±5 % (zgomotul măsurătorii).
- Foile refăcute: `hero_b1.webp` → `hero_b1t.webp` (trim nou 75,80,247,225), `hero_b1_sk.webp`, `hero_s2t.webp` (67,76,258,235), `hero_s2_sk.webp`; `tools/apply_hero_skins.py` scrie în index.html cadrele, box-ul și HVIS_PRE.
- Eroul ★2 e în cod dar ASCUNS (se vede doar cu `index.html?hero=2`) până se decide deblocarea Awakening ★2.
- Testat (emulare 360 px): cont nou cap. 1 (eroul ★1, 0 erori JS), salvare avansată cap. 12 `lag_audit.py 12` – toate scenariile 94-101 MB (≤ 120), 0 erori JS; ★2 cu `?hero=2` (atac, CRIMSON WAVE 2 unde, hurt), 0 erori.
- Fișa Ember: neschimbată (doar corecție vizuală, nimic nou pentru jucători).
- ⏭ Awakening ★2: deblocare + bonus (de decis cu Marius).

## 🧪 7 dec 2026 – PREVIEW erou ★2 pe branch `preview-hero-s2` (NU e pe live; nimic nu schimbă salvarea)
- Marius la skill: varianta **A** (o lovitură, 2 unde). Unda #C6-FX primită ca PNG → `art/sheets/C6FX_crimson_wave_16.png` → `assets/fx_cwave.webp` (negrul = transparent).
- `tools/build_hero_s2.py` (pe modelul ★1): `assets/hero_s2t.webp` (idle 28 / walk 40 / attack / hurt din #C5 cadrele 2-4 / KO, 60 fps, fără margini: 26 MB decodați ca ★1) + `assets/hero_s2_sk.webp` (CRIMSON WAVE, 28 cadre, unda 1 pe cadrul 9, unda 2 pe 11).
- Cod: skin `HERO_S2` (după `HERO_B1`), `cwaveFx()` (unda zboară din sabie până după ultimul monstru, în spatele eroului, doar transform), damage-ul la 0,12 s după fiecare undă. **Se vede doar cu `index.html?hero=2`** (`S2PREV`) – jocul normal rămâne ★1.
- Testat (emulare, 360 px, salvare avansată cap. 8): idle / atac / skill cu 2 unde / hurt, 0 erori JS. Video: `tools/rec_hero_s2.py`.
- ⏭ De decis cu Marius: cum se deblochează ★2 în noul Awakening (quests / boss / resursă) și ce bonus dă → apoi butonul în CHARACTER (cercul AWAKENING „SOON”) și live.

## 🎨 7 dec 2026 – NOUL AWAKENING: eroul ★2 (Marius: „trecem la eroul de 2 stele pentru Awakening”)
- Pasul 1 = conceptul: prompt **#C1** în `PROMPTS_HERO.md`, referință `art/ref/C1_hero_s2_ref.jpg` (cadrul 1 din idle-ul ★1 #B2, mărit). ★2 = cavaler antrenat: platoșă de oțel, 2 umeri de oțel cu rubine mici, pelerină până la genunchi, sabie de oțel cu rune roșii. Fără dragon / foc / aripi (pentru ★3-★5).
- După poza #C1 (→ `art/C1_hero_s2_concept.png`): planșele 4×4 #C2 idle, #C3 walk (ambele picioare, ca #B3b), #C4 attack, #C5 hit/KO, apoi skill-ul. Apoi `sheet_anim.py` + `fixscale()` + 60 fps (`build_hero_b1.py` adaptat). Nimic în joc fără OK.
- De decis cu Marius: cum se deblochează ★2 (sistemul nou: quests / boss / resursă) și ce bonus dă.
- ✅ 7 dec: primit #C1 → `art/C1_hero_s2_concept.png` (platoșă de oțel, 2 umeri cu rubine, genunchiere, pelerină lungă ruptă, sabie cu rune roșii).
- Prompt **#C2 IDLE** dat, ref `art/ref/C2_hero_s2_side_ref.jpg`.
- ✅ 7 dec: primită `art/sheets/C2_hero_s2_idle_16.png` – verificată cu `sheet_anim.py`: tălpile fixe pe linia de sol, respiră ~7 px (înălțime 285–293 px), fără salturi de mărime. Cadrele 13-16 aproape identice (mică pauză la capăt). MP4 normal + încetinit ×4 trimise lui Marius.
- ✅ Marius: idle OK („Next”). Prompt **#C3 WALK** dat (2 poze: `art/ref/C3_hero_s2_ref.jpg` + `art/ref/C3_walk_pose_guide.png`).
- Marius: „trimite direct attack” → prompt **#C4 ATTACK** dat (ref `art/ref/C4_hero_s2_ref.jpg`, impact cadrul 9); #C3 walk rămâne pentru mai târziu (prompt + ghid gata).
- Marius: skill-ul ★2 trebuie să fie ALTUL decât la ★1 (nu WHIRLWIND SLASH) → ales **CRIMSON WAVE**: tăietură largă, din sabie pleacă o undă roșie de rune care trece prin toți monștrii din față. Planșe: #C6 eroul (verde) + #C6-FX unda (negru), după #C4 / #C5.
- ✅ 7 dec: primite #C4 attack (`art/sheets/C4_hero_s2_attack_16.png`, verificat: tălpile pe sol, impactul real pe cadrul 8-9, MP4 trimis) și #C3 walk (`C3_hero_s2_walk_16.png`) – Marius: mersul „nu merge bine cu sabia” → prompt **#C3b** (sabia ținută ca la idle, cu ambele mâini în față). Prompt **#C6 CRIMSON WAVE** (eroul) dat; #C6-FX (unda, negru) după ce vine #C6.
- ✅ 7 dec: primite #C6 CRIMSON WAVE eroul (`C6_hero_s2_crimson_wave_16.png`, verificat: încărcare 3-8, eliberare cadrul 9 cu sabia întinsă, revenire 13-16) și #C3b walk (`C3b_hero_s2_walk_16.png`, sabia ca la idle, `--anchor head`; a doua jumătate 9-16 are pași mai mici decât 1-8 → de văzut în MP4 dacă șchiopătează). Prompt **#C6-FX** (unda, negru, ref `art/ref/C6FX_glow_ref.jpg`) dat.
- Marius la #C3b: „tot nu vedem piciorul din spate așa bine” → prompt **#C3c** (ref 2 = mersul ★1 #B3b ca model de mișcare a picioarelor, `art/ref/C3c_walk_motion_ref.jpg`; pași egali în ambele jumătăți; pelerina deasupra genunchilor). Dacă ChatGPT nu reușește → Gemini.
- ✅ 7 dec: primit #C6-FX ca GIF (16 cadre, 309 px, 0,18 s/cadru) → `art/sheets/C6FX_crimson_wave_16.gif` + planșa 4×4 refăcută din el `C6FX_crimson_wave_16.png`. Desenul e bun (naștere 1-3, plin 4, buclă 5-12, se stinge 13-16). Rezoluție mică (GIF, 256 de culori) – cerut PNG-ul mare dacă există.
- Marius: și #C3c nu reușește → ghid nou **#C3d** (`art/ref/C3d_walk_pose_guide.jpg`: bustul real al eroului ★2 din idle + picioare desenate din cod pe un ciclu de mers, deschis = față, închis = spate; `tools/make_walk_guide_c3d.py`). De încercat și în Gemini.
- Prompt **#C5 HIT + KO** dat (ref `art/ref/C5_hero_s2_ref.jpg`).
- ✅ 7 dec: primit #C5 HIT + KO (`C5_hero_s2_hit_ko_16.png`): căderea + KO bune, corpul întreg în celulă; cadrul 1 are sabia orizontală (≠ idle) → în joc animația pornește de la cadrul 2. Prompt **#C6-FX v2** dat (PNG mare, „NOT a GIF”).
- ✅ 7 dec: primit #C3d walk (`C3d_hero_s2_walk_16.png`) – mult mai bine: piciorul din spate se vede în 12 din 16 cadre (în 5-6 și 13-14 picioarele trec unul pe lângă altul = normal), pași în ambele jumătăți, sabia ca la idle. Tăiat cu `--anchor head`. MP4 normal + ×4 trimise.
- 🖼 Lipsește: #C6-FX v2 PNG.

## ✅ 7 dec 2026 – v0.294.0 LIVE pe `main` (Marius: „Go live”) – goblinul #MV1 + STUN #FXST1
- #MV1 (mers goblin 4×4, `art/sheets/MV1_goblin_walk_16.png`) → `tools/mon_newanim.py goblin walk …` (nou: sheet_anim → aceeași mărime ca goblinul din joc prin SIFT + fixscale → celule HD 480×400 → `art/mon_hd/mon_goblin_v2.webp` = originalul + cadrele noi, originalul neatins; sursa ENEMY de dinainte de 60 fps în `art/mon_src.json`) → `smooth60_mon.build` → `apply_mon60.py`. Mersul: 16 cadre reale ×3 = 48 (înainte 8 cadre + intermediare cu fantome).
- `smooth60_mon.py`: intermediar FĂRĂ amestec când ar ieși fantomă (piciorul care apare dintr-un cadru în altul, `inter_safe`, prag 3,2× pixeli semi-transparenți) – la goblin trecerile 1→2 și 6→7.
- STUN #FXST1 (`art/fx3/FXST1_stun_16.png` → `tools/build_fx3.py` → `assets/fx3_stun.webp`, 4×4 de 200 px, negru → alfa): eroul = inelul de stele pe capul VIZIBIL (`heroVis`, pus la `stunHero`), monștrii (`gstun`) = `.gstfx` pe cap; cadrul se schimbă din bucla luptei (`stunFx`, 0,055 s, fără animație CSS infinită). Scoase punctele vechi + textul STUNNED + „✦ ✦”. FROZEN ascunde stelele (vine #FXFR1). Foaia decodată dinainte (`eaFxSheets`).
- Testat (emulare 360 px, salvare avansată): cap. 1 mers / stun erou + monștri, cap. 8, 0 erori; perf story ≈ ca pe main (zgomot).
- Fișa Ember: nu s-a schimbat nimic de gameplay (doar animații) – de completat la următorul update din repo-ul Torque Empire (acces de scriere refuzat în chatul ăsta).
- 🖼 Lipsesc: #MV2–#MV15, #FXFR1–#FXBD1.

## 🖼 7 dec 2026 – claritatea monștrilor 60 fps verificată + prompturi noi (nimic schimbat în joc)
- Marius: „vezi care monștri au pierdut din claritate la 60 fps, dă-mi alte prompturi; trebuie animații pentru stun etc.”.
- Verificat (`tools/mon_clarity.py` + cadru cu cadru, `art/ref/MV_compare.jpg`): cadrele intermediare sunt ~20-40 % mai moi unde planșa veche de 8 cadre are salturi mari → fantome: goblin (mers, picioare dublate), crawler (atac, bot moale), golem cap. 3 (atac, 2 pumni), Glacial Sentinel / igolem (atac), magma (mers), lizard (mers). Wolf / prowler: atac moale + mersul oricum pe 8 cadre. Ceilalți (boși cap. 5-9, orc, skel, bknight, geode, phoenix…) arată ok.
- Prompturi noi `PROMPTS_MON60.md` #MV1–#MV15 (4×4, 1536x1024, pe verde, ref `art/ref/MV*_ref.jpg` = monstrul + cele 8 cadre vechi ca idee de mișcare; `tools/make_ref_mon60.py`). Ordinea: #MV1 goblin walk → #MV2 goblin attack → crawler → golem → lizard → igolem → magma → prowler → wolf.
- Efecte de status `PROMPTS_STATUS.md`: #FXST1 STUN (stele care se învârt, buclă), #FXFR1 FROZEN (gheață care prinde + se sparge), #FXPO1 POISON, #FXBL1 BLIND, #FXSI1 SILENCE, #FXAM1 ARMOR MELT, #FXBD1 BLEED (monștri). Pe negru 1024x1024, Claude le pune mici după mărimea eroului / monstrului. SCORCHED = `fx_burn` existent.
- ⏭ Când vin planșele: `sheet_anim.py` → `fixscale()` → 60 fps (`smooth60_mon.py` adaptat pe 16 cadre) → verificare → preview → live doar cu OK.
- 🖼 Lipsesc: planșele #MV1–#MV15 și #FXST1–#FXBD1.

## ✅ 7 dec 2026 – v0.291.0 LIVE pe `main` (Marius: „Go live”) – golemul mai viu + 2 rânduri (erou sus, golem jos), 32 de monștri la 60 fps, deblocare treptată (Dungeons cap. 1, Rune Forge + Companion Trial cap. 2, Egg Merge + Boss Rush cap. 3, Spire cap. 4) cu ghiduri. Detaliile în „PREVIEW v0.291” de mai jos. Fișa Ember actualizată.
- 🖼 Lipsesc (opțional): planșe noi de MERS 4×4 pentru wolf, prowler, cking, igolem, phoenix.

## (istoric) 7 dec 2026 – v0.291.0 PREVIEW (branch `preview-v291`, NU e pe live) – golem mai viu + 2 rânduri, TOȚI monștrii 60 fps, deblocare treptată cu ghid
- Marius: „golemul mai viu; unul mai sus, unul mai jos, eroul sus normal și monștrii așa se împart; toți monștrii și boșii 60 fps; Dungeon deblocat treptat cu tutorial, la fel Egg Merge și Rune Forge”.
- POZIȚII: cu golem, eroul urcă pe rândul de sus (`.game.hasop .arena .knight` +.30 cellh), golemul pe rândul de jos (−.14) și puțin în față (`GL.dx` .46). Monștrii care atacă golemul stau pe rândul lui (`GL.low` .2), ceilalți pe rândul eroului (`GL.up` .17 mai sus); zigzagul `SLOT_Y` ×.45 ca rândurile să se vadă clar.
- GOLEM MAI VIU (din cod, fără poze noi): respiră (proprietatea `scale`, doar compozitor), lumină de rune pe sol sub el + 4 scântei care urcă (`.glglow`, dispare la KO), avânt înainte la pumn / slam și recul când e lovit (proprietatea `translate`, `glKick`).
- 60 FPS MONȘTRI: `tools/smooth60_mon.py` (din originalele HD `art/mon_hd/`) → `assets/mon_X_s.webp` pentru 32 de monștri (boss-ul cap. 1 era deja). Mers ×3, atac / skill ×2 doar la pregătire și revenire (telegraf, lovitura și IMPACTUL curate), hurt / die ×2, aceiași timpi totali (lovitura cade la aceeași secundă). Foile la 0,7× + fără margini goale (`trim`) → memoria a scăzut (372 → ~230 MB toate foile). `tools/apply_mon60.py` le pune în `ENEMY`; foile vechi șterse din `assets/` (originalele rămân în `art/mon_hd/`).
  - Mersul a rămas ORIGINAL (8 cadre) la: lup (wolf), prowler, crystal king (cking), ice golem (igolem), phoenix – intermediarele dădeau picioare dublate (verificat cadru cu cadru). Pentru 60 fps complet la ei = planșă nouă de mers 4×4.
- DEBLOCARE TREPTATĂ (`UNL`): DUNGEONS (Resource) după cap. 1 → RUNE FORGE + Companion Trial după cap. 2 → EGG MERGE + Boss Rush după cap. 3 → Eternal Spire după cap. 4. Butoanele încuiate: gri + lacăt + „CH.N”, atingere = mesaj „Clear Chapter N…”. La deblocare: butonul pulsează + ghid cu mâna pe buton; prima intrare în DUNGEONS = ghid de 3 pași (`P_.tutDg`); tab-urile încuiate au 🔒. Rune Forge / Egg Merge păstrează ghidurile lor la prima deschidere. Jucătorii care erau deja mai departe la update: totul deblocat, FĂRĂ ghiduri (`P_.unl` setat la prima pornire). Pasul DUNGEONS scos din ghidul de început.
- Testat (emulare, telefon 360 px): cont nou cap. 1 → 4 (toate cele 6 deblocări + ghidurile, 0 erori JS); salvare avansată cap. 12 (nimic încuiat, niciun ghid, 0 erori); `lag_audit.py 12` vs main: luptă 123 → 104 MB, etapă→etapă 109 → 92, boss 115 → 94, 0 erori; `perf_phone story` ≈ ca pe main (35–37 vs 35–42 fps, zgomot).
- ⏭ Marius se uită → OK → merge pe `main` (live) + fișa Ember (deblocările pe capitole).
- 🖼 Lipsesc (opțional): planșe noi de MERS 4×4 pentru wolf, prowler, cking, igolem, phoenix (pentru 60 fps complet).

## ✅ 7 dec 2026 – v0.290.0 LIVE pe `main` (Marius: „go live cu tot A B C D; la Awakening păstrăm doar eroul standard, restul delete tot ce ține de el” → „tot sistemul”)
- AWAKENING SCOS COMPLET: formele ★2-★5, Phoenix, aripile, pagina nouă (stele / quests / Soul Trial) și vechiul Awakening (P_.awk, pagina awkscreen), bonusurile de stats; eroul = mereu ★1 standard (`FORM_SKIN` tot HERO_B1, `P_.awk=0` la încărcare). Cercul AWAKENING din CHARACTER = „SOON”. Salvările `P_.awn` / `P_.awk` rămân în save dar nu se mai folosesc. Șterse 25 de poze din `assets/` (hero_s2/v2/s4/v3 + _ult, hero_v3_phx, fx_phx*, aw_wings_*, aw_shadow, ui/awn/*, ui/awk2_bg, ui/awf0-3). Originalele lui Marius din `art/` și `PROMPTS_AWAKEN.md` rămân (pentru noul sistem).
- B: LOADING la intrarea în dungeons – primul val pornește după ce foile + fundalul sunt decodate (max 2 s, lupta story oprită cât așteaptă).
- C: închiderea paginilor mari (> 300 de elemente – Bag-ul) fără copia întregii pagini (doar rama se stinge).
- D: regulile în `CLAUDE.md` (≤ 120 MB poze pe ecran, `lag_audit.py` după orice update mare).
- Rezultate audit (emulare, CPU ×4): dungeons 137-160 → 90-104 MB, dragon fără decodări, luptă ~110-123 MB; perf_phone story 36 fps (main 17), rush 34 (main 29), 0 erori JS; jucător avansat cap. 12 cu Awakening ★5 vechi în save → eroul ★1, 0 erori.
- Rămâne de urmărit: intrarea în etapa BOSS (decodări ~600 ms în emulare – foaia boss-ului 2688×1120 + fundalul boss), paginile DUNGEONS / RUNE FORGE / EGG MERGE intră în ~350 ms.

### (istoric) v0.290.0 PREVIEW – LAG: dragon, trecerea între etape + AUDIT pe tot jocul
- Marius: „tot avem lag de la un stagiu la altul / la dragon” → apoi „verifică tot, unde mai trebuie loading sau chestii inteligente, ca pe viitor să nu mai avem probleme”.
- Unelte noi: `tools/lag_trace.py 12` (trecere + dragon) și **`tools/lag_audit.py 12 [filtru]`** = 34 de scenarii (pornire, etape, guardian, boss, capitol nou, dragon, Berserk, Awakening ★5, 5 dungeons, ieșire, 20 de pagini): decodări de poze, task-uri lungi, timpul paginii (pgIn) și **MB = memoria pozelor de pe ecran**.
- CAUZA principală găsită: memoria pozelor de pe ecran e prea mare (luptă ★1 ≈ 160 MB, ★5 ≈ 175, Boss Rush ≈ 200) → telefonul aruncă și re-decodează foile (eroul, golemul…) exact când apare ceva nou (etapă, boss, dragon, pagină) = sacadare.
- Făcut în v0.290:
  1. foaia eroului ★1 fără margini goale (`tools/trim_sheet.py` → `assets/hero_b1t.webp`, 59 → 24 MB, 0 pixeli pierduți, eroul identic);
  2. `eaWarm` ține decodate și fundalurile etapelor următoare + efectele dragonului (`eaFxSheets`, `eaFieldOf`), LOADING-ul așteaptă și fundalul → dragonul fără sacadare;
  3. dragonul: loviturile fiecărui val împărțite pe cadre (câte 4 monștri);
  4. **Awakening: schimbarea formei bloca jocul ~1 s (CPU ×4) – `heroVisMeasure` (v0.289) desena foaia întreagă 3840 px pe canvas** → acum conturul e calculat dinainte (`HVIS_PRE`), 0 task-uri lungi;
  5. (încercat și SCOS: desenarea invizibilă a etapei următoare – mărea memoria, inclusiv în dungeons.)
- Rezultate (emulare): luptă ★1 117 MB (era ~160), dragon 0 decodări la venire / foc, Awakening fără blocare, perf_phone story 38–42 fps (ca pe main), 0 erori JS.
- PROPUNERI (NU făcute, așteaptă OK-ul lui Marius – schimbă puțin pozele / tranzițiile):
  A. formele de Awakening ★2-★5 (55 MB fiecare) + ultimate (31 MB) + Phoenix (18 MB) la celule 0,8× (384×320, ca eroul ★1) → ★5 de la ~175 la ~120 MB;
  B. LOADING scurt (ca la etape) la intrarea în dungeons (Boss Rush / Spire / Resource / Companion Trial: 140–160 MB, 200–580 ms decodări la intrare) + foi doar pentru primul val;
  C. ieșirea paginilor: „fantoma” (`pgOut`) copiază toată pagina (bag cu 100 de obiecte → 60-80 ms); la paginile mari doar fade simplu;
  D. regula pe viitor: buget de memorie pe ecran ≤ 120 MB în orice scenariu (`lag_audit.py`), orice foaie nouă trecută prin `trim_sheet.py`.
- ⏭ Marius: „go live” pentru v0.290 și ce propuneri vrea (A, B, C, D).
- 🖼 Lipsește: nimic.

## ✅ 7 dec 2026 – v0.289.0 LIVE pe `main` (Marius: „Go live”) – efectele noi #FXH1 heal (erou + golem), #FXS1 scutul de rune, #FXB1 Berserk, #FXI1 Indomitable Shield, toate după mărimea reală a eroului (`heroVis`). Detaliile în secțiunile „PREVIEW v0.289” de mai jos. Fișa Ember actualizată.

## 🧪 7 dec 2026 – v0.289.0 PREVIEW actualizat: efectele după mărimea REALĂ a eroului (Marius: „ce mari sunt față de erou… să facă live pe baza mărimii”)
- `heroVis()`: bbox-ul cadrului idle din foaia skin-ului curent (măsurat o dată pe foaie, canvas 96 px) → sus / jos / centru în px; se schimbă singur la Awakening (alt skin = altă măsurătoare). Heal 1,15 × corpul, scutul de rune 1,3 ×, Berserk 1,25 ×, Indomitable 1,35 × (înainte 1,4-1,55 × celula, mult mai mare decât eroul desenat). Heal-ul golemului după `GM.bodyH`.

## 🧪 7 dec 2026 – v0.289.0 PREVIEW (branch `preview-v289`) – EFECTE NOI: heal, rune shield, Berserk, Indomitable Shield
- Primite #FXH1, #FXS1, #FXB1, #FXI1 (`art/fx2/`). `tools/build_fx2.py` → `assets/fx2_heal|rshield|berserk|indom.webp` (32 de cadre = 16 + amestec între ele, 8×4 de 256 px, negrul transformat în transparență – merg și în interiorul eroului). Liniile de sol în `art/fx2/fx2.json`.
- Cod: `fx2Burst` (heal pe erou ȘI pe golem – înainte golemul nu avea efect), `fx2Shield` (scutul de rune al lui Lumi: se formează, stă în buclă cât ține `C.opSh`, se sparge), Berserk = aura nouă în buclă (`BSKAURA`), Indomitable Shield = scutul coboară + impact + dom (buclă 16-27, opacitate .5 ca eroul să se vadă), apoi se stinge (`SHDOME`).
- Testat: salvare avansată cap. 12 – toate 4 efectele declanșate, 0 erori JS.
- ⏭ OK de la Marius → merge pe `main` + fișa Ember.

## ✅ 7 dec 2026 – v0.288.0 LIVE pe `main` (Marius: „Go live”) – max 4 tipuri de monștri în etapele MIX, LOADING înainte de luptă (doar dacă foile nu sunt gata), golemul mai jos + monștrii împărțiți pe 2 rânduri. Detaliile în secțiunea „PREVIEW v0.288” de mai jos. Fișa Ember actualizată.
- ⏭ Efectele noi: #FXH1, #FXS1, #FXB1, #FXI1 (`PROMPTS_FX2.md`).

## 🧪 7 dec 2026 – v0.288.0 PREVIEW (branch `preview-v288`) – mai puțin lag + LOADING + golemul mai jos + efecte noi (prompturi)
- Marius: „mai are puțin lag, modifică monștrii cum ai zis” → soluția B: capitolele MIX au max `MIX_TYPES`=4 tipuri de monștri pe etapă / hoardă (înainte până la 11) → 8 foi ținute decodate în loc de 12.
- „o mică pagină de loading înainte de battle” → în `nextBattle` monștrii pornesc abia când foile etapei sunt decodate (`eaWarm` ține promisiunea `im._d`); dacă nu sunt gata: bannerul STAGE + „LOADING” cu 3 puncte (`#stgLoad`), max 2 s. De obicei nu apare (foile se pregătesc cu 2 etape înainte).
- „golemul puțin mai jos să se poată împărți monștrii” → `.optk.golem` și inelul mai jos (−.1 cellh în loc de +.05); monștrii de aproape care atacă golemul (`glLow`, `glTgt`) stau pe rândul lui (`GL.low` .16 × heroH mai jos) și în fața lui; ceilalți pe rândul eroului; dacă golemul e KO revin la erou.
- „pasivele, shield, heal să fie mai vii” → prompturi #FXH1 HEAL LIGHT, #FXS1 RUNE SHIELD, #FXB1 BERSERK, #FXI1 INDOMITABLE SHIELD în `PROMPTS_FX2.md` (efecte 4×4 pe negru, 60 fps).
- 🖼 Lipsesc: #FXH1, #FXS1, #FXB1, #FXI1.

## ✅ 7 dec 2026 – v0.287.0 LIVE pe `main` (Marius: „Ok go”) – țestoasa forma 3 + golemul TITAN (cu mers și inel), fără COMBO / kill-uri, lag (monștri 0,7×, doar etapele apropiate decodate), aceeași mărime între cadre, Lumi 60 fps. Detaliile în secțiunile „PREVIEW” de mai jos. Fișa Ember actualizată.
- ⏭ Dacă tot e lag: soluția B (max 4-5 tipuri de monștri într-o hoardă MIX) – doar cu OK-ul lui Marius.

## 🧪 7 dec 2026 (6) – v0.287.0 PREVIEW actualizat (`preview-c3-lv3`) – soluția A + mărimea cadrelor + LUMI 60 fps
- Marius: „A” → foile monștrilor (33) la 0,7× (`art/mon_hd/` = originalele): memorie decodată 746 → 366 MB. Trace 5 s (aceeași mașină): decodări în luptă 974 ms (main) → ~200 ms.
- Marius: „verifică bine cadrele, câteodată unul e mai mare, unul mai mic la golem” → `fixscale()` (SIFT) în `build_companions2*.py`: corectate mersul golemului L2 (era ×0,93) și L3 (×1,10), atacul țestoasei T1 (×0,94) + cadre izolate (golem L1 idle 7/9, T2 atac 6-7, T3 atac 9-10 / skill 5,6,10,11, golem L3 skill 8 / KO 6). Toate foile refăcute.
- Lumi 60 fps: #LU1 / #LU2 / #LU3 primite → `tools/build_lumi60.py` → `assets/lumi60.webp` (cheia `lumi` în `C2`); în cod `c2Play` / `c2Tick`: idle, STAR ORB (steaua pleacă pe cadrul 9), HEAL LIGHT (heal-ul pe cadrul 9, animație nouă). Pagina lui Lumi rămâne pe foaia veche `sp_lumi.webp`.
- Testat: salvare avansată cap. 12 (golem L3, T3, Lumi), 0 erori JS.
- ⏭ OK de la Marius → merge pe `main` (live) + fișa Ember (fără COMBO / kill-uri, golem / țestoasă formele 3).
- 🖼 Lipsește: nimic.

## 🧪 7 dec 2026 (5) – v0.287.0 PREVIEW actualizat (`preview-c3-lv3`) – mersul golemului L3 + fără COMBO / kill-uri + LAG
- #GC2 (mers Gemini, `art/sheets/GC2_golem_l3_walk_8_gemini.png`) în `golem_l3.webp` (cadrele 1-7, ×0.789, 60 fps).
- Marius: „scoate COMBO și tot ce ține de killing spree, penta kill” → `comboKill` face doar efectul de suflet, `killBanner` nu mai afișează nimic (și în Boss Rush). Pozele kill_* rămân în repo.
- LAG (Marius: „aceeași problemă am avut și la Torque”): măsurat cu trace Chrome (salvare cap. 12, golem L3 + T3). Cauza: în capitolele MIX (5, 10, 11…) `eaWarm` ținea decodate TOATE foile de monștri (27 foi ≈ 600 MB) + lupul și drona (≈ 60 MB, `uiWarm`) → telefonul le arunca și le re-decoda în luptă (decodări de 50-100 ms = sacadat, ca la Torque v16-489). Acum: `eaStSheets(b)` = foile etapei curente + următoarele 2 (aceeași alegere ca în startBattle), loading-ul decodează doar etapa curentă + următoarea, lupul / drona scoase din `uiWarm`. Trace 5 s: decodări 750 ms → 180 ms, 12 foi ținute în loc de 27.
- Propuneri pentru Marius (NU făcute): (A) foile monștrilor la 0,7× (memorie ×0,5, ca STANDARD la Torque); (B) hoarda din capitolele MIX cu max 4-5 tipuri de monștri pe etapă (acum până la 11 tipuri odată).
- Lumi 60 fps: prompturi #LU1 idle, #LU2 STAR ORB, #LU3 HEAL LIGHT în `PROMPTS_SUPPORT.md` (ref `art/ref/LU_lumi_ref.jpg`).
- 🖼 Lipsesc: #LU1, #LU2, #LU3.

## 🧪 7 dec 2026 (4) – v0.287.0 PREVIEW (branch `preview-c3-lv3`, NU e pe live) – țestoasa FORMA 3 + golemul NIVEL 3 TITAN
- Primite #GC1 idle, #GC4 pumn, #GC3 slam, #GC5 HIT+KO (`art/sheets/GC*`), verificate cu `sheet_anim.py`. `tools/build_companions2_lv3.py` → `assets/golem_l3.webp` (97 cadre) + `assets/tort_f3.webp` (84 cadre), cheile `golem3` / `tort3` în `art/comp2.json` și în `C2`.
- Cod: `C2S` are a 3-a foaie; `tortLook` / `glSheet` aleg foaia 3 la forma / nivelul 3; inelul TITAN din cod (`.glring`, în spatele golemului, doar transform/opacity, dispare la KO).
- Mersul golemului L3 lipsește (Gemini #GC2): până vine, golemul L3 stă în idle când merge (`GM.anims.walk` verificat).
- Testat: salvare avansată cap. 12 cu pet f3 / drone f3 (golem L3 + T3), luptă, KO, 0 erori; perf_phone story ≈ ca pe main (49,7 vs 47,8 fps pe aceeași mașină).
- ⏭ #GC2 (mers Gemini) → rebuild `build_companions2_lv3.py` → OK de la Marius → merge pe `main` (live) + fișa Ember.
- 🖼 Lipsește: #GC2.

## 🎨 7 dec 2026 – prompturi FORMA 3 / NIVEL 3 (Marius: „continuăm cu Eternal, trimite next prompts”) – `PROMPTS_COMPANIONS2.md`
- Țestoasa T3: #TC1 idle, #TC3 tun, #TC4 Starfall (ref `art/ref/TC_tortoise_f3_ref.jpg`, din #ST2 celula 3, cu aureola).
- Golemul L3 TITAN: întâi #GC0 (profil, ref `art/ref/GC0_golem_l3_side_ref.jpg` = poza L2 din profil + designul L3 din #GL1; fără inelul din spate – îl pune codul). După #GC0: #GC1 idle, #GC4 pumn, #GC3 slam, #GC5 HIT+KO + mersul #GC2 în Gemini (ghid `art/ref/GW_golem_walk_guide_color.jpg`).
- ⏭ Când vin planșele: `sheet_anim.py` → verificare → foile T3 / L3 + 60 fps → preview, live doar cu OK-ul lui Marius.
- ✅ Primite #GC0, #TC1, #TC3, #TC4 (verificate cu `sheet_anim.py`, `check.png` OK). Foaia țestoasei T3: `tools/build_companions2_lv3.py` → `assets/tort_f3.webp` (cheia `tort3` în `art/comp2.json`, idle ×2, 84 cadre) – NU e încă în cod (`C2`/`tortLook` folosesc foaia 2 la forma 3).
- Trimise prompturile golemului L3: #GC1 idle, #GC4 pumn, #GC3 slam, #GC5 HIT+KO (ref `art/ref/GC_golem_l3_ref.jpg`) + #GC2 mers în Gemini (ref + ghidul GW).
- 🖼 Lipsesc: #GC1, #GC2, #GC3, #GC4, #GC5. Apoi: `build_companions2_lv3.py` (face și golem3) → cod (`C2`, `tortLook`, `glSheet`, `C2S` pentru forma / nivelul 3 + inelul TITAN din cod) → preview.

## ✅ 7 dec 2026 – v0.286.0 LIVE: FEREASTRA DE RECOMPENSE reparată + poza #RW1 + 6 iconițe #RW2 (Marius: „go live”)
- Bug (Sisyphus pe Discord: „The fast afk get us stuck since there's no confirmation nor exit button”): fereastra de recompense (`sysResult` / `rwShow` – FAST AFK, mail, shop…) avea doar un buton INVIZIBIL (`hit3`) peste poza `exr_bg.webp`, ștearsă la curățenia din 1 dec → nimic de apăsat.
- Acum: poza lui Marius #RW1 (`art/rw1/RW1_reward_window.png` → `assets/ui/exr_bg.webp`, 1064x1478, benzile negre tăiate) cu titlu, bandă de text, 6 cartonașe și butonul auriu; codul scrie doar textul (`.rw1` în CSS, `RWC` în `sysResult`), STRETCH `exrBox` pe golurile pozei (39,9 / 57,2 / 75,1). Butonul CONTINUE (`#exrOk`), ✕ (`#exrX`), atingere în afara ferestrei = închide.
- Iconițe noi #RW2 (`tools/cut_rw2.py` → `assets/ui/ic_es|ic_rt|ic_gsc|ic_evt|ic_dve|ic_ac.webp`, 256x256): Enhance Stone, Roulette Ticket, Summon Scroll, Event Token, Divine Essence, Awakening Stone (înainte cartonașele lor erau fără iconiță). Prompturile în `PROMPTS_REWARD.md`.
- Testat: 360 px, salvare avansată: FAST AFK → CONTINUE / ✕ închid, 6 recompense cu iconițe, 0 erori.
- 🖼 Lipsește: nimic pentru fereastra de recompense.

## ✅ 7 dec 2026 – v0.285.0 LIVE pe `main` (Marius: „Go Live”) + fișa Ember actualizată (repo-ul Torque Empire)
Pachetul: eroul ★1 (din `preview-hero-b1`), golemul în locul petului (cu pozele #GE1–#GE5), țestoasa forma 2 + golemul nivel 2 la 60 fps, mersul golemului (Gemini), bannerul STAGE între etape, kill-urile pe dreapta + GODLIKE. Detaliile mai jos (secțiunile „PREVIEW” din 7 dec).
- ⏭ Următorul: forma 3 a țestoasei (#TC) și nivelul 3 al golemului TITAN (#GC) – planșe 4×4 (idle / atac / skill / HIT+KO) + mers de la Gemini cu ghidul colorat `art/ref/GW_golem_walk_guide_color.jpg`.

## 🧪 7 dec 2026 (3) – v0.285.0 PREVIEW: GOLEMUL ÎN LOCUL PETULUI (Marius: „Ok go”)
- Golemul = fostul pet: apare când se deblochează petul (`opOn` = `petOn`), nivelul / forma lui = `P_.pet` (înfățișare `GL_FLOOK`: STONE / CRYSTAL / CRYSTAL / TITAN), puterea tancului (`opAtk`) din `petAtkPct`. Lupul nu mai apare (`petStep` oprit, `haspet` scos). Golemul face și loviturile petului: pumnul = MOON CLAW (acum RUNE FIST, `petClaw`), GROUND SLAM = LUNAR BARRIER (acum STONE BARRIER, `petBarrier`) – cronometrele petului merg în `opStep`. Damage-ul golemului primește bonusul GOLEM DMG (fost PET DMG).
- Pagina PETS → GOLEM: nume (Stone Golem / Crystal Golem / Crystal Warden / Titan Golem), poze (`assets/ui/golem/gl_pgN.webp` din #GL1), skill-uri redenumite, „Golem Essence”, buton BATTLE (pagina golemului de luptă, mutată de pe pagina țestoasei), panoul NEW GOLEM. Iconițele lupului înlocuite temporar cu `ui/op/ic_golem|ic_fist|ic_slam`.
- Tabel damage însoțitori (40 s, salvarea avansată, înainte = main v0.284 / după): cap.1 1,9K → 7,2K (golemul apare de la început), cap.4 94K → 90K, cap.8 1,58M → 2,04M, cap.12 15,8M → 13,9M.
- ✅ 7 dec: pozele #GE1–#GE5 ale lui Marius în joc (`art/ge/` originalele → `assets/ui/golem/`: gl_bg, gl_skpage, ic_essence, hi_golem, sk_*). Nu mai lipsesc poze pentru golem.
- ⏭ OK de la Marius → live (main) + fișa Ember.

## 🧪 7 dec 2026 (2) – v0.285.0 PREVIEW actualizat (`preview-c2-lv2`)
- Marius: „eroul poate umbla, adaugă eroul de ieri (cel mic standard)” → `preview-hero-b1` (eroul ★1, HIT/KO, Whirlwind Slash, petii/boss 60 fps) unit cu acest branch. Eroul pornește puțin în stânga și MERGE spre monștri; golemul merge cu el (mersurile de la Gemini: L1 `GA2c` și L2 `GB2`, cadrele 1-7, 60 fps). Între etape: doar bannerul STAGE (fără alergat afară / înăuntru).
- Marius: „triple kill se suprapune cu stage” → bannerele DOUBLE…PENTA KILL și seriile (KILLING SPREE / RAMPAGE / UNSTOPPABLE) pe dreapta, sub COMBO, intră din dreapta; seria nouă **GODLIKE** la 50 de kill-uri (aur + sclipire); seria continuă între etapele câștigate.
- ⏭ Marius: „petul dispare de peste tot, îl înlocuim cu golemul; rămân aceleași bonusuri, schimbă iconița, numele” → planul trimis lui Marius, așteaptă OK.
- 🖼 Opțional: banner GODLIKE ca poză (ca kill_penta).

## 🧪 7 dec 2026 – v0.285.0 PREVIEW (branch `preview-c2-lv2`, NU e pe live) – așteaptă OK-ul lui Marius
- Țestoasa forma 2 (#TB1/#TB3/#TB4) și golemul nivel 2 (#GB1/#GB4/#GB3/#GB5) în luptă, la 60 fps: `tools/build_companions2_lv2.py` → `assets/tort_f2.webp`, `assets/golem_l2.webp` (cheile `tort2` / `golem2` în `art/comp2.json` și în `C2`). Foaia se alege după înfățișare (`tortLook`, `glSheet`, `C2S`); forma / nivelul 3 folosesc deocamdată foaia 2; mărimea crește puțin pe nivel (`C2K`).
- Marius: „toată lumea este pe loc și doar monștrii vin” → nimeni nu mai merge: eroul pornește direct la mijloc (`C.hxH`), nu mai aleargă afară / înăuntru între etape; trecerea = bannerul `STAGE X-Y` (`stageBanner`, rama `hud_stage`), fundalul nou cu fade, monștrii intră din dreapta. Bossii mari vin ei la erou (`slotX`). După ce e împins înapoi, eroul alunecă la locul lui (fără cadre de mers).
- Mersul golemului: ChatGPT n-a reușit (3 încercări); Gemini da (`art/sheets/GB2_golem_l2_walk_8_gemini.png`, `GA2c_golem_l1_walk_8_gemini.png`, ghidul colorat `art/ref/GW_golem_walk_guide_color.jpg`). Acum nu mai e nevoie de mers (rămân în repo).
- Testat (emulare 360 px): salvare avansată (golem L2 + țestoasa T2), cont nou, trecerea între etape, Boss Rush, Spire – 0 erori JS; perf_phone story 56–57 fps / 2,5–2,9 ms (ca înainte).
- ⏭ După OK: merge pe `main` (live) + fișa Ember. Apoi forma 3 / nivelul 3 (prompturi #TC / #GC).

## 🎨 7 dec 2026 – prompturi FORMA 2 / NIVEL 2 (Marius: „next prompt țestoasă și golem fps 60”) – `PROMPTS_COMPANIONS2.md`
- Țestoasa T2: #TB1 idle, #TB3 tun, #TB4 Starfall (ref `art/ref/TB_tortoise_f2_ref.jpg`). Golemul L2: întâi #GB0 (golemul nivel 2 din profil, ref `art/ref/GB0_golem_l2_side_ref.jpg`), apoi #GB1-5 cu #GB0 ca referință.
- ⏭ Când vin planșele: `sheet_anim.py` → verificare → `build_companions2.py` (foile T2 / L2) + `smooth60_c2.py` (60 fps) → preview, live doar cu OK-ul lui Marius.
- 🖼 Lipsesc: #TB1, #TB3, #TB4, #GB0.

## ✅ 6 dec 2026 – v0.284.0 LIVE: doar 3 ÎNFĂȚIȘĂRI (Marius: „3 nivele, nu mai multe” → a ales „doar 3 aspecte”, progresul și puterea rămân)
- Țestoasa: T1 Lv.1, T2 Lv.50 (și Lv.100, tot „Rune Tortoise”), T3 Lv.150. Golemul: STONE Lv.20 (și 50), CRYSTAL Lv.90 (și 130), TITAN Lv.170 – `GL_LOOK`, pagina arată 3 golemi, „GOLEM EVOLVED” doar când se schimbă înfățișarea. Puterea crește tot la cele 5 praguri.
- ⏭ Planșele de luptă pentru T2 / T3 și golemul 2 / 3 (acum în luptă toți au forma 1).

## ✅ 6 dec 2026 – v0.283.0 LIVE: COMPANIONS 2.0 – CRYSTAL TORTOISE (în locul dronei) + RUNE GOLEM (în locul tancului) (Marius: „bagă pe live dar vezi să fie aceeași mărime între cadre”)
- Foile de luptă: `tools/build_companions2.py` → `assets/golem_l1.webp` (109 cadre), `assets/tort_f1.webp` (85 cadre), meta în `art/comp2.json` (copiată inline în index.html ca `C2`). ACEEAȘI MĂRIME: toate animațiile scalate la înălțimea idle-ului (mersul #GA2b era ~35 % mai mare, ×0.742) și centrate pe același punct. Cadre intermediare cu `tools/smooth60_c2.py` (regulile 60 fps).
- Țestoasa (cod: tot `drone`): stă pe sol în spatele eroului (`.dronew.tort`), CRYSTAL SHOT (`droneBolt`, proiectil `.tshot` + spargere #FXT1), STARFALL BARRAGE în locul BLADE DASH (`tortStar`, 3 comete #FXT2 la cadrele 7/10/13 din #TA4, 80 % fiecare), Overdrive / Chain neschimbate. Paginile: `tort_pgN.webp` (din #ST2), nume noi (Crystal / Rune / Starlight / Celestial Tortoise), titlul paginii TORTOISE, butonul STARFALL.
- Golemul (cod: tot `op`): pe linia eroului (`GL.dx` .34 × cellW, z 61 sub erou ca eroul să se vadă), HP = 90 % din HP-ul eroului × (1 + 15 % / treaptă), bară mică doar când e lovit; `glTake` în `goblinHit`: monștrii de aproape pe rând golem / erou, boșii și cei de la distanță pe golem, skill-urile mari (heavy===true) pe amândoi; KO (#GA5) → revine după 10 s (KO invers) sau la valul următor; Lumi îl vindecă (`glHeal`). STONE FIST la 4 s (#GA4b), GROUND SLAM la 10 s (#GA3b + unda #FXG1, 160 % pe toți + OVERCHARGE pentru erou). Pagina GOLEM (`golem_pg.webp` din #GL1, iconițe `ui/op/ic_fist|slam|golem`).
- Testat: 360 px, salvare avansată (lupte, KO + revenire, skill-uri, paginile) + cont nou, 0 erori; perf_phone story 57,5 fps / 2,75 ms (înainte 58,8 / 2,26).
- ⏭ Lipsă: formele 2-4 ale țestoasei și nivelele 2-5 ale golemului (acum toți folosesc forma / nivelul 1 în luptă), alte texte „drone” rămase (Companion Gear DRONE DMG, resursa Drone Gears, posterul / ghidurile vechi), iconițele skill-urilor țestoasei (sunt cele ale dronei).

## 🎨 6 dec 2026 (seara) – ÎNSOȚITORI NOI, FANTASY (doar concepte + prompturi, NIMIC în joc încă) – detalii în `PROMPTS_COMPANIONS2.md`
Marius: „drona și tancul nu au legătură cu jocul” → **Crystal Tortoise CU TUN de rune** (#ST2, în locul dronei; 3 forme: drona forma 1 → T1, 2+3 → T2, 4 → T3) + **Rune Golem** (#GL1, în locul tancului, 3 nivele, crește cu țestoasa). Lumi rămâne.
Reguli GOLEM (Marius: „golemul să aibă HP, în aceeași linie cu eroul”, „monștrii se pot împărți” → „Yes”):
- stă puțin ÎN FAȚA eroului, mai jos / lateral, eroul rămâne mereu vizibil; are HP și bară proprie
- monștrii de aproape se împart pe rând (unul la golem, următorul la erou); cei de la distanță trag în cel mai apropiat; boșii: atac normal pe golem, skill-urile mari pe amândoi
- golemul cade → se prăbușește în pietre, revine după ~10 s; între timp toți merg pe erou
- GROUND SLAM de aproape + unda de rune împinge puțin monștrii; Lumi îl vindecă și pe el; HP / damage cresc cu țestoasa (fără pagină separată); echilibrul se reglează din HP-ul golemului (Sisyphus: jocul e deja ușor)
- ✅ 6 dec seara: TOATE planșele nivelului 1 primite (`art/sheets/`): golem din PROFIL (Marius: „să fie la fel toate”) – GA1b idle, GA2b walk (8 cadre, ghid de poze), GA4b pumn = basic, GA3b ground slam = skill, GA5 HIT+KO (KO invers = revenirea); țestoasa (3/4, FĂRĂ mers – stă pe loc) – TA1 idle, TA3 tun = basic, TA4 Starfall = skill; efecte `art/fx/` FXT1 tir, FXT2 starfall, FXG1 unda de rune. Vechile GA1 / GA2 / GA3 (3/4) nu se mai folosesc.
- ⏭ URMEAZĂ: integrare în joc pe ramură PREVIEW (nu live): țestoasa în locul dronei (formele: dronă 1 → T1, 2+3 → T2, 4 → T3; paginile / Companion Gear rămân, doar numele + pozele), golemul în locul tancului (pe linia eroului, HP, monștrii se împart, KO + revenire ~10 s, Lumi îl vindecă), 60 fps (`smooth60.py`), FX sincronizate. Apoi formele 2-3 / nivelele 2-3.

## ✅ 6 dec 2026 – v0.282.0 LIVE: FARM ÎN FUNDAL la 50 % (Discord, Sisyphus: „I used to farm while watching my anime, now it just stops”; Marius: „poți face activ dar mai scădem %”)
- Cauza: când fereastra jocului e acoperită / minimizată, browserul oprește `requestAnimationFrame` (nu era o pauză în cod).
- Acum: un Web Worker trimite un tic la 250 ms; dacă n-a mai fost un cadru real > 0,7 s, lupta din STORY continuă din tic (pași .05 s, aceeași viteză, trece și etape), dar prada e la `BG_LOOT` = 50 % (gold, XP, stones, șansa de iteme). Fără fereastră AFK la întoarcere pentru timpul jucat în fundal. Dungeons și tutorialele NU merg în fundal. Pauză > 30 s (PC adormit, telefonul îngheață pagina) → AFK ca înainte.
- Tabel arătat lui Marius înainte (gold/min AFK → activ): cap.1 81→312, cap.4 251→602, cap.8 1 260→3 710, cap.12 12 762→34 741. În fundal acum ≈ jumătate din activ (≈1,2–1,9× AFK-ul).
- Testat (Chromium simulat, timp real): vizibil 144 gold/min → fundal 72 gold/min (50 % exact), lupta merge, 0 noduri DOM în plus, fără fereastră AFK; jocul activ neschimbat (cap. 8: ~3 500 gold/min); 0 erori JS.
- Cod: `BG_LOOT`, `EA_BG`, workerul de lângă `loop()`, `loot()`.

## 📢 6 dec 2026 – Discord #announcements: video BEFORE / AFTER al eroului (idle, mers, atac, skill WHIRLWIND SLASH, 60 fps) postat de Torque Bot (`discord/posts/eternal-hero-60fps/` în repo-ul Torque Empire). Textul spune „vine în următorul update” – eroul nou e încă doar pe preview v0.282.0.

## ⚔ 6 dec 2026 – prompturile skill-ului eroului ★1: **#B6 WHIRLWIND SLASH** (eroul, verde, lovituri pe cadrele 8 și 12) + **#B6-FX** (efectul, negru) în `PROMPTS_HERO.md`. Va înlocui skill-ul automat (acum animația veche hero_f1_ult). 🖼 Lipsesc: planșele #B6 și #B6-FX.

## 🧪 6 dec 2026 – preview v0.282.0 (branch `preview-hero-b1`): eroul ★1 complet (idle / walk / attack / HIT / KO) + pets / drone / boss cap. 1 „60 fps”. Metoda „60 fps” scrisă în `CLAUDE.md`. Așteaptă OK-ul lui Marius pentru live.

## 🎨 6 dec 2026 – Marius despre eroul ★1 în joc (preview v0.282.0): „wow”. Prompt **#B5 HIT + KO** dat (`PROMPTS_HERO.md`). 🖼 Lipsește: planșa #B5.

## 🧪 6 dec 2026 – eroul ★1 basic: preview v0.282.0 pe branch `preview-hero-b1` (detalii în NEXT_STEPS de pe acel branch) – așteaptă OK-ul lui Marius pentru live.

## 🧑 6 dec 2026 – EROUL REFĂCUT ★1 „basic” după metoda nouă (Marius: „întâi basic, nu așa echipat, puțină armură”)
- Pasul 1 = conceptul: prompt **#B1** în `PROMPTS_HERO.md`, referință `art/ref/B1_hero_base_ref.jpg` (doar fața / cicatricea / părul / ochii / fularul / proporțiile din `01b`). Armură ușoară: piele + un umăr de fier, pelerină scurtă, sabie simplă de oțel, fără pietre / foc / aur.
- După ce vine poza #B1 (→ `art/B1_hero_base_concept.png`): planșele 4×4 pe rând – IDLE → WALK → ATTACK → HIT/KO → skill-urile. Nimic în joc fără acordul lui Marius. Formele ★2–★5 rămân cum sunt.
- Prompturile planșelor (pregătite 6 dec, `PROMPTS_HERO.md`): **#B2 IDLE**, **#B3 WALK** (pe loc), **#B4 BASIC ATTACK** (impact cadrul 9) – 1024x1024, 4×4, referință = poza #B1.
- ✅ 6 dec: primite planșele `art/sheets/B2_hero_base_idle_16.png`, `B3_hero_base_walk_16.png`, `B4_hero_base_attack_16.png` (eroul identic în toate). Verificate cu `sheet_anim.py`: idle – capul stă pe loc (±3 px), respiră ~10 px; walk – tăiat cu `--anchor head` (nou: corpul fix, picioarele se mișcă; aliniat pe talpă tremura ~65 px); attack – impact pe cadrul 9, talpa din spate fixă, fandare naturală. MP4 de test trimis lui Marius. `sheet_anim.py`: buclele fără pauza de 0,5 s (pauza doar la atacuri).
- 6 dec (Marius: mersul „se oprește și pleacă iar”): cadrul 16 ≈ cadrul 1 (diferență 3,9 %) și 9 ≈ 8 → la bucla stătea pe loc. Mersul folosește acum cadrele **1-8, 10-15** (14 cadre) cu timp după cât se schimbă poza (0,05–0,09 s, ~1 s pe 2 pași). `sheet_anim.py --order` nou.
- 6 dec: Marius a văzut problema reală – piciorul din spate nu apare în planșa #B3 → prompt nou **#B3b** (ambele picioare vizibile, sabia pe umăr) + ghid de poziții `art/ref/B3b_walk_pose_guide.png` (16 cadre, generat din cod, fără cadre dublate).
- ✅ 6 dec: primită `art/sheets/B3b_hero_base_walk_16.png` – ambele picioare se văd în toate cele 16 cadre, sabia pe umăr; ciclul e simetric (trecere 3 cadre → mijloc → pas larg 2 → mijloc 2, de 2 ori), 16→1 curge. Tăiat cu `--anchor head` (capul fix ±2 px), timp pe cadru după cât se schimbă poza: `1:0.057,2:0.075,3:0.092,4:0.077,5:0.068,6:0.067,7:0.061,8:0.061,9:0.046,10:0.066,11:0.076,12:0.072,13:0.081,14:0.079,15:0.070,16:0.054` (~1,1 s / 2 pași). **Mersul folosit = #B3b** (#B3 rămâne doar arhivă).
- 6 dec (Marius: „la cadrul 16 o ia de la început”): 15, 16 și 1 = aproape aceeași poză (piciorul din spate ridicat) → stătea pe loc. Mersul folosește acum **cadrele 2-8, 10-16** (14, fără 1 și 9 – dublate), timp `2:0.071,3:0.090,4:0.076,5:0.067,6:0.066,7:0.061,8:0.064,10:0.068,11:0.075,12:0.071,13:0.080,14:0.078,15:0.069,16:0.065`. Test 60 fps cu cadre intermediare (ffmpeg `minterpolate`, fără instalări): arată bine, mică urmă pe talpa din spate; RIFE ar fi mai curat dar cere instalare (aprobarea lui Marius). În joc: cadre intermediare pre-calculate ca PNG (nu calcul pe telefon).
- ⏭ Dacă Marius zice OK: le pun în joc ca eroul ★1 (în locul animațiilor vechi idle / walk / atac) + dâra loviturii din cod pe cadrul 9 – test 360 px, cont nou + salvare avansată, apoi live doar cu acordul lui.
- 🖼 Lipsesc: poza #B1 în repo (conceptul – trimite-o dacă vrei păstrată), HIT/KO, skill-urile.

## 🎬 6 dec 2026 – METODA NOUĂ DE ANIMAȚIE: planșe de cadre ChatGPT (rig-ul pe pauză)
- Decizia lui Marius: rig-ul cu oase (`rig/`) e pus pe pauză (piesele nu au legătură la articulații, nu se mișcă natural). Animațiile se fac cu **planșe 4×4 dintr-o singură generare** + efecte separate pe negru (regulile complete în `CLAUDE.md`, „Metoda de animație”).
- Primul test reușit: **DRAGONFIRE WRATH** – planșa `art/sheets/S1_dragonfire_wrath_16.png` (16 cadre, eroul identic în toate), tăiată și aliniată cu `tools/sheet_anim.py ... --impact 11` (încărcare lentă, lovitură rapidă, hit-stop + tremurat + damage pe cadrul 11). NU e în joc – doar test.
- Următorul pas propus: refacem DRAGONFIRE WRATH cu **eroul fără foc** (verde) + **efectul de foc separat** (negru), apoi îl punem în joc în locul skill-ului actual **doar cu acordul lui Marius**.
- 🖼 Lipsesc: planșa eroului fără foc (#S1b) și planșa efectului de foc (#S1-FX) – prompturile se dau când zice Marius.

## ✅ 6 dec 2026 – v0.281.0 LIVE: DUNGEONS – LEAVE nu mai pierde intrarea (Discord, Sisyphus: „the dungeons are still using the tries if we leave”)
- Înainte (v0.279): LEAVE dădea intrarea înapoi doar dacă nu câștigai NIMIC. Acum, la BOSS RUSH / RESOURCE / COMPANION: LEAVE după ce ai câștigat ceva = runda se **păstrează** (ca la Rune Forge). În DUNGEONS butonul devine **CONTINUE** („Saved run: Boss 4 / Golem Lv.3 / Wave 3/5 · no entry needed”) și reiei exact de unde ai rămas (bossul + HP-ul eroului la Rush, nivelul golemului + bara + furia la Resource, valul la Companion), fără intrare nouă.
- Fără exploatare: prada se dă tot pe loc la fiecare kill, reluarea nu dă nimic în plus; bara neterminată a golemului nu se mai plătește la LEAVE dacă runda e păstrată (se plătește la final). O rundă reluată nu mai dă intrarea înapoi la un nou LEAVE (rămâne păstrată).
- Dacă jocul se închide în mijlocul rundei: `P_.dgRun` (salvat la ~3 s) → la pornire devine runda păstrată (sau intrarea înapoi dacă nu câștigase nimic).
- Cod: `DG_KEEP`, `dgSnap`, `dgResOf`, `dgResTxt`, `P_.dgRes`, `P_.dgRun`; `dgStart` / `dgEnd` / `renderDungeons`.
- Testat (ff_test, salvarea avansată + cont nou): Rush LEAVE la boss 3 → CONTINUE → Stage 4/500, intrări neschimbate; Resource LEAVE la golem Lv.3 → reluat Lv.3 cu aceeași bară; Companion LEAVE imediat → intrarea înapoi; închis la valul 3 → după repornire CONTINUE · Wave 3/5; 0 erori JS.
- **Farm-ul care „se oprește”** (tot Sisyphus): în cod NU există pauză când fereastra pierde focusul. Când fereastra jocului e acoperită complet de altă fereastră (ex. anime pe tot ecranul), browserul o tratează ca ascunsă și oprește jocul singur (atunci intră AFK-ul la întoarcere). Rezolvarea posibilă = lupta continuă și în fundal (timer în Web Worker) → schimbare de economie (fundal = joc activ în loc de AFK ~24 %) → **așteaptă decizia lui Marius**. Notat și: tutorialele noi (ex. BATTLE TANK) opresc lupta până la o atingere.
- 🖼 Nu lipsesc poze. Fișa Ember: actualizată (repo-ul Torque Empire) doar dacă Marius vrea – Ember e oprit.

## 🧪 5 dec 2026 – UNEALTĂ DE CAPTURĂ pentru rig (test separat, NU în joc)
- `rig/stage.html` primește parametri în adresă: `?anim=idle|walk|attack|dragonfire|inferno|phoenix`, `&t=0.4` (îngheață exact la acel moment: ceas virtual + seed fix, același URL = același cadru), `&bones=1` (oase + articulații peste piese), `&ground=1` (linia de sol), `&wings=off|small|fire|gold`. `rig-core.js` neschimbat.
- `python tools/rig_capture.py attack --fps 30` (sau `idle walk attack`) → `rig/captures/<anim>/`: planșa de cadre (numerotate + timpul), planșa piese | oase, GIF (360 px), MP4 (720 px, repetat la min. 3 s). Cere Playwright Python (aceeași versiune ca browserul), Pillow, ffmpeg.
- Testat pe idle (48 cadre), walk (22), attack (23): oasele cad exact pe piese, același URL dă poza identică, pagina live / înghețată fără erori (și pe PHOENIX). Walk la 30 fps are o mică săritură la reluarea GIF-ului (pasul = 0,72 s); `--fps 25` iese exact.
- 🖼 Nu lipsesc poze pentru acest pas. Pentru rig rămân: RIG2–RIG5.

## 🧪 5 dec 2026 – ANIMAȚII CU OASE (test separat, NU în joc): `rig/` + skillul rig-animation-studio
- Marius a vrut animații mai fluide (a încercat Rive). Rive nu se poate exporta de aici, așa că eroul e pus pe oase în cod (aceeași idee ca Rive, 60 fps): planșa RIG1 (14 bucăți pe verde, `PROMPTS_RIG.md`, `art/rig/`) → `rig/parts/`.
- Pagina de test: `rig/stage.html` – Idle, Walk, Attack, SKILL (DRAGONFIRE WRATH: încărcare, săritură cu rotire, lovitură), ULTIMATE (DRAGON'S INFERNO cu dragonul din joc), PHOENIX JUDGEMENT (urcă în aer cu aripile, 3×3 lame de foc + lama uriașă), aripile ★2 / ★4 / ★5. Marius: „mi se pare super”, „a ieșit mai bine ca în joc”.
- Lucrul se face cu skillul **rig-animation-studio** (planificator: singur sau echipă de agenți; motor fix `rig-core.js`, câte un fișier pe mișcare, verificare cadru cu cadru la 360 px). Testul Rive (Rive Test Lab) a rămas doar ca artefact.
- Următorii pași propuși: (1) Hit, Death, Revive; (2) în joc ca opțiune „Hero animation: Classic / Smooth (beta)” cu fallback (doar când zice Marius); (3) RIG2–RIG5 pentru formele de Awakening; (4) apoi boși / pet / dronă.
- 🖼 Lipsesc (pentru pasul 3): planșele RIG2–RIG5.

## ✅ 5 dec 2026 – v0.274.0 LIVE: panoul LEVEL UP și mai mare (Marius: „Poți mai mare?”)
- Titlul de deasupra a ieșit din panou: `LV.138 → 139` (sau clasa la PROMOTE) e acum mic, în buton, sub LEVEL UP / PROMOTE (`.c4-sub`).
- Tot panoul din stânga e pentru XP și GOLD: 3,9 → 4,9 cqw (de ~1,6× față de v0.269), iconițe 5,8 cqw, alb (roșu când nu ajunge), `fitLine` pe fiecare rând. Fără spații la „/” ca să încapă.
- Testat 360 px, salvarea avansată, level up + promote: 0 erori. 🖼 Nu lipsesc poze.

## ✅ 5 dec 2026 – v0.273.0 LIVE: LAG „PESTE TOT, MEREU” (Marius: „jocul are lag mare” – peste tot, fără Awakening)
- Cauza 1 – MEMORIA: la pornire se decodau toate ~300 de poze (foile de 3840 px) + 150 MB de pagini ținute decodate + capitolul următor mereu în memorie → renderer ~800 MB (măsurat). Acum: la pornire se decodează doar eroul + monștrii capitolului curent (restul doar se descarcă), paginile max 80 MB (formele PETS / DRONES primele, se oprește când e plin), capitolul următor doar în ultimele 3 etape. Renderer: 710 → 367 MB după loader, 800 → 615 MB în luptă.
- Cauza 2 – ANIMAȚII CSS care redesenează toată zona la fiecare cadru (left / box-shadow / filter, infinite): sclipirile (sweep, rkshine, cShine, fgShine) → `transform`; badge-ul „+N” fără glow animat (sclipirea rămâne), în BAG fără animație (până la 120 de badge-uri); hpPlus, tbXpR (bara XP plină), rkglow, rkpulse, rfpulse → fără filter (scale / opacity). Pagina CHARACTER: 354 → 179 ms/s de lucru (desktop).
- Dronă: mărimile din cache (`oW/oH/oT(droneEl)`, în `_GX`).
- Testat: perf_phone story/rush, flash_test (0 poze întârziate), cont nou, salvare avansată, hordă, Spire, Trial, pagini (Bag, Pets, Drones, Dungeons, Rune Forge, Egg, Dragon, Ranking, Awakening, Profile, Settings) – 0 erori.
- Rămas de văzut: titlurile animate din PROFILE (ttGlow box-shadow, ttFlow background-position) – doar pe pagina Profile; foile de 3840 px (eroul 55 MB decodat) – dacă tot e lag pe telefonul lui Marius, următorul pas = foi mai mici (ex. 75 %) sau o setare „telefon slab”.
- 🖼 Nu lipsesc poze. Fișa Ember: nu e nevoie.

## ✅ 4 dec 2026 – v0.271.0 LIVE: LAG LA HORDĂ (Marius, screenshot 5-5 cu PENTA KILL / KILLING SPREE: „aici am avut foarte mare lag”)
- Cauza (măsurat: horda 5-5, CPU ×6, salvare avansată ch5): când mor 10+ monștri odată, fiecare lovitură / moarte citea mărimi (`offsetTop/Height/Width`, `clientHeight/Width`) după ce scria ceva → recalcul de pagină de zeci de ori într-un cadru; în plus: 2 bucle noi de animație a gold-ului la FIECARE kill (26 odată), numele eroului rescris + măsurat la fiecare kill, canvasul cu flăcări al barei de etapă (ascunsă în story) măsurat și redimensionat la FIECARE cadru, salvarea completă la fiecare monstru.
- Reparat: cache de mărimi citite TOATE odată pe cadru (`_gb`, `oT/oH/oW/aH`, + pet / Lumi / tanc în `_GX`; în afara buclei valorile de < 150 ms); `countTo` = o singură animație pe cifră; `renderTop` rescrie numele doar când se schimbă; `stFire` încearcă măsurarea max 1×/s; numele monștrilor (interval 250 ms) – întâi citește tot, apoi scrie; limită de elemente vii (cifre 14 / 22 la crit, slash 8, fireboom 8 – scânteile aveau deja 36); salvarea după kill grupată (`saveSoon`, max 1/s, salvare sigură la `pagehide` / minimizare).
- Rezultat (burst de 10-12 kill-uri, CPU ×6): cel mai lung cadru 230-420 ms → 70-200 ms; `perf_phone story` 54 fps / 3,0 ms (înainte ~50 / 4,3), `rush` 48 fps / 4,7 ms (înainte ~41 / 6,6). Testat: cont nou, salvare avansată (hordă), Spire, Companion Trial, flush la pagehide – 0 erori JS. Vizual neschimbat.
- 🖼 Nu lipsesc poze. Fișa Ember: nu e nevoie (nimic nou pentru jucători).

## ✅ 4 dec 2026 – v0.270.0 LIVE: panoul LEVEL UP mai mare (Discord, Sisyphus: „i can never see it at all”)
- Pagina CHARACTER, jos: titlul scurtat (`LV.138 → 139` în loc de `LEVEL UP · 138 → 139`; la promote `→ CLASA`) și mărit 3 → 4,6 cqw; rândurile XP / GOLD 3 → 3,9 cqw, iconițe 4 → 4,8 cqw, alb cu umbră neagră; `fitLine` pe fiecare rând (numerele lungi nu ies din ramă); MAX 4 → 5 cqw.
- Testat 360 px cu salvarea avansată (level up + promote): 0 erori. 🖼 Nu lipsesc poze.

## ✅ 4 dec 2026 – v0.268.0 LIVE: FORGE RESONANCE (Marius: „Ok go”)
- Discord, Sisyphus: „resonance when every slot hits 10, 20, 30”. Slotul cel mai slab decide treapta (`fgResLv`, `fgResT`, `fgResPct`): toate 8 la +10 = +2 % ATK / HP, +2 % pe fiecare +10, la +50 încă +5 %, la +100 încă +10 % (max +35 %). Intră în `gearTotals` (POWER, AUTO EQUIP). Caseta FORGE RESONANCE în fereastra itemului (sub FORGE) + toast când urci o treaptă.
- Câștig de putere măsurat (salvarea avansată): +10 → +1,6 %, +40 → +6,3 %, +50 → +11,8 %, +80 → +16,5 %, +100 → +27,6 %. Testat 360 px, 0 erori.
- Live pe `main` + fișa Ember + răspuns Torque Bot lui Sisyphus. 🖼 Opțional: iconiță Resonance (acum casetă din cod).

## ✅ 4 dec 2026 – v0.267.0 LIVE (Marius: „Ok fă toți pașii”): sugestiile lui Sisyphus (Discord)
- **TRANSCENDENT (7★)** ×1,27 → **×1,8** (`G_TR`, `gradeMul`): bate tot din capitolul următor în afară de Ascended (cap. 4: Trans 6,08 vs Mythic cap. 5 5,97 / Ascended cap. 5 6,20). Celelalte grade neschimbate (regula din 1 dec rămâne pentru ele), Limited neschimbat. Piesele Transcendent deja avute primesc aceeași creștere o dată (`P_.tr18`, doar ATK / HP / DEF plate) – testat: identic cu un item nou.
- **GUARDIAN** de la cap. 5: șansa de item după etapă – X-10 25 %, X-20 50 %, X-30 75 %, X-40 100 % (`guP`, `dropItems(...,st)`); cap. 1-4 rămân 100 %. Gold / XP / pietre / embers neschimbate. DROP RATES arată noile procente.
- Testat: cont nou + salvarea avansată (ff_test), migrarea, DROP RATES – 0 erori. Tabel înainte/după arătat lui Marius. Botul i-a răspuns lui Sisyphus.

## ✅ 4 dec 2026 – v0.266.0 LIVE: fix „se văd două caractere când umblă” (Marius)
- Cauza: la mers eroul pune cadrul de mers direct (`setFrame`), dar stratul de amestec (`.fxnx`) rămânea vizibil cu cadrul de idle → 2 eroi suprapuși. Acum `setFrame` stinge stratul, eroul nu se amestecă cât merge / aleargă, iar petul și monștrii se amestecă doar în idle (mersul = cadre curate).
- Verificat cadru cu cadru (`/tmp/rec_walk.py`, mers între valuri, salvarea avansată): un singur erou; ff_test cont nou + avansat + Boss Rush: 0 erori.

## ✅ 3 dec 2026 – v0.265.0 LIVE pe `main` (Marius: „Ok live”) + fișa Ember actualizată. Fost preview `preview-smooth-dragon`: DRAGONUL FLUID (Marius: „de ce video poți face foarte fluid dar jocurile nu?” → „vreau din eternal”)
- Ideea: aceleași poze ale lui Marius, dar **amestec între cadre** (al doilea strat `.fxnx` cu cadrul următor, opacitate = cât din cadru a trecut – `fxBlendInit` / `fxBlend`) + **mișcare calculată** pe `requestAnimationFrame`, ca în video-uri.
- Dragonul (`dragonFly`): intră în picaj pe o curbă cu frână (`eOutBack`) și înclinare, inspiră (pieptul se umflă 7 %, capul înapoi), recul cât suflă, pleacă în arc cu nasul în sus; cadrele de zbor / gură amestecate.
- Jetul de foc (`dragonStream`): pe rAF în loc de `setTimeout` 75 ms; „țâșnește” din gură (scaleX 0→1 în 0,2 s), pâlpâie (scaleY), se subțiază la final; ținta recitită tot la 75 ms (fără layout pe fiecare cadru). Scântei: canvas propriu `.fxembers` (z 61, 1x, se șterge singur) – `fxEmber`; + scântei pe monștri la fiecare val de foc.
- BURN: flăcările de pe monștri amestecate pe rAF (`BURN_LIVE` / `burnVis`); intervalul vechi ține doar damage-ul (balanța neschimbată).
- POWER SAVE / calitate LOW (`lowFx`) = exact ca înainte.
- Testat: filmat la 60 fps EXACT cu `tools/rec_skill.py` (nou: Playwright clock oprit, timpul avansează câte 1/60 s între poze) cu salvarea avansată, vechi vs nou – 0 erori; `perf_phone.py story`: 53,1 fps / 4,09 ms (main: 50,6 fps / 3,93 ms – la fel). Filmuleț înainte/după trimis lui Marius.
- **Actualizare (Marius: „vreau o bătălie cu boss înainte și după, eroul, pet-urile, tot”)**: amestecul între cadre e acum pe TOT ce are cadre în luptă – eroul (`fxB(heroBody…)` în `combatStep`), monștrii și boșii (`g.img`), petul (`petImg`), drona (`droneImg`, plutire + atac), Lumi, tancul (`opTk`). Helper generic `fxB(el,poziția A,poziția B,k)`; la atac `fxK` ține cadrul clar ~30 % din timp și abia apoi îl topește (lovitura rămâne „tare”); idle / mers = amestec continuu.
- Filmat cu `tools/rec_battle.py` (nou): bossul cap. 8 (The Abyssal Sovereign), salvarea avansată, eroul nemuritor, 12 s + dragonul la secunda 6, vechi vs nou + încetinit ×0.4 – 0 erori. `perf_phone.py story`: 46,8 fps / 4,88 ms / Layout 0,52 (main: 50,6 fps / 3,93 ms) → ~1 ms în plus pe cadru, sub ținta de 8 ms; pe LOW / POWER SAVE nimic în plus.
- **Verificare 3 dec (seara):** cadru cu cadru la boss (cap. 8) s-au văzut FANTOME (2 tridente / 2 săbii) când amesteci cadre de atac foarte diferite → acum loviturile = tăietură curată, amestecul rămâne doar pe bucle (idle / walk / zbor / dragon / flăcări). Refilmat: curat, 0 erori JS.
- **Rămase pe viitor:** buton SMOOTH separat (cere poză nouă de Settings, rând 8); cadre RIFE pentru atacuri. Propuse inițial: lovituri cu ritm (pregătire lentă → lovitură rapidă → revenire), hit-stop 60–90 ms la crit / boss, recul monstru după putere, urmă de sabie; mai târziu cadre intermediare reale (RIFE) pentru atacurile eroului.
- **3 dec seara (după „Ok”):** am găsit că ritmul loviturilor, hit-stop, reculul și zguduirea EXISTAU deja (v0.166/v0.175) → adăugat doar: recul după cât din viață ia lovitura; amestecul ascultă de Settings › ANIMATIONS (nu e loc pe poza Settings pentru rând nou); opacitate în trepte de 1/8; la monștri amestec doar când sunt ≤ 3 sau boss.
  - Teste: cont nou (bătălia 8, fără erori), salvare avansată, Boss Rush, Companion Trial, Spire → 0 erori JS; ANIMATIONS OFF → 0 straturi vizibile. perf_phone: story 49.6 fps / 4.3 ms (main 43 / 6.0), rush 40.6 fps / 6.6 ms (main 37 / 7.3). Cadru cu cadru: fără fantome.
  - Video: „Eternal Ascent boss v2 (before vs after).mp4”. ⏭ Dacă Marius zice DA: git pull, versiune > 0.264.0, build.py, test 360 px, merge pe main, fișa Ember.
⏭ După OK: merge în `main`, `git pull` + versiune mai mare decât main (main = 0.264.0), build, test 360 px (cont nou + avansat, `ff_test`), push, fișa Ember (nu e nevoie – doar vizual). 🖼 Nu lipsesc poze.

## v0.264.0 LIVE (3 dec 2026, Marius: „ok go live”) – RUNE FORGE: AUTO ×2 + EXIT CU RUNDA SALVATĂ (Marius: „bagă și aici auto X2” + „să putem ieși… să nu pierdem șansa și dacă intru iar să nu fie altă șansă la puncte, să rămână același joc”)
- Butoane noi sub bara de mutări: **EXIT** (stânga) și **AUTO ×2** (dreapta, stilul Egg Merge; alegerea ținută în `P_.rf.auto`).
- **Runda în curs** în `P_.rf.cur` {b: tabla (culoare + 10 blast / 20 dragon), sc, mv, rs: seed, pd: mutarea în curs}; salvată la start (încercarea se consumă o dată), la fiecare mutare și la EXIT. Meniul: „Your round is saved…” + **CONTINUE** (nu consumă încercare). `rfResult` șterge `cur`.
- **Fără „altă șansă”**: runele noi și SHUFFLE vin din `rfRnd()` (mulberry32, seed salvat); mutarea în curs (`pd`) se salvează ÎNAINTE de rezolvare → aplicația închisă în mijlocul cascadei = la reintrare mutarea se rejoacă IDENTIC (testat). Închis în primele 180 ms = mutarea nu contează, tabla e aceeași.
- AUTO (`rfBest`): mutare validă la întâmplare („ca un jucător obișnuit”), totul ×2 (`rfWait` /2 + clasa `rf-x2`). 8 runde: median ~3 000 (varianta „cea mai bună mutare” dădea ~5 000 și ar fi dominat ranking-ul). Mâna e blocată cât e AUTO pornit.
- Testat 360 px (cont nou + salvare avansată): start, mutare, AUTO, EXIT, CONTINUE, reload în mijlocul mutării, final cu recompense – 0 erori.
- Live: urcat pe `main` (0.264.0) + fișa Ember actualizată (Rune Forge: AUTO ×2, EXIT / CONTINUE).

## v0.263.0 LIVE (3 dec 2026) – SOUL ORBS PENTRU TANC ȘI LUMI (Marius: „merită echipamente și lor?” → propunere: fără echipament nou, doar sub-stats noi pe Soul Orbs → „go live”)
- 4 tipuri noi de Soul Orb (cad în Companion Trial ca celelalte, `ORB_T`): **TANK DMG** (+3 → +22 %, damage-ul tancului), **OVERCHARGE** (+0,5 → +4 % ATK în plus la buff), **LUMI HEAL** (+4 → +30 % heal), **LUMI SHIELD** (+0,5 → +4 % reducere în plus, max 60 %). Folosesc pozele orbelor existente (`ORB_IMG`: droneDmg / atkPct / hpPct / defPct) cu alt chenar de culoare. Se văd în totalurile Companion Gear și pe paginile TANK / LUMI (`cgT`).
- Testat 360 px: orbele în bag, în locașuri, totaluri, paginile TANK / LUMI, lupta – 0 erori.
## v0.262.0 LIVE (3 dec 2026) – SKILLURI INVERSATE: TANCUL = ATAC + BUFF, LUMI = HEAL (Marius: „tankul trebuie pe attack și buff și pet support pe heal” → „bagă direct pe live”)
- Tancul: lovitura rămâne (3 × damage-ul dronei); în loc de heal → **OVERCHARGE** la 10 s: rază albastră, eroul are +10/14/18/22/25 % ATK (după tanc) timp de 4 s pe atacul de bază și skilluri (`C.ovc`, `C.ovcA`); Titan → **TITAN CORE** +10 % CRIT în OVERCHARGE (`C.ovcC`). RUNE SHIELD scos de la tanc.
- Lumi: steaua 55 % → **30 %** din damage-ul petului; **HEAL LIGHT** la 8 s, 3 % → 7 % HP max cu nivelul petului (`lumiHealPct`, raza verde pleacă de la Lumi); **RUNE SHIELD** de la Pet Lv.100 (-30 % damage 3 s la 12 s, `lumiShOn`, `C.opSh` în `hurtHero`).
- Paginile TANK și LUMI + ghidurile au textele noi. Testat 360 px (salvarea avansată): buff activ, HP crește din heal-ul lui Lumi, scut, pagini – 0 erori.
## v0.261.0 LIVE (3 dec 2026) – PROFIL REFĂCUT + IDLE MODE (Marius: „buton de idle direct în profil, jocul intră instant în idle mode” + „rework puțin la profil de unde schimbăm cadrele, adăugăm titlurile noi”)
- Profilul (avatarul de sus → `openProfile`, panoul `ach pf3p`): cartea eroului cu rama și titlul purtate, nume + ✎, rang, LEVEL / POWER / BEST STAGE, buton **IDLE MODE**, tab-uri **TITLES** (2 coloane) / **FRAMES** direct în profil (aceleași reguli ca în ACHIEVEMENTS), SETTINGS / TITLE SCREEN / RESET (apasă de 2 ori). Vechiul profil cu poza fixă (`.pf2`) nu mai e folosit.
- IDLE MODE (`idleOn` / `idleOff`, `#idleScreen`): ecran negru peste joc, lupta merge mai departe (arena `visibility:hidden` = mai puțină baterie), ceas, etapa, câștigurile de când a intrat (gold + gold/min, monștri + /min, boși, level up, etape noi, iteme), timpul; **atinge de 2 ori** ca să ieși; Wake Lock (ecranul nu se stinge) unde merge.
- Testat 360 px cu salvarea avansată: profil, titluri, rame, idle 25 s (lupta a continuat, a trecut o etapă), ieșirea – 0 erori.
## v0.260.0 LIVE (3 dec 2026) – TANCUL DRONEI (Marius: „go live”)
- Ramura `preview-outpost` unită în `main`: tancul apare la Drone Lv.20, crește cu drona (3 × damage-ul dronei), tanc nou la Drone Lv.20/50/90/130/170, HEAL BEAM, Titan + RUNE SHIELD, pagina TANK pe pagina DRONE, Lumi mai mare. Fără bază, fără Iron Cores (detalii mai jos).
- ⚠ Versiunea 0.259.0 e folosită de preview-ul Awakening (alt chat) – live-ul tancului e 0.260.0; Awakening trebuie să ia o versiune mai mare la merge.

## ⏳ 3 dec 2026 – AWAKENING NOU în PREVIEW pe ramura `preview-awakening` (v0.259.0, NU e live): 5 stele cu quests + SOUL TRIAL (umbra eroului) + conceptul #AW1 (aripi, sabie de dragon, Awakened Form). Detaliile în `NEXT_STEPS.md` de pe ramură. Așteaptă OK-ul lui Marius pe concept + demo.
## v0.259 PREVIEW (actualizare 2, 3 dec 2026) – TANCUL CREȘTE CU DRONA, FĂRĂ IRON CORES (Marius: „așa vreau și tancul” – ca Lumi cu petul; „dai delete la resursa nouă și scoți din joc”)
- Scos: Iron Cores (`P_.ic`, `opDrop`, `opCost`, `opCap`, `opFarm`, iconița `ic_core`), butonul UPGRADE, nivelul propriu al tancului (`P_.op`).
- Acum: tancul apare la **Drone Lv.20** (ghid o dată, `P_.tutOp`); damage = `3 × droneAtkPct()` × [1; 1,1; 1,2; 1,35; 1,5] (nivelul dronei + DRONE DMG din Companion Gear); tanc nou la **Drone Lv.20 / 50 / 90 / 130 / 170** (Cannon, Laser, Rocket, Plasma, Titan) cu „TANK EVOLVED!” singur când drona trece pragul; heal 3 / 4 / 5 / 6 / 7,5 % max HP la 8 s; Titan + RUNE SHIELD.
- Pagina TANK (butonul de pe pagina DRONE) = doar informații, ca pagina lui Lumi.
- Testat 360 px cu salvarea avansată: ghidul, evoluția la Drone Lv.50, pagina, Titan la Lv.175 – 0 erori.
## v0.259 PREVIEW (actualizare, 3 dec 2026) – BAZA SCOASĂ, doar TANCUL (Marius: „baza nu îmi place, dai delete, lasă doar tankul, scoți tot ce ține de bază, fă tankul puțin mai mare, pet helper și el puțin mai mare, restul e ok”)
- Scos: baza din luptă (`.opw`), aterizarea/decolarea dronei (`opLaunch/opLand/opDroneTick`), pozele `op_base.webp`, `ic_outpost.webp`, #OP1. Pagina se cheamă acum după tanc (butonul **TANK** pe pagina DRONE, iconița `ic_cannon`), formele = cele 5 tancuri, evoluția „TANK EVOLVED!”, ghidul „NEW: BATTLE TANK”.
- Tancul mai mare: `OP.th` .5 → .66 × cellh, stă chiar în spatele eroului (`opPlace`). Lumi mai mare: `LUMI.h` .5 → .6.
- Testat 360 px (salvarea avansată): luptă T1 + T5, pagina, butonul, evoluția, deblocarea + ghid – 0 erori. Filmuleț nou trimis.
## v0.259 PREVIEW pe ramura `preview-outpost` (3 dec 2026) – OUTPOST: baza dronei + mini-tancul (NU e live – Marius vede demo-ul întâi)
- Marius: „o mică bază în spatele eroului, de acolo iese drona în luptă, și un mini tanc care trage foarte tare și dă heal la erou cu o rază; baza se face upgrade, la fiecare upgrade tanc diferit și skills mai bune, cu lasere” → „ai acces la Google și ChatGPT să faci animații fluide”. Decizii („cum propui tu”): resursă nouă IRON CORES, deblocare la Drone Lv.20, 5 forme.
- Pozele (toate de Claude în ChatGPT, `PROMPTS_OUTPOST.md`, #OP1-#OP10, urcate ca pack prin GitHub Upload, tăiate cu `tools/cut_outpost.py`): `assets/op_base.webp` (5 baze), `assets/op_tank.webp` (5 tancuri × 8 cadre de tragere), `fx_opboom.webp` (explozie 0-3, heal 4-7), `fx_opproj.webp` (obuz, rachetă, plasmă, laser-hit, scut 4-7), `assets/ui/op/ic_*.webp` (core, outpost, cannon, laser, rockets, plasma, heal, shield). Originalele în `art/outpost/`.
- Cod (`OP`, `opStep`, `opFire`, `opHeal`, `opShield`, `openOutpost`, `opDrop`, `tryOpUnlock`): baza stânga-jos, eroul și monștrii urcă cu .15 cellh (`.game.hasop .arena{--ground}`). Drona aterizează în bază la `runOut` și decolează la `runIn` (`opLaunch`/`opLand`, `opDroneTick` în `droneStep`). Tancul trage la 4 s (cadrul 3 al animației): T1 obuz, T2 laser care străpunge 2, T3 3 rachete, T4 plasmă (+50 % la boși), T5 2 lasere care străpung 3 + RUNE SHIELD (-30 % damage 3 s la 12 s, în `hurtHero`). HEAL BEAM la 8 s (3 % → ~8 % max HP). Damage `opAtk = (0,8 + 0,02/nivel) × [1;1,15;1,3;1,5;1,75]` × ATK (sursa 'drone').
- Nivel 1-100, max `10 + 10 × capitolul`; formă nouă la 20/40/60/80 (evoFx). Cost: Iron Cores `3 + nivel/3` (total 114 până la 20, 747 până la 60, 1 914 până la 100) + gold 4-24 % dintr-un level-up al eroului. Iron Cores: boss nou 6-8, boss 3-5, mini 1-2; boși rejucați max 80 / zi (`P_.icD`). La deblocare +20 Iron Cores + ghid în 3 pași (`P_.tutOp`).
- Pagina: butonul BASE pe pagina DRONE (sub BLADE) → `openOutpost` (panou `drg opp`).
- Testat 360 px cu salvarea avansată: toate 5 formele în luptă, laser/rachete/plasmă/scut, heal, aterizare/decolare, pagina, evoluția, deblocarea + ghid; perf story cu OUTPOST Lv.85: js 4,05 ms/cadru, Layout 0,5/cadru, 0 erori (fără: 2,96 ms). Filmuleț trimis lui Marius.
- ⏭ După OK: merge în `main`, build, fișa lui Ember (OUTPOST, Iron Cores). 🖼 Nu lipsesc poze.

## v0.259.0 (3 dec 2026) – PREVIEW pe ramura `preview-awakening` (NU e live – Marius vede demo-ul întâi): AWAKENING NOU + SOUL TRIAL
Marius: „La Awakening trebuie făcute anumite quests pentru a debloca și la sfârșit ne batem direct Soul Trial. Fără Soul Shards, doar un mic challenge.” + „alte versiuni ale eroului, aripi, la fiecare Awakening ceva nou pe el (arma, aripi)”.
- **5 stele, doar pentru EROU** (dragonul are PROMOTE). Cercul 3 de pe CHARACTER = AWAKENING (poza eroului la steaua de acum, „!” când poți face Soul Trial) → `awnOpen()` (panel `drg awn`): stelele, ACUM ➜ URMĂTOAREA (pozele #AW1), quests cu bare de progres, butonul ⚔ SOUL TRIAL, lista celor 5 stele.
- Quests (`AWN[n].q`): nivel erou, capitol, monștri / boși învinși (contor de la începutul stelei: `P_.awn.b` din `achI().k/.b`), Pet / Drone / Dragon Lv, FORGE +N, Rune Forge / Egg Merge score, Spire floor, piese Ascendant. Fără resurse noi.
- **SOUL TRIAL** (`awnTrial`): DG `kind:'soul'` cu `sp` – umbra eroului (`ENEMY.soul` = `rivalT(0)` cu foaia `assets/aw_shadow.webp`, făcută din `hero_f1.webp` cu `tools`-ul din chat: violet-negru, roșul aprins păstrat). HP = DPS-ul tău × 20 s × `AWN_TRIAL[n]` (.78 → 1.1), ATK = Arena × .17 × același → câștigi în ~25 s cu ~1/3 HP. Pierzi / LEAVE → încerci iar oricând. Câștig → steaua + `evoFx` „AWAKENED!”. Umbra nu dă embers / încercări Rune Forge / achievements.
- Efecte (cumulative): ★1 HP/ATK/DEF +8 % + atacul de bază → bleed (15 %); ★2 +18 %, Dragonfire Wrath +25 % + armură spartă (+15 % dmg primit, 6 s); ★3 +30 %, Berserk +3 s și +8 % lifesteal; ★4 +44 %, scut +8 % Max HP și întoarce 25 % din ce blochează; ★5 +60 %, Wrath stun (1,5 s / boși 0,75 s), atacul de bază → burn (20 %). Aura în luptă: `.knight.awn1-5 .awkaura` (gradient + scântei, fără filter). Bleed / burn / stun pe monștri fără filter (își păstrează culorile).
- Bug prins la test: `sysStep` (arena veche) rula pentru orice DG cu `sp` → excepție → bucla jocului se oprea (`pw_run` NU arată erorile din requestAnimationFrame – la teste noi învelește `loop` cu try/catch, vezi /tmp/a10.json din chat). Reparat: `DG.kind!=='soul'`.
- Testat 360 px cu salvarea avansată + cont nou: pagina, quests, Soul Trial câștigat / pierdut, efectele ★5 (bleed/burn/vuln/stun), aura; perf story 51 fps, flash_test 0 re-intrări, 0 erori. Filmuleț trimis lui Marius.
- ⏭ Look-ul în luptă (după OK-ul lui Marius pe conceptul #AW1): aripi ★2 și ★4 ca strat separat (8 cadre), eroul v2 (★3: sabie de dragon) și v3 (★5: Awakened Form) = foi noi (idle, walk, atac 16, lovit, KO, skill). Apoi merge în `main` + fișa lui Ember.
- 🖼 Lipsesc: aripi ★2, aripi ★4, foile eroului v2 și v3, (opțional) iconița Soul Trial.
## v0.258.0 (3 dec 2026) – cercurile de pe pagina CHARACTER cu nume (Marius: „pui scris pentru fiecare; 3 iconițe de skills trebuie doar o pagină, celelalte lăsăm pentru Awakening și altceva; prima să fie dragonul”)
- `#csSk` (rândul cu 4 cercuri): **DRAGON** (`sk_dinf` → `openDragon`) · **SKILLS** (`sk_ult` → `skillsSheet`, toate skillurile într-o pagină) · **AWAKENING** (încuiat, lacăt, toast „arrives in a later update”) · **SOON** (încuiat, „?”, încă nu știm ce). Numele pe o plăcuță sub fiecare cerc (`.sk-lb`). Punctul roșu al dragonului rămâne pe primul cerc.
- 🖼 Lipsesc (opțional, desenate acum din cod): iconița AWAKENING și iconița pentru al 4-lea cerc – când știm ce vine acolo.
## v0.257.0 (3 dec 2026) – pagina nu mai „apare încă o dată” (Marius: „când deschid o pagină parcă mai apare o dată”)
- **Cauza** (filmat cadru cu cadru): animația de intrare era o clasă (`.pgpop` / `.pgfade`) care ÎNLOCUIA animația proprie a paginii (ex. `.panel.drg` la DRAGON). La final clasa se scotea → animația proprie pornea din nou → fereastra mai intra o dată. În plus: lumina aurie (`pgsweep`) trecea după ce pagina era deja deschisă (părea a doua apariție), iar la PETS / DRONES formele mari (`pet3_f3`, `drone_f4`…) și iconițele apăreau după pagină.
- **Reparat**: intrarea e acum Web Animation (`el.animate` – fade pe pagina întreagă + zoom mic pe conținut, fără opacitate dublă), nu mai repornește nimic; lumina aurie scoasă; așteptarea pozelor max 0,45 s; `uiWarm` decodează dinainte și formele pet / dronă (bugetul `EA_UIPIN` 150 MB); copia de la închidere nu-și mai repornește animațiile (`.pgghost *{animation:none}`).
- `tools/flash_test.py` verifică acum și **RE-INTRAREA** (după ce pagina e gata, imaginea nu mai are voie să se schimbe) + lista pozelor întârziate. Rulat cu salvarea avansată: 12 pagini – 0 re-intrări, 0 cadre negre, 0 poze întârziate, 0 erori; perf story 54,6 fps / 3,15 ms. 🖼 Nu lipsesc poze.
## v0.256.0 (3 dec 2026) – RUNE FORGE: iconițe la recompense + titlul nu mai e tăiat (Marius: „visual bug și ar trebui să apară icoanele de la rewards”)
- Titlul ferestrelor Rune Forge / Egg Merge / Relics (`.rf-card h2, .rl-pg h2`) era tăiat de nestemata din mijlocul plăcii de sus → coborât (margin -47px), 22 px, letter-spacing .06em, pe un rând.
- Recompensele de la final (Rune Forge și Egg Merge) au iconițe: `RW_IC` + `rwRow` (gold `hi_gold`, Promotion `hi_promo`, Pet Essence `ic_pet`, Drone Parts `ic_gear`, Dragon Embers `sp_ember`, Wyrm `wyrm`). Relic Dust = punga `cgi_dust` colorată mov (`.rw-rd`) – nu are încă poză proprie. Grila `minmax(0,1fr)` ca să nu iasă din fereastră.
- Testat 360 px cu salvarea avansată (meniu, rezultat RF, rezultat Egg, RELICS), 0 erori. 🖼 Opțional: iconiță proprie pentru Relic Dust.
## v0.255.0 (3 dec 2026) – FĂRĂ PÂLPÂIT la pagini + intrare / ieșire mai frumoasă (Marius: „când deschid pagini pâlpâie ceva, așa a fost și la Torque Empire; mai vreau animații mai faine”)
- **Cauza** (filmat cadru cu cadru, CPU ×4, `tools/flash_test.py`): (1) ferestrele (`panelWrap`: DRAGON, SETTINGS, ACHIEV., SETS…) apăreau cu fundalul încețoșat, dispăreau un cadru și apoi intrau din nou cu fade; (2) paginile mari (CHARACTER, BAG, PETS, DRONES, DUNGEONS, RUNE FORGE, EGG MERGE) arătau întâi fundalul gol, apoi conținutul „sărea”, iar pozele (ramele DUNGEONS din `::before`) apăreau după.
- **Reparat** (`pgIn`, ca la Torque Empire): pagina / fereastra stă invizibilă (`pgpre`) până se decodează pozele ei (`uiUrls` – și `::before/::after`; max 0,26 s), apoi intră TOATĂ odată (fade + zoom cu ridicare ușoară). Cât intră, lupta rămâne vizibilă dedesubt (`body.pgwait`), deci fără ecran negru. Pozele paginilor rămân decodate (`EA_UIPIN`, LRU max ~94 MB); `uiWarm` decodează pe rând fundalurile paginilor la 9 s după pornire → prima deschidere e și ea rapidă.
- **Animații noi**: o lumină aurie trece pe diagonală peste pagina nouă (`.pgsweep`); la ÎNCHIDERE pagina nu mai dispare brusc – o copie („fantomă”, `pgOut`, fără clicuri, scroll și canvasuri păstrate) se micșorează și se stinge în 0,2 s. Respectă setarea ANIMATIONS (off = fără). `cmpscreen` are animația ei.
- Chip-ul „POWER ▲” se ascunde când se deschide o pagină.
- Testat pe 360 px cu salvarea avansată: 12 pagini deschise + închise filmate (0 cadre negre / goale, 0 fantome rămase), deschideri rapide repetate, PET SKILLS peste PETS, perf story neschimbat (39 fps la CPU ×6 = la fel ca v0.254 în același sandbox), 0 erori. 🖼 Nu lipsesc poze.
- **Regulă pentru orice pagină nouă**: să aibă id care se termină în `screen` (sau să folosească `openPanel`) → primește singură anti-flash + animațiile. Test: `python3 tools/flash_test.py /tmp/fl`.
## v0.252.0 (3 dec 2026) – ACHIEVEMENTS LIVE (preview arătat, Marius: „go live”)
- `ACH`: 11 categorii × 5 stele (CONQUEROR stage, SLAYER monștri `P_.ach.k`, BOSS HUNTER `P_.ach.b`, ASCENSION nivel, DRAGON LORD, DRAGON TAMER promote, SET COLLECTOR seturi de 4 văzute `P_.ach.sets`, FORGEMASTER, RUNE MASTER, EGG MASTER, COMPANIONS pet+dronă). Contoarele noi în `loot()` (`achKill`) – pornesc de la 0 pentru toți.
- CLAIM pe stea: gold `goldCost(nivel)×(.15+.1×stea)` + Promotion Stones `(2+2×stea)×1,3^(cap-1)`; ★3 = titlu, ★5 = titlu legendar animat (`TITLES`, clase `tt-glow/fire/ice/venom/arcane/gold/rainbow` – prefix `tt-` pentru că `.glow` exista deja în joc). Total pe tot jocul ≈ 25 de level-up-uri în gold.
- `FRAMES`: 8 rame de avatar (#AC1 → `assets/ui/ach/fr_N.webp`), deblocate din stele (5 / 40 stele totale, ★3/★4/★5 la anumite categorii); Golden Dragon + Celestial animate. Rama aleasă în jurul `#tbAvatar` (`achAvatar`), titlul în cadrul de sus lângă nume (`#tbTitle`, `fitLine`).
- Pagina: buton ACHIEV. pe hero page (`#csAch`, punct roșu `#achDot`), 3 taburi ACHIEVEMENTS / TITLES / FRAMES, animația `evoFx` la titlu / ramă nouă. Iconițe #AC2 → `assets/ui/ach/ic_N.webp`.
- Ranking: `lbProf().ac = [titlu, ramă]`; serverul (`server/ea.js` în repo-ul Torque Empire, `cleanProf`) păstrează `ac`; fișa eroului arată titlul. Fișa lui Ember actualizată.
- Testat pe 360 px (salvare avansată + 2 min accelerat), 0 erori. 🖼 Nu lipsesc poze. (Alt chat a pus v0.251 – Dungeons REWARDS – în paralel; rebase făcut.)
## v0.251.0 (3 dec 2026) – DUNGEONS: banda REWARDS înainte de intrare (Marius: „la dungeon înainte să intrăm poți pune ce rewards primim”)
- Pe vitrina fiecărui dungeon (pagina DUNGEONS), sus: `dgRw` / `dgRwHtml` – cifrele vin din aceleași funcții ca recompensele reale, deci se schimbă cu nivelul ales:
  - ETERNAL SPIRE: recompensa următorului etaj x10 (`resGift(2*BOX_K)`: XP, Promotion, Essence, Gears) + „gold & XP every floor · Legendary/Mythic item at floor N”.
  - BOSS RUSH: cutia la fiecare 3 boși (`resGift(BOX_K/3)`) + „gold, XP & Promotion Stones from every boss”.
  - RESOURCE: pe nivel de golem la MINE LV. ales (`resLvGift`) – XP, Gold, Essence, Gears + Promotion la 3 nivele; se schimbă cu ◀ ▶.
  - COMPANION: la bossul final, TRIAL LV. ales: Companion Gear (1+lv/3), Orbs (1+lv/4), XP, Gold + gradul maxim care poate cădea și % de gear pe monstru. Blocat → doar ce dă.
- Testat 360 px cu salvarea avansată (toate 4 taburile, MINE LV. 8→7, intrare în Resource + lupta) și cu cont nou, 0 erori. 🖼 Nu lipsesc poze. ✅ Fișa lui Ember actualizată.
## v0.250.0 (3 dec 2026) – EGG MERGE: AUTO ×2 (Marius: „mod automat ×2 în caz că cineva nu vrea manual”)
- Buton AUTO ×2 sub BEST (`#egAuto`, ținut minte în `P_.egg.auto`): ouăle cad singure, fizica merge de 2 ori pe cadru. `egBotX()` alege locul: ou la fel dedesubt (+), ou la fel lângă (+), cel mai jos, nu acoperi ouă mai mici cu unul mare, evită linia roșie. Pas nou în ghid.
- Test: AUTO a făcut ~21k scor în ~100 s → gold-ul din Egg Merge plafonat la scor 10k (`u` max 5, la fel ca Promotion Stones). Wyrm Shards erau deja max 15 (+3 / hatch), Embers max 2.
- 0 erori. 🖼 Nu lipsesc poze. ⏭ Urmează: ACHIEVEMENTS (titluri animate + rame de avatar), Marius: „începe”.
## v0.254.0 (3 dec 2026) – PREVIEW `preview-ch9`: setul ASCENDANT pe 8 piese (Marius: „set la fiecare capitol, nu sărite; glow când punem piese; de la prima piesă până la final”)
- FIECARE piesă purtată (1-8) dă ATK % + HP % după capitolul ei: `setP(t)=2 % + 0,25 %/cap.` (cap. 9 = 4 %/piesă, 8 piese = 32 %). 4 piese = SOUL ECHO (al 5-lea atac), 8 piese = SOUL ECHO II (al 3-lea atac). Butonul SETS arată x/8.
- Pagina setului: tabel cu TOATE capitolele 1-50 (1 / 4 / 8 piese, ecou), rândul capitolului tău evidențiat, derulat la el.
- Glow: sloturile cu piese de set au o strălucire mov care pulsează (`.slot3.setg`, mai tare cu mai multe piese); bannerul apare la FIECARE piesă nouă (x/8, bonusul total), cu ACTIVATED la 4 și 8.
## v0.253.0 (3 dec 2026) – PREVIEW pe ramura `preview-ch9` (NU e live – Marius vede demo-ul întâi): SET UNIC ASCENDANT + CAPITOLUL 9 „The Crypt of the Dead”
- **SETUL UNIC** (Marius: „prea multe seturi – doar unul, fiecare cu mai multă putere; se combină, dar bonus mai mic”): cele 7 seturi → **ASCENDANT** (`GSET` cu un singur set, emblema #SE2 `assets/ui/set/set_asc.webp`). Puterea piesei = capitolul ei (`it.ch`). 2 piese = ATK % + HP % `setV(t)=4 % + 0,5 %/cap.` după a 2-a cea mai bună piesă; 4 piese = încă o dată `setV` după a 4-a piesă + SOUL ECHO (al 5-lea atac de bază = ecou `100 + 5 %/cap.` din ATK). Amestecat = bonusul după piesa cea mai slabă (ales de Marius). Gauntlet dă același set cu capitolul lui. Itemii vechi devin Ascendant (`P_.set1`). Efectele vechi (BLOODLUST, REGROWTH…) scoase (cârligele rămân, nu fac nimic). Pagina ASCENDANT SET: piesele purtate (Ch.X), tabel cap. 1/5/9/20/35/50. Achievement SET COLLECTOR = capitolul setului complet (`A.setT`, prag 1/3/6/9/15).
- **CAPITOLUL 9 – The Crypt of the Dead** (`CHAPTERS` n:9, câmpurile `crypt1..3`, harta #M12 `assets/map8.jpg`, `FIELD_LIGHT.crypt`): Grave Walker (`skel`, #120-#123), Wailing Wraith (`wraith`, #124-#127), mini-boss The Bone Knight (`bknight`, #128-#132, BONE SPIKES la 7 s = lovitură 1,5 + stun 1 s), boss The Lich King (`lich`, #133-#137, SOUL STORM la 8 s = lovitură 1,6 + se vindecă 6 %; pasiv RISE, MY SERVANTS: sub 50 % HP cheamă 2 Grave Walkers). Gauntlet-ul se mută la capitolul 10 (SEQ = 10; cap. 10-50 = amestec din 1-9).
- Pozele: toate făcute de Claude în ChatGPT (`PROMPTS_CH9.md`), urcate prin GitHub Upload ca „pack” (mai multe poze dintr-o conversație lipite una sub alta: `tools/split_pack.py`), originalele în `art/new9/` și `art/12x-13x_*.png`. Unelte noi: `tools/make_ref_ch9.py`, `tools/split_pack.py`.
- Testat pe 360 px cu salvarea avansată (cap. 9): valuri normale, BONE SPIKES, SOUL STORM, RISE MY SERVANTS, CHAPTER 9 CLEARED, pagina setului; 0 erori. Filmuleț trimis lui Marius.
- ⏭ După OK-ul lui Marius: merge în `main`, fișa lui Ember (Gear Sets → Ascendant, capitolul 9). 🖼 Nu lipsesc poze.
## v0.249.0 (3 dec 2026) – CADRUL EROULUI de sus completat (Marius: „la cadrul de erou parcă lipsesc chestii”)
- Iconița fulger (`ui199/bolt.webp`) lângă POWER; bara de XP sub nivel (`#tbXp`, `tbXp()` în `renderTop`) – mov, devine aurie și pulsează când poți face LEVEL UP, plină aurie la nivel maxim.
- Loc pregătit pentru TITLU (`#tbTitle`, `P_.title` + `TITLES` – încă nu există; vine cu achievements), în mijlocul cadrului, rândul 2.
- VIP: Marius a ales să nu-l facem acum (doar cadrele). 0 erori. 🖼 Nu lipsesc poze.
- ⏭ Propunere în discuție: ACHIEVEMENTS cu recompense = rame noi de avatar + titluri animate.
## v0.248.0 (3 dec 2026) – placa de GOLD de sus mai lungă (Marius: „fă mai lungă bara puțin, parcă tot nu se vede”)
- `assets/ui/hud_top.webp`: placa de gold lungită cu 110 px spre stânga (capetele păstrate, mijlocul întins; originalul în `art/hud_top_old.webp`). CSS: fundalul ferestrei 28,82 % (poz. 92,85 %), `#tbGold` left 66,05 % / width 28,75 %, cifra 4,3cqw. Verificat 9,999 → 1.23B + animația, 0 erori. 🖼 Nu lipsesc poze.
## v0.247.0 (3 dec 2026) – GOLD sus: cifra nu mai iese din chenar (Marius: „și la gold mă refer”)
- `#tbGold`: font 4,4 → 3,7cqw, loc liber de 1,8cqw la capătul din dreapta, „bump”-ul la schimbare 1,18 → 1,07 (`goldBump`). Verificat 9,999 · 98.7K · 987K · 9.87M · 98.7M · 1.23B și în timpul animației; plăcile din CHARACTER erau ok. 0 erori. 🖼 Nu lipsesc poze.
## v0.246.0 (3 dec 2026) – BARE HP / SCUT + CIFRE (Marius: „verifică bara de HP și shield, cred că au bug vizual… și cifrele câteodată ies din chenar”)
- **Barele** (erou, monștri, boss): umplerea era tăiată doar din dreapta (`clip-path` pe `.hbf`) → la HP mic bucata roșie / albastră ieșea pe lângă capătul din stânga al ramei. Acum e tăiată și din stânga la `--x0`. HP sau scut > 0 rămâne vizibil (min. 3,5 %, `updateBars`).
- **Cifrele de damage** (`fireNum`): erau ținute la 30 px de marginea ecranului indiferent de lungime → cifrele mari (crit 5 cifre, mărite în animație) ieșeau din ecran. Acum marginea se calculează după lungimea cifrei și mărimea ei (fără citiri de layout în luptă).
- **CHARACTER**: textul „PROMOTE · BLOOD TEMPLAR” ieșea din rama de jos → max 36 % lățime + `fitLine`. Chip-ul „POWER ▲ +X” nu mai apare peste ferestre (DRAGON etc.).
- Testat pe 360 px cu salvare avansată (Lv.150, gold 987M), 1,5 min joc accelerat, 0 erori. 🖼 Nu lipsesc poze.
## v0.245.0 (3 dec 2026) – LIVE (făcut pe ramura `preview-sets`, Marius după demo: „bagă pe live”): GEAR SETS + DRAGON PROMOTE + EGG MERGE (Marius: „seturi, promote la dragon, mini-joc cu ouă – faci tot sistemul și toate pozele, îmi trimiți demo”)
- **GEAR SETS** (`GSET`): 7 seturi, unul pe capitol cu temă – Warlord (cap. 1), Bogborn (2), Amethyst (3), Phoenix (4), Frostbound (6), Resonance (7), Abyssal (8); capitolele Gauntlet dau un set la întâmplare din capitolele de dinainte. Piesele cad din MINI BOSS (20 %) și BOSS (35 %) ai capitolului, Rare+, nu în dungeons (`setRoll` în `dropItems`, `it.set`). Statisticile = itemul normal al capitolului. 2 piese = bonus (ATK/HP/DEF/CRIT/CRIT DMG %), 4 piese = bonusul ×2 + efect: BLOODLUST (+20 % pe boși), REGROWTH (kill = 3 % HP), CRYSTAL WARD (blochează o lovitură la 8 s), PHOENIX FIRE (crit → foc 30 %, burn +50 %), ICE ARMOR (−15 % damage primit), ECHO STRIKE (al 5-lea atac de bază = ecou 150 %), ABYSSAL TIDE (dragon +40 %, bara +20 %). Bonusurile intră în `gearTotals` (deci și în POWER / AUTO EQUIP). Emblema setului pe item (stânga sus), butonul SETS pe pagina eroului (`#csSets`, emblema setului cel mai plin, x/4), pagina GEAR SETS (`openSets`), setul în fereastra itemului, bannerul „SET ACTIVATED” la 2 / 4 piese (`setBanner`).
- **DRAGON PROMOTE** (`DRG_TIER`, `P_.drg.tier` 0-5, `P_.wyrm`): I Lv.10 / 15 Wyrm Shards – SEARING BREATH (burn 6 s, +60 %) · II Lv.20 / 30 – TWIN BLAST (4 valuri) · III Lv.30 / 50 – METEOR RAIN (meteoriți #DP2 + explozii #DP3) · IV Lv.40 / 80 – DRAGON AEGIS (scut 15 % + vindecare 10 %) · V Lv.50 / 120 – INFERNO ASCENDED (dragon ×1,25, jet ×1,3, explozie finală pe toți). Fiecare treaptă +15 % la focul dragonului (`drgTierMul` în `drgMul`). Secțiunea PROMOTE în pagina dragonului, animația = `evoFx` („DRAGON PROMOTED!”, aceeași temă ca EVOLVE).
- **EGG MERGE** (buton nou în bara de jos `#tabEgg`, `openEgg`): mini-joc fizic ca Suika în cuibul #EG3 – 10 ouă (Pebble → Dragon), 2 la fel se unesc; 2 Dragon Eggs = HATCH (puiul de dragon zboară, +600 scor, +3 Wyrm Shards). Linia roșie 1,5 s = final. 3 bilete / zi (`P_.egg`). Animații: aterizare cu squash, pop la unire, explozie de coajă #EG4 + cioburi, COMBO ×n, „EMBER EGG!” la ouăle mari, shake, ouăle mari strălucesc, final „NEST FULL!” cu ouăle sparte pe rând. Recompense (`egRewards`): Wyrm Shards = scor/400 (max 15) + 3 / HATCH, gold / Promotion Stones ≈ 60 % din Rune Forge la același scor, Dragon Embers 1-2 la 3000 / 5000+. Ghid în 4 pași (`EGG_TUT`, `P_.tutEg`).
- Economie (scor 3000): cap. 1 → 450 gold · 3 stones · 10 shards; cap. 4 → 1,5k · 7; cap. 8 → 7,7k · 19 (~1,5 min de joc normal); cap. 12 → 39k · 54. Rune Forge la 3000: 12k gold · 33 stones la cap. 8. Promote total = 295 shards ≈ 15-25 zile, plus nivelul dragonului (Lv.50 = cap. 24).
- Poze (toate făcute de Claude în ChatGPT, urcate prin GitHub Upload pe ramura `inbox-sets`, originalele în `art/new/`): #SE1 embleme → `assets/ui/set/`, #DP1 creste + Wyrm Shard → `assets/ui/drg/`, #DP2/#DP3 → `assets/fx_meteor.webp`, `fx_fboom.webp` (`tools/fx_black.py`), #EG1-#EG5 → `assets/ui/egg/`. Prompturi: `PROMPTS_SETS.md`. Unelte noi: `tools/cut_newsets.py`, `tools/make_ref_grid.py`, `tools/pw_run.py` (test fără server separat).
- Testat pe 360 px cu salvarea avansată: seturi (toate efectele 5 min joc accelerat), promote I-V, dragon V în luptă cadru cu cadru, Egg Merge (joc + hatch + final), perf story 50 fps / js 4,5 ms / layout 0,47, 0 erori. Filmuleț trimis lui Marius.
- ✅ Fișa lui Ember actualizată (Gear Sets, Dragon Promote, Egg Merge). ⏭ Urmează: Ranking pentru Egg Merge (ca la Rune Forge, `server/ea.js`) – nefăcut.
- 🖼 Nu lipsesc poze.
## v0.244.0 (3 dec 2026) – ANIMAȚII DE EVOLVE + BUTOANE + PAGINI (arătate pe ramura `preview-evolve`, Marius: „e ok, bagă pe live”) – EVOLVE (Discord: „a little animation when things evolve… literally everything”, Marius: „ok să văd tot”)
- O singură animație, aceeași temă: `evoFx` MARE (înainte → flash + inele + scântei → după, titlu, detalii, TAP TO CONTINUE, singur după 3,4 s, sunet `sfxEvo`) și `evoMini` MIC (inel + scântei + „LV.N” pe poză, sunet `sfxEvoMini`). Doar pe pagini, nu în bucla de luptă.
- MARE: PROMOTED (rang vechi → nou, înlocuiește `promoFx`), PET EVOLVED, DRONE EVOLVED, DRAGON EVOLVED (culoare nouă la Lv.10/20/…), Companion Gear UPGRADED (sinteză cu grad nou). MIC: level up erou / pet / dronă / dragon / Companion Gear, orb pus în slot, sinteză SAME GRADE. FORGE își păstrează efectul de la v0.200.
- Reparat tot aici: `pwFloat` („POWER ▲/▼”) ieșea ca o cutie uriașă peste PETS / DRONES / GEAR → nu mai apare cât e deschisă o pagină.
- **+ ANIMAȚII DE INTERFAȚĂ** (Marius: „la fiecare click pe butoane… când deschidem pagini noi, la jucători le place”): orice buton se apasă (`button:active` scale .94) + inel auriu cu 6 scântei unde atingi (`tapFx`, listener `pointerdown`); orice pagină `*screen` sau fereastră (`panelWrap`) intră cu zoom .9→1 (`pgIn`, MutationObserver pe `hidden`; conținutul pornește după primul cadru desenat, fundalul paginii rămâne – fără ecran negru). Perf story neschimbat (57,5 fps, js 2,3 ms/cadru).
- Testat pe 360 px cu salvarea avansată (toate cazurile + 4 min joc accelerat), 0 erori. 2 filmulețe trimise lui Marius. LIVE ca v0.244.0; fișa lui Ember actualizată (secțiunea Animations).
## v0.243.0 (3 dec 2026) – ECHILIBRARE după verificarea completă (salvare avansată Lv.78 cap. 8, timp accelerat) – Marius: „tot go live”
| | Înainte | Acum |
|---|---|---|
| Boss Rush, 1 min | 87k gold · 142k XP · 267 stones | 29k gold · 47k XP · 100 stones (mul boss 1,5→0,5, minioni 0,6→0,2, stones ÷3, cutia la 3 boși ÷3) |
| Spire, 1 min (etaj 12) | 650 gold · 1,4k XP | 1,3k gold · 2,8k XP (mul ×2, cutia la 10 etaje ×2) |
| AFK, 1 oră (cap. 8) | 19k gold · 31k XP (~6 % din jocul activ) | 76k gold · 126k XP (~24 %), `AFK_KPM` ×4 – și la Power Save minimizat |
| Embers din boși rejucați / zi | 20 | 30 (`DEM_FARM`) |
| Forge | – | neschimbat (+0→+40 ≈ 246k gold pe slot; gold-ul „ieftin” venea din Boss Rush) |
Referință: jocul normal la cap. 8 ≈ 5k gold + 8,4k XP pe minut; level up la Lv.78 = 494k gold + 1,02M XP.
- Testat: `tools/ff_test.py` cu `tools/adv_save.js`, 0 erori. 🖼 Nu lipsesc poze.
## v0.242.0 (3 dec 2026) – LUMI mai repede + ghid; SYNTHESIS reparat (Marius)
- **LUMI** (Marius: „Lumi support pet să vină mai repede cu un mic tutorial”): `LUMI.unlock` 50 → **Pet Lv.10**. Ghid în 3 pași o dată (`LUMI_TUT`, `lumiTut`, `P_.tutLumi`): la UPGRADE când petul trece de Lv.10 (pasul 2 arată butonul LUMI din PETS); la pornire pentru cine are deja pet Lv.10-49; cine avea Lumi (Lv.50+) nu-l mai vede.
- **SYNTHESIS** (poza lui Marius, „visual bug”): X-ul acoperea titlul, primul loc și „?” erau tăiate, NORMAL / LEGENDARY ieșeau din tab → titlu mai mic cu loc pentru X, locurile 12,4cqw, tab-uri 2cqw.
- Testat pe 360 px, 0 erori. 🖼 Nu lipsesc poze.
- ✅ Fișa lui Ember: „Lumi la Pet Lv.10” – făcut odată cu v0.244.
## v0.241.0 (3 dec 2026) – RESOURCE DUNGEON: recompensa după MINĂ, nu după nivelul golemului (Discord, Sisyphus: „the mechanic is inversed”)
- Înainte: nivelul L al golemului dădea L unități, Essence/Gears creșteau doar liniar cu mina → MINE 1 (golem Lv.27) dădea ~8× mai mult decât MINE 7 (golem Lv.6).
- Acum `resLvGift`: `RES_U(L)` = 2,5 unități până la golem Lv.10, 0,75 după; XP/gold ×1,5 pe nivel de mină, Essence/Gears/Forge Dust ×1,4 (`M`). Ex.: mina 1 → Lv.27 ≈ 330 Essence; mina 7 → Lv.6 ≈ 850 Essence. Textul din DUNGEONS explică asta.
- Testat pe 360 px, 0 erori. 🖼 Nu lipsesc poze.
## v0.240.0 (3 dec 2026) – FĂRĂ LAG, după metodele din Torque Empire (Marius)
- **AUTO QUALITY** (ca `lowRes` din TE `battle.js`): `qaFrame` în pompa de cadre măsoară luptele; 2 ferestre la rând de ~2,5 s prea lente (medie > 45 ms/cadru sau mult sub limita de FPS) → HIGH → MEDIUM → LOW doar pentru sesiune (`sessionStorage ea_qa`) + toast. Alegerea manuală în Settings › QUALITY o oprește (`QA.man`).
- **Citiri de mărime pe cadru** (forțau recalcularea paginii): `elW(o)` = lățimea monstrului o dată pe cadru (39 de locuri `t/g/front/far.el.offsetWidth`); observatorul FIT nu mai caută la fiecare cifră de damage (doar când apare / se schimbă un text din `FIT_SEL`) – înainte ~6 citiri + `querySelectorAll` la fiecare cadru.
- Canvasul de particule (foc, fum, frunze) la 1x în loc de 2x (`fitG`) – pe tot ecranul, desenat la fiecare cadru.
- Scos `filter` de pe ce se mișcă: umbrele erou / monștri / pet (blur – erau deja gradient), barele de HP ale monștrilor (drop-shadow).
- Unealtă nouă `tools/perf_phone.py story|rush` (ca `budget_phone.py` din TE). Sandbox CPU ×6: Boss Rush 29 → 48 fps, story 44 → 53 fps, layout-uri forțate ~13 → ~4 / cadru, 0 erori.
- 🖼 Nu lipsesc poze. (Decodarea foilor din dungeons + harta nereconstruită = v0.237.)
## v0.239.0 (3 dec 2026) – COMPANION TRIAL: fundal nou #M11 „Moonlit Sanctuary” (poza lui Marius)
- `art/M11_comp.png` → `assets/map_comp.jpg` (și pe cardul din DUNGEONS). FIELDS `comp` + `NEW_MAPS.comp` (lună/cascadă/flăcări albastre = glow/fall, cercul cu laba = ring, licurici albaștri), `FIELD_LIGHT.comp`; `cgSpec` folosește mereu `field:'comp'` (înainte: harta unui capitol la întâmplare).
- Testat pe 360 px, 0 erori. 🖼 Nu lipsesc poze pentru Trial.
## v0.238.0 (3 dec 2026) – AUTO SALVAGE reparat + FORGE mai scump (Discord, Sisyphus)
- „Auto salvage isn't working”: topea doar itemele NOI la cădere; itemele deja din bag și cele vechi scoase de AUTO EQUIP rămâneau. Acum `asgSweep()`: la pornirea AUTO SALVAGE (topește imediat bag-ul, cu toast), după fiecare AUTO EQUIP, după AFK și în Spire. Nu atinge LOCK și ▲.
- „Forge too cheap atm, not as before”: `forgeRefLv` 1+0,8n → 5+n. Gold pe nivel: +20 ≈ 3k · +40 ≈ 31k · +50 ≈ 91k · +60 ≈ 260k · +80 ≈ 2,1M · +99 ≈ 14M (înainte de v0.232 depindea de nivelul eroului: +40 la Lv.78 ≈ 600k).
- Testat pe 360 px, 0 erori. 🖼 Lipsește încă fundalul Companion Trial (#M11).
## v0.237.0 (3 dec 2026) – BOSS RUSH fără sacadare între stage-uri (Marius)
- Cauza: foile monștrilor din dungeons (3840 px, ~1 MB fiecare) nu erau decodate dinainte (`eaWarm` ține doar capitolele din story) → la fiecare stage nou (alt boss) telefonul decoda poza în mijlocul luptei.
- Acum: `dgWarm(kind)` la intrare decodează toate foile dungeon-ului (Rush: 3 boși + 3 minioni; Spire: goblin, crawler, sentinel, warden, archon; Resource: golem) și le ține în `EA_DG` cât durează run-ul; `dgUnwarm()` le eliberează la `dgEnd`.
- `dgNext`: harta nu mai e reconstruită la fiecare stage dacă e aceeași (`current.id`).
- Bannerul de drop în dungeons e mai jos (nu mai acoperă LEAVE).
- Testat pe 360 px (Rush stage 1→2, CPU ×4), 0 erori. 🖼 Nu lipsesc poze.
## v0.236.0 (3 dec 2026) – COMPANION TRIAL: eroul atacă normal (Marius: „la compania dungeon eroul nu atacă… atacă normal”)
- Scoase toate blocările `compMode()` (atac de bază, skill, Berserk, dragon/ultimate) și CSS-ul `.incomp` care ascundea bara ULT. Textele: „Your hero, pet and drone fight together”.
- Trial-ul devine mai ușor (monștrii au tot HP ×0,34 / ATK ×0,5) – de reechilibrat dacă Marius vrea.
- 🖼 Lipsește: fundalul nou al Trial-ului – prompt **#M11** (`PROMPTS_MAPS.md`, ref `art/ref/M11_comp_ref.jpg`), Marius îl face în ChatGPT. Până atunci Trial-ul folosește hărțile capitolelor.
## v0.235.0 (3 dec 2026) – HERO CARD în RANKING (Marius: „click pe alt jucător să vedem main page-ul lui, ce iteme are”)
- Atingi un erou din RANKING (podium, listă sau rândul tău) → fișa lui: rang/clasă, LV, POWER, STAGE, cele 8 iteme purtate (grad, capitol, nume, +FORGE), HP/ATK/DEF/CRIT/CRIT DMG/SPEED, pet / dronă / dragon (formă + nivel).
- Jocul trimite fișa cu `lbSub` (`lbProf()` → `prof`); serverul `server/ea.js` (repo Torque Empire): coloana `prof` (curățată, max 3000 caractere), op nou `prof {id}`; boții au fișă făcută din progres (`botProf`). Jucătorii pe versiuni vechi: „plays an older version”.
- Testat pe 360 px (bot, jucător vechi, fișa mea), 0 erori. 🖼 Nu lipsesc poze.
## v0.234.0 (3 dec 2026) – LIVE POWER INCREASE (Marius: „să vedem când se schimbă puterea”)
- Când puterea se schimbă în luptă (AUTO EQUIP, level up, forge…), cifra de sus numără până la noua valoare (.65 s, strălucire verde / roșie) și sub ea apare „POWER ▲ +X” (verde) sau „▼ −X” (roșu), 1,5 s. Schimbările rapide (sub 1,6 s) se adună într-un singur text. Nu apare când e deschisă o pagină (CHARACTER etc.).
- Cod: `renderPowerChip` + `pwFloat` (`#pwFloat`, position fixed sub `#tbPow`). Testat pe 360 px, 0 erori. 🖼 Nu lipsesc poze.
## v0.233.0 (3 dec 2026) – cifrele de damage + drop-uri fără rază (Marius)
- **Bug cifre** (poză Marius: cifrele pe erou roz / gri, ascunse sub bare): `.fdmg.in` / `.fdmg.blk` mai aveau `hue-rotate` de la cifrele vechi pe poză → scos. `.fdmg` z-index 30 → 66 (crit 67), peste erou (62) și pet (64). Damage-ul primit de erou apare în STÂNGA eroului, la piept (nu mai trece prin barele HP / ULT).
- **Drop-uri** (Marius: „raza e urâtă, doar scris / notificare la arma bună”): raza `beam()` scoasă (+ CSS, și la gear pet/dronă). Fără numele fiecărui item în luptă. Legendary+ sau Epic ▲ = bannerul de sus (`dropNote`, max 3 în coadă); alt ▲ = text scurt „EQUIPPED ▲” / „▲ BETTER”; restul intră în BAG în liniște.
- Testat pe 360 px, 0 erori JS. 🖼 Nu lipsesc poze.
## v0.232.0 (3 dec 2026) – retururi Discord (Sisyphus) + Marius
- **DRAGON EMBERS** (Marius: „farmăm boss-ul cap. 1 câteva ore și dragonul e maxat”): plafon `drgCap()` = 3 + 2 × capitolul atins (cap. 1 = Lv.5 … cap. 29 = Lv.60; cine e peste rămâne). Boss nou = 2-4, mini nou = 1; boși rejucați (farm / dungeons) 1-3 / 1 dar max `DEM_FARM`=20 pe zi (`P_.demD`). Fereastra dragonului: LOCKED + „Reach chapter X”.
- **Bara dragonului +25 %** (`ULT_GAIN` 1.25 în `chargeUlt`).
- **INDOMITABLE SHIELD**: o lovitură mortală → 1 HP + scutul pornește (`shSave`, o dată pe luptă), popup UNBREAKABLE!.
- **POWER SAVE / browser minimizat**: `EA_LF` = ultimul cadru real; gol ≥ 2 min → `afkCheck` (în Power Save recompensele intră direct, rând OFFLINE). Intervalul de 20 s nu mai mută `afkT` dacă jocul nu desenează.
- **Settings → AUTO POWER SAVE** on/off (`S.psave`, rândul 7); SHOW FPS mutat ca „SHOW: ON/OFF” pe rândul FRAME RATE.
- **AUTO SALVAGE în BAG** (`P_.asg`, OFF / NORMAL / ≤ RARE / ≤ EPIC / ≤ LEGENDARY): itemele noi de gradul ales, care nu sunt ▲, devin gold + Forge Dust (și la AFK).
- **Descrieri**: atingi o statistică (HP, ATK, DEF, CRIT, CRIT DMG, SPEED) sau o resursă (XP, GOLD, PROMOTION) pe CHARACTER → fereastră scurtă (`INFO`, `openInfo`).
- **FORGE** (Marius: „+5 costa 40k, după cap. 6 150k”): prețul depindea de nivelul EROULUI. Acum doar de + slotului: `goldCost(1+0,8n)×(.25+.025n)` → +5 ≈ 240, +20 ≈ 1,4k, +40 ≈ 10k, +60 ≈ 62k, +99 ≈ 1,6M.
- Preset-uri rune: NU (Marius). Discord: botul nu mai pune 👀, reacțiile vechi scoase. Fișa lui Ember actualizată.
- Testat pe 360 px (dragon, settings, bag, info, scut, power save), 0 erori JS. 🖼 Nu lipsesc poze.
## v0.231.0 (2 dec 2026) – RUNE FORGE: ghid în 5 pași (Discord: „a lil tutorial on the rune forge… i still don't know what is the relic dust”) – la prima deschidere (`P_.tutRf`), butonul ? îl arată iar (`RF_TUT`, `rfTut`); în RELICS sub dust: „Earned by playing RUNE FORGE · 50 dust = 1 relic”.
## v0.230.0 (2 dec 2026) – RUNE FORGE: 20 MUTĂRI în loc de 60 s (Marius). Doar mutările bune consumă; combo ×4 = +1 mutare (în loc de +2 s); ultimele 5 = sunet + roșu; final „NO MOVES LEFT!”. Recompensele rescalate pentru 20 de mutări (`rfRewards`: dust sc/80, gold u=sc/1700, pet/drone sc/480, embers 3000/6000). Boții din ranking: scoruri Rune Forge ×0,5 (server).
## v0.229.0 (2 dec 2026) – RELICS cu toate pozele lui Marius + RANKING RUNE FORGE (pasul 3)
- #RL2 pet (fangs) și #RL3 dronă (cores) → `assets/ui/rl/rl_<owner>_<element>.webp` (`tools/cut_relics.py`: NATURE flood fill, restul cheie completă de verde). #RL4 altarul → `assets/ui/rl/rl_altar.webp` (banner în RELICS + fundal la SUMMON).
- RANKING în Rune Forge (buton RANKING): TODAY (cea mai bună rundă azi, zi UTC) + ALL TIME, fără recompense. Jocul trimite `rf` / `rfd` în `lbMine`; serverul `server/ea.js` din repo-ul Torque Empire: coloane `rf, rfd, rfday`, `top by rune / runed`, boții au și scoruri Rune Forge.
- Reparat: cărțile de la SUMMON apăreau goale (2 atribute style).
- Testat pe 360 px, 0 erori; serverul testat local (node:sqlite). Rune Forge + Relics = COMPLET (toate pozele). Fișa lui Ember actualizată.
## v0.228.0 (2 dec 2026) – RUNE FORGE: încercările din boși (Discord, Sisyphus: „the bosses aren't giving tries” + „limit the number of tries daily”)
- Cauza: `rfBoss` era apelat doar pentru `rank:'boss'` (boss de capitol) – mini boșii (★ la 10 stage-uri) nu dădeau nimic.
- Acum: boss SAU mini boss = +1 încercare (Treasure Golem nu), cu toast „+1 RUNE FORGE TRY (n/2 today)”.
- Limită zilnică: 3 gratuite la reset + max **+2 pe zi din boși** (`RF_BOSS`, contor `P_.rf.bb`), max 5 deodată. Textul din fereastră arată „today n/2”.
- Testat pe 360 px: mini/boss/golem, plafonul de 2, ziua nouă, max 5, fereastra – 0 erori JS.
- 🖼 Nu lipsesc poze. Urmează: pozele relicvelor #RL2 PET, #RL3 DRONE, apoi ranking Rune Forge.
## v0.227.0 (2 dec 2026) – RELICS: relicvele eroului = pozele lui Marius (#RL1) → `assets/ui/rl/rl_hero_*.webp` (`tools/cut_relics.py`, `RL_IMG`). Urmează #RL2 PET (prompt trimis), #RL3 DRONE.
## v0.226.0 (2 dec 2026) – RUNE FORGE: ferestrele (start, rezultat, RELICS) pe poza lui Marius (#RF7) → `assets/ui/rf/rf_win.webp`, nine-slice 215/100/150/100. Toate pozele #RF1–#RF7 sunt în joc. 🖼 Lipsesc: pozele relicvelor (#RL…). Urmează: ranking Rune Forge.
## v0.225.0 (2 dec 2026) – RELICS (Rune Forge pasul 2, Marius: „relicvele bonus la tot”)
- Din RUNE FORGE → butonul RELICS. 6 locuri: 2 HERO, 2 PET, 2 DRONE. Relicva = proprietar + element (fire / ice / blood / nature / gold, ca runele) + grad 0-5 (Normal → Ascended).
- Stat principal: HERO fire ATK % / ice HP % / blood CRIT DMG / nature DEF % / gold CRIT RATE; PET = PET DMG; DRONE = DRONE DMG (`RL_V`).
- SET (același element, oricare loc): 2 / 4 bucăți – FIRE ATK (+ DRAGON FIRE la 4), ICE HP (+DEF), BLOOD CRIT DMG (+CRIT), NATURE PET+DRONE DMG, GOLD GOLD % (+ATK) (`RL_SET`).
- Altar: 50 dust ×1, 450 ×10. Șanse 60 / 28 / 9 / 2.5 / 0.5 %, Ascended doar din MERGE (3 libere, același proprietar și grad → +1 grad). AUTO MERGE (până la Mythic), AUTO EQUIP, SALVAGE (dust înapoi), sac max 120.
- Legat în: `heroStats` (`rlAdd`), `hitEnemy` (PET / DRONE DMG), `drgMul` (DRAGON FIRE), `goldMul` (GOLD). Save `P_.rlx`.
- Iconițe PROVIZORII: runele #RF1 în rama culorii gradului + literă H/P/D. 🖼 Lipsesc: pozele relicvelor (15: 3 proprietari × 5 elemente), fundal pagina RELICS, altarul. Urmează: pasul 3 – ranking Rune Forge.
## v0.224.0 (2 dec 2026) – RUNE FORGE: butonul din bara de jos = poza lui Marius (#RF6) → `assets/ui/rf/btn_rune.webp`. Urmează #RF7 fereastra (start / rezultat).
## v0.223.0 (2 dec 2026) – RUNE FORGE: raza DRAGON = poza lui Marius (#RF5) → `assets/ui/rf/fx_dbeam.webp` (4 cadre, rând + coloană rotită, culoarea dragonului). Urmează #RF6 iconița butonului (prompt trimis), #RF7 ferestrele.
## v0.222.0 (2 dec 2026) – RUNE FORGE: explozia BLAST = poza lui Marius (#RF4) → `assets/ui/rf/fx_blast.webp` (8 cadre, blend screen, .52 s). Urmează #RF5 raza dragonului, #RF6 iconița butonului.
## v0.221.0 (2 dec 2026) – RUNE FORGE: rama tablei = poza lui Marius (#RF3) → `assets/ui/rf/rf_frame.webp`; tabla în `.rf-wrap` (runele tăiate în interior, rama iese în afară, tabla ~76vw). Urmează #RF4 explozie (trimis), #RF5 raza dragonului.
## v0.220.0 (2 dec 2026) – RUNE FORGE: fundalul = poza lui Marius (#RF2) → `assets/ui/rf/rf_bg.webp` (cover). Urmează #RF3 rama tablei.
## v0.219.0 (2 dec 2026) – RUNE FORGE: runele = pozele lui Marius (#RF1)
- `art/rf/RF1_runes.png` tăiat cu `tools/cut_runes.py` → `assets/ui/rf/rune_fire|ice|blood|nature|gold|blast|dragon.webp` (256x256). NATURE e verde → flood fill doar de la margine.
- BLAST / DRAGON păstrează culoarea runei (hue-rotate pe poza lor) + aură pulsantă, ca să se vadă cu ce se potrivesc. Pozele preîncărcate (fără flash).
- 🖼 Lipsesc: #RF2 fundal (prompt trimis), #RF3 rama tablei, #RF4 efecte, #RF5 iconița butonului, #RF6 ferestrele.
## v0.218.0 (2 dec 2026) – RUNE FORGE, pasul 1: mini-jocul match-3 (Marius: „relic cu un mini joc gen candy crush”, „combo șmecher”, rewards gold / promotion stones / resurse)
- Buton nou în bara de jos: RUNE FORGE (`#tabRune`, iconiță PROVIZORIE din cod, punct roșu când ai încercări). Ecran `#rfscreen` (în `XS`).
- Tabla 7×7, 5 rune (fire, ice, blood, nature, gold – forme diferite), 60 s, scor liber. Swipe sau tap-tap. 4 la rând = BLAST (3×3), 5 = DRAGON (rând + coloană, culoarea dragonului `--drgf`), 2 speciale schimbate = mega (5×5 sau 3 rânduri + 3 coloane). Lanțuri = COMBO ×n (NICE / GREAT / AWESOME / INFERNO…), combo ≥4 = +2 s. Hint după 5 s, SHUFFLE dacă nu mai sunt mutări. Sunete WebAudio, vibrație la combo ≥3.
- Încercări: 3 pe zi + 1 la fiecare boss (max 5) – `P_.rf` {d, t, best, bd, plays}. Recompense (`rfRewards`): Relic Dust (`P_.rdust`, max 60), gold și Promotion Stones după capitol, Pet Essence / Drone Parts dacă sunt deblocate, Dragon Embers la 4500+ / 9000+.
- Clase CSS cu prefix `rf-` / `rfc0-4` (atenție: `.c3`, `.sel` etc. există deja global!).
- Testat pe 360 px: joc complet, speciale, combo, ecran final, 0 erori JS.
- URMEAZĂ: pasul 2 – RELICS (6 locuri: 2 erou, 2 pet, 2 dronă; altar cu Relic Dust, grade, merge 3→1, set bonus), pasul 3 – ranking Rune Forge (fără recompense), pasul 4 – prompturi poze.
- 🖼 Lipsesc (din cod acum): iconița butonului RUNE FORGE, cele 5 rune + BLAST + DRAGON, rama tablei, fundalul ecranului, efectele (explozie, raza dragonului), fereastra de start / rezultat.
## v0.217.0 (2 dec 2026) – EMBERS ȘI DIN MINI BOȘI (Discord, Sisyphus: „the bosses don't really drop the embers”)
- Cauza: `drgDrop` dădea embers DOAR pentru `rank:'boss'` (boss de capitol, Boss Rush, ultimul val Trial, Spire Archon) – mini boșii (★ la 10 stage-uri) și Spire Warden (afișat „Boss”, dar `rank:'mini'`) nu dădeau nimic.
- Acum: boss = 1-3 embers (100 %), mini boss = 1 ember (100 %), Treasure Golem (`inf`) nimic. Popup-ul „+N DRAGON EMBER(S)” apare imediat (înainte după 0,9 s, se pierdea la trecerea la bătălia următoare).
- Textele din ghidul DRAGON și pagina THE DRAGON actualizate.
- Testat: mini +1, boss +1-3, normal 0, golem 0, 0 erori JS.
- 🖼 Nu lipsesc poze.

## v0.216.0 (2 dec 2026) – CURĂȚENIE ÎN COD (Marius: „fă curățenie deocamdată”)
- Scoși monștrii vechi `clizard` / `vscorp` / `fwolf` din `ENEMY` (+ CSS) – minionii Boss Rush rămân wolf / lizard / scorp.
- Scoasă fereastra veche de rezultat din Resource Dungeon (`openResResult`, `#rdscreen`, intrarea `rdBox` din `STRETCH`, tasta Back). `RD_CARDS` rămâne (îl folosesc alte ferestre).
- Scoase **toate funcțiile și constantele pe care nu le mai apela nimeni** (≈ 50 funcții + 12 constante, ~24 KB): cufere vechi, login vechi, `openSalvage` (pagina veche), `itemPow`, variantele `*_old`, panourile vechi ale paginii eroului etc. Găsite cu un analizor (acorn): o funcție e ștearsă doar dacă numele ei nu mai apare nicăieri în fișier.
- `index.html`: 1 012 869 → 988 439 octeți. Testat pe 360 px: toate paginile (Settings, Stage, Ranking, Character, Pets, Bag, Drop Rates, Companion Gear, Dungeons, Dragon, Lumi, Blade, Drones) + cele 4 dungeon-uri cu ferestrele de rezultat → **0 erori JS**.
- ⏳ Rămâne (pas mai mare, de făcut cu grijă dacă vrea Marius): codul OPRIT al sistemelor scoase (Expeditions, Artefacts/Relics, Divine, Arena, Guild, Login/Quests/Pass/VIP/Shop/Mail/Roulette, Guardians, Awakening) – ~45 KB care încă pornesc la start (timere, butoane ascunse) și sunt amestecate cu funcții folosite (`away`, `dayNum`, `goldMul`, `merge`, `afkMax`, `critProc`…) → trebuie mutate întâi funcțiile vii, apoi șterse blocurile.
- 🖼 Mai lipsește (opțional): TREASURE GOLEM cu căruța (`cart`, Resource Dungeon).

## v0.215.0 (2 dec 2026) – PUNCT ROȘU + GHID PENTRU DRAGON (Discord, Sisyphus: „red dot when we have enough food and a tutorial abt the dragon”)
- Hrana dragonului = DRAGON EMBERS (`P_.dem`), 1-3 de la fiecare boss (poveste + dungeons). FEED costă 5 + 2 × nivel.
- Punct roșu `!` pe butonul CHARACTER (`#charDot`) și pe iconița dragonului din pagina eroului (`#drgDot`, frate cu butonul, pentru că butoanele au `clip-path`) când FEED e posibil (`drgAlert()`), actualizat la drop, la FEED și la deschiderea paginii.
- Ghid DRAGON în 3 pași (`DRG_TUT`, o singură dată, `P_.tutDrg`): după primul ember sau la pornire pentru cine are deja embers / dragon Lv.2+; așteaptă să se termine ghidul principal și să ieși din dungeon. Ghidul a devenit general (`tutL`, `tutK`, `tutOpen()`).
- Testat pe 360 px: ghidul 1/3-3/3, punctele apar și dispar după FEED, 0 erori JS.
- 🖼 Nu lipsesc poze (folosește tut_box / tut_hand existente).
## v0.214.0 (2 dec 2026) – ECRANUL DIN DUNGEONS REPARAT (Discord, Sisyphus: „ecranul din resource dg e tot ciudat”)
- Cauza: la curățenie s-au șters `rb_frame.webp` / `rb_fill.webp` → în Resource Dungeon „LV. 8”, „x8”, „45%” pluteau fără ramă peste hartă, iar placa cu titlul era ascunsă.
- Acum TOATE dungeon-urile au același HUD: placa de etapă sus (Resource: „Treasure Mine · Lv.X”), sub ea (doar Resource) bara golemului pe pozele ui199 (`bar` / `fill`) cu „GOLEM LV.X” și procentul, LEAVE la aceeași poziție (în Resource puțin mai jos, sub bară), COMBO mai jos.
- Bossul din Resource = golemul de cristal (cap. 4, `golem`, scale 1.35) cu numele TREASURE GOLEM, în loc de BLOODAXE WARLORD. Recompensa ×6 merge după `t.inf`, nu după tipul `cart`.
- Numele monștrilor (ex. CAPTAIN DREADTIDE) nu mai plutesc singure cât timp bossul e încă în afara ecranului.
- Testat pe 360 px în Resource, Spire, Boss Rush, Companion: 0 erori JS.
- 🖼 Mai lipsește: TREASURE GOLEM cu căruța (`cart`) – opțional.
## v0.213.0 (2 dec 2026) – SALVAGE OLD nu mai lasă iteme (Discord, Sisyphus)
- `weakItems()` folosea doar puterea itemului (`itemPow`), iar AUTO EQUIP / ▲ folosesc puterea reală a eroului (`powerWith`) → rămâneau iteme „nici mai bune, nici vechi”. Acum „vechi” = cu el puterea eroului nu crește (aceeași regulă ca AUTO EQUIP). Contează și pentru auto-salvage când BAG e plin.
- Test: 60 iteme cap. 4 → AUTO EQUIP + SALVAGE OLD → 0 rămase, 0 erori.

## v0.212.0 (2 dec 2026) – AFK REWARDS ÎN DIRECT (Discord, Sisyphus)
- Pagina AFK REWARDS se actualizează la fiecare secundă cât timp e deschisă: timpul AWAY (cu secunde sub 1 h), gold, XP (cifrele cresc cu un mic „bump”) și prada nouă din lupta care merge în spate. Nu se numără nimic de două ori (doar ce s-a câștigat efectiv; cheltuielile nu scad cifrele).
- Dacă jucătorul iese din aplicație cu pagina deschisă și revine (> 2 min), recompensele AFK noi intră în ACEEAȘI pagină (nu se mai deschide alta după CLAIM). Butonul EQUIP BEST ▲ apare dacă vine un item mai bun.
- Cod: `AKL`, `akLive()` (setInterval 1 s), `akEqBind`, `akNum` lângă `afkCheck`. Testat pe 360 px: 0 erori.
- 🖼 Nu lipsesc poze pentru asta.

## v0.211.0 (2 dec 2026) – CAPITOLUL 8 COMPLET (Abyss Prowler nou)
- #100-#103 Abyss Prowler (rechin-lup: walk, mușcătură, lovit + moarte) → `assets/mon_prowler.webp` (3 rânduri, h .62), `MON_OK`, `EA_ASSETS`. Acum și CALL OF THE DEEP (sover) cheamă prowleri noi.
- **Toate capitolele 1-8 + Boss Rush au monștri noi.** Scan complet: MISSING [], doar erorile știute (net blocat în test, openPetSkills fără pet).
- 🖼 **Mai lipsește**: TREASURE GOLEM cu căruța (`cart`, Resource Dungeon) – acum apare BLOODAXE WARLORD în loc. `clizard` / `vscorp` / `fwolf` – ✅ șterși în v0.216.0.

## v0.210.0 (2 dec 2026) – CAP. 8: Tidal Leviathan + Abyssal Sovereign NOI
- #108-#112 Tidal Leviathan (mini-boss: walk, atac cu tentacula, INK CLOUD cu nor de cerneală violet, lovit, moarte = cască spartă) și #113-#117 Abyssal Sovereign (boss: walk, atac cu tridentul, TIDAL WAVE cu val uriaș, lovit, moarte = se topește în apă, rămân coroana și tridentul) → `assets/mon_levi.webp` (h .95), `mon_sover.webp` (h 1.25), 4 rânduri, `MON_OK`, `EA_ASSETS`. Skill-urile rămân la fel (INK CLOUD = blind 4 s, TIDAL WAVE = scut șters + împins înapoi, pasiv CALL OF THE DEEP).
- Testat pe 360 px: cap. 8 = `startBattle(8, …)` (SEQ: 4 = Gauntlet, 8 = Gauntlet), etapa 10 levi, etapa 50 sover: 0 erori, eroul se vede.
- ⏳ Mai lipsește doar Abyss Prowler: #101 walk ✅, #102 attack ✅ (tăiate), #103 hit+death trimis în ChatGPT.

## v0.209.0 (2 dec 2026) – CAP. 8: Coral Crusher NOU
- #104-#107 Coral Crusher (walk, atac cu cleștele, lovit + moarte = crab pe spate, coralul cade) → `assets/mon_coral.webp` (3 rânduri), `MON_OK`, `EA_ASSETS`, h .66. Testat în cap. 8 pe 360 px: 0 erori.
- Unealtă nouă `tools/walk_scale.py` (scale-ul walk-ului unui monstru nou: corp ≈ 360 px lățime / 420 px înălțime, ca ceilalți).
- ⏳ În ChatGPT: #112 levi death, #117 sover death, #102 prowler attack (gata: levi walk/attack/skill, sover walk/attack/skill, prowler walk – tăiate în `art/mon/`). Apoi #103 prowler death.

## v0.208.0 (2 dec 2026) – BOSS RUSH: Malzarek + Dreadtide NOI (toți bossii Boss Rush au poze noi)
- #B6-#B10 Malzarek (walk, atac, VOID BEAM cu rază violet, lovit, moarte = se topește în fum violet, rămân coarnele) și #B11-#B15 Captain Dreadtide (walk, atac cu sabia de foc albastru, PHANTOM SHIP cu val, lovit, moarte = fantomă care se stinge, rămân haina și sabia) → `assets/mon_demon.webp`, `mon_pirate.webp` (4 rânduri, grilă ca lgolem), `MON_OK`, `EA_ASSETS`. Skill-urile (VOID BEAM = silence + ult −30 %, PHANTOM SHIP = scut șters + blind) rămân la fel. Malzarek h 1.1 (aripile mari ajungeau peste erou la 1.2), Dreadtide h 1.2.
- Unelte noi: `tools/respace.py` (planșă ChatGPT cu cadre care se ating – sabia intră în celula vecină: fiecare bucată merge în celula ei, celulele se depărtează, apoi `cut_free … grid` normal) – folosit la #B13 rândul 2. `tools/fade_edge.py` (estompează o margine tăiată drept) – ATENȚIE: pe foldere întregi prinde și marginile normale ale corpului; folosit doar pe raza lui Malzarek (skill 5-6).
- Verificat pe telefon 360 px cadru cu cadru în Boss Rush (mers, atac, skill, lovit, moarte): 0 erori, eroul se vede, raza nu mai are margine dreaptă.
- ⏳ Cap. 8: ✅ #100 prowler concept, ✅ #105 coral walk, ✅ #109 levi walk, ✅ #114 sover walk (în `art/`). Trimise în ChatGPT: #106 coral attack, #110 levi attack, #115 sover attack. Urmează: #107 coral death, #111/#112 levi skill+death, #116/#117 sover skill+death, apoi prowler #101-#103 (prompturi + referințe de făcut), apoi integrare în joc.

## v0.207.0 (2 dec 2026) – CAPITOLUL 7 COMPLET (The Resonance Maw + The Hollow Geode noi)
- #90-#94 Maw (walk, attack, RESONANT SHRIEK cu unde violet, lovit, moarte = se sparge în vârtej) și #95-#99 Geode (walk „șarpe”, mușcătură, CRYSTAL ERUPTION cu țepi din pământ, moarte = grămadă de pietre) → `assets/mon_maw.webp`, `mon_geode.webp` (4 rânduri), `MON_OK`, `EA_ASSETS`. Geode h 1.12 (la 1.22 mușcătura acoperea eroul).
- Capitolul 7 are acum toți monștrii noi (lizard, stalker, maw, geode). **Următorul: capitolul 8** (prowler, coral, levi, sover) + Malzarek / Dreadtide în Boss Rush.

## v0.206.0 (2 dec 2026) – CAPITOLUL 7: Crystal Lizard + Crystal Stalker NOI; minionii Boss Rush
- Pozele făcute de Claude în ChatGPT (`PROMPTS_CH7.md`, #82-#99; referințe `tools/make_ref_ch78.py` + `tools/make_ref_pose.py`), urcate în `art/inbox/` și mutate la locul lor.
- **Lizard** (#82 concept, #83 walk, #84 attack, #85 hit+death) și **Stalker** (#86-#89) în joc: `assets/mon_lizard.webp`, `mon_stalker.webp` (3 rânduri: walk / attack / hurt+die), `MON_OK`, `EA_ASSETS`.
- Unelte noi: `tools/mon_scale.py` (scale față de walk, automat), `tools/clean_slivers.py` (scoate bucățile rupte din celula vecină – NU pe maw, are cristale care plutesc).
- **Boss Rush – minionii** (Marius a vrut la Spire „cei mici din ce am făcut”): `RUSH_MIN` = lup (cap. 6), șopârla (cap. 7), scorpionul (cap. 4) în loc de fwolf / clizard / vscorp (fără poze noi necesare).
- ⏳ În lucru: Resonance Maw (#90-#94: walk, attack, skill gata, death trimis), Hollow Geode (#95-#99: death trimis), Malzarek (#B6 concept, #B7 walk gata, #B8 attack trimis), Dreadtide (#B11, #B12 gata, #B13 trimis).
- ⚠ ChatGPT a dat uneori un **GIF** în loc de planșă (B7/B12) → cere „ONE still sprite-sheet image, NOT a GIF”. Uneori arată 2 variante („Which option do you prefer?”) → alege una.

## v0.205.0 (2 dec 2026) – MOLTEN TITAN nou în Boss Rush
- #B5 (lovit + moarte) trimis de Claude în ChatGPT → `art/rush/B5_lgolem_death.png` → `art/mon/lgolem_die/` (cut_free AX=440 MON=1 … grid) → `tools/build_mon_sheet.py lgolem walk attack skill die` → `assets/mon_lgolem.webp`. `ENEMY.lgolem` pe grilă (ca magma), MAGMA ERUPTION la 8 s, `MON_OK` + `EA_ASSETS`. Verificat cadru cu cadru în Boss Rush (mers, atac, skill, lovit, moarte → grămadă de pietre).
- **Metoda nouă pentru poze (fără Marius)**: Claude trimite promptul + referința în ChatGPT (Chrome), apoi copiază poza (F8 → clipboard PNG) și o lipește (Ctrl+V) în pagina GitHub „Upload files” → `art/inbox/` → commit; după `git pull` le mută la locul lor.
- ⏳ În lucru: conceptele cap. 7 ✅ primite (`art/inbox/82,86,90,95_*_concept.png`) → urmează walk / attack / skill / hit+death (`PROMPTS_CH7.md`).

## v0.204.0 (2 dec 2026) – scan complet + echilibru + curățenie
- Marius: „fă un scan … ce mai lipsește” → QA pe telefon simulat (salvare nouă, nivel 150, cap. 7, Boss Rush): 0 erori JS, toate paginile merg.
- **Echilibru**: `kOf` încă înmulțea monștrii cu sistemele scoase (artefacte, divine, guild, guardians: ×1,9 la cap. 8 … ×9,3 la cap. 50). Măsurat (`/home/claude/qa/bal.js`): FORGE (70 % din max) + Companion Gear dau eroului cam la fel până la cap. ~30 (FORGE ×1,4 cap. 2 → ×3,4 de la cap. 10), apoi se opresc → factorul sistemelor e acum plafonat la `SYS_CAP` = 4,8 (nimic nu se schimbă sub cap. ~30, după cap. 30 monștrii nu mai cresc din sistemele care nu există).
- **Curățenie 404**: `MON_OK` (o singură listă cu monștrii care au poze noi – folosită de `spawnEnemy` și `eaChSheets`) → nu se mai cer foile lipsă ale cap. 7-8; scoase cererile `shield.webp` și `ui/dg_bg.webp` (→ `dg_bg4`). La un monstru nou: adaugă tipul în `MON_OK`.
- 🖼 **LIPSESC (14 monștri, acum goblin/orc/boss în loc)**: cap. 7 lizard, stalker, maw (THE RESONANCE MAW), geode (THE HOLLOW GEODE); cap. 8 prowler, coral, levi (TIDAL LEVIATHAN), sover (ABYSSAL SOVEREIGN); Boss Rush lgolem (Molten Titan: #B1-#B4 gata, lipsește #B5 hit+death), demon (Malzarek), pirate (Dreadtide), minionii fwolf, clizard, vscorp.

## v0.203.0 (2 dec 2026) – RANKING online: STAGE + POWER
- Marius: „ranking pentru stage și power, îți creezi tu singur pozele, vezi cum e făcut la Torque Empire”.
- Butonul **RANKING** în bara de jos (lângă CHARACTER / DUNGEONS) → pagina pe tot ecranul cu 2 taburi **STAGE** (cea mai bună etapă terminată) și **POWER** (puterea eroului). Podium top 3 (insigna de clasă rk1-15 deasupra), lista 4-100 cu medalii, rândul tău jos („YOUR PLACE #x”), FIND ME / REFRESH. Fără net: „No connection”.
- **Server**: același Torque Guard ca Torque Empire (repo `mariussima0077-cell.github.io`, fișierul `server/ea.js`, ruta `/api/ea/sub` + `/api/ea/top`, tabelul propriu `ea_rank` – nu atinge nimic din Torque Empire; se publică singur pe Cloudflare la push). Verificat live: răspunde OK.
- Jocul trimite progresul la ~8 s după pornire și apoi la fiecare minut doar dacă s-a schimbat (id aleator `P_.rid`, fără cont). Numele = numele eroului (sau „Hero XXXX” dacă nu l-a schimbat). Verificări ușoare pe server: max 1 scriere / 15 s, etapa nu sare cu +300 dintr-odată, puterea nu crește ×4 dintr-odată (rândul primește `sus`), `hid=1` ascunde un jucător (din consola D1 deocamdată).
- **Pozele le-a făcut Claude din piesele lui Marius** (`tools/make_rank_art.py`): `assets/ui/rk/rk_bg.webp` (ss_bg + podium auriu/argintiu/bronz cu raze), `rk/btn_rank.webp` (insigna rk15), `rk/md1-3.webp` (medalii). Rândurile/taburile = ui199. Dacă vrea poze ChatGPT mai frumoase pentru podium / buton → le înlocuim 1:1 (aceleași mărimi).
- **BOȚI (2 dec, Marius: „bagă ceva live să vedem și ceilalți concurenți”)**: 20 de eroi-boți în ranking (Draven, Lyra, Kael…), în `server/ea.js` (`BOTS`). Nu sunt salvați nicăieri: etapa / puterea / nivelul se calculează din timpul de când „au intrat” → urcă singuri ca un jucător free; unii intră în zilele următoare (până la +5 zile). Se scot ștergând lista `BOTS`.
- Idei pentru mai târziu (doar dacă vrea): recompense săptămânale pentru top, ranking Spire / Boss Rush, pagina /admin pentru ascunderea trișorilor.

## v0.202.0 (2 dec 2026) – simbolurile din cod → iconițe pe poze (#UI7)
- Lacăt, bifă, fulger și insigna EQUIPPED (ChatGPT, trimise de Claude) înlocuiesc 🔒 ✓ ⚡ și „E” pe paginile care se pot deschide; fereastra obiectului are iconițe pe poze la Type / Rarity / Chapter / Power. QA din nou: 0 erori.
- Mai e din cod: textele (normal), barele HP din luptă, insignele de pe paginile vechi ascunse (Arena, Events, Pass, VIP – nu se pot deschide).

## v0.199.0 (2 dec 2026) – verificare completă + ultimele bucăți din cod pe poze
- QA automat (Playwright, telefon 360 px): salvare nouă + salvare avansată; toate paginile (Hero, Skills, Stats, Settings, Bag, Item, Compare, Forge, Salvage, Pets, Pet Skills, Lumi, Drone, Blade, Companion Gear: pop / sinteză / auto merge / orbs / bonds / rates, Dungeons 4 taburi, Dragon + feed, Drop Rates) + lupte în story și în toate 4 dungeon-urile (Spire, Boss Rush, Resource, Companion Trial) la viteză mare → **0 erori JS, 0 erori în consolă**.
- #UI5 + #UI6 (ChatGPT, trimise de Claude) → `assets/ui/ui199/`: rânduri, cutii, bara de nivel, socluri, taburi, butonul rotund ✕ (peste tot) și inelul butoanelor GEAR / LUMI / BLADE. Prompturi: `PROMPTS_UI199.md`.
- Mai e din cod (mic): chip-urile de statistici din fereastra obiectului Companion, insignele E / lacăt pe iconițe, butoanele ✕ ale paginilor vechi ascunse (Arena, Events, Ranking – nu se pot deschide).

# Eternal Ascent – stare și pași următori

RPG fantasy dark (un erou, valuri de monștri, pets, drone, guardians, dungeons, events, VIP, shop). Regulile de lucru: `CLAUDE.md`.
- Joc live: https://mariussima0077-cell.github.io/eternal-ascent/ (GitHub Pages, ramura `main`)
- Artefactul original (v61): https://claude.ai/artifact/AzqSZHpNL8XtfEGWZ6gNFy + testul de animații https://claude.ai/artifact/44qVa7BKhJmRN3KzPo7Rz3
- Aplicația Android: `android-app/` → pagina **Releases** (`EternalAscent-test-N.apk`).
- **Discord (1 dec)**: secțiunea **⚔️ ETERNAL ASCENT** pe serverul Torque Empire (rol ⚔️ Eternal Ascent, canale 📢┃ea-announcements + 🧪┃ea-play-test fixate, 💬┃ea-chat, 🐞┃ea-bug-reports). Scriptul și textele sunt în repo-ul `mariussima0077-cell.github.io`: `discord/eternal.mjs`, `discord/eternal/` (Actions → Discord → `eternal`). Linkul APK din play-test = `android-2`; la un APK nou (`android-N`) se schimbă în `discord/eternal/test/text.md` și se editează mesajul.
- Construire: `python3 tools/build.py X.Y.Z` → bannerul UPDATE + `version.json`.

## 🎬 ANIMAȚII PROFESIONALE – planul din cercetare (2 dec 2026)
Cercetarea (PixiJS, sprite-uri AI, game feel, WebView Android) a fost făcută pentru toate jocurile; Marius a ales să începem cu Eternal Ascent.
**Ce are deja jocul:** buclă cu delta time + clamp (.05 s), limită de FPS din Settings, knockback care se oprește lin, hit-stop pe atacul de bază (16 cadre), preîncărcare cu `decode()`.
**Ce am găsit (audit 2 dec):** toate pozele = ~760 MB decodate (foile monștrilor 3840 px = ~25 MB fiecare); 8 benzi mai late de 4096 px (`pet*_f*.webp` 7360 px, `drone_f*.webp` 5376–6208 px) – risc pe telefoane slabe; ~16 `setInterval`-uri de animație separate de bucla principală; citiri `offsetTop/offsetWidth` în bucla de luptă (layout la fiecare cadru).
- ✅ **v0.182.0: încărcare inteligentă** – la pornire se decodează doar monștrii capitolului curent (+ cap. 1); restul se descarcă după intrare, pe rând. La fiecare luptă, capitolul curent + următorul sunt decodați dinainte (`eaWarm`, `EA_PIN`). Încărcarea: ~4,8 s → ~3,3 s pe telefon slab simulat.
- ✅ **v0.184.0** (Marius: „go cu toate”): (1) benzile pet/drone refăcute în grilă de 8 coloane (pet 1840×1048, dronă ≤ 3104×822; helperii `shSize`/`shPos`, câmpul `cols:8` în `PET_FORMS`/`DRONE_FORMS`); (2) tremuratul ecranului cu „trauma” (`addTrauma`, `shakeTick` în buclă – loviturile se adună lin, nu mai repornesc animația CSS) + MOON CLAW cu hit-stop mic și CHAIN SPARK cu tremurat mic; (3) în bucla de luptă mărimile eroului/arenei se citesc o dată pe cadru (`_lay`, `heroH()`); (4) setarea SCREEN SHAKE exista deja și oprește și noul tremurat. Flash pe monștri NU (regula 2 a luptei clare).
- ✅ **v0.189.0** (Marius: „nu văd diferența” → „toate”): (1) ultimate DRAGON de film – `camPunch` zoom 1.14 pe erou + încetinitor .3 (doar lupta; dragonul merge normal) cât vine dragonul, eliberat brusc la foc (`camRelease`), oprit dacă REDUCED MOTION; (2) cifrele de damage mai mari, „explodează” (`fdpop`/`fdcrit` – criticele mari, se clatină), plutesc în lateral (`--dx`); (3) SCÂNTEI la lovituri (`sparks`, refolosite, WAAPI, oprite pe LOW; aurii / albastre pet / mov dronă, 16 la critic); (4) URME după erou (`trailTick`) la activarea BERSERK și la atacurile din modul Berserk, în spatele eroului (z 61).
- ⏳ Următoarele idei (când vrea Marius): timing per cadru + hit-stop și pe Berserk / Shield; mai târziu PixiJS doar pentru arena de luptă (pas mare, de discutat).

- 2 dec, **v0.199.0** (Discord #suggestions, Sisyphus + Marius): (1) **Resource Dungeon – „jocul înghețat”**: fereastra de rezultat folosea poza veche `rd_bg.webp` (ștearsă) → cifre fără cutii și butonul CONTINUE invizibil. Acum folosește aceeași fereastră ca Spire / Boss Rush (`openDgResult`, `dg_res.webp`, titlul RUN COMPLETE). `openResResult` + `RD_CARDS` au rămas nefolosite (de șters la curățenie). (2) **lupta la mijloc**: eroul la `vw*.5 - cellW*.42` (min `.26 vw`) în loc de `.42 vw`, monștrii merg mai repede spre el (`vw*.34/s` în loc de `.2`); (3) **încă un mic zoom out** (`--cellh` clamp(92px,15.8dvh,152px)). Bara dragonului la 50 % la fiecare stage: **NU** (Marius).

## Notița curentă (30 nov 2026, v0.62.0)
**Făcut:**
- Jocul mutat din artefact pe GitHub: `index.html` + 398 de poze în `assets/` (toate verificate cu sha256).
- Update la pornire: bannerul UPDATE (stil auriu) descarcă doar fișierele schimbate, service worker `sw.js` (jocul merge și fără net după prima pornire), manifest pe tot ecranul.
- APK Capacitor (`com.eternalascent.game`, pe tot ecranul, ecranul rămâne aprins), iconiță provizorie (fața eroului din `title.jpg`) și splash din `loading_bg` (`tools/android_icons.py`, originale în `art/`).

- 30 nov: pornit refacerea animațiilor eroului de la zero (metoda din `PROMPTS_HERO.md`): #1 concept → #1b concept chibi ✅ (`art/01b_hero_concept_chibi.png`).

- 30 nov, v0.63.0: **eroul nou (forma 1) e în joc** – idle, alergare, atac simplu, double, triple (pozele lui Marius, `assets/hero_f1.webp`). Double/triple se rotesc deocamdată doar ca animație.

**Urmează:**
1. ✅ v0.64.0: DOUBLE (15 % +0,1 %/level, max 40 %) și TRIPLE attack (5 % +0,05 %/level, max 20 %, ultima lovitură ×1,5) – `h.dbl`/`h.tpl` (+ `v('dbl')`/`v('tpl')` din echipament, încă fără substat-uri; de adăugat în echipament și pe pagina de statistici).
2. ✅ v0.65.0: harta 1 nouă (vedere laterală) la toate capitolele + damage: normal 1×, double 2×, triple 6× (+ Normal ATK DMG / Double Combo DMG / Triple Combo DMG, de pus în echipament și pe pagina de statistici).
3. ✅ v0.67.0: ultimate DRAGONFIRE WRATH în 24 cadre (3 părți). ✅ v0.68.0: efectul #9 pe fiecare monstru (8 cadre). ✅ v0.69.0: efectul pe monstru în 24 cadre. ✅ v0.70.0: BURN 4 s după ultimate (flăcările lui pe monstru, 25 % ATK/s). ✅ #10b iconița BURN. ✅ v0.71.0: eroul ~12 % mai mic + bara de ultimate.
4. ⏳ MONȘTRII refăcuți (Marius: „nu au legătură” cu eroul): ✅ #12 GOBLIN concept. ✅ #13 GOBLIN WALK. ✅ #14 GOBLIN ATTACK. ✅ v0.72.0: goblinul nou în joc. ✅ #15 hit/death → ✅ v0.75.0 GOBLINUL GATA (lovit + moarte). ✅ #16 ORC concept. ✅ #17 ORC WALK. ✅ #18 ORC ATTACK. ✅ #19 RAGE. ✅ v0.83.0 orcul nou în joc. ✅ #20 hit/death → ✅ v0.84.0 ORCUL GATA. ✅ #21 BOSS concept (Warchief Grak). ✅ #22 BOSS WALK. ✅ #23 ATTACK. ✅ #24 EARTHSPLITTER. ✅ v0.91.0 boss-ul nou în joc. ✅ #25 → ✅ v0.94.0 **CAPITOLUL 1 COMPLET** (goblin, orc, boss noi). ⏳ URMEAZĂ: monștrii capitolului 2 (rețeta în `PROMPTS_HERO.md`, „Cum continuăm cu monștrii”); #24 smash, #25 hit/death; #19 rage, #20 hit/death; apoi orc, boss, ceilalți. #11 lovit/KO erou mai târziu. Celelalte hărți pe rând (fiecare capitol: `NEW_MAPS[id]`). (Formele 2-4 ale eroului nu mai trebuie – Awakening scos.)
5. ✅ **PETUL refăcut de la zero** (1 dec, Marius: „ca la Torque: pagină, animații, atac, tot”, în paralel cu monștrii – alt chat) → planul și prompturile în `PROMPTS_PET.md`. ✅ #P1 concept (`art/pet/P1_pet_concept.png`). ✅ #P2 idle (`art/pet/f1_idle/`). ✅ #P3 run (`art/pet/f1_run/`). ✅ #P4 atac (`art/pet/f1_atk/`). ✅ #P5 skill. ✅✅ **v0.77.0: Moonlight Pup nou în joc** (idle, run, atac, urlet). ✅✅ **v0.80.0: efectul MOON CLAW pe monștri.** ✅✅ **v0.81.0: domul LUNAR BARRIER pe erou.** ✅ #P8 iconițele (`assets/ui/pet/psk_*.webp`). ✅✅ **v0.87.0: pagina PET SKILLS nouă + textul corect (Lv.50/100/150) pe pagina PETS.** ✅ #P10 concept formele 2-4 (`art/pet/P10_pet_forms_concept.png`). ✅ #P11 idle Lunar Wolf (`art/pet/f2_idle/`). ✅ #P12 run (`art/pet/f2_run/`). ✅ #P13 atac (`art/pet/f2_atk/`). ✅ #P14 urlet. ✅✅ **v0.95.0: LUNAR WOLF nou în joc (forma 2).** ✅ #P15 idle Moon Guardian (`art/pet/f3_idle/`). ✅ #P15 idle + #P16 run Moon Guardian (`art/pet/f3_idle/`, `f3_run/`). ✅ #P17 atac (`art/pet/f3_atk/`). ✅ #P17 atac + #P18 urlet. ✅✅ **v0.103.0: MOON GUARDIAN nou în joc (forma 3).** ✅ #P19 idle Celestial (`art/pet/f4_idle/`). ✅ #P20 run (`art/pet/f4_run/`). ✅ #P21 atac (`art/pet/f4_atk/`). ✅ #P20-#P22. ✅✅ **v0.112.0: CELESTIAL MOON WOLF nou în joc – toate cele 4 forme gata.** ✅✅ **v0.116.0: posterul NEW PET – PETUL GATA COMPLET** (detalii în `PROMPTS_PET.md`).
6. ⏳ **DRONA refăcută de la zero** (1 dec, Marius: „remake la dronă”, al 3-lea chat în paralel) → planul și prompturile în `PROMPTS_DRONE.md`. Ordinea (Marius): întâi cele 4 FORME + PAGINA DRONES nouă (remake total), apoi animațiile. ✅ #D1 cele 4 forme (`art/drone/form1..4.png`). ✅✅ **v0.86.0: cele 4 forme noi + pagina DRONES nouă în joc.** ✅✅ v0.90.0: posterul NEW DRONE nou. ✅✅ v0.92.0: iconițele skillurilor (#D4). ✅✅ v0.93.0: plutirea (#D5). ✅✅ v0.96.0: atacul (#D6). ✅✅ v0.97.0: proiectilul (#D7). ✅✅ v0.98.0: impactul (#D8). ✅✅ v0.99.0: CHAIN SPARK (#D9) – forma 1 gata. ⏳ Formele 2-4 animate: ✅✅ v0.105.0 forma 2 plutește (#D10) → ✅✅ v0.104.0 forma 2 atac (#D11) – forma 2 gata → ✅✅ v0.106.0 forma 3 plutește (#D12) → ✅✅ v0.110.0 forma 3 atac (#D13) – forma 3 gata → ✅✅ v0.113.0 forma 4 plutește (#D14) → ✅✅ v0.115.0 forma 4 atac (#D15) – toate formele animate → ✅✅ v0.118.0 raza OVERDRIVE (#D16). **DRONA GATA.** Ce mai rămâne la dronă (DRONE HANGAR, iconița din meniu, Expedition Gear, Focus Lens): lista de la sfârșitul `PROMPTS_DRONE.md` (+ raza OVERDRIVE).

- 1 dec, v0.72.0: **hărțile vechi scoase** (22 de poze ale capitolelor, nu aveau legătură cu eroul nou) – toate capitolele pe harta 1 până vin cele noi. Plan: o hartă nouă pe capitol, #M2 MAP 2 Cursed Swamp ✅ (v0.73.0, capitolul 2) → #M3 Crystal Depths ✅ (v0.74.0, cap. 3), #M4 Burning Wastes ✅ (v0.76.0, cap. 4), #M5 Frozen Throne ✅ (v0.78.0, cap. 6), #M6 Crystal Mines ✅ (v0.79.0, cap. 7), #M7 Sunken Ruins ✅ (v0.80.0, cap. 8) – toate capitolele au hărți noi, apoi dungeon-urile: #M8 Eternal Spire ✅ (v0.82.0), #M9 Boss Rush ✅ (v0.83.0), #M10 Resource ✅ (v0.84.0) – **toate hărțile sunt noi**, vechile `f_*.jpg` șterse (rămâne doar `f_spire.jpg` în panoul Spire) – detalii și prompturi în `PROMPTS_MAPS.md`.

- ⚠ 1 dec: v0.76.0 avea un conflict git rămas în `index.html` → jocul nu pornea; reparat în v0.77.0. **Verificați înainte de fiecare push:** `grep -n "^<<<<<<<" index.html` = nimic.

- 1 dec, v0.80.0: scoasă bara de ultimate cu pătrățele de sub erou (`ultMini`, Marius: „avem 2 bare de ultimate”) – rămâne bara subțire `ultBar` + pietrele de lângă butonul ULT.

- 1 dec, v0.85.0: **VIP, PASS, ARENA, GUILD scoase din joc** (Marius: „șterge din joc”). Butoanele ascunse (CSS `#sdPass,#sdVip,#tabArena,#tabGuild,#shVip,#evPs`), `arOn()`/`gdOn()` = false (questurile de arena/guild nu mai apar), evenimentul „Arena Frenzy” și pachetul „Premium Season Pass” scoase, recompensele nu mai dau VIP XP / Pass XP / Arena Coins / Guild Coins. Codul lor a rămas (oprit) ca salvările să nu se strice. ⏳ De decis cu Marius: bonusurile VIP care încă merg în fundal (viteza ×2/×3 de la VIP 4, ore AFK în plus, Fast AFK în plus, auto-salvage Legendary de la VIP 4).

- 1 dec, v0.88.0: **LOGIN, QUESTS, SHOP, FAST AFK, GUARDIANS scoase din joc** (Marius: „și sistemele lor”). Butoanele ascunse (CSS `#sdLogin,#sdQuest,#sdShop,#sdFast,#sdGuard,#tbPlusGems,#tbPlusGold,#evLg`); `lgCan()`/`qAlert()`/`fsAlert()` = false, `faMax()` = 0, `guOn()` = false (guardianul nu mai coboară în luptă), `guBonus()` = {} (fără ATK/HP% de la guardians); evenimentul „Summon Festival” scos (rămân Double Drop, Boss Hunt, Spire Rush); recompensele nu mai dau Summon Scrolls / Guardian Essence. Codul vechi rămâne oprit (`*_old`), salvările nu se strică.
  Rămase în stânga: NEWS, EVENTS, MAIL. Jos: CHARACTER, DUNGEONS.

- 1 dec, v0.89.0: **EVENTS, NEWS, MAIL scoase din joc**. Butoanele ascunse (CSS `#sideAnn,#sideEvent,#sideMail,#btnAnn,#ldAnn`); `evIs()` = false (fără bonusuri de eveniment), `evAdd()` / `mailAdd()` nu mai fac nimic, `evAlert()` = false. Codul vechi oprit (`*_old`). Pe ecran au rămas doar: bara de sus, lupta, butonul ULT, CHARACTER și DUNGEONS jos.

7. ⏳ **EROUL: bara de ultimate nouă + pasivele** (1 dec, Marius) → planul în `PROMPTS_HERO.md` („BARA DE ULTIMATE NOUĂ + PASIVELE”, prompturi `#U…`). ✅✅ **v0.101.0: bara ULT nouă în joc** (#U1, `assets/ui/hb_ult_frame.webp` + `hb_ult_fill.webp`, sub HP/SHD, barele urcate puțin) → ✅✅ v0.105.0: iconița BERSERK nouă (#U2) → ✅✅ v0.110.0: activarea BERSERK (#U3, rândul 6 din `hero_f1.webp` – planșa are acum 6 rânduri) → ✅✅ v0.116.0: aura BERSERK (#U4) → ✅✅ v0.117.0: iconița SHIELD (#U5) → ✅✅ **v0.119.0: domul INDOMITABLE SHIELD pe erou (#U6)** – în locul scutului vechi care se rotea → ✅✅ **v0.120.0: iconița ULT nouă (#U7)** – toate iconițele de skill sunt noi → ✅✅ **v0.121.0: iconițele echipamentului noi (#H4)** – în sloturile paginii eroului (goale = estompate) și la toate itemele → ✅✅ **v0.122.0: eroul lovit + KO (#11)** → **EROUL GATA** (formele 2-4 nu mai trebuie: veneau din Awakening, scos). ⏳ De ales cu Marius ce urmează.

- 1 dec, v0.100.0: **DIVINE, RELICS, ARTEFACTS, ENHANCE, AWAKENING scoase** (Marius: „păstrăm doar Bag, Pets și Drones”). `arBonus()`/`compBonus()`/`dwBonus()` = fără bonus, `arGain()` = nu mai cad artefacte/relicve, `dwOn()` = false, `slotE()` = 0 (fără +Enhance pe sloturi, fără butonul ENHANCE în fereastra itemului), `canAwaken()` = false și eroul folosește `AWK[0]`. Bara eroului: Pets, Drones, Bag. Cutia „Enhance” scoasă de pe pagină. Codul vechi oprit (`*_old`). ⏳ De decis: Enhance Stones ✦ încă vin din salvage (nu mai folosesc la nimic) și cristalele de Awakening din dungeon.
- ⏳ **PAGINA EROULUI – remake total** (1 dec): planul și promptul #H1 în `PROMPTS_HERO.md` („PAGINA EROULUI”), referința `art/ref/H1_hero_page_ref.jpg`. ✅ Poza #H1 primită → ✅✅ **v0.107.0: pagina eroului nouă în joc** (detalii în `PROMPTS_HERO.md`). v0.108.0: **Enhance Stones ✦ și Awakening Stones scoase de tot** (Marius: „scoți da”) – nu mai vin din salvage, cutii, dungeon, expediții, nu mai apar în recompense (`resGift`/`salvageValue` es:0, dungeon es/ac = 0). ✅✅ v0.111.0: iconițele #H2 în joc (PETS, DRONES, BAG, XP, GOLD, PROMOTION) → ⏳ #H3 iconițele statisticilor, #H4 sloturile echipamentului. De curățat mai târziu: pozele vechi ale paginii (`cs_header`, `cs_lvpanel`, `portrait3`, `rc_*`, `mn_artefacts/relics/divine/enhance/awaken/skills`). ✅✅ v0.116.0: iconițele STATS noi (#H3, `assets/ui/hero/hs_*.webp`, puse din chatul pasivelor – Marius a trimis poza acolo).

- 1 dec, v0.120.0: **animațiile eroului + ULTIMATE mai fluide** (Marius: „nu e fluid”). Cauze găsite în cod (pozele erau bine aliniate): totul mergea prea încet din cauza SLOWMO .72 → ultimate ~8 cadre/s, idle ~5 cadre/s. Acum: ultimate fd .085→.05 (~14 cadre/s, 1,7 s), idle .15→.1, run .08→.06, atacuri ~.045, BERSERK fd .12→.07 / activare .11→.075. Scoase: „pop”-ul de mărime (ultgrow) la ultimate/berserk, respirația adăugată din cod peste idle-ul desenat (`drawnIdle`), `image-rendering:pixelated` pe erou (tremura la micșorare; „Sharp” din Settings încă merge). ⏳ În desene rămân 2 salturi de poză la ultimate: cadrul 9→10 (din picioare → ghemuit în salt) și 17→18 (în aer → în genunchi), granițele dintre cele 3 planșe – se pot repara doar cu cadre noi de la Marius, dacă vrea.

- 1 dec, v0.122.0: **eroul își păstrează culorile originale** (Marius: „glow verde”) – cauza: filtrul de „lumină a hărții” din artefactul vechi (`FIELD_LIGHT`, `--charf`: întunecare + contur colorat de 1 px, verde pe harta Swamp, albastru/mov pe altele). Acum `.arena .knight{--charf:none}` – eroul nu mai primește nicio nuanță. Monștrii încă o primesc (de întrebat Marius). + **zoom out ~15 %** în luptă (`--cellh` clamp(117px,20.4dvh,194px) → clamp(100px,17.3dvh,165px)): eroul, monștrii, petul, drona, efectele – tot se micșorează la fel.

- 1 dec, v0.123.0: **și monștrii (petul, drona, tot ce e în luptă) fără nuanța hărții** (Marius: „da”) – `.arena{--charf:none!important}`, `FIELD_LIGHT.f` nu mai are efect (rămân doar umbra/ceața de jos a hărții).

- 1 dec, v0.124.0: **DRONE HANGAR scos cu tot sistemul** (Marius: „nu am nevoie”) – colecția de drone (Storm/Aegis/Void): butonul de pe pagina DRONES, tab-ul DRONES din PET COLLECTION, teaserul din Expedition Gear, bonusul de colecție ATK/HP, drona de colecție din luptă (`cpActive('drone')` = null, `openCp('drone')` nu mai face nimic). Drona principală (Arcane Sphere, 4 forme) rămâne. PET COLLECTION rămâne. Salvările nu se strică (datele vechi rămân în `P_.cps`).
- ⏳ 1 dec: **pagina eroului (CHARACTER) pe tot ecranul** (Marius) – poza `hero_pg.webp` e 2:3 (1024×1536, maximul ChatGPT), telefonul e ~9:19,5 → sus și jos rămân ~120 px de fundal estompat. Pets / Bag / Drones sunt deja pe tot ecranul. ✅✅ **v0.126.0: pagina eroului nouă PE TOT ECRANUL** – #H5a + #H5b lipite în `assets/ui/hero_pg2.webp` (1024×2186; H5b micșorată la 1024×683, îmbinarea pe bara aurie; originalele în `art/hero_page/H5*.png`), toate pozițiile din cod mutate (blocul CSS „v0.125” după `.hp1`), vitrina eroului mai mare, STATS și SKILLS mai mari. `hero_pg.webp` vechi rămâne (de curățat).

- 1 dec: **verificată pagina PETS** – petul nou e complet (4 forme, PET SKILLS, poster). Marius: „scoate amândouă + reface pagina mai fain”. ✅✅ **v0.125.0: PET COLLECTION scos** cu tot sistemul. ✅✅ **v0.127.0: pagina PETS nouă pe tot ecranul (#P24)** – fără file și fără MY PETS (detalii în `PROMPTS_PET.md`).

- 1 dec, v0.134.0: **animațiile de atac ale eroului reparate** (Marius: „câteodată nu înțelegi nimic cum atacă, cred că berserk”). Cauze: (1) în timpul BERSERK, idle-ul eroului rula în paralel cu animația berserk și cele două își suprascriau cadrele → amestec de poze; acum `C.anim` stă pe loc cât `C.bsT>0`. (2) Cele 5 lovituri BERSERK veneau toate în 0,35 s pe primele cadre ale atacului simplu; acum după activare joacă DOUBLE + TRIPLE la rând (rândurile 4 și 5) = 5 tăieturi, fiecare lovitură pe tăietura ei (heal la cadrul 7, scut la 15). (3) Loviturile 2 și 3 de la double/triple veneau cu `setTimeout` (mai repede decât desenul, din cauza SLOWMO) → acum pe cadrele exacte (`hits` în HERO_SKINS: double [2,5], triple [1,3,6]).

- 1 dec, **v0.138.0: lupta se înțelege mai bine** (Marius: „tot nu se înțelege nimic la animațiile eroului”). Verificat pe telefon simulat, cadru cu cadru (atac, BERSERK, ULTIMATE). Cauze: (1) **monstrul lovit devenea alb, ca un schelet** (`.gob.hit` brightness 2.2 + saturate .4, la fiecare lovitură de la erou / pet / dronă) → acum doar brightness 1.35, își păstrează culorile; (2) **eroul și monstrul stăteau lipiți** (sabia și efectele treceau prin goblin) → monstrul din față stă mai departe (`slotX` .3→.42 cellW, perechile de boss .26→.36), tăietura tot îl atinge; (3) eroul lovit primea strălucire roșie + albă → doar brightness 1.25; (4) atacurile puțin mai lente (normal .045→.055, double .042→.052, triple .048→.056) – lovitura se vede; (5) domul de scut .45→.28 opacitate și aura BERSERK .7, ca eroul să se vadă prin ele; (6) fără `pixelated` pe monștri (tremurau la micșorare). Planșele eroului sunt bune, nu trebuie refăcute.

- 1 dec, **v0.140.0: restul skillurilor verificate** (Marius: „vezi și restul de skills”), cu petul și drona la forma 4: MOON CLAW, LUNAR BARRIER, CHAIN SPARK, ARCANE BOLT, OVERDRIVE, INDOMITABLE SHIELD, BURN. Reparat: **raza OVERDRIVE și bolturile dronei treceau peste erou** → acum în spatele lui (`.dbeam`/`.dbolt` z-index 70→61); **petul stătea în fața eroului** (coada peste el) → în spate (`.petw` 63→61); domul de scut se ridica opac → .6 la apariție, .45 la dispariție. Regulile pentru viitor sunt în `CLAUDE.md` („Regulile luptei clare”).

- 2 dec, **v0.165.0: SUGESTIILE DE PE DISCORD (Sisyphus, #suggestions)** – Marius: „le facem pe toate”:
  1. **Rama pe PC** – pe ecran lat (lățime > 0,8 × înălțime și > 700 px) `index.html` trimite la **`frame.html`**: jocul într-un iframe de telefon (9:19,5) cu ramă aurie, fundal = harta capitolului estompată, titlul în stânga. Iframe-ul = `index.html?framed=1`. `sw.js`: doar `/` → index.html (înainte orice navigare primea index.html). `frame.html` e și în `version.json` (`tools/build.py`).
  2. **„Merge pe apă”** – pe PC harta (portret) era tăiată pe lățime și eroul ajungea pe lac; rezolvat de rama de la (1) – pe telefon eroul era deja pe drum. (Capitolul 6 = lac înghețat, e gheață, intenționat.)
  3. **SELECT STAGE** – atingi bara „1-1 / 10” (are ▼) → alegi capitolul ◀ ▶ și orice etapă trecută. Eroul rămâne pe ea (`P_.hold`, pe bară „FARM ↻”) până apeși CONTINUE ▶ (= cea mai bună etapă). `nextBattle`: `P_.hold` are prioritate față de FARM-ul automat.
  4. **RESOURCE DUNGEON pe niveluri fixe** – „MINE LV. ◀ N ▶” (1 … capitolul maxim, `P_.resLv`, implicit maximul); golemul și recompensele = capitolul ales (`DG.ml`, `dgCh()`), nu mai cresc singure cu progresul.
  5. **TUTORIAL** – 7 pași la prima pornire (și pentru jucătorii existenți, o dată – `P_.tut`): bun venit, bara de stage, ULT, CHARACTER, DUNGEONS, viteza, AFK. Lumină pe buton + mânuță, SKIP, lupta pe pauză cât e deschis. `tutStart(true)` îl repornește.
  6. **AFK** – exista deja (fereastra AFK REWARDS, max 6 h) – doar pomenit în tutorial.
  ⏳ **Pozele pentru ce e din cod** (Marius: „aceeași temă, butoane la fel peste tot”) → `PROMPTS_UI165.md`: ✅✅ #SS1 pagina SELECT STAGE (v0.166.0) → ✅✅ #SS2 butoanele de etapă + selectorul MINE LV. (v0.168.0) → ✅✅ #T1 tutorialul (v0.170.0) → ✅✅ #PC1 rama de PC (v0.171.0) – **toate gata**.

- 2 dec, **v0.174.0: iconițele SKILLS de pe pagina eroului tăiate rotund** (Marius: „iconițele sunt pătrate dar cadrele rotunde”) – `clip-path:circle(49%)`, umplu gaura ramei. ✅✅ **v0.177.0: #D17 pagina DRONES pe tot ecranul** (`PROMPTS_DRONE.md`). + **Textele nu mai ies din cadru** (Marius: „scrisul de pe echipamente iese din cadru”): `fitLine()` micșorează textul pe un rând până încape (fereastra itemului: nume, raritate, statistici, Type/Rarity/Power; plăcile tuturor paginilor prin `FIT_SEL` + MutationObserver); numele monștrilor (ex. ISOLDE, THE FROST QUEEN) nu mai ies din ecran. Verificat automat pe telefon simulat (`ovf.js` – caută textul care depășește cutia) cu iteme Transcendent, nivel 300, gold 987B: BAG, 8 iteme, pagina eroului, DUNGEONS, DRONES – OK.

- 2 dec, **v0.179.0: lupta merge și cu paginile deschise** (Marius: „jocul să ruleze dacă deschid altă pagină / meniu”) – `loop()`: `combatStep` rulează mereu, doar tutorialul îl oprește (înainte: pauză la CHARACTER, PETS, BAG, DUNGEONS, ferestre). Testat: cu CHARACTER + BAG deschise eroul a trecut de la 1-1 la 1-4, gold/XP cresc.

- 2 dec, **v0.180.0: PROFILE refăcut** (Discord, Sisyphus: apăsând pe avatar apărea pagina veche goală – `profile_bg` ștearsă) – fereastră nouă din cod în aceeași temă + **numele se poate schimba** (RENAME ✎, max 14, fără < >). ✅✅ v0.181.0: fereastra pe poza #PF1 (`PROMPTS_UI165.md`). ⚠ SETTINGS e încă pagina veche (fundal estompat) – de refăcut după.

- 2 dec, **v0.183.0: RANGUL separat de nume** (Marius: „promotion-ul schimbă numele – separat, cu badge cu animații”): fără nume ales = „Hero”; clasa (15 ranguri, la 20 de niveluri) = badge `rkBadge()` lângă nume (bara de sus, pagina eroului, PROFILE), 5 trepte × 3 stele, luciu + puls; PROMOTE → animația „PROMOTED!”. ✅✅ v0.185.0: badge-urile pe pozele #RB1 (`assets/ui/rank/rk1..15.webp`).

- 2 dec, **v0.187.0: iconițele SKILLS de pe pagina eroului încadrate bine** (Marius: „tot nu sunt încadrate bine”) – iconițele au rama lor pătrată desenată (colțuri + ornamentul de sus) care se vedea în cerc → mărite ×1,3 ca rama lor să iasă din cerc, tăiate în elipsa găurii (`clip-path:ellipse(48.5% 46% at 50% 47%)`), butonul 16,6×17,6 cqw; acum poza umple gaura și inelul auriu se vede de jur împrejur.

## 🔍 VERIFICAREA REWORK-ULUI (1 dec, Marius: „vezi dacă am omis ceva”)
Metoda: jocul pornit pe telefon simulat, pe fiecare ecran listate pozele VIZIBILE care n-au fost schimbate deloc de la mutarea din artefact (commit `90e79e7`). Ce e încă VECHI:
- **Monștrii capitolelor 2-8 + dungeon-uri (~27 tipuri):** lizard, stalker, maw, geode, wolf, igolem, queen, scorp, magma, phoenix, golem, dwarf, cking, crawler, troll, bogking, clizard, vscorp, fwolf, lgolem, demon, pirate, prowler, coral, levi, sover, cart (`*_sheet.webp`). Doar capitolul 1 e nou.
- **Ecranul de încărcare:** `loading_bg` (eroul vechi realist) + bara `loading_fill`; are încă butonul ANNOUNCEMENT (News e scos).
- **Ecranul de luptă (HUD):** bara de sus `topbar2` (portretul vechi), ramele barelor HP/SHD ale eroului și ale monștrilor (`hb_*`), butoanele de jos CHARACTER / DUNGEONS (`btn_char`, `btn_dung` – eroul vechi), cifrele de damage `digits`.
- **BAG:** fundalul (`bag_top/mid/bot/sl/sr`) + filtrele (`bf_*`). Fereastra itemului `is_bg`.
- **DUNGEONS:** pagina `dg_bg`, filele `dg_tab`, `dg2_spire`, pagina ETERNAL SPIRE (`spire_bg` + `f_spire.jpg`), clasamentul `rank_board` (cu nume inventate).
- **SALVAGE:** `salv_bg` + textul greșit („Melt items into Enhance Stones” – pietrele sunt scoase).
- **Iconițe mici:** PET ESSENCE `ic_pet`, atacul de bază `sk_sword` (singura iconiță de skill veche), `ic_gear`, `lock`.
- **Expedițiile** (după capitolul 1: `exp_bg`, `exr_bg`, Expedition Gear pe paginile PETS/DRONES) – sistem vechi încă pornit, de decis.
- **Iconița aplicației** (provizorie, eroul vechi).

- 1 dec, **v0.128.0: EXPEDIȚIILE, SALVAGE, CLASAMENTUL și RAMELE VECHI ALE ITEMELOR scoase** (Marius: „delete expediții, salvage, toate cadrele de echipamente, clasament”). `expOn()` = false (nici Expedition Gear pe PETS/DRONES), `away()` = false (petul și drona mereu în luptă), butoanele Expeditions și Ranking scoase din DUNGEONS, `openRanking`/`openSalvage` nu mai fac nimic, fără SALVAGE în fereastra itemului, fără auto-salvage (doar când BAG e plin, itemul nou devine gold). Ramele `fr_*` ascunse: raritatea = marginea + lumina în culoarea ei (`.ibox`). Codul vechi rămâne oprit. ⚠ Butonul SALVAGE e încă desenat în poza veche de sus a BAG (dispare cu pagina BAG nouă).
- 1 dec, **v0.129.0: TOT CE ERA VECHI ȘTERS** (Marius: „delete la tot ce e vechi, resurse etc., păstrăm doar ce am creat și o luăm încet”; ales: pozele vechi + monștrii cap. 2-8 + resursele vechi + itemele vechi):
  - **354 de poze vechi șterse** din `assets/` (tot ce nu s-a schimbat de la mutarea din artefact; sunt în istoria git, commit `90e79e7`). Rămân ~80 de poze, toate ale lui Marius.
  - Ce nu are încă poză nouă are un **aspect simplu din cod** (blocul CSS „v0.129” de la sfârșitul stilurilor): încărcarea (map1 + titlu text), bara de sus (avatarul nou `assets/ui/av_hero.webp` tăiat din conceptul chibi #1b, gold cu `hi_gold`, gems ascunse), bara de stage, barele HP/SHD (erou, monștri, boss), cifrele de damage (text, `fireNum`), butoanele CHARACTER / DUNGEONS (avatarul + `map_spire`), BAG (panou + filtrele cu iconițele noi `it_*`), fereastra itemului, DUNGEONS / SPIRE (fundal = hărțile noi), iconițele mici vechi → cele noi (`ic_pet`→`hi_pets`, `ic_gear`→`hi_drones`, `ic_gold/xp/stone`→`hi_*`, `sk_sword`→`it_weapon` până vine #U8).
  - **Monștrii vechi scoși:** în `spawnEnemy` orice tip vechi devine goblin / orc (mini) / boss din capitolul 1 (și numele: ORC WARCHIEF / BLOODAXE WARLORD), în toate capitolele și dungeon-urile.
  - **Resursele și itemele vechi:** o singură dată (`P_.rw129`) BAG + echipamentul golite, gems / es / scr / gsc / arc / dve / rt / gue / ac / gc = 0; gems nu se mai câștigă. Rămân: gold, XP, pietrele de PROMOTION, PET ESSENCE, DRONE GEARS.
  - ⚠ `EA_ASSETS` (lista de preîncărcare din `index.html`) **nu** e scrisă de `tools/build.py` – trebuie ținută la zi de mână (acum = doar pozele care există).
- 1 dec: Marius lucrează cu **2 chaturi ChatGPT în paralel**: #U8 (iconița atacului de bază) + #R1 (PET ESSENCE, DRONE GEARS, butoanele CHARACTER / DUNGEONS) – ambele prompturi în `PROMPTS_HERO.md`. Apoi încă 2 chaturi: #R2 HUD-ul de luptă + #R3 ecranul de încărcare (prompturi gata).
- **Ordinea pozelor (Marius: „cu ce e mai ușor, pe rând”):** #U8 iconița atacului de bază → PET ESSENCE `ic_pet` → butoanele CHARACTER / DUNGEONS → HUD-ul de luptă (bara de sus, ramele HP) → ecranul de încărcare → pagina BAG → DUNGEONS / SPIRE → monștrii capitolelor 5-8.

- ✅✅ v0.130.0: #U8 atac de bază + #R1 (PET ESSENCE, DRONE GEARS, CHARACTER / DUNGEONS). ✅✅ v0.131.0: #R2 HUD-ul de luptă + #R3 ecranul de încărcare (detalii în `PROMPTS_HERO.md`).
- 1 dec: **RAMELE DE GRAD ALE ECHIPAMENTULUI** (Marius) → #G1 trimis (`PROMPTS_GEAR.md`, referința `art/ref/G1_rarity_frames_ref.jpg`): 7 rame Normal→Transcendent + slotul gol, interiorul verde. ✅✅ **v0.132.0: ramele de grad noi în joc** (BAG, pagina eroului, fereastra itemului, drop-uri; `fr_e` slotul gol păstrat pentru pagina BAG nouă).

- ✅✅ v0.133.0: #R4 pagina BAG + #R5 fereastra itemului + #R6 pagina DUNGEONS (pe tot ecranul, detalii în `PROMPTS_HERO.md`).

- ⏳ **MONȘTRII CAPITOLULUI 2** (1 dec): ✅ conceptele #26 crawler, #30 troll, #35 Bog King → ✅ walk #27 / #31 / #36 → ✅ attack → ✅✅ **v0.139.0: crawler, troll și Bog King NOI în joc** → ✅✅ v0.140.0: crawler GATA (+ moarte), TOXIC SLAM + BOG ERUPTION noi → ✅✅ v0.141.0: troll + Bog King hit+death → **CAPITOLUL 2 COMPLET**.
- ✅✅ **MONȘTRII CAPITOLULUI 3 COMPLEȚI** (v0.154–0.155: Crystal Golem, Crystal Warden, The Amethyst King). 
- ✅✅ **MONȘTRII CAPITOLULUI 4 COMPLEȚI** (v0.158–0.162: Lava Scorpion, Magma Colossus, Ignis Phoenix cu REBIRTH). ~~Următorul: capitolul 5~~ → **capitolul 5 = GAUNTLET** (amestec din cap. 1-4, `mixOf`), nu are monștri proprii. ⏳ **CAPITOLUL 6 (Frozen Throne)** pornit 1 dec: ✅ concepte #68 Frost Wolf, #72 Glacial Sentinel, #77 Isolde primite → trimise TOATE prompturile deodată (Marius): lup #69 walk, #70 attack, #71 hit+death; Sentinel #73 walk, #74 attack, #75 GLACIAL ARMOR, #76 hit+death; Isolde #78 walk, #79 attack, #80 BLIZZARD, #81 hit+death (`PROMPTS_HERO.md`, referințele `art/ref/69…81_*_ref.jpg`). → ✅✅ **v0.164.0: CAPITOLUL 6 COMPLET** – Frost Wolf, Glacial Sentinel (GLACIAL ARMOR desenat: lovește pământul, se acoperă cu gheață), Isolde (BLIZZARD desenat) noi în joc (walk, attack, skill, lovit, moarte). Tăiere: `regrid.py` la atacuri, `tools/regrid_manual.py` (granițe de mână) la BLIZZARD, `cut_free … grid`, planșa jocului cu **`tools/build_mon_sheet.py <nume> walk attack [skill] die`** (nou). + hoardele (la fiecare câteva etape) nu mai bagă goblini printre monștrii capitolului (`MO_NEW` scos). ⚠ #79 atacul Isoldei: în cadrele 5-6 ChatGPT i-a tăiat spatele (aripa/rochia) – se vede puțin, de refăcut dacă Marius vrea. Următorul: **capitolul 7** (lizard, stalker, maw, geode). Apoi cap. 7 (lizard, stalker, maw, geode) și cap. 8 (prowler, coral, levi, sover). Rețeta: concept → walk → attack → skill → hit+death; `tools/regrid.py` dacă loviturile ies din celulă.
- 1 dec, **v0.135.0: SPIRE** (Marius: „treci la spire”) – bara cu etajul + butonul LEAVE DUNGEON se văd iar în Spire / Boss Rush (erau ascunse, nu puteai ieși). ✅✅ v0.136.0 #S1 fereastra de rezultat nouă, ✅✅ v0.137.0 #S2 butonul LEAVE + bannerul FLOOR CLEARED – planul în `PROMPTS_SPIRE.md` (#S1 rezultat → #S2 LEAVE + FLOOR CLEARED → monștrii Spire-ului).

- 1 dec, **v0.142.0: SKILLURILE EROULUI REFĂCUTE** (Marius): fără double/triple, BERSERK = viteză + crit + lifesteal, SHIELD o dată sub 10 % HP, DRAGONFIRE WRATH = skill automat la ~7-8 s (fără bară, doar damage), ULTIMATE nou DRAGON'S INFERNO (bara vizibilă, foc + BURN) – provizoriu cu focul #9 până vine dragonul. Bannerul DOUBLE/TRIPLE KILL oprit (pozele vechi șterse). Detalii + promptul #U9 în `PROMPTS_HERO.md` („REWORK SKILLURI EROU”). ✅ #U9 dragon MIC concept (`art/U9_dragon_concept.png`) → ✅✅ **v0.143.0 dragonul în joc** (#U10, 8 cadre) → ✅✅ v0.144.0 #U10b zbor lin → ✅✅ v0.145.0 #U10c suflarea lină (dragonul are 16 cadre) → ✅✅ v0.146.0 #U10d jetul lung de foc – **DRAGONUL GATA** → ✅✅ v0.147.0 iconița #U11 – **ULTIMATE-UL NOU GATA**. **Mai târziu: Awakening nou** cu skilluri mai mari (dragon mare etc.).

- 1 dec, **v0.148.0: viteza ×2 pentru toți** (butonul ×1/×2 din dreapta-jos, înainte cerea VIP 4 – `vipSpeeds()` = [1,2]) + **butonul ↺ RESTART pentru teste** (dreapta-sus, sub bara de gold; două atingeri → șterge cheile `ea_*`, nu `eaup_*`, și repornește de la 1-1; `window.__noSave` oprește salvarea până la reîncărcare). ⚠ De scos înainte de lansare (Marius: „pentru teste”).

- 1 dec, **v0.150.0: trecerea de la o etapă la alta FĂRĂ ECRAN NEGRU** (Marius) – după victorie eroul (cu petul și drona) iese alergând pe dreapta (`runOut`), apoi intră alergând din stânga la locul lui (`runIn`), harta nouă cu fade (`fieldFade`). Doar la înfrângere / retry / dungeon rămâne vălul negru. + **jetul de foc al dragonului mai mare și vizibil** (Marius: „nu am văzut flacăra”): dragonul stă acum deasupra capului eroului (`y=top-hh*.95`, `x1=hx-w*.55`), jetul cade pe monstru fără să treacă prin erou, mai gros (`DSTREAM.h .62`) și mai lung (`fd .09`).
- 1 dec: prompturi #A1 iconița aplicației + #K1 bannerele KILL trimise (`PROMPTS_HERO.md`).

- 1 dec, **v0.151.0: petul ÎN FAȚA eroului** (Marius: „pet să fie în față, eroul puțin în spate sau mai sus”) – petul jos, puțin înainte (`PET_DX` .26, `.arena .petw` z 64, bottom −3 % cellh), eroul mai sus în planul din spate (`.arena .knight` bottom +13 % cellh). Regula din `CLAUDE.md` actualizată.

- 1 dec, **v0.152.0: iconița aplicației nouă (#A1)** – Android (APK nou în Releases, splash = ecranul de încărcare nou) + iconițele web; **bannerele DOUBLE / TRIPLE / QUADRA / PENTA KILL noi (#K1)**, pornite iar.

- 1 dec: **ETERNAL SPIRE – monștrii** (Marius: „trimite prompt eternal spire”; pagina veche `openSpire` nu mai e folosită, ENTER pornește direct lupta) → ✅✅ **v0.153.0 SPIRE SENTINEL în joc** (#S3-#S7: walk, attack, hit/death, skill RUNE BARRAGE care cheamă goblin + crawler fără skill; Marius: „cei mici din ce am făcut, fără skill, el invocă”) → ✅ #S8 2 concepte păstrate (Marius): SPIRE WARDEN (boss la 10 etaje) + SPIRE ARCHON (mega boss la 50) → ✅ #S9 + #S14 walk → ✅ #S10 + #S15 attack → ✅✅ **v0.154.0 SPIRE WARDEN (boss la 10 etaje) + SPIRE ARCHON (mega boss la 50, cheamă Sentinels) în joc** – **SPIRE GATA deocamdată** (Marius).

- 1 dec, **v0.156.0: ECHIPAMENTUL PE CAPITOLE** (Marius: „nu pe nivele deocamdată, pe capitole; din cap. 1 putem primi ultimul grad, dar cel mai mic grad din cap. 2 să fie mai tare decât cel mai mare din cap. 1”). Verificat: itemele cad din stage (normal 10 %, mini / boss mereu) și din AFK (2 / oră, max 6 h) + gold – merg. Formula nouă `rollItem` (vechea = `rollItem_old`): buget = 90 × 1,5^(cap-1) × grad (Normal ×1 … Transcendent ×1,27) × noroc ±3 % → testat cu puterea reală a eroului (nivel 1 / 100 / 300, cu restul echipamentului pus): Normal cap. N+1 > Transcendent cap. N mereu ✅. Scoase din echipament ATK % / HP % / DEF % (înmulțeau tot echipamentul și stricau ordinea). Transcendent poate cădea din cap. 1 (boss 1 %, mini .5 %, AFK 1 %). Itemele vechi din salvare refăcute o dată (`P_.rw155`). Pe cardul itemului: „Power”. ⏳ De văzut cu Marius: echilibrul (Transcendent cap. 1 e acum mult mai slab decât înainte: ~+30 % față de Normal, nu ×6,5).

- 1 dec, **v0.157.0: DRAGONUL SCOATE FOC CLAR** (Marius: „tot nu scoate nimic… dacă dă din spate și trece peste erou, no problem”). Cauza (văzut pe telefon simulat): jetul pornea de deasupra capului, cădea aproape vertical pe monstrul din față și ținea ~0,4 s – nu se vedea. Acum: dragonul stă în spatele eroului, gura la înălțimea capului; jetul (#U10d) merge aproape orizontal peste erou (în spatele lui, z 61, eroul se vede) până DUPĂ ultimul monstru, mai gros (`DSTREAM.h` .95), ține ~1,5 s (cadrele mari 3-5 în buclă, `DRAGON_FX.holdT`), urmărește monștrii; gura dragonului rămâne deschisă (cadrele 11-12 în buclă) cât curge focul; cele 3 lovituri întinse pe durata jetului (420 ms). Jetul apare și pe grafica Low.

- 1 dec, **v0.159.0: ITEMELE – 6 îmbunătățiri** (Marius a ales din sugestii nr. 1-5 + 7): (1) ▲ la drop („EQUIPPED ▲” / nume ▲) și în bannerul de drop („▲ BETTER”), în BAG exista deja; (2) **AUTO: ON/OFF** în BAG (`P_.aeq`, implicit ON) – itemul mai bun căzut se echipează singur (`gearIn`); (3) **SELL OLD** în BAG (două atingeri) = vinde pe gold itemele mai slabe decât ce porți pe același slot (`weakItems`/`sellWeak`, după `itemPow`); se face singur la BAG plin, la AFK și la capitol terminat; (4) **PITY**: al 10-lea boss de poveste fără Legendary+ dă sigur Legendary+ (`P_.pity`, `PITY_N`, scris în DROP RATES); (5) **cufărul de capitol**: 1 item Epic+ din capitolul URMĂTOR (Epic 55 %, Legendary 30 %, Mythic 10 %, Ascended 5 %, rar Transcendent), arătat în fereastra CHAPTER CLEARED; (7) fereastra **AFK**: itemele mai bune primele cu ▲ + butonul **EQUIP BEST ▲**. Testat pe telefon simulat.

- 1 dec, **v0.161.0: pagina AFK REWARDS refăcută** (Marius: „remake pagină asta”) – titlul cu ornamente, eroul animat (idle) pe harta etapei AFK + „STAGE x-y”, bara timpului (din max 6h), plăcile GOLD și XP cu iconițele noi (`hi_gold`/`hi_xp`) și numere care urcă, LOOT în grilă de 4, EQUIP BEST ▲ + CLAIM unul lângă altul (CSS `.afk2`, `ak-*`). Fără poză nouă → ✅✅ **v0.163.0: fundalul #AFK1 al lui Marius în joc** (`assets/ui/afk_bg.webp`, detalii în `PROMPTS_AFK.md`). + **drona în luptă ~15 % mai mică** (`DRONE_FORMS[].s` .563/.586/.606/.616 → .48/.5/.515/.525).

**Lipsesc (cu aspect provizoriu din cod):** monștrii capitolelor 7-8 (acum goblin/orc/boss); Boss Rush în lucru (alt chat).

- 1 dec: **BOSS RUSH – monștrii noi** (Marius: „facem boss rush”) → planul în `PROMPTS_RUSH.md`: 3 boss-i (Molten Titan, Malzarek, Dreadtide) + 3 minioni, rețeta de la cap. 1. ✅ #B1 concept Molten Titan. ✅ #B2 walk. ✅ #B3 attack. ✅ #B4 MAGMA ERUPTION. ⏳ #B5 hit + death trimis.

**Lista veche:** dronă: iconița meniului (vezi `PROMPTS_DRONE.md`), monștrii capitolului 2, iconița aplicației făcută de Marius (acum e provizorie).



**⚠️ 3 chaturi lucrează în paralel (monștri/hărți + pet + dronă):** `git pull` chiar înainte de `tools/build.py`, versiunea = următoarea după cea de pe `main`.

**Regula lui Marius (30 nov):** la sfârșitul fiecărui pas se salvează tot pe GitHub (`NEXT_STEPS.md`, `PROMPTS_HERO.md`, pozele în `art/`), ca un chat nou să știe exact unde am rămas. Un singur prompt odată.

- 2 dec: **verificate animațiile eroului** (Marius: „mai multe cadre, mai smooth”). Idle și run (8 cadre) sunt OK; **atacul de bază are doar 8 cadre cu salturi mari** (sabia sare peste cap, tăietura apare dintr-odată). Plan: atacul în **16 cadre** (2 părți, metoda Torque) → prompturile **#A1** și **#A2** în `PROMPTS_HERO.md` („ATACUL DE BAZĂ ÎN 16 CADRE”), referințele `art/ref/A1_atk_part1_ref.jpg`, `art/ref/A2_atk_part2_ref.jpg`. ⏳ Aștept pozele lui Marius → tăiere cu `tools/cut_free.py` (ca #4, ×1,305) → 2 rânduri noi în `hero_f1.webp` → `atk[0]` 16 cadre, d ≈ .035, hit index 7 → verificare cadru cu cadru pe telefon simulat.
- 2 dec: ✅ #A1 primit și tăiat (`art/hero/f1_atkA1/`). ⏳ #A2 trimis → apoi atacul de 16 cadre în joc (timp pe cadru + hit-stop + knockback mic).
- 2 dec, **v0.167.0: atacul de bază în 16 cadre** (#A1 + #A2) cu timp pe fiecare cadru, hit-stop și knockback lin – verificat pe telefon simulat. ⏳ De întrebat Marius: și alergarea / BERSERK / monștrii în același stil?
- 2 dec, **v0.169.0: skillurile eroului mai line** (DRAGONFIRE WRATH + BERSERK cu timp pe cadru, hit-stop la impact, reparat amestecul de cadre vechi după BERSERK). ⏳ #W1 trimis (legătura 1 a ultimate-ului), apoi #W2 (`art/ref/W2_ult_bridge2_ref.jpg`, cadrele 18→19: din aer → aterizare).
- 2 dec, **v0.172.0: #W1 în ultimate** (dragonul se desface în flăcări → eroul se ghemuiește, 30 cadre). ⏳ #W2 trimis (aterizarea) → `tools/cut_ultbridge.py <planșa> art/hero/f1_ultW2 17 18` + `tools/build_ult_sheet.py` (pune singur W2), apoi `frames`/`rows`/`hit`/`ds` în `HERO_SKINS[0].ult`.
- 2 dec, **v0.173.0: #W2 în ultimate** (aterizarea lină) → DRAGONFIRE WRATH 36 cadre, fără salturi. Skillurile eroului gata (atac 16, BERSERK, ULT). ⏳ De ales cu Marius: atacurile monștrilor / dragonul DRAGON'S INFERNO / alergarea în același stil.
- 2 dec, **v0.175.0: atacurile monștrilor mai line** (telegraf, timp pe cadru, hit-stop la armele grele, squash & stretch, monstrul lovit se apleacă, eroul lovit împins înapoi) – toți monștrii, fără poze noi. ⏳ Opțional: goblinul în 16 cadre cu poze noi.
- 2 dec, **v0.176.0: monștrii mai aproape** (coada strânsă, toată pe ecran) + **DRAGON'S INFERNO** cu inspirare ținută și hit-stop. ⏳ #A3 trimis (Discord: dâra tăieturii arăta ca o împunsătură) → înlocuiește cadrele A1 5-8 + A2 1-4.
- 2 dec, **v0.178.0: #A3 – dâra atacului de bază merge acum de sus în jos** (Discord: arăta ca o împunsătură).

- 2 dec, **v0.186.0: MUSIC scos din PROFILE** (Marius: „apare deja la Settings”) – placa rândului tăiată din poza #PF1 (`pf_bg2.webp`), verificat pe telefon simulat. ⏳ **#ST1 pagina SETTINGS pe poză TRIMIS** (Marius: „trebuie alta, nu din cod”) – `PROMPTS_UI165.md`, apoi #ST2 (întrerupătoare / butoane / slider).
- 2 dec, **v0.188.0: SETTINGS pe poza #ST1** (aceleași setări; DEVELOPER BUTTONS = 5 atingeri pe titlu), verificat pe telefon simulat. ⏳ **#ST2 TRIMIS** (umplutura ON, bila, butonul ales, bara sliderului) – `PROMPTS_UI165.md`.
- 2 dec, **v0.190.0: #ST2 în SETTINGS** (întrerupătoare, butonul ales, slider pe poze) – **SETTINGS GATA**. Verificat pe telefon simulat.

- 2 dec, **v0.191.0: sugestiile de pe Discord (Sisyphus, #suggestions)** – (1) **AFK pe etapa aleasă**: dacă jucătorul ține o etapă cu FARM ↻ (`P_.hold`), recompensele AFK (de la 2 min plecat) se calculează pe ea, nu pe ultima etapă trecută (`afkStage()`). (2) **POWER SAVE automat**: după 3 min fără atingere, ecran negru cu STAGE / TIME / WINS / GOLD / LEVEL; lupta merge la fel de repede (FPS 20 = pasul .05 al buclei), nimic nu se desenează dedesubt, efecte ca LOW, sunetul oprit; o atingere = trezire (atingerea nu apasă nimic dedesubt). Testat pe telefon simulat (lupta avansează în somn, fără erori). ⏳ De discutat: un rând ON/OFF + timp (1/3/5 min) în SETTINGS – cere o poză #ST1 nouă (pagina e pe poză, 7 rânduri pline); ecranul POWER SAVE e din cod (se poate face pe poză mai târziu).

- 2 dec, **v0.192.0: fereastra COMPARE înainte de EQUIP** (Discord, Sisyphus #suggestions: „comparison interface before changing equips”; Marius: „așa frumos cu animație”). În fereastra itemului, EQUIP (item din BAG, slotul are deja ceva) → `openCompare(it)`: pe poza `is_bg2.webp` – itemul NOU (zboară din dreapta, strălucire în culoarea rarității, eticheta NEW) + ECHIPAT ACUM (mic), tabelul eroului NOW › NEW ± (HP, ATK, DEF, CRIT, CRIT DMG, SPEED, iconițele `hs_*`, ▲ verde / ▼ roșu, rândurile intră pe rând), POWER care urcă/coboară animat; EQUIP = inel + flash + ștampila EQUIPPED!, apoi fereastra itemului (echipat). CANCEL / Esc închide. Slot gol → echipează direct. ANIMATIONS OFF / reduced motion = fără animații. CSS `.cmpw`, `.c-*`; JS `statsWith`, `CMP_ROWS`, `openCompare`, `cmpClose`. Verificat pe telefon simulat 360 px. ✅✅ **v0.193.0: COMPARE pe poza #CP1** (`cp_bg.webp` + ștampila `cp_stamp.webp`) – **gata**, verificat pe telefon simulat.

- 2 dec, **v0.194.0: COMPANION GEAR + COMPANION TRIAL + FORGE** (Marius: „iteme pentru dronă și pet din dungeon unde atacă doar ei” + „enhance la echipamente din salvage”; „creezi tot din cod, pozele după”). Totul e din cod, provizoriu – pozele vin după.
  - **COMPANION TRIAL** = al 4-lea tab în DUNGEONS (cele 4 taburi sunt desenate din cod peste cele 3 plăci ale pozei `dg_bg3`, până vine o poză cu 4 plăci; vitrina = `map3.jpg` provizoriu). Atacă DOAR petul și drona (`compMode()`: eroul nu atacă, fără skill / BERSERK / dragon, butonul ULT estompat); monștrii îl lovesc pe erou. 5 valuri, monștri random din capitolele ≤ nivelul ales, ultimul val = boss-ul capitolului (HP ×.34, ATK ×.5, `BAL.cgK`). TRIAL LV. 1…capitolul atins (`P_.cgLv`), 3 intrări / zi. Nivelul mai mare = mai multe drop-uri. Rezultatul pe fereastra dungeon-urilor (XP, GOLD, PET GEAR, DRONE GEAR, ORBS).
  - **COMPANION GEAR** (`P_.cg`, pagina `openCG()` pe fundalul BAG; butonul rotund **GEAR** pe paginile PETS / DRONE și pe tabul COMPANION): Pet = Collar (HP%), Claws (PET DMG), Talisman (DEF%); Dronă = Core (ATK%), Cannon (DRONE DMG), Chip (CRIT DMG). 6 grade (Normal → Ascended), **Lv.1-100 la toate gradele**, statistica principală ×(1+.02×(lv-1)). Iconițele = provizoriu iconițele skillurilor pet/dronă.
    - **Level up** cu COPII (același tip + același grad): fiecare copie +20 niveluri (+ jumătate din nivelul ei).
    - **SINTEZA**: 3 obiecte de același grad, orice tip, la Lv.100, neechipate, neblocate → obiect random (tip random): Normal→Rare 80 %, →Epic 60 %, →Legendary 40 %, →Mythic 25 %, →Ascended 10 %, altfel același grad. **Fără pity** (Marius).
    - **Drop**: cad doar gradele deja obținute (`P_.cg.top`; la început doar Normal); un grad nou din sinteză începe să cadă și el, mai rar (greutăți 100/30/10/3/1), până la Mythic. Ascended doar din sinteză.
    - **SOUL ORBS** (cu grade, aceeași regulă de drop): sub-stats ATK% / HP% / DEF% / CRIT / CRIT DMG / PET DMG / DRONE DMG / SPEED, locașuri după grad 1,1,2,2,3,4; la sinteză / hrănire se întorc în sac.
    - **BOND** (fără animații): Collar+Core → HP%, Claws+Cannon → ATK%, Talisman+Chip → CRIT, după gradul mai mic din pereche (filtrul BOND).
    - **LOCK**, **AUTO MERGE** (doar Normal + Rare: hrănește copiile, apoi sintetizează), **RATES %**, ▲ = mai bun decât ce e echipat, slot gol = se echipează singur.
    - Statisticile intră în erou prin `cgAdd()` în `heroStats` (ATK/HP/DEF %, CRIT, CRIT DMG, SPEED); PET DMG / DRONE DMG în `hitEnemy`.
  - **FORGE pe slot** (eroul): nivelul stă pe SLOT (`P_.sf`), rămâne când schimbi itemul, +3 % statistica principală și +1,5 % cele bonus pe nivel, la toate raritățile. Cost: gold (după nivelul eroului) + **Forge Dust** (`P_.fd`) din **SALVAGE OLD** (fost SELL OLD; dă gold + Forge Dust, și când BAG e plin). Max = 10 × capitolul atins (max 100). Panoul FORGE e sub fereastra itemului echipat; `+N` pe iconița itemului echipat.
  - ⏳ **Urmează (ales de Marius)**: (1) **pet de suport** care atacă de la distanță (al 2-lea pet, în spate) – trebuie poze noi; (2) **o dronă care atacă de aproape** – poze noi; (3) **dragonul crește**: deocamdată doar culoarea dragonului / flăcărilor pe niveluri (de stabilit cu ce se hrănește); (4) tichetele: pentru un sistem de mai târziu (rune / artefacte, nume propriu); Ascent Tower = nu acum.
  - 🖼 **Poze lipsă** (după cod, Marius): iconițele celor 6 sloturi (Collar, Claws, Talisman, Core, Cannon, Chip), iconițele orb-urilor (8 tipuri), fundalul paginii COMPANION GEAR, poza DUNGEONS cu 4 plăci de tab, vitrina COMPANION TRIAL, iconița GEAR, iconița Forge Dust, panoul FORGE.

- 2 dec, **v0.195.0: pozele Companion Gear în joc** (Marius: „deschide mai multe taburi în ChatGPT, trimite referințele și dă-i să facă ce ai nevoie”). Prompturile #CG1-#CG3 în `PROMPTS_COMPANION.md`, trimise de Claude direct în ChatGPT, pozele urcate pe GitHub prin Upload files și tăiate cu `tools/cut_companion.py` → `assets/ui/cg/`. În joc: iconițele celor 6 sloturi, cele 8 Soul Orbs (sac, locașuri, rezultatul dungeon-ului), butoanele GEAR (Pets / Drone / Dungeons), filtrele ORBS și BOND, SYNTHESIS, AUTO MERGE, FORGE + Forge Dust.
  - 🖼 **Mai lipsesc**: fundalul paginii COMPANION GEAR (acum fundalul BAG), poza DUNGEONS cu 4 plăci de tab (acum taburi din cod), vitrina COMPANION TRIAL (acum `map3.jpg`), panoul FORGE și ferestrele (item / sinteză) încă din cod.
  - ⏳ Urmează ce a ales Marius: pet de suport (atacă de la distanță), dronă care atacă de aproape, culoarea dragonului pe niveluri.

- 2 dec, **v0.196.0: pozele #CG4-#CG6 în joc + eroul ascuns în COMPANION TRIAL**. Fundalul nou al paginii COMPANION GEAR (`cg_bg.webp`, lista sub linia aurie), DUNGEONS cu 4 plăci de tab pe poză (`dg_bg4.webp`, gata taburile din cod), vitrina COMPANION TRIAL (`map_comp.jpg`). Marius: „eroul nu trebuie să apară în bătălie” → în `.incomp` eroul e invizibil (doar bara de HP = viața echipei, mutată deasupra petului), fără butonul ULT; se bat doar petul și drona.
  - 🖼 Mai sunt din cod: fereastra unui obiect Companion, fereastra SINTEZEI, panoul FORGE.
  - ⏳ Urmează: pet de suport (atacă de la distanță), dronă care atacă de aproape, culoarea dragonului pe niveluri.

- 2 dec, **v0.197.0: LUMI (pet de suport), BLADE DASH (drona de aproape), DRAGONUL CREȘTE** – făcute pe ramura `preview-companions`, arătate lui Marius (filmuleț + poze), el: „totul îmi place … bagă pe live”. Prompturile #SP1-#SP5 și #DM1 în `PROMPTS_SUPPORT.md` (trimise de Claude în ChatGPT, pozele urcate prin GitHub Upload files).
  - **Lumi, the Star Owl**: deblocat la Pet Lv.50, plutește în spatele eroului, la 2,6 s aruncă STAR ORB (55 % din damage-ul petului, sursa 'pet'). Butonul rotund **LUMI** pe pagina PETS (stânga sus) → fereastra lui Lumi.
  - **BLADE DASH**: la 7 s drona zboară la primul monstru, taie (2,2× damage-ul dronei), se întoarce. Butonul **BLADE** pe pagina DRONE.
  - **Dragonul**: Dragon Lv.1-60 (`P_.drg`), Dragon Embers (`P_.dem`) din boși, +3 % foc pe nivel, 7 culori (Crimson, Azure, Amethyst, Emerald, Golden, Abyssal, Celestial) la Lv.1/10/…/60 – filtru CSS pe dragon, jet, flăcări, burn. Pagina THE DRAGON = cercul DRAGON'S INFERNO de pe pagina eroului.
  - Iconițe #SP5 → `assets/ui/sp/` (ember, blade, star, lumi, emblema dragonului, insigna SUPPORT).
  - ⏳ Idei pentru mai târziu: tichetele pentru rune / artefacte (nume propriu), Ascent Tower, fereastra obiectului Companion / Sinteza / Forge pe poze.
- 2 dec, **v0.198.0: ultimele ferestre din cod pe poze** (Marius: „fă toate pozele ce ai nevoie”) – #UI1 ramă 9-slice, #UI2 butoane (auriu / închis / roșu), #UI3 bârlogul dragonului, #UI4 cerul lui Lumi (`PROMPTS_UI198.md`). Folosite la: fereastra obiectului Companion, SINTEZA, FORGE, THE DRAGON, LUMI, BLADE DASH.

- 2 dec, **v0.200.0: + de FORGE vizibil, ca în Torque Empire, cu BONUS** (Marius: „am dat enhance și nu apare … mică animație de culori pentru + … cu tot cu bonus”). Badge-ul vechi `.s3enh` citea `slotE()` (Enhance scos) → acum `forgeBadge()` cu `slotF()`:
  - Pe pagina eroului (`.s3fg` în colțul sloturilor), pe iconițele din sac / fereastra itemului (`.fgB.sm`) și în panoul FORGE (`.fgB.big`).
  - Culoare nouă la fiecare **+10** (`FORGE_COL`, gri → verde → albastru → mov → roz → portocaliu → roșu), strălucire care pulsează + o lumină care trece peste; la **+100** auriu care curge (ca `slvB` din Torque Empire). La FORGE: badge-ul sare, scântei în culoarea treptei, vibrație (`forgeFx`, `_fgPop`).
  - **BONUS la fiecare +5** (`forgeMs`, `forgeMain`, `forgeSub`): +5/+15/+25… = Bonus stats +4 %, +10/+20/+30… = Main stat +5 % (20 bonusuri până la +100). Panoul FORGE arată câte bonusuri ai și următorul; toast „★ BONUS UNLOCKED!”.

- 2 dec, **v0.201.0: eroul PUS ÎNAPOI în COMPANION TRIAL** (Marius, captură: „petul îmi dă scut dar eu nu sunt acolo… mai bine punem caracterul înapoi”). Scos CSS-ul din v0.196 care îl ascundea: eroul stă în arenă, primește loviturile (viața lui = viața echipei), scutul/vindecarea petului cad pe el; tot NU atacă și nu are ULT (se bat doar petul și drona). Bug-uri vizuale reparate în toate dungeon-urile: (1) titlul „Trial Lv.X · Wave Y/5” stătea sus pe placă, cu o casetă goală dedesubt → acum în mijlocul plăcii (`.stagebar.dgmode .st-title` top 50 %); (2) cercul gol din stânga jos era încărcarea GUARDIANS (sistem scos) → `.guchg` ascuns peste tot. Testat pe telefon simulat.

## 4 dec 2026 – Awakening (branch preview-awakening, NU e pe live)
- ★2 (s2), ★3 (v2), ★4 (s4), ★5 (v3): animațiile făcute de Marius în ChatGPT (#AW35–#AW73), aliniate cu tools/aw_build_form.py; aripi (mică/foc/aur) rămân și la skilluri (Marius).
- ★5 skill nou PHOENIX JUDGEMENT (#AW74–#AW76, tools/aw_phoenix.py → assets/hero_v3_phx.webp): 300% ATK la toți, +10% HP, la 25 s (cifre aprobate).
- Urmează: pozele de pe pagina Awakening (ui/awn/hero_s2..s5) din formele noi + aripi; teste complete (adv save, perf_phone, flash_test); demo; live doar la „bagă pe live” (+ fișa Ember).

## v0.269.0 (4 dec 2026) – LIVE pe `main` (Marius, 18:34: „Go live cu Awakening”): HERO AWAKENING
- Pozele de pe pagina AWAKENING (`assets/ui/awn/hero_s1..s5.webp`) refăcute din formele reale (f1, s2, v2, s4, v3) + aripile puse exact ca în joc: `python3 tools/aw_portraits.py`.
- ★5 scrie acum și skillul nou PHOENIX JUDGEMENT (la 25 s: 300 % ATK la toți, +10 % HP).
- Am adus `main` (v0.268: Battle Tank / OUTPOST, eroul „fluid” cu `fxB`) în ramura preview; conflictele rezolvate (setFrame cu Phoenix + amestec, awnProc/awnWrath + `ovc`, hurtHero cu scutul ★4 + `opSh`). `fxB` nu mai atinge eroul cât ține Phoenix.
- Teste: salvare avansată ★5 în timp real – 3 Phoenix la rând, eroul vizibil 100 % (0/767 verificări), 0 erori; cont nou OK; perf story ★5 37.7 fps js 7.4 ms Layout .87 (★0: 40.6 / 6.2 / .47); rush ★5 js 10.9 (★0 10.1 – rush e deja peste 8 pe `main`); flash_test 0 căderi. `tools/perf_phone.py` are acum `AWN=5`.
- Demo: `trimis/AW_demo_final_v0.269.mp4`.
- ✅ Urcat pe `main` (fast-forward din `preview-awakening`); fișa Ember actualizată (secțiunea Hero Awakening, scos din „Removed”).
- ⏭ Discord (Sisyphus, 4 dec): rata Transcendent la Guardian 0,5 % / 1 % Gauntlet – propunere PITY Transcendent la 100 de bossi; tabel ÎNAINTE / DUPĂ de arătat lui Marius înainte.
- 🖼 Lipsesc: nimic obligatoriu. Opțional #AW79 (zbor cu picioarele în mișcare), iconița Soul Trial.

## v0.272.0 (5 dec 2026) – FIX URGENT: jocul rămânea la 0% (Sisyphus, Discord)
- Cauza: v0.269 – `const AWN` (Hero Awakening) era definit DUPĂ prima calculare de statistici la pornire (`renderTop` → `heroStats` → `awnMul`). Orice jucător cu Awakening ★1+ primea `Cannot access 'AWN' before initialization` → ecranul de încărcare blocat la 0%. Conturile fără Awakening mergeau (de aceea nu s-a văzut la teste).
- Fix: `AWN` + `AWN_TRIAL` mutate înainte de `heroStats`. Testat cu reîncărcare reală: ★0/★1/★3/★4/★5 → 100 %, 0 erori.
- REGULĂ nouă la teste: după orice sistem nou care intră în statistici, testează și o **reîncărcare a paginii cu salvarea care îl folosește** (nu doar setarea în pagină).
- Bulina roșie pe butonul CHARACTER (Sisyphus): apare acum și când AWAKENING e gata (toate quests făcute) – `drgDots()` combină dragon + awakening + achievements, se actualizează la 4 s.

## 5 dec 2026 – Plan economie (Marius: „Îmi place tot”), în așteptare
- Pași: (1) diamante – surse gratis + Fast AFK + încercări în plus (cifrele propuse: capitol nou 30+5×cap, Soul Trial 100-300, Spire la 10 etaje 40, achievement ★3/★5 30/80, prima rundă Rune Forge / Egg 10; Fast AFK 2 h prima gratis apoi 50/100/200, max 4/zi; încercare în plus 30, max 2/zi) – așteaptă ok-ul lui Marius pe cifre; (2) intrări / Sweep dungeons + Transcendent Vault; (3) VIP; (4) Shop cu bani reali (la Google Play).
- ❌ Marius (5 dec): NU scădem AFK-ul (rămâne ×4, 6 kill-uri/min). VIP dă doar în plus (ore de AFK, Fast AFK mai des), nu „înapoi”.
- ×2 viteză rămâne gratis pentru toți cât testăm (Marius, 5 dec).

## v0.275.0 (5 dec 2026) – LIVE: drop-uri de echipament mai mici (Marius: „Ok”)
- Monștri: item 10 % → 5 %, Mythic .4→.2, Ascended .08→.04, Transcendent .02→.01. Guardian: Mythic 3,5→2, Ascended 1→.6, Transcendent .5→.4. Boss: Mythic 9→7, Ascended 3→2, Transcendent 1 (la fel). Gauntlet în `DROP_MIX`.
- Pe oră (cap. 8, 20 kill/min): Mythic 1,8 → 1,05, Ascended .52 → .29, Transcendent .19 → .16, iteme total 144 → 84. Forge Dust la salvage ×1,25.
- DROP RATES arată acum și 0,04 % / 0,01 % (nu „0 %”).
- ⏭ Diamante (pasul 1 din planul de economie) – aștept ok pe cifre.

## v0.276.0 (5 dec 2026) – LIVE: DIAMANTE (pasul 1 din planul de economie, Marius: „Ok”)
- Contor 💎 în bara de sus (rândul 2, lângă putere; apăsat → FAST AFK). Iconița `assets/ui/ic_gem.webp` = poza lui Marius #G1 (v0.277, original în `art/ui/G1_diamond.png`).
- Surse (`GEM_BAL`, lângă `DROP`): capitol trecut prima dată 30+5×cap · Soul Trial 100/150/200/250/300 · Spire la 10 etaje 40 · achievement ★3 30 / ★5 80 · prima rundă din zi la Rune Forge și Egg Merge 10. Retroactiv o dată (`P_.gemV`): Soul Trial + achievements.
- FAST AFK înapoi (butonul rotund din stânga): 2 h de AFK, prima pe zi gratis, apoi 50 / 100 / 200 💎 (max 4).
- Rune Forge / Egg Merge: +1 încercare 30 💎, max 2 pe zi la fiecare (butonul apare când n-ai încercări).
- Teste: salvare avansată (Fast AFK, +1 try, capitol, Soul Trial, achievement), migrare (690 = 100 + 450 + 140), cont nou 4 min accelerat (cap. 1 → 35 💎), flash_test 0 căderi, perf story 38 fps js 5.9 Layout .43, 0 erori.
- ⏭ Pasul 2: intrări pe zi + Sweep la dungeons + Transcendent Vault (tabel întâi). 🖼 #G2 butonul FAST AFK = poza lui Marius (v0.278, `assets/ui/btn_fastafk.webp`, original `art/ui/G2_fastafk.png`). Nu mai lipsește nimic pentru pasul 1.

## v0.279.0 (5 dec 2026) – LIVE: DUNGEONS pasul 2 (Marius: „Ok fără tabel”) + LEAVE (Discord)
- Intrări în plus la Boss Rush / Resource / Companion: 50 apoi 100 💎 (max 2 pe zi, `GEM_BAL.dgx`, `dgLeft`) – butonul ENTER arată „ENTER · 50 💎” când n-ai intrări.
- SWEEP (cercul din dreapta jos, doar Resource): aceeași pradă ca ultima ta rundă terminată (`P_.dgLast.res`), folosește o intrare.
- LEAVE fără nimic câștigat (nicio pradă / niciun nivel) → intrarea NU se consumă (cerut pe Discord). Dacă ai câștigat ceva, intrarea rămâne folosită (altfel s-ar putea farma la infinit).
- TRANSCENDENT VAULT (cercul din stânga jos, după capitolul 1): 1 intrare / zi (+1 cu 100 💎), bossul ultimului capitol trecut ×1,5 HP, item sigur (Transcendent 3 %), +1 Vault Shard; 30 shard-uri = piesă Transcendent la alegere (slot). `vaultStart` / `vaultEnd`, `P_.vt`.
- REPARAT: în v0.276 un comentariu `//` tăia restul liniei la Soul Trial (awnApply / saveP nu rulau după câștig) – acum `/* */`.
- Teste: intrare cumpărată, LEAVE (gratis fără câștig / folosită cu câștig), Sweep, Vault câștigat (Ch.7 boss, Epic + shard), craft (Transcendent ch.7 echipat), flash_test 0 căderi, 0 erori.
- 🖼 #G3 VAULT = poza lui Marius (v0.280, `assets/ui/btn_vault.webp`). Lipsește: #G4 SWEEP (acum gold vechi în cerc).

## Rig erou (5 dec seara)
- Pagina de test `rig/stage.html` (bucățile RIG1) – îmbunătățită: mișcare secundară, respirație, picioare mai calme la atac.
- Planul pe straturi (B1/B2/A1…) OPRIT: bucățile cerute separat ies cu unghiuri/mărimi diferite. B1 păstrat ca arhivă.
- **R1 HERO RIG POSE ✅** → `rig/hero2/` (o singură poză, bucățile tăiate de Claude, plasă moale pe oase, WebGL): IDLE, MERS, ATAC verificate cadru cu cadru. `src.html` + `build.py` (pune pozele în `index.html`). Urmează: păreri Marius, apoi SKILL / ULTIMATE pe noul erou.
- **Decizia lui Marius (5 dec, 20:37): animațiile le face EL în Rive** (nu Claude). Claude a tăiat eroul R1 în bucăți pentru Rive: `art/rig/rive_parts/` (18 PNG + `_positions.json` = unde stă fiecare bucată în poza de 506×888). Urmează: Marius animă în Rive → trimite `.riv` → Claude îl pune în joc (runtime web Rive), cu fallback la animațiile actuale. Atenție: pe planul Rive gratuit exportul pornește cu ecranul Rive (Cadet 9 $/lună îl scoate).
