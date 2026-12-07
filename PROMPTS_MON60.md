# Monștri 60 fps – planșe noi 4×4 acolo unde cadrele intermediare au pierdut claritate (7 dec 2026)
Marius: „ai pus monștrii la 60 fps, vezi care au pierdut din claritate, dă-mi alte prompturi”.
Verificat (`tools/mon_clarity.py` + poze cadru cu cadru, `art/ref/MV_compare.jpg`): cadrele intermediare făcute din planșele vechi de 8 cadre sunt cu ~20-40 % mai moi la monștrii cu salturi mari între cadre – fantome (2 pumni la golem, picioare dublate la goblin / magma / lizard, botul moale la crawler / prowler). La wolf / prowler / cking / igolem / phoenix mersul a rămas oricum pe 8 cadre (fără 60 fps).
Soluția = planșă nouă 4×4 = 16 cadre ADEVĂRATE (fără intermediare inventate între salturi mari).

Mărime: **1536x1024** (landscape, celule 384×256 – monștrii sunt lați). Merge și Gemini în Full HD (același prompt). Atașezi poza de referință `art/ref/<nr>_<monstru>_ref.jpg` (sus monstrul, jos cele 8 cadre vechi = ideea mișcării).
Ordinea: cei mai văzuți întâi (cap. 1 → 3), apoi restul. Unul câte unul; după fiecare: `sheet_anim.py` → `fixscale()` → 60 fps → verificare → preview.

