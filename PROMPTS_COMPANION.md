# Companion Gear / Companion Trial / Forge – prompturi (v0.194, 2 dec 2026)

Marius (2 dec): „ai acces la ChatGPT, deschide mai multe taburi, trimite pozele de referință și dă-i să facă ce ai nevoie”.
Claude trimite prompturile direct în ChatGPT (contul lui Marius), câte unul pe tab, cu poza de referință (celule numerotate) + poza de stil.
Referințele: `tools/make_ref_companion.py` → `art/ref/CG1_slot_icons_ref.jpg`, `CG2_soul_orbs_ref.jpg`, `CG3_feature_icons_ref.jpg`, `CG_style_ref.jpg`.
Pozele primite → `art/companion/` → tăiate în `assets/ui/cg/`.

## #CG1 – COMPANION GEAR SLOT ICONS – 1536x1024, 3×2 celule de 512×512, iconița ~380 px
```
#CG1 COMPANION GEAR SLOT ICONS – Eternal Ascent. Mobile game item icon sheet, glossy painted dark-fantasy RPG style, exactly the same style as the attached STYLE REFERENCE icons (rich gold metal, glowing blue magic, crystals, thick clean outlines, soft highlights).
Size 1536x1024, flat pure green #00FF00 background, 3 columns x 2 rows = 6 cells of 512x512, follow the attached numbered sketch exactly: ONE item per cell, centered, about 380x380 px, every item fully inside its cell with green space around it. Do NOT draw the cell lines, the white boxes, the numbers or the labels.
These are equipment items for a magical moon-wolf PET (1-3) and a flying arcane DRONE (4-6):
1 COLLAR – a jeweled pet collar: gold-and-dark-leather ring with a crescent-moon tag and a glowing blue gem.
2 CLAWS – a set of three curved enchanted metal claw blades on a gold paw guard, glowing blue edges.
3 TALISMAN – a pet talisman pendant: round gold amulet with a glowing blue paw rune and a small star crystal, short chain.
4 CORE – a drone power core: glowing blue energy sphere inside a gold ring cage with small crystal studs.
5 CANNON – a small drone blaster cannon: gold-and-steel barrel with blue energy coils and a glowing muzzle.
6 CHIP – an arcane microchip: hexagonal gold circuit plate with glowing blue rune lines and a crystal in the center.
Each item shown alone, no frame, no circle background, no text, no letters, no numbers, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## #CG2 – SOUL ORBS – 1536x1024, 4×2 celule de 384×512, orb-ul ~300 px
```
#CG2 SOUL ORBS – Eternal Ascent. Mobile game icon sheet, glossy painted dark-fantasy RPG style, exactly the same style as the attached STYLE REFERENCE icons (rich gold metal, glowing magic, crystals, thick clean outlines, soft highlights).
Size 1536x1024, flat pure green #00FF00 background, 4 columns x 2 rows = 8 cells of 384x512, follow the attached numbered sketch exactly: ONE orb per cell, centered in the white box, about 300x300 px, all orbs the same size and the same shape, every orb fully inside its cell. Do NOT draw the cell lines, the white boxes, the numbers or the labels.
Each orb is a glossy glass sphere with swirling glowing energy inside, held by a small ornate gold claw setting at the bottom, with a small symbol glowing inside the energy:
1 ATK – deep red fire energy, a small sword symbol.
2 HP – emerald green energy, a small heart symbol.
3 DEF – bronze-amber energy, a small shield symbol.
4 CRIT RATE – bright yellow lightning energy, a small target/crosshair symbol.
5 CRIT DMG – hot pink energy, a small burst/explosion star symbol.
6 PET DMG – sky blue energy, a small paw symbol.
7 DRONE DMG – violet energy, a small gear symbol.
8 SPEED – cyan energy, a small wing symbol.
No text, no letters, no numbers, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## #CG3 – FEATURE ICONS – 1536x1024, 3×2 celule de 512×512, iconița ~380 px
```
#CG3 FEATURE ICONS – Eternal Ascent. Mobile game UI icon sheet, glossy painted dark-fantasy RPG style, exactly the same style as the attached STYLE REFERENCE icons (rich gold metal, glowing magic, crystals, thick clean outlines, soft highlights).
Size 1536x1024, flat pure green #00FF00 background, 3 columns x 2 rows = 6 cells of 512x512, follow the attached numbered sketch exactly: ONE icon per cell, centered, about 380x380 px, every icon fully inside its cell. Do NOT draw the cell lines, the white boxes, the numbers or the labels.
1 GEAR – companion gear emblem: a glowing blue paw print and a small gold gear crossed together on a round gold badge.
2 FORGE DUST – a small heap of glowing orange-gold ember dust with sparkles, in a tiny open leather pouch.
3 FORGE – a gold-and-iron blacksmith hammer striking a small anvil, orange sparks flying.
4 SYNTHESIS – three small glowing crystals (white, blue, purple) spiraling and merging into one bigger golden crystal, magic swirl.
5 AUTO MERGE – two curved gold arrows forming a circle around a glowing blue crystal.
6 BOND – a glowing golden chain link connecting a blue paw print on the left and a small gold gear on the right.
No text, no letters, no numbers, no shadow on the background, crisp clean edges, high detail, no watermark.
```

