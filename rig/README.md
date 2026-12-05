# rig/ – animații cu oase (test, separat de joc)

Pagina de test: `rig/stage.html` (pe GitHub Pages: https://mariussima0077-cell.github.io/eternal-ascent/rig/stage.html).
NU face parte din joc: `index.html` și `version.json` nu o folosesc; jucătorii nu o primesc.

- `rig-core.js` – motorul (fix). `character.js` – eroul ★1 (bucățile din planșa RIG1, punctele de prindere, aripile, goblinul de test).
- `moves/` – câte un fișier pe mișcare: `attack`, `dragonfire` (skill), `inferno` (ultimate), `phoenix` (PHOENIX JUDGEMENT). `moves/index.js` = lista.
- `parts/` – cele 14 bucăți tăiate din `art/rig/RIG1_hero_parts.png` (promptul: `PROMPTS_RIG.md`).
- Se lucrează cu skillul **rig-animation-studio** (planificator solo / echipă de agenți, tăiere, verificare cadru cu cadru).

## Captură (cadre, oase, GIF, MP4)
- Parametri în adresa paginii: `?anim=idle|walk|attack|dragonfire|inferno|phoenix`, `&t=0.4` (îngheață exact la 0,4 s – ceas virtual + seed fix, același URL = același cadru), `&bones=1` (oase + articulații peste piese), `&ground=1` (linia de sol), `&wings=off|small|fire|gold`. Fără `t` animația merge live (mișcările se repetă).
- `python tools/rig_capture.py attack --fps 30` (sau mai multe: `idle walk attack`) → `rig/captures/<anim>/`: `<anim>_frames.png` (planșa cu cadrele numerotate și timpul), `<anim>_bones.png` (piese | oase), `<anim>.gif`, `<anim>.mp4`. Opțiuni: `--dur`, `--wings`, `--ground`, `--cols`, `--thumb`, `--min-sec`, `--keep-frames`.
- Cere Playwright pentru Python (aceeași versiune ca browserul), Pillow și ffmpeg. `rig-core.js` nu e schimbat.
