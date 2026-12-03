# GEAR SETS + DRAGON PROMOTE + EGG MERGE – prompturi ChatGPT (v0.244, 3 dec 2026)

Marius (3 dec): „seturi pe chapter, dragonul cu Promote pe trepte (skilluri mai bune), mini-joc Egg Merge cu bilete zilnice – faci tot sistemul și toate pozele, îmi trimiți demo”.
Trimise de Claude direct în ChatGPT (Chrome-ul lui Marius), cu referința + `art/ref/STYLE_board.jpg`.

STIL (în fiecare prompt): dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, clean silhouette, premium mobile RPG quality – match the attached STYLE REFERENCE (Eternal Ascent).

| # | Ce | Mărime | Fond | Referință | Tăiere → fișier |
|---|---|---|---|---|---|
| #SE1 | 7 embleme de set (Warlord, Bogborn, Amethyst, Phoenix, Frostbound, Resonance, Abyssal) | 1536x1024, 4x2 | verde | `art/ref/SE1_sets_ref.png` | `tools/cut_newsets.py` → `assets/ui/set/set_1..7.webp` |
| #DP1 | 5 creste PROMOTE (I-V) + iconița WYRM SHARD | 1536x1024, 3x2 | verde | `art/ref/DP1_promote_ref.png` | → `assets/ui/drg/tier_1..5.webp`, `wyrm.webp` |
| #DP2 | METEOR (8 cadre) | 1536x1024, 4x2 | negru | `art/ref/DP2_meteor_ref.png` | → `assets/fx_meteor.webp` |
| #DP3 | FIRE EXPLOSION (8 cadre) | 1536x1024, 4x2 | negru | `art/ref/DP3_explosion_ref.png` | → `assets/fx_fboom.webp` |
| #EG1 | 10 ouă (Pebble → Dragon) | 1536x1024, 5x2 | verde | `art/ref/EG1_eggs_ref.png` | → `assets/ui/egg/egg_1..10.webp` |
| #EG2 | fundal EGG MERGE | 1024x1536 | scenă | `art/ref/EG2_bg_ref.png` | → `assets/ui/egg/eg_bg.webp` |
| #EG3 | cuibul (containerul) | 1024x1536 | verde | `art/ref/EG3_nest_ref.png` | → `assets/ui/egg/eg_nest.webp` |
| #EG4 | explozia de coajă la MERGE (8 cadre) | 1536x1024, 4x2 | negru | `art/ref/EG4_burst_ref.png` | → `assets/ui/egg/fx_eburst.webp` |
| #EG5 | butonul EGG MERGE (rotund) | 1024x1024 | verde | `art/ref/EG5_icon_ref.png` | → `assets/ui/egg/btn_egg.webp` |

## #SE1
```
#SE1 SET EMBLEMS – Eternal Ascent. Make ONE image 1536x1024: a 4x2 grid of cells 384x512, exactly like the attached reference #SE1 (same order, same cell positions), on a pure flat green #00FF00 background. No labels, no text, no grid lines. Each cell: one centered heraldic emblem (about 300px wide), gold-trimmed medallion, readable at a small size (48px). 1 WARLORD: two crossed blood-red war axes over a dark iron shield. 2 BOGBORN: mossy green swamp skull with twisted roots and glowing green eyes. 3 AMETHYST: purple crystal crown with shining amethyst gems. 4 PHOENIX: blazing orange phoenix with spread fire wings. 5 FROSTBOUND: icy blue crown of frost crystals with a snowflake. 6 RESONANCE: cyan-teal geode crystal heart with resonant energy rings. 7 ABYSSAL: dark navy trident with a glowing deep-sea eye and small tentacles. Cell 8 stays empty green. No shadow on the green, no green inside the emblems, every emblem fully inside its cell with margin. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, clean silhouette, premium mobile RPG quality – match the attached STYLE REFERENCE (Eternal Ascent).
```

## #DP1
```
#DP1 DRAGON PROMOTE CRESTS – Eternal Ascent. Make ONE image 1536x1024: a 3x2 grid of cells 512x512, exactly like the attached reference #DP1, on a pure flat green #00FF00 background. No labels, no text, no roman numerals, no grid lines. Cells 1-5 = five dragon promotion crests that clearly grow more powerful: 1 TIER I: small bronze crest with one dragon wing and one red gem. 2 TIER II: silver crest with two dragon wings and two red gems. 3 TIER III: gold crest with a dragon head and three red gems. 4 TIER IV: radiant gold and ruby crest with a horned dragon head, flames and four gems. 5 TIER V: legendary crest with a crowned dragon head, huge golden wings, white-hot flames, five gems and a glowing aura. Cell 6 = WYRM SHARD resource icon: a jagged glowing crimson-gold dragon crystal shard with fire inside. Each object centered, about 400px, fully inside its cell. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, clean silhouette, premium mobile RPG quality – match the attached STYLE REFERENCE (Eternal Ascent), the dragon on it is the hero's dragon.
```

## #DP2
```
#DP2 METEOR – Eternal Ascent. An 8-frame animation sprite sheet, ONE image 1536x1024, 4x2 cells of 384x512, exactly like the attached reference #DP2, on a pure black #000000 background (light effect, blended with screen in the game). A dragon-fire meteor falling diagonally from the top-left to the bottom-right: in all 8 frames the SAME fireball (glowing molten rock core, white-yellow hot centre, orange and crimson flames) at the SAME size and SAME position (core centered at 60% width, 62% height of each cell), with a long tail of fire and sparks behind it toward the upper-left; only the flames and sparks flicker from frame to frame so it loops. No ground, no explosion, no text, no grid lines, nothing touching the cell edges. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, premium mobile RPG VFX – match the fire of the dragon on the attached STYLE REFERENCE (Eternal Ascent).
```

