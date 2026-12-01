# ETERNAL SPIRE (și Boss Rush) – refacere (1 dec 2026)

Marius (1 dec): „treci la spire”. Pagina DUNGEONS e gata (v0.133.0, #R6). Pagina veche a Spire-ului (`openSpire`, `spire_bg`) nu mai e folosită: ENTER de pe DUNGEONS pornește direct lupta.
Ce se vede în Spire: harta `map_spire` (nouă), monștrii (încă goblin/orc/boss din cap. 1), bara cu etajul, butonul LEAVE, fereastra de rezultat la ieșire.

- ✅ **v0.135.0:** bara cu etajul („Spire · Floor 1/500”, „Floor 10/500 · Boss”) și butonul **‹ LEAVE DUNGEON** se văd iar în Spire / Boss Rush (erau ascunse de tot – nu puteai ieși din Spire). Aspect provizoriu din cod (blocul CSS „v0.135”).

## Planul
#S1 fereastra de REZULTAT (Spire + Boss Rush) → #S2 butonul LEAVE + bannerul FLOOR CLEARED → monștrii Spire-ului (gardieni ai turnului, ca la cap. 1: concept, walk, attack, hit/death; boss la fiecare 10 etaje, mega boss la 50).

## #S1 – DUNGEON RESULT WINDOW (trimis 1 dec) – referință `art/ref/S1_dg_result_ref.jpg` (`tools/make_ref_spire.py`)
1024x1024, fereastra pe VERDE. Înlocuiește panoul `dgres` (fond albastru-maro estompat, din cod). Codul scrie: titlul (THE ETERNAL SPIRE / BOSS RUSH), rândul „Cleared! Highest floor …”, până la 5 recompense (XP, Gold, Promotion, Pet Essence, Drone Gears), itemele primite, butonul CONTINUE.
```
#S1 DUNGEON RESULT WINDOW – Eternal Ascent. Mobile game UI popup window, 1024x1024, follow the attached layout sketch exactly (same plates, same positions, same sizes). Pure flat green #00FF00 background AROUND the window (outside it), the window itself fully opaque.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frame with gold trim, small red gems and glowing purple runes, matching a chibi knight hero in black-gold armor with a red cape and the Eternal Spire (a magic tower floating among purple clouds). At the top center, sticking out above the window: an ornate gold crest with a small dark tower and a purple glowing crystal. Inside the window: a big ornate title plate; under it a thin plate; then a row of 5 equal small vertical reward card frames (dark inside, gold rim); then a wide dark plate; at the bottom a big shiny gold button.
IMPORTANT: ALL plates, cards and buttons EMPTY – no text, no numbers, no letters, no icons (the game adds them). Clean edges, high detail, no watermark.
```

✅ Poza #S1 primită (`art/res/S1_dg_result.png`, 1254×1254) → `assets/ui/dg_res.webp` (crop 59,6 → 1136×1232, verdele scos, 852×924).
✅✅ **v0.136.0: fereastra de REZULTAT nouă** (Spire + Boss Rush): `openDgResult()` în `#dgrscreen` (în loc de panoul vechi `dgres`). Sus titlul (ETERNAL SPIRE / BOSS RUSH), placa mare: CLEARED! / DEFEATED / YOU LEFT THE DUNGEON, rândul „Highest floor X / 500” (sau Bosses defeated), 5 cartonașe XP · GOLD · PROMOTION · ESSENCE · GEARS (cele fără câștig estompate), placa lată: itemele primite, butonul CONTINUE. Pozițiile = pixelii pozei originale (funcția `P(x0,y0,x1,y1)`).

## Urmează: #S2 butonul LEAVE + bannerul FLOOR CLEARED, apoi monștrii Spire-ului.
