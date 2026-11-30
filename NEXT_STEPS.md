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

**Urmează:**
1. ✅ #2 IDLE primit și tăiat (`art/hero/f1_idle/`). ✅ #4 ATTACK 1 primit și tăiat (`art/hero/f1_atk1/`, `tools/cut_free.py`). ⏳ Aștept pozele #3 HERO RUN, #5 DOUBLE ATTACK și #6 TRIPLE ATTACK (prompturile trimise). Eroul nou intră în joc când avem idle + run + atac 1 + atac 2 (ca să nu amestecăm stilurile).
2. Mecanica DOUBLE/TRIPLE attack nu există încă în joc – de propus lui Marius. Apoi, pe rând (câte un prompt): #7 ultimate (eroul), #8 efectul ultimate, #9 lovit/KO. După forma 1 → formele 2-4 (`HERO_SKINS`), monștrii, pets, drone.

**Lipsesc:** pozele #3, #5 și #6, iconița aplicației făcută de Marius (acum e provizorie).

**Regula lui Marius (30 nov):** la sfârșitul fiecărui pas se salvează tot pe GitHub (`NEXT_STEPS.md`, `PROMPTS_HERO.md`, pozele în `art/`), ca un chat nou să știe exact unde am rămas. Un singur prompt odată.