## ✅ Rezultat (2 dec, v0.195.0)
Toate 3 trimise de Claude în ChatGPT (3 taburi în paralel), primite din prima. Pozele au ajuns în repo prin pagina GitHub „Upload files” (copiere din ChatGPT → lipire pe GitHub, în Chrome-ul lui Marius) → `art/companion/CG1_slot_icons.png`, `CG2_soul_orbs.png`, `CG3_feature_icons.png`.
`tools/cut_companion.py` (verde → transparent doar pentru verdele legat de margine + găurile verde curat, ca orb-ul verde HP să rămână întreg) → `assets/ui/cg/`: `cg_collar/claws/talis/core/cannon/chip` (192), `orb_<stat>` (128), `cgi_gear/dust/forge/synth/auto/bond` (160).

## #CG4 – COMPANION GEAR PAGE (editare pe poza BAG) – 1024x1536, referință `art/ref/CG4_bag_bg_padded.jpg`
Poza BAG (746×1536) e pusă la mijloc pe 1024×1536 cu benzi negre; după primire se taie înapoi banda din mijloc (139…885) → `assets/ui/cg/cg_bg.webp`. Aranjamentul trebuie să rămână identic (pozițiile din CSS `.bg4`).
```
#CG4 COMPANION GEAR PAGE – Eternal Ascent. Edit the attached image (mobile game page background, glossy painted dark-fantasy RPG style: deep purple-black stone and dark metal, gold trim, red gems). Size 1024x1536. Keep the black side bars exactly black. Keep EVERYTHING exactly the same – the same layout, the same plates, the same 9 small boxes, the same big panel, the same buttons, the same positions and sizes – change ONLY these things:
1 Replace the backpack emblem on top of the title plate with a glowing emblem of a blue moon-wolf paw print and a small gold gear, same size and position.
2 Inside the big middle panel, add a thin gold divider line across the panel at about one third of its height (the upper part shows equipped gear, the lower part the gear list); keep the panel inside empty and dark.
3 Add a soft blue-violet magical glow and a few small floating crystals in the corners of the page, matching the pet and drone pages.
No text, no letters, no numbers anywhere, all plates and buttons empty, no watermark.
```

## #CG5 – DUNGEONS PAGE CU 4 TABURI (editare pe `dg_bg3`) – 1024x1536, referință `art/ref/CG5_dg_bg3_padded.jpg`
Pus la mijloc pe 1024×1536 (721 lățime → banda 151…872); după primire se taie înapoi → `assets/ui/dg_bg4.webp`.
```
#CG5 DUNGEONS PAGE 4 TABS – Eternal Ascent. Edit the attached image (mobile game page background, glossy painted dark-fantasy RPG style: deep purple-black stone and dark metal, gold trim, red gems). Size 1024x1536. Keep the black side bars exactly black. Keep EVERYTHING exactly the same – the title plate, the big picture window, the text panel, the small bar, the big gold button, the pillars, the same positions and sizes – change ONLY the row of 3 tab plates under the title: replace it with a row of 4 tab plates, all 4 the same size and the same style as the old ones (dark purple plate, gold frame, small red gem on top), evenly spaced in the same row, same height, the row the same total width as before. No text, no letters, no numbers anywhere, all plates empty, no watermark.
```

## #CG6 – COMPANION TRIAL MAP (vitrina în DUNGEONS) – 1024x1536, referință de stil `art/ref/CG6_style_map_resdg.jpg`
→ `assets/map_comp.jpg`
```
#CG6 COMPANION TRIAL MAP – Eternal Ascent. Vertical mobile game dungeon picture, glossy painted dark-fantasy RPG style, exactly the same style, colors and lighting as the attached reference map. Size 1024x1536. A moonlit sacred training arena for magical companions: a round ancient stone arena floor with a glowing blue paw-print rune circle in the middle, surrounded by tall stone pillars with glowing blue crystals and floating arcane gear rings (drone theme), a big full moon and starry night sky above, silver trees and waterfalls in the distance, magical blue and violet fireflies. The center and the lower half of the picture stay fairly open (the game puts text over the bottom). No characters, no animals, no creatures, no people, no text, no letters, no watermark.
```

## ✅ #CG4-#CG6 (2 dec, v0.196.0)
Trimise de Claude în 3 taburi ChatGPT, primite din prima, urcate prin GitHub Upload files → `art/companion/CG4_companion_page.png`, `CG5_dungeons_4tabs.png`, `CG6_companion_trial_map.png`.
- `assets/ui/cg/cg_bg.webp` (746×1536, banda din mijloc) – aranjamentul identic cu BAG; linia aurie la ~42,7 % = sub ea lista.
- `assets/ui/dg_bg4.webp` (721×1536) – fereastra transparentă luată din canalul alfa al lui `dg_bg3`; plăcile de tab la x 4,3 / 27,9 / 51 / 74,2 %, lățime 21,6 %, sus 12,8 %.
- `assets/map_comp.jpg` – vitrina COMPANION TRIAL.
