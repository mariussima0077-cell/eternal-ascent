# Eternal Ascent – stare și pași următori

RPG fantasy dark (un erou, valuri de monștri, pets, drone, guardians, dungeons, events, VIP, shop). Regulile de lucru: `CLAUDE.md`.
- Joc live: https://mariussima0077-cell.github.io/eternal-ascent/ (GitHub Pages, ramura `main`)
- Artefactul original (v61): https://claude.ai/artifact/AzqSZHpNL8XtfEGWZ6gNFy + testul de animații https://claude.ai/artifact/44qVa7BKhJmRN3KzPo7Rz3
- Aplicația Android: `android-app/` → pagina **Releases** (`EternalAscent-test-N.apk`).
- Construire: `python3 tools/build.py X.Y.Z` → bannerul UPDATE + `version.json`.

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
4. ⏳ MONȘTRII refăcuți (Marius: „nu au legătură” cu eroul): ✅ #12 GOBLIN concept. ✅ #13 GOBLIN WALK. ✅ #14 GOBLIN ATTACK. ✅ v0.72.0: goblinul nou în joc. ✅ #15 hit/death → ✅ v0.75.0 GOBLINUL GATA (lovit + moarte). ✅ #16 ORC concept. ✅ #17 ORC WALK. ✅ #18 ORC ATTACK. ✅ #19 RAGE. ✅ v0.83.0 orcul nou în joc. ✅ #20 hit/death → ✅ v0.84.0 ORCUL GATA. ✅ #21 BOSS concept (Warchief Grak). ✅ #22 BOSS WALK. ✅ #23 ATTACK. ✅ #24 EARTHSPLITTER. ✅ v0.91.0 boss-ul nou în joc. ✅ #25 → ✅ v0.94.0 **CAPITOLUL 1 COMPLET** (goblin, orc, boss noi). ⏳ URMEAZĂ: monștrii capitolului 2 (rețeta în `PROMPTS_HERO.md`, „Cum continuăm cu monștrii”); #24 smash, #25 hit/death; #19 rage, #20 hit/death; apoi orc, boss, ceilalți. #11 lovit/KO erou mai târziu. Celelalte hărți pe rând (fiecare capitol: `NEW_MAPS[id]`). Apoi formele 2-4 (`HERO_SKINS[1..3]`, `FORM_SKIN`), drone.
5. ⏳ **PETUL refăcut de la zero** (1 dec, Marius: „ca la Torque: pagină, animații, atac, tot”, în paralel cu monștrii – alt chat) → planul și prompturile în `PROMPTS_PET.md`. ✅ #P1 concept (`art/pet/P1_pet_concept.png`). ✅ #P2 idle (`art/pet/f1_idle/`). ✅ #P3 run (`art/pet/f1_run/`). ✅ #P4 atac (`art/pet/f1_atk/`). ✅ #P5 skill. ✅✅ **v0.77.0: Moonlight Pup nou în joc** (idle, run, atac, urlet). ✅✅ **v0.80.0: efectul MOON CLAW pe monștri.** ✅✅ **v0.81.0: domul LUNAR BARRIER pe erou.** ✅ #P8 iconițele (`assets/ui/pet/psk_*.webp`). ✅✅ **v0.87.0: pagina PET SKILLS nouă + textul corect (Lv.50/100/150) pe pagina PETS.** ✅ #P10 concept formele 2-4 (`art/pet/P10_pet_forms_concept.png`). ✅ #P11 idle Lunar Wolf (`art/pet/f2_idle/`). ✅ #P12 run (`art/pet/f2_run/`). ✅ #P13 atac (`art/pet/f2_atk/`). ✅ #P14 urlet. ✅✅ **v0.95.0: LUNAR WOLF nou în joc (forma 2).** ✅ #P15 idle Moon Guardian (`art/pet/f3_idle/`). ✅ #P15 idle + #P16 run Moon Guardian (`art/pet/f3_idle/`, `f3_run/`). ✅ #P17 atac (`art/pet/f3_atk/`). ✅ #P17 atac + #P18 urlet. ✅✅ **v0.103.0: MOON GUARDIAN nou în joc (forma 3).** ✅ #P19 idle Celestial (`art/pet/f4_idle/`). ✅ #P20 run (`art/pet/f4_run/`). ⏳ #P21 atac Celestial Moon Wolf.
6. ⏳ **DRONA refăcută de la zero** (1 dec, Marius: „remake la dronă”, al 3-lea chat în paralel) → planul și prompturile în `PROMPTS_DRONE.md`. Ordinea (Marius): întâi cele 4 FORME + PAGINA DRONES nouă (remake total), apoi animațiile. ✅ #D1 cele 4 forme (`art/drone/form1..4.png`). ✅✅ **v0.86.0: cele 4 forme noi + pagina DRONES nouă în joc.** ✅✅ v0.90.0: posterul NEW DRONE nou. ✅✅ v0.92.0: iconițele skillurilor (#D4). ✅✅ v0.93.0: plutirea (#D5). ✅✅ v0.96.0: atacul (#D6). ✅✅ v0.97.0: proiectilul (#D7). ✅✅ v0.98.0: impactul (#D8). ✅✅ v0.99.0: CHAIN SPARK (#D9) – forma 1 gata. ⏳ Formele 2-4 animate: ✅✅ v0.105.0 forma 2 plutește (#D10) → ✅✅ v0.104.0 forma 2 atac (#D11) – forma 2 gata → ✅✅ v0.106.0 forma 3 plutește (#D12) → ⏳ #D13 forma 3 atac trimis (`art/ref/D13_drone_ref.jpg`) → forma 4 (+ raza OVERDRIVE).

