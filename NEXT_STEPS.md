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
4. ⏳ MONȘTRII refăcuți (Marius: „nu au legătură” cu eroul): #12 GOBLIN concept trimis → walk, attack, hit/death; apoi orc, boss, ceilalți. #11 lovit/KO erou mai târziu. Apoi #10 BURN (efect + iconiță status, ca la Torque), #11 lovit/KO. Celelalte hărți pe rând (fiecare capitol: `NEW_MAPS[id]`). Apoi formele 2-4 (`HERO_SKINS[1..3]`, `FORM_SKIN`), monștrii, pets, drone.
5. ⏳ **PETUL refăcut de la zero** (1 dec, Marius: „ca la Torque: pagină, animații, atac, tot”, în paralel cu monștrii – alt chat) → planul și prompturile în `PROMPTS_PET.md`. #P1 concept Moonlight Pup trimis.

**Lipsesc:** poza #P1 concept pet, poza #12 goblin concept, #11 KO erou, #10 burn, #11 KO, hărțile capitolelor 2+, iconița aplicației făcută de Marius (acum e provizorie).

**Regula lui Marius (30 nov):** la sfârșitul fiecărui pas se salvează tot pe GitHub (`NEXT_STEPS.md`, `PROMPTS_HERO.md`, pozele în `art/`), ca un chat nou să știe exact unde am rămas. Un singur prompt odată.
