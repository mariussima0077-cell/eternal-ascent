# Efecte de status 4×4 (stun, frozen, poison, blind, silence, armor melt, bleed) – 7 dec 2026
Marius: „trebuie niște animații pentru stun etc.”. Acum: STUN = 4 puncte desenate din cod + textul STUNNED, FROZEN = filtru albastru pe erou, poison / blind / silence / melt / scorch = doar text sau culoare, monstrul cu stun = „✦ ✦”.
Planșe 4×4 dintr-o generare, **1024x1024**, pe NEGRU #000000 (Claude le pune cu blend „screen”, mărite după mărimea eroului / monstrului – mici, ca la efectele de pasive; 60 fps cu cadre intermediare). Nu trebuie poză de referință (efectul nu are personaj). SCORCHED folosește focul existent `fx_burn` (fără planșă nouă).
Ordinea propusă: #FXST1 (stun – cel mai des), #FXFR1, #FXPO1, apoi restul.

## #FXST1 – STUN (eroul (boși: Bone Knight, Crystal King, Spire Warden) + monștrii (bleed/stun ai eroului))
```
#FXST1 STUN – dizzy stars – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect floats ABOVE a character's head: imagine the top of the head at the bottom center of each cell; the effect stays in the upper 70 % of the cell, centered, fully inside the cell, same size in every frame.
A small ring of 4-5 spinning golden stars with tiny white sparkles and a thin golden swirl line, circling like a halo (seen slightly from above, an ellipse).
1-16: ONE full turn of the ring (each frame the stars move a little further around the circle, the stars at the back look smaller and dimmer, the front ones bigger and brighter), the sparkles twinkle. Frame 16 flows smoothly into frame 1 (seamless loop). Cute, clear and readable even when small, not an explosion.
```

## #FXFR1 – FROZEN (eroul (boși: Frost Queen BLIZZARD, Spire Archon))
```
#FXFR1 FROZEN – ice prison – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect sits around a character standing in the middle of each cell (the character is NOT drawn), feet near the bottom of the cell, everything fully inside the cell, same size in every frame.
Ice that freezes a character in place: light-blue and white crystal ice, cyan glow, frosty sparkles.
1-5: frost spreads up from the ground, ice crystals grow quickly around the legs and body.
6-12: a clear ice block / crystal shell holds the shape (a character-sized ice prison, transparent in the middle so the character can be seen through it), small sparkles shine on it and snowflakes drift.
13-16: the ice cracks and SHATTERS into small shards flying outward and fading.
Frames 6-12 must also work as a loop (the game repeats them while the character is frozen).
```

## #FXPO1 – POISONED (eroul (boși cu otravă))
```
#FXPO1 POISON – toxic bubbles – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect sits around a character standing in the middle of each cell (the character is NOT drawn), feet near the bottom of the cell, everything fully inside the cell, same size in every frame.
Toxic poison around a character: bright toxic green and purple, small bubbles, thin green mist, little skull-shaped wisps.
1-16: green bubbles rise from the body and pop, a thin toxic mist swirls slowly around the waist, two small green drips fall, a tiny skull-shaped wisp rises and fades once. Frame 16 flows smoothly into frame 1 (seamless loop). Subtle and small, the character must stay visible.
```

## #FXBL1 – BLINDED (eroul)
```
#FXBL1 BLIND – dark smoke over the eyes – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect floats ABOVE a character's head: imagine the character's eyes at the bottom center of each cell; the effect stays in the upper 70 % of the cell, centered, fully inside the cell, same size in every frame.
A band of dark purple-black smoke with a few dim violet sparks swirling around the eyes like a blindfold.
1-16: the smoke band slowly swirls and curls around, thin wisps drift off the ends and fade. Frame 16 flows smoothly into frame 1 (seamless loop). Dark but readable on a dark battle map (thin violet rim light on the smoke).
```

## #FXSI1 – SILENCED (eroul (nu poate folosi skill-uri))
```
#FXSI1 SILENCE – sealed rune – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect floats ABOVE a character's head: imagine the top of the head at the bottom center of each cell; the effect stays in the upper 70 % of the cell, centered, fully inside the cell, same size in every frame.
A magic seal that stops spells: a glowing violet rune circle with a crossed-out symbol in the middle, and two small broken purple chains crossing behind it, tiny violet sparks.
1-4: the seal appears with a small flash and grows to full size.
5-16: the seal slowly rotates and pulses softly, the chains sway a little, sparks drift (frames 5-16 loop: frame 16 flows into frame 5).
```

## #FXAM1 – ARMOR MELTED (eroul (boss-ul cu ARMOR MELT))
```
#FXAM1 ARMOR MELT – molten drips – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect sits around a character standing in the middle of each cell (the character is NOT drawn), feet near the bottom of the cell, everything fully inside the cell, same size in every frame.
Armor that melts from heat: glowing orange-red molten metal drips, thin smoke and small embers.
1-16: a few bright molten drops slide down along the body outline and fall to the ground, making tiny hot splashes; thin grey smoke and orange embers rise. Frame 16 flows smoothly into frame 1 (seamless loop). Small effect, the character must stay visible.
```

## #FXBD1 – BLEEDING (monștrii (sângerare de la atacul eroului))
```
#FXBD1 BLEED – red slash drops – Eternal Ascent status effect.
Size 1024x1024, flat pure black #000000 background, a 4x4 grid = 16 frames of 256x256, read left to right, top to bottom. Mobile game visual effect sprite sheet, glossy painted dark-fantasy RPG style, bright clean glowing shapes, soft glow. ONE still image, NOT a GIF. Do NOT draw the cell lines, numbers, text or any character.
The effect sits around a character standing in the middle of each cell (the character is NOT drawn), feet near the bottom of the cell, everything fully inside the cell, same size in every frame.
A stylized game bleed effect, NOT gore: three thin bright red slash marks glow for a moment, then a few small dark-red droplets fall.
1-4: three thin red claw-slash lines flash across the middle of the body and fade.
5-16: small red droplets fall and disappear before the ground, a faint red pulse twice. Frame 16 flows smoothly into frame 1 (seamless loop). Clean, cartoon-like, small.
```
