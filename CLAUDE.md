# Eternal Ascent – instrucțiuni pentru Claude

Al treilea joc al lui Marius (RPG fantasy dark, un erou, monștri pe valuri, pets, drone, guardians, dungeons, events). Pornit ca artefact Claude (v61, nov 2026), mutat aici pe 30 nov 2026. Aceeași strategie de lucru ca la Torque Empire și Nova Loot.

- Starea și pașii următori: `NEXT_STEPS.md` (ține-l la zi la fiecare update).
- **Salvează pe GitHub la sfârșitul FIECĂRUI pas** (regula lui Marius, 30 nov): `NEXT_STEPS.md` + prompturile + pozele, ca un chat nou să știe unde am rămas. Un singur prompt odată, pe rând.
- **Notiță la sfârșitul FIECĂRUI răspuns**: ce am făcut acum, ce urmează, ce poze / iconițe / pagini lipsesc. Aceeași listă și în `NEXT_STEPS.md`.
- Marius vorbește română și lucrează de pe telefon. Jocul e în engleză.
- Jocul: `index.html` (cod) + `assets/` (pozele). **La fiecare update**: schimbă codul / pozele, rulează `python3 tools/build.py X.Y.Z` (versiune mai mare – pune bannerul UPDATE și scrie `version.json` cu hash-ul fiecărui fișier), testează pe telefon simulat (360 px lățime), urcă pe `main`. Jucătorii primesc update-ul la pornire: bannerul UPDATE descarcă doar fișierele schimbate (cache `ea`, `sw.js`) și repornește.
- Nu edita blocul `<!-- EA-UPDATER -->` din `index.html` de mână: se schimbă în `src/updater.html`.
- Nu reseta salvarea (`localStorage`, cheile `ea_*`; `eaup_*` sunt ale updater-ului).
- **Pozele noi sunt ale lui Marius (ChatGPT)**. Ce e desenat din cod trebuie înlocuit treptat cu pozele lui.
- **Prompturi ChatGPT**: bloc separat de copiat, stilul inclus în FIECARE prompt, numele elementului și numărul promptului în prompt și pe poza de referință, mărimea verificată întâi și scrisă lângă prompt. Personaje/iconițe pe verde #00FF00, efecte de lumină pe negru #000000. Poza de referință se trimite direct în chat (nu linkuri).
- Aplicația Android: `android-app/` (Capacitor 8, `com.eternalascent.game`, pe tot ecranul, deschide https://mariussima0077-cell.github.io/eternal-ascent/). Se construiește singură cu `.github/workflows/android.yml` → pagina **Releases** (`EternalAscent-test-N.apk`). Iconița / splash: `tools/android_icons.py`.
- Secretele (chei de semnare, parole) stau doar în Google Drive, niciodată aici (repository public).
- **Regulile luptei clare** (Marius, 1 dec: „ține minte pe viitor”) – pentru ORICE skill / efect / monstru nou: (1) eroul trebuie să se vadă mereu – raza dronei, proiectilele stau **în spatele** eroului (z-index sub `.knight` 62); **excepție petul** (v0.151, Marius): stă jos ÎN FAȚA eroului (`.petw` z 64, `PET_DX` .26), eroul e puțin mai sus (`.arena .knight` bottom +13 % cellh) ca să se vadă amândoi, scuturile/aurele peste erou sunt transparente (≤ .6); (2) monstrul lovit își păstrează culorile (fără brightness mare / desaturare – devenea „schelet alb”); (3) eroul și monstrul nu stau lipiți (distanța din `slotX`), sabia și efectele nu trec prin monstru; (4) loviturile nu prea rapide (cadrele eroului ≈ .055 s); (5) **verifică pe telefon simulat cadru cu cadru** (Playwright, poze la ~60 ms) înainte de push, nu doar codul.
- **Ember (botul Discord, 2 dec 2026)** știe jocul din fișa `discord/kb/eternal-ascent.md` din repo-ul Torque Empire (`mariussima0077-cell.github.io`). La orice update pe care îl văd jucătorii, actualizează și fișa (și scoate ce s-a scos din joc).