- 1 dec, v0.72.0: **hărțile vechi scoase** (22 de poze ale capitolelor, nu aveau legătură cu eroul nou) – toate capitolele pe harta 1 până vin cele noi. Plan: o hartă nouă pe capitol, #M2 MAP 2 Cursed Swamp ✅ (v0.73.0, capitolul 2) → #M3 Crystal Depths ✅ (v0.74.0, cap. 3), #M4 Burning Wastes ✅ (v0.76.0, cap. 4), #M5 Frozen Throne ✅ (v0.78.0, cap. 6), #M6 Crystal Mines ✅ (v0.79.0, cap. 7), #M7 Sunken Ruins ✅ (v0.80.0, cap. 8) – toate capitolele au hărți noi, apoi dungeon-urile: #M8 Eternal Spire ✅ (v0.82.0), #M9 Boss Rush ✅ (v0.83.0), #M10 Resource ✅ (v0.84.0) – **toate hărțile sunt noi**, vechile `f_*.jpg` șterse (rămâne doar `f_spire.jpg` în panoul Spire) – detalii și prompturi în `PROMPTS_MAPS.md`.

- ⚠ 1 dec: v0.76.0 avea un conflict git rămas în `index.html` → jocul nu pornea; reparat în v0.77.0. **Verificați înainte de fiecare push:** `grep -n "^<<<<<<<" index.html` = nimic.

- 1 dec, v0.80.0: scoasă bara de ultimate cu pătrățele de sub erou (`ultMini`, Marius: „avem 2 bare de ultimate”) – rămâne bara subțire `ultBar` + pietrele de lângă butonul ULT.

- 1 dec, v0.85.0: **VIP, PASS, ARENA, GUILD scoase din joc** (Marius: „șterge din joc”). Butoanele ascunse (CSS `#sdPass,#sdVip,#tabArena,#tabGuild,#shVip,#evPs`), `arOn()`/`gdOn()` = false (questurile de arena/guild nu mai apar), evenimentul „Arena Frenzy” și pachetul „Premium Season Pass” scoase, recompensele nu mai dau VIP XP / Pass XP / Arena Coins / Guild Coins. Codul lor a rămas (oprit) ca salvările să nu se strice. ⏳ De decis cu Marius: bonusurile VIP care încă merg în fundal (viteza ×2/×3 de la VIP 4, ore AFK în plus, Fast AFK în plus, auto-salvage Legendary de la VIP 4).