## #DP3
```
#DP3 FIRE EXPLOSION – Eternal Ascent. An 8-frame animation sprite sheet, ONE image 1536x1024, 4x2 cells of 384x512, exactly like the attached reference #DP3, on a pure black #000000 background (light effect, blended with screen). Frames left to right, top row then bottom row: 1 tiny white-hot flash, 2 bright fireball grows, 3 big orange explosion with a shockwave ring, 4 biggest blast with flying embers, 5 the fire breaks apart, 6 smoke and embers, 7 fading dark-red smoke and sparks, 8 almost gone, a few sparks. Centered horizontally, the bottom of the blast at about 85% of the cell height (ground impact), never touching the cell edges. Dragon-fire palette: white-yellow core, orange, crimson. No text, no ground, no grid lines. Style: dark-fantasy mobile RPG game art, polished glossy 2D, premium mobile RPG VFX – match the attached STYLE REFERENCE (Eternal Ascent).
```

## #EG1
```
#EG1 EGGS – Eternal Ascent mini-game EGG MERGE. Make ONE image 1536x1024: a 5x2 grid of cells (about 307x512), exactly like the attached reference #EG1, on a pure flat green #00FF00 background. No labels, no text, no grid lines. 10 fantasy eggs, each almost ROUND (width about 90% of its height), centered in its cell, all drawn at the SAME size (about 260px tall – the game scales them): 1 PEBBLE: grey speckled stone egg. 2 MOSS: green egg with moss and tiny leaves. 3 SKY: light blue egg with white cloud swirls. 4 CORAL: pink coral egg with a seashell pattern. 5 AMBER: orange amber egg with a golden glow inside. 6 AMETHYST: purple faceted crystal egg. 7 FROST: icy blue egg with frost patterns. 8 EMBER: red-orange egg with glowing lava cracks. 9 GOLDEN: shining gold egg with ornate engravings. 10 DRAGON: dark crimson scaled egg with a gold rim, glowing fiery cracks and two small horns. Glossy, cute, readable from far, no faces. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, clean silhouette, premium mobile RPG quality – match the attached STYLE REFERENCE (Eternal Ascent).
```

## #EG2
```
#EG2 EGG MERGE BACKGROUND – Eternal Ascent. ONE portrait image 1024x1536, a full scene (no green): a warm magical dragon nesting cave – glowing crystals on the walls, floating embers, a huge sleeping dragon silhouette far in the background, straw and scattered gold coins on the floor. The central area (about 70% of the width, between 22% and 85% of the height – the nest of the game sits there, see the attached reference #EG2) calmer and darker so the eggs stay readable. No UI, no text, no eggs in the centre. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, premium mobile RPG quality – match the attached STYLE REFERENCE (Eternal Ascent).
```

## #EG3
```
#EG3 EGG NEST CONTAINER – Eternal Ascent. ONE portrait image 1024x1536 on a pure flat green #00FF00 background. A tall open-top U-shaped container: a magical dragon nest made of woven golden straw and dark carved stone, with small gold caps on the two top ends. Exactly the shape of the attached reference #EG3: left wall, right wall and bottom, each about 60px thick; the inner empty area from x=170 to x=854 and down to y=1325. Inside the container pure green #00FF00 (empty, nothing inside), outside pure green. No lid, no text, no eggs. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light, premium mobile RPG quality – match the attached STYLE REFERENCE (Eternal Ascent).
```

## #EG4
```
#EG4 EGG MERGE BURST – Eternal Ascent. An 8-frame animation sprite sheet, ONE image 1536x1024, 4x2 cells of 384x512, exactly like the attached reference #EG4, on a pure black #000000 background (light effect, blended with screen). A magical egg-shell burst when two eggs merge: 1 small bright white-gold flash, 2 a ring of light expands, 3 egg-shell fragments (white, cream) fly out with golden sparkles, 4 bigger sparkle ring and star shapes, 5 shell pieces further out, sparkles fading, 6 soft glow ring, 7 a few sparkles, 8 almost empty. Centered in each cell (50% / 50%), never touching the edges. Neutral white-gold colors (tinted in code). No text, no grid lines. Style: premium mobile RPG VFX, polished glossy 2D – match the attached STYLE REFERENCE (Eternal Ascent).
```

## #EG5
```
#EG5 EGG MERGE BUTTON ICON – Eternal Ascent. ONE image 1024x1024 on a pure flat green #00FF00 background. A round game menu button in exactly the same style as the round RUNE FORGE button on the attached STYLE REFERENCE (round, thick gold ring frame, dark purple inside): inside it a glowing crimson-gold DRAGON EGG with fiery cracks sitting in a small golden nest, two smaller colorful eggs beside it, sparkles. No text. The circle fills about 92% of the image, centered. Style: dark-fantasy mobile RPG game art, polished glossy 2D, rich saturated colors, strong rim light – match the attached STYLE REFERENCE (Eternal Ascent).
```

# ACHIEVEMENTS (v0.251)
| #AC1 | 8 rame de avatar (Bronze, Ember, Frost, Venom, Amethyst, Abyss, Gold Dragon, Celestial) | 1536x1024, 4x2 | verde | `art/ref/AC1_frames_ref.png` | → `assets/ui/ach/fr_1..8.webp` (256²) |
| #AC2 | 11 iconițe de categorii + butonul TROPHY | 1536x1024, 4x3 | verde | `art/ref/AC2_icons_ref.png` | → `assets/ui/ach/ic_1..12.webp` (192²) |
Originalele: `art/new/AC1.png`, `art/new/AC2.png`. Textele prompturilor: ca la #SE1 (ramă rotundă cu interiorul verde gol / medalie rotundă), stilul + STYLE_board.
