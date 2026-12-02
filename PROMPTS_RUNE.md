# RUNE FORGE – prompturi ChatGPT (v0.218, 2 dec 2026)

Mini-jocul match-3 (Marius: „relic cu un mini joc gen candy crush”). Acum totul e desenat din cod; pozele lui Marius îl înlocuiesc pe rând, un prompt odată.
Stil comun (în FIECARE prompt): dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, clean silhouette, like premium match-3 / RPG mobile games.

## #RF1 – RUNES (7 rune) – 1536x1024, 4x2 celule de 384x512 – referință `art/ref/RF1_runes_ref.png`
Pe verde #00FF00. Tăiere: `tools/cut_sheet.py` (4x2) → `assets/ui/rf/rune_fire|ice|blood|nature|gold|blast|dragon.webp` (256x256).
Prompt: vezi chatul din 2 dec (același text ca mai jos).

Next: #RF2 rama tablei + fundal, #RF3 efecte (explozie BLAST, raza DRAGON, particule) pe negru, #RF4 iconița RUNE FORGE, #RF5 ferestrele de start / rezultat.

## #RF2 – BACKGROUND (fundalul ecranului Rune Forge) – 1024x1536 portret – referință `art/ref/RF2_bg_ref.png`
Fără tablă, fără UI, fără text. Centrul (unde stă tabla, ~70 % din lățime, între 30 % și 78 % din înălțime) mai întunecat și liniștit. → `assets/ui/rf/rf_bg.webp` (cover).

## #RF3 – BOARD FRAME (rama tablei 7x7) – 1024x1024 – referință `art/ref/RF3_frame_ref.png`
Doar rama (64 px grosime), interiorul verde #00FF00 gol, fundal exterior verde. → `assets/ui/rf/rf_frame.webp` (cheie de verde, interiorul transparent; celulele întunecate rămân din cod).

## #RF4 – BLAST EXPLOSION (8 cadre) – 1536x1024, 4x2 celule 384x512 – referință `art/ref/RF4_blast_ref.png`
Pe negru #000000 (efect de lumină, se pune cu blend screen). → `assets/ui/rf/fx_blast.webp` (sheet 8 cadre).

## #RF5 – DRAGON FIRE BEAM (4 cadre) – 1536x1024, 4 rânduri de 1536x256 – referință `art/ref/RF5_beam_ref.png`
Pe negru. Raza orizontală a dragonului (rând); pe coloană se rotește 90° din cod; culoarea se schimbă cu `--drgf`. → `assets/ui/rf/fx_dbeam.webp`.

## #RF6 – ICONIȚA BUTONULUI RUNE FORGE – 1024x1024, pe verde – referință `art/ref/RF6_icon_ref.png`
Rotundă, ca CHARACTER / DUNGEONS / RANKING din bara de jos (fără text). → `assets/ui/rf/btn_rune.webp`.

## #RF7 – FEREASTRA RUNE FORGE (start + rezultat) – 1024x1536, pe verde – referință `art/ref/RF7_window_ref.png`
O singură ramă goală (placă de titlu sus, interior mov închis), textul / butoanele rămân din cod. → `assets/ui/rf/rf_win.webp`.

# RELICS – prompturi (v0.226)
15 relicve = 3 proprietari (HERO, PET, DRONE) × 5 elemente (fire, ice, blood, nature, gold). Câte un prompt pe proprietar, 3x2 celule de 512x512 pe verde, a 6-a goală. Rama de grad și litera H/P/D rămân din cod.
## #RL1 – HERO RELICS (Ember Heart, Frost Sigil, Blood Chalice, Warden Bark, Sun Idol) – 1536x1024 – referință `art/ref/RL1_hero_ref.png` → `assets/ui/rl/rl_hero_<element>.webp`
Next: #RL2 PET RELICS (fangs), #RL3 DRONE RELICS (cores), #RL4 altarul / fundal RELICS.
## #RL2 – PET RELICS (Flame / Frost / Blood / Thorn / Gold Fang) – 1536x1024, 3x2 – referință `art/ref/RL2_pet_ref.png` → `python3 tools/cut_relics.py art/rl/RL2_pet.png pet`
## #RL3 – DRONE RELICS (Flame / Frost / Blood / Verdant / Gold Core) – 1536x1024, 3x2 – referință `art/ref/RL3_drone_ref.png` → `python3 tools/cut_relics.py art/rl/RL3_drone.png drone`
## #RL4 – RELIC ALTAR (banner în pagina RELICS + fundal la SUMMON) – 1536x1024 – referință `art/ref/RL4_altar_ref.png`
Scenă completă (fără verde); în pagină se folosește banda din mijloc ~1536x640 (cover). → `assets/ui/rl/rl_altar.webp`.