- 1 dec, v0.88.0: **LOGIN, QUESTS, SHOP, FAST AFK, GUARDIANS scoase din joc** (Marius: „și sistemele lor”). Butoanele ascunse (CSS `#sdLogin,#sdQuest,#sdShop,#sdFast,#sdGuard,#tbPlusGems,#tbPlusGold,#evLg`); `lgCan()`/`qAlert()`/`fsAlert()` = false, `faMax()` = 0, `guOn()` = false (guardianul nu mai coboară în luptă), `guBonus()` = {} (fără ATK/HP% de la guardians); evenimentul „Summon Festival” scos (rămân Double Drop, Boss Hunt, Spire Rush); recompensele nu mai dau Summon Scrolls / Guardian Essence. Codul vechi rămâne oprit (`*_old`), salvările nu se strică.
  Rămase în stânga: NEWS, EVENTS, MAIL. Jos: CHARACTER, DUNGEONS.

- 1 dec, v0.89.0: **EVENTS, NEWS, MAIL scoase din joc**. Butoanele ascunse (CSS `#sideAnn,#sideEvent,#sideMail,#btnAnn,#ldAnn`); `evIs()` = false (fără bonusuri de eveniment), `evAdd()` / `mailAdd()` nu mai fac nimic, `evAlert()` = false. Codul vechi oprit (`*_old`). Pe ecran au rămas doar: bara de sus, lupta, butonul ULT, CHARACTER și DUNGEONS jos.

7. ⏳ **EROUL: bara de ultimate nouă + pasivele** (1 dec, Marius) → planul în `PROMPTS_HERO.md` („BARA DE ULTIMATE NOUĂ + PASIVELE”, prompturi `#U…`). ✅✅ **v0.101.0: bara ULT nouă în joc** (#U1, `assets/ui/hb_ult_frame.webp` + `hb_ult_fill.webp`, sub HP/SHD, barele urcate puțin) → ✅✅ v0.105.0: iconița BERSERK nouă (#U2) → ⏳ #U3 activare trimis (`art/ref/U3_berserk_activation_ref.jpg`) → #U4 aura → #U5 iconița SHIELD → #U6 scutul pe erou → iconița ULT nouă.

- 1 dec, v0.100.0: **DIVINE, RELICS, ARTEFACTS, ENHANCE, AWAKENING scoase** (Marius: „păstrăm doar Bag, Pets și Drones”). `arBonus()`/`compBonus()`/`dwBonus()` = fără bonus, `arGain()` = nu mai cad artefacte/relicve, `dwOn()` = false, `slotE()` = 0 (fără +Enhance pe sloturi, fără butonul ENHANCE în fereastra itemului), `canAwaken()` = false și eroul folosește `AWK[0]`. Bara eroului: Pets, Drones, Bag. Cutia „Enhance” scoasă de pe pagină. Codul vechi oprit (`*_old`). ⏳ De decis: Enhance Stones ✦ încă vin din salvage (nu mai folosesc la nimic) și cristalele de Awakening din dungeon.
- ⏳ **PAGINA EROULUI – remake total** (1 dec): planul și promptul #H1 în `PROMPTS_HERO.md` („PAGINA EROULUI”), referința `art/ref/H1_hero_page_ref.jpg`. Aștept poza #H1 de la Marius.

**Lipsesc:** poza #H1 pagina eroului, poza #U3 activare BERSERK, iconițele + efectele pasivelor (Bloodfire Berserk, Indomitable Shield – acum vechi / CSS), poza #D13 atac forma 3 dronă, poza #P21 atac Celestial Moon Wolf, monștrii capitolului 2, #11 KO erou, iconița aplicației făcută de Marius (acum e provizorie).

**⚠️ 3 chaturi lucrează în paralel (monștri/hărți + pet + dronă):** `git pull` chiar înainte de `tools/build.py`, versiunea = următoarea după cea de pe `main`.

**Regula lui Marius (30 nov):** la sfârșitul fiecărui pas se salvează tot pe GitHub (`NEXT_STEPS.md`, `PROMPTS_HERO.md`, pozele în `art/`), ca un chat nou să știe exact unde am rămas. Un singur prompt odată.
