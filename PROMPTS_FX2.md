# Efecte mai „vii” pentru pasive / heal / scut (7 dec 2026) – Marius: „pasivele, shield, heal etc. vezi dacă putem să le facem mai vii”
Planșe 4×4 dintr-o generare, 1024x1024 (16 cadre de 256×256), pe NEGRU #000000 (Claude le pune cu blend „screen”, le mărește / colorează din cod, 60 fps cu cadre intermediare). Înlocuiesc efectele vechi de 8 cadre: `fx_opboom` (heal), `fx_opproj` (rune shield), `fx_bskaura` (Berserk), `fx_shdome` (Indomitable Shield).

### #FXH1 – HEAL LIGHT (Lumi vindecă eroul / golemul)
```
#FXH1 HEAL LIGHT effect – Eternal Ascent. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, soft holy healing magic: blue-white starlight with warm gold sparkles (from a celestial star owl).
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. The effect sits around a character standing in the middle of each cell (the character is NOT drawn), feet near the bottom of the cell, everything fully inside the cell.
1-3: a soft column of starlight falls from the top onto the center
4-6: a glowing ring of light opens on the ground under the feet, small stars spin around it
7-10: healing light rises from the ring: soft glowing vertical streaks, small plus-shaped sparkles and tiny stars float upward
11-13: the light gently pulses brighter once, the sparkles keep rising
14-16: everything fades out softly, a few last sparkles disappear at the top
Smooth, calm and magical, not an explosion. Do NOT draw the cell lines, numbers, text or any character.
```

### #FXS1 – RUNE SHIELD (scutul de rune al lui Lumi pe erou)
```
#FXS1 RUNE SHIELD effect – Eternal Ascent. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, a protective magic bubble made of glowing blue rune light with thin gold rune circles.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. The bubble is centered in every cell (a character would stand inside it, NOT drawn), the bubble is a tall oval that fills about 80% of the cell, fully inside the cell.
1-4: the shield forms: small runes appear in a circle, then a thin bright line draws the oval, which fills with light
5: the shield is complete with a bright flash on its edge
6-12: the shield holds (loop): a transparent blue bubble, gold runes slowly turning on its surface, a soft light wave moving over it – frame 12 leads back to frame 6
13-16: the shield breaks: cracks of light, it shatters into small glowing shards that fade out
The inside of the bubble stays mostly transparent (dark), only the edge, runes and light waves glow. Do NOT draw the cell lines, numbers, text or any character.
```

### #FXB1 – BLOODFIRE BERSERK (aura pasivă a eroului, buclă)
```
#FXB1 BLOODFIRE BERSERK aura – Eternal Ascent. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, a fierce blood-red and orange fire aura with dark red smoke and small embers.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. The aura surrounds a character standing in the middle of each cell (the character is NOT drawn): flames rise from the ground around the feet and around the body shape, the middle of the aura (where the body is) stays dark and empty.
Seamless LOOP: the flames rise, flicker and roll upward continuously, embers float up, frame 16 leads back to frame 1 smoothly.
Same size and position in all 16 frames, everything fully inside the cell. Do NOT draw the cell lines, numbers, text or any character.
```

### #FXI1 – INDOMITABLE SHIELD (pasiva eroului sub 10 % HP)
```
#FXI1 INDOMITABLE SHIELD effect – Eternal Ascent. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, a heroic golden holy shield dome with white light and a big golden crest symbol.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. The dome is centered in every cell over a character standing inside it (NOT drawn), feet near the bottom, fully inside the cell.
1-3: a golden crest (shield symbol) flashes above the center and slams down
4-5: IMPACT – a burst of golden light, a shockwave ring on the ground
6-8: a golden dome rises around the center, bright edge
9-14: the dome holds (loop): transparent golden light, slow shimmering, small light motes rising – frame 14 leads back to frame 9
15-16: the dome glows once more and settles
The inside of the dome stays mostly transparent (dark), only the edge, the crest and the light glow. Do NOT draw the cell lines, numbers, text or any character.
```