## #MV1 – GOBLIN (chapter 1) – WALK – 1536x1024 – ref `art/ref/MV1_goblin_ref.jpg`
```
#MV1 – GOBLIN – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a small green-skinned goblin, huge pointed ears, yellow eyes, small fangs, brown leather shoulder armor and belt, torn red cloth skirt, bandaged shins, a spiked wooden club held in both hands. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Frames 1-8 = step with the near leg, frames 9-16 = the same step with the far leg, same stride length (no limping).
- The FAR leg is ALWAYS VISIBLE (a bit darker, in shadow), never hidden behind the near leg; the legs cross only in frames 1 and 9.
- The body bobs slightly (lowest when both feet touch the ground). Arms / weapon swing a little, opposite to the legs.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV2 – GOBLIN (chapter 1) – ATTACK – 1536x1024 – ref `art/ref/MV2_goblin_ref.jpg`
```
#MV2 – GOBLIN – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a small green-skinned goblin, huge pointed ears, yellow eyes, small fangs, brown leather shoulder armor and belt, torn red cloth skirt, bandaged shins, a spiked wooden club held in both hands. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster raises the club high over his head, then SMASHES it down on the ground in front of him (left), small sparks and dust at the impact.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV3 – SWAMP CRAWLER (chapter 2) – WALK – 1536x1024 – ref `art/ref/MV3_crawler_ref.jpg`
```
#MV3 – SWAMP CRAWLER – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a squat four-legged toad-lizard beast, mossy olive-brown skin, rows of orange bony spikes along its back, glowing red eyes, a wide mouth full of sharp teeth dripping green slime, clawed feet. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: four-legged WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Real four-legged gait: front-near leg and back-far leg move together, then the other pair; ALL FOUR legs visible in every frame (far legs a bit darker, in shadow).
- Frames 1-8 = first half of the stride, frames 9-16 = second half, same stride length.
- The body and head bob slightly, the tail sways gently.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV4 – SWAMP CRAWLER (chapter 2) – ATTACK – 1536x1024 – ref `art/ref/MV4_crawler_ref.jpg`
```
#MV4 – SWAMP CRAWLER – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a squat four-legged toad-lizard beast, mossy olive-brown skin, rows of orange bony spikes along its back, glowing red eyes, a wide mouth full of sharp teeth dripping green slime, clawed feet. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster crouches low, rears up with the mouth wide open, then LUNGES forward (left) and BITES, spitting a little green slime.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV5 – CRYSTAL GOLEM (chapter 3) – ATTACK – 1536x1024 – ref `art/ref/MV5_golem_ref.jpg`
```
#MV5 – CRYSTAL GOLEM – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a hulking grey stone golem, big blocky rock fists, glowing blue cracks on the chest, blue and purple crystals growing from its back and shoulders, glowing blue eyes and a jagged glowing mouth. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster pulls one rock fist far back, then PUNCHES forward (left), a burst of blue crystal energy on the fist at the impact.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV6 – CRYSTAL GOLEM (chapter 3) – WALK – 1536x1024 – ref `art/ref/MV6_golem_ref.jpg`
```
#MV6 – CRYSTAL GOLEM – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a hulking grey stone golem, big blocky rock fists, glowing blue cracks on the chest, blue and purple crystals growing from its back and shoulders, glowing blue eyes and a jagged glowing mouth. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Frames 1-8 = step with the near leg, frames 9-16 = the same step with the far leg, same stride length (no limping).
- The FAR leg is ALWAYS VISIBLE (a bit darker, in shadow), never hidden behind the near leg; the legs cross only in frames 1 and 9.
- The body bobs slightly (lowest when both feet touch the ground). Arms / weapon swing a little, opposite to the legs.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV7 – CRYSTAL LIZARD (chapter 7) – WALK – 1536x1024 – ref `art/ref/MV7_lizard_ref.jpg`
```
#MV7 – CRYSTAL LIZARD – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a slim four-legged purple lizard with sparkling purple scales, sharp purple-pink crystal spikes along its back and tail. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: four-legged WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Real four-legged gait: front-near leg and back-far leg move together, then the other pair; ALL FOUR legs visible in every frame (far legs a bit darker, in shadow).
- Frames 1-8 = first half of the stride, frames 9-16 = second half, same stride length.
- The body and head bob slightly, the tail sways gently.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV8 – CRYSTAL LIZARD (chapter 7) – ATTACK – 1536x1024 – ref `art/ref/MV8_lizard_ref.jpg`
```
#MV8 – CRYSTAL LIZARD – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a slim four-legged purple lizard with sparkling purple scales, sharp purple-pink crystal spikes along its back and tail. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster crouches low like a cat, then LUNGES forward (left) with an open-mouth BITE, small purple crystal sparks at the impact.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV9 – GLACIAL SENTINEL (mini-boss, chapter 6) – ATTACK – 1536x1024 – ref `art/ref/MV9_igolem_ref.jpg`
```
#MV9 – GLACIAL SENTINEL – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a big ice golem in dark steel armor plates with rivets, a body of blue ice crystals, spiky ice crystals on the head, one huge glowing ice gauntlet, cyan magic glow. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster pulls the huge ice gauntlet back, charging cyan ice energy, then PUNCHES forward (left), a burst of ice shards at the impact.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV10 – GLACIAL SENTINEL (mini-boss, chapter 6) – WALK – 1536x1024 – ref `art/ref/MV10_igolem_ref.jpg`
```
#MV10 – GLACIAL SENTINEL – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a big ice golem in dark steel armor plates with rivets, a body of blue ice crystals, spiky ice crystals on the head, one huge glowing ice gauntlet, cyan magic glow. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Frames 1-8 = step with the near leg, frames 9-16 = the same step with the far leg, same stride length (no limping).
- The FAR leg is ALWAYS VISIBLE (a bit darker, in shadow), never hidden behind the near leg; the legs cross only in frames 1 and 9.
- The body bobs slightly (lowest when both feet touch the ground). Arms / weapon swing a little, opposite to the legs.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV11 – MAGMA GOLEM (chapter 4) – WALK – 1536x1024 – ref `art/ref/MV11_magma_ref.jpg`
```
#MV11 – MAGMA GOLEM – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a molten lava rock golem, glowing orange cracks, a glowing core in the chest, small horns, fire and black smoke on its shoulders, huge rock fists. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Frames 1-8 = step with the near leg, frames 9-16 = the same step with the far leg, same stride length (no limping).
- The FAR leg is ALWAYS VISIBLE (a bit darker, in shadow), never hidden behind the near leg; the legs cross only in frames 1 and 9.
- The body bobs slightly (lowest when both feet touch the ground). Arms / weapon swing a little, opposite to the legs.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV12 – PROWLER (chapter 8) – WALK – 1536x1024 – ref `art/ref/MV12_prowler_ref.jpg`
```
#MV12 – PROWLER – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a blue sea beast like a shark on four clawed legs, a big dorsal fin and shark tail, glowing cyan stripes, sharp teeth, small water bubbles around it. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: four-legged WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Real four-legged gait: front-near leg and back-far leg move together, then the other pair; ALL FOUR legs visible in every frame (far legs a bit darker, in shadow).
- Frames 1-8 = first half of the stride, frames 9-16 = second half, same stride length.
- The body and head bob slightly, the tail sways gently.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV13 – PROWLER (chapter 8) – ATTACK – 1536x1024 – ref `art/ref/MV13_prowler_ref.jpg`
```
#MV13 – PROWLER – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a blue sea beast like a shark on four clawed legs, a big dorsal fin and shark tail, glowing cyan stripes, sharp teeth, small water bubbles around it. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster crouches back, then LUNGES forward (left) with the jaws wide open and BITES, a splash of water at the impact.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV14 – FROST WOLF (chapter 6) – WALK – 1536x1024 – ref `art/ref/MV14_wolf_ref.jpg`
```
#MV14 – FROST WOLF – WALK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a white wolf with ice-blue spiky fur, a blue icy mane and tail, glowing blue eyes. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: four-legged WALK cycle IN PLACE (no forward travel), toward the LEFT.
- Real four-legged gait: front-near leg and back-far leg move together, then the other pair; ALL FOUR legs visible in every frame (far legs a bit darker, in shadow).
- Frames 1-8 = first half of the stride, frames 9-16 = second half, same stride length.
- The body and head bob slightly, the tail sways gently.
- Every frame is a different pose. Frame 16 flows smoothly into frame 1 (seamless loop).
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```

## #MV15 – FROST WOLF (chapter 6) – ATTACK – 1536x1024 – ref `art/ref/MV15_wolf_ref.jpg`
```
#MV15 – FROST WOLF – ATTACK – 16 frames sprite sheet. Eternal Ascent.
Style: glossy painted 2D mobile RPG art, chibi-fantasy proportions, clean dark outlines, soft cel shading, dark fantasy – EXACTLY like the attached reference (same colors, same details, same size in every frame).
The attached image = the monster: a white wolf with ice-blue spiky fur, a blue icy mane and tail, glowing blue eyes. Do NOT redesign it. The small numbered frames at the bottom of the reference only show the idea of the motion – draw 16 NEW clean frames.
Create ONE sprite sheet, size 1536x1024: a 4x4 grid = 16 frames, all cells the same size (384x256), read left to right, top to bottom.
Animation: ATTACK, toward the LEFT, then back to the starting stance. The monster crouches low, then LEAPS a little forward (left) and BITES, a puff of frost at the impact.
- 1-2: idle stance (same as the reference). 3-6: SLOW wind-up / anticipation (pulls back, gathers force).
- 7: fast strike. 8: IMPACT (the strongest pose, the weapon / jaws / fist fully forward). 9-10: short hold of the impact pose.
- 11-16: slow recovery back to the stance of frame 1. Small changes between frames (smooth motion).
- Keep the monster in the same place (only the body leans forward); big effects stay small – they are added by the game.
Rules for EVERY cell: ONE still image, NOT a GIF. Flat pure green #00FF00 background. The monster faces LEFT, pure side view, same camera, same scale and same size in all 16 frames, feet on the SAME ground line near the bottom of each cell, body centered at the same point, fully inside the cell with a small margin. Every frame is a clean, sharp, fully drawn pose (no motion blur, no ghost copies, no transparent double limbs). No text, no numbers, no cell lines, no ground, no shadow.
```
