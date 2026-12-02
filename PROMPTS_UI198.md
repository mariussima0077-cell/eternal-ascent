# Ferestrele din cod → pe poze (v0.198, 2 dec 2026)
Marius (2 dec, 11:08): „fă toate pozele ce ai nevoie”. Ce mai era desenat din cod: fereastra obiectului Companion, fereastra SINTEZEI, panoul FORGE, ferestrele LUMI / BLADE DASH / THE DRAGON, butoanele lor.
Soluția: o ramă 9-slice (#UI1, `border-image`, merge la orice mărime) + plăci de buton (#UI2) + două vitrine (#UI3 dragonul, #UI4 Lumi). Trimise de Claude în ChatGPT, 4 taburi.

## #UI1 – PANEL FRAME (9-slice) – 1024x1024 – referință `art/ref/UI1_panel_frame_ref.jpg`
```
#UI1 PANEL FRAME – Eternal Ascent. Mobile game UI window frame, glossy painted dark-fantasy RPG style, the same style as the attached game page (deep purple-black stone and dark metal, gold trim, red gems). Size 1024x1024, flat pure green #00FF00 outside the frame. One big SQUARE window frame filling almost the whole image (about 40 px of green margin), follow the attached sketch: the frame border is about 90-110 px thick; rich ornaments ONLY in the 4 corners (gold filigree, a red gem in each corner); the 4 edges between the corners are plain straight gold-and-dark-metal bands with NO ornaments, NO gems and NO pattern changes (they will be stretched); the inside is a plain dark purple-black stone surface, very slightly textured, evenly lit, with NO ornaments, NO light spots, NO text. No text, no letters, no numbers, crisp clean edges, high detail, no watermark.
```

## #UI2 – BUTTON PLATES – 1536x1024 – referință `art/ref/UI2_buttons_ref.jpg`
```
#UI2 BUTTON PLATES – Eternal Ascent. Mobile game UI buttons, glossy painted dark-fantasy RPG style, the same style as the attached game page (gold trim, red gems, deep purple). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch: 3 wide horizontal empty buttons, each about 1300x220 px, centered, one under the other, with green space between them. 1 GOLD – shiny polished gold plate. 2 DARK – deep purple-black plate with a thin gold frame. 3 RED – deep crimson plate with a thin gold frame. Each button: rounded ends, a small gem ornament ONLY at the left and right ends, the long middle part is plain and even (it will be stretched). No text, no letters, no icons, crisp clean edges, high detail, no watermark.
```

## #UI3 – DRAGON LAIR (vitrina paginii THE DRAGON) – 1024x1024 – referință de stil `art/ref/UI_style_map_comp.jpg`
```
#UI3 DRAGON LAIR – Eternal Ascent. Square mobile game background picture, glossy painted dark-fantasy RPG style, the same style, colors and lighting as the attached map. Size 1024x1024. The inside of a volcanic dragon lair: a dark stone cave with glowing lava cracks, a big round stone platform in the center lit from below by warm ember light, piles of gold coins and dragon scales at the sides, floating embers, a soft dark vignette at the edges. The center stays open and fairly dark (the game puts a dragon in the middle). No dragon, no creatures, no people, no text, no watermark.
```

## #UI4 – LUMI SKY (vitrina ferestrei LUMI) – 1024x1024 – referință de stil `art/ref/UI_style_map_comp.jpg`
```
#UI4 LUMI SKY – Eternal Ascent. Square mobile game background picture, glossy painted dark-fantasy RPG style, the same style, colors and lighting as the attached map. Size 1024x1024. A magical night sky for a celestial owl: deep blue starry sky, a big glowing full moon in the upper right, soft violet clouds, floating blue crystals and tiny glowing stars, silver tree branches at the lower left corner. The center stays open (the game puts a small owl in the middle). No animals, no creatures, no people, no text, no watermark.
```

## ✅ Rezultat (2 dec, v0.198.0)
Toate 4 primite din prima (`art/ui198/`), tăiate cu `tools/cut_ui198.py` → `assets/ui/ui198/`: `ui_frame.webp` (600×600, `border-image` slice 70), `btn_gold/dark/red.webp` (640 lățime, slice 0 60), `show_dragon.jpg`, `show_lumi.jpg`.
În joc (blocul CSS „v0.198”): fereastra obiectului Companion, fereastra SINTEZEI, panoul FORGE, ferestrele THE DRAGON / LUMI / BLADE DASH – rama #UI1; butoanele `.cg-b` = placa închisă / aurie, CLOSE = placa roșie; vitrina dragonului = bârlogul de lavă, vitrina lui Lumi = cerul cu lună.
