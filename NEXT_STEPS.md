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

**Urmează:**
1. Marius pornește GitHub Pages (Settings → Pages → Branch `main` / root) și instalează APK-ul din Releases.
2. Refacerea animațiilor (erou, monștri, pets, drone) cu pozele lui Marius din ChatGPT – pe rând, cu prompturi numerotate.

**Lipsesc:** iconița aplicației făcută de Marius (acum e provizorie), planșele noi de animații.
