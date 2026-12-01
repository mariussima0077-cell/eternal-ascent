# Echipamentul Eternal Ascent – ramele de grad (1 dec 2026)

Cerut de Marius (1 dec): „pentru Eternal avem nevoie de prompturi pentru cadrele de grad pentru echipamente”.
Ramele vechi `fr_*` au fost scoase în v0.128.0; acum raritatea = doar marginea colorată din cod (`.ibox`).
Gradele din joc (`RAR` în index.html): Normal · Rare · Epic · Legendary · Mythic · Ascended · Transcendent (Limited nu mai e folosit – Login scos).
În joc rama stă PESTE iconița itemului (`.ibox .ifr`, iconița = 72 % din cutie) → interiorul ramei trebuie să fie GOL (verde → transparent).

## #G1 – RARITY FRAMES (trimis 1 dec) – referință `art/ref/G1_rarity_frames_ref.jpg` (`tools/make_ref_rarity_frames.py`)
1536x1024, 4×2 celule de 384×512, rama pătrată ~310 px în partea de sus a fiecărei celule, interiorul VERDE. Celula 8 = slot gol (BAG / sloturile goale).
```
#G1 RARITY FRAMES – Eternal Ascent. Mobile game UI item frame sheet, glossy painted dark-fantasy RPG style, exactly the same style as the hero page in the attached reference (deep purple-black stone and dark metal, gold trim, small gems, glowing runes).
Size 1536x1024, flat pure green #00FF00 background, 4 columns x 2 rows = 8 cells, each cell 384x512, follow the attached sketch exactly: one SQUARE item frame with slightly rounded corners in each cell, about 310x310 px, same size and same position in every cell, every frame fully inside its cell. Do NOT draw the cell lines and do NOT write the labels.
The INSIDE of every frame is EMPTY pure flat green #00FF00 (an item icon is placed inside by the game) – the frame border is about 22-28 px thick, ornaments only on the border and the corners, never covering the center.
Each frame is more ornate and more precious than the one before:
1 NORMAL – plain worn grey iron frame, simple, no gems.
2 RARE – polished steel frame with blue enamel and one small blue gem on top.
3 EPIC – dark metal frame with purple enamel, small purple gems on top and bottom, faint purple glow.
4 LEGENDARY – rich gold frame with orange-gold glow, ornate gold corners, a bigger amber gem on top.
5 MYTHIC – black-and-gold frame with crimson red glow, small dragon-scale corners, red gems on all 4 corners, tiny embers.
6 ASCENDED – white-gold frame with small angel wings on the top corners, glowing magenta-pink crystals on the corners, soft pink light rays.
7 TRANSCENDENT – the most magnificent: celestial gold frame with a shimmering prismatic rainbow edge (cyan, pink, gold), star-shaped crystals on all 4 corners, a small glowing crown on top, sparkles of light.
8 EMPTY SLOT – very simple dark bronze frame, slightly faded, no glow, no gems (marks an empty bag slot).
No text, no letters, no numbers, no item inside the frames, no shadow on the background, crisp clean edges, high detail, no watermark.
```

✅ Poza #G1 primită (`art/gear/G1_rarity_frames.png`) → `tools/cut_rarity_frames.py` → `assets/ui/fr_0..6.webp` (Normal..Transcendent, 256×256) + `fr_e.webp` (slotul gol, încă nefolosit – pentru pagina BAG nouă). Gaura fiecărei rame e pusă la 22 %–78 % din poză, deci toate ramele se aliniază la fel.
✅✅ **v0.132.0: ramele noi în joc** – peste iconița itemului peste tot (`.ibox .ifr`, inset −26 %, blocul CSS „v0.132”): BAG (cutiile micșorate la 82 % ca ornamentele să încapă), fereastra itemului, drop-urile, sloturile paginii eroului (`.s3fr`, inset −12 %). `frameOf(r)` = r (Limited → Transcendent).

## v0.156.0 – echipamentul pe CAPITOLE (nu pe nivele)
Regula lui Marius: toate gradele pot cădea din capitolul 1, dar cel mai slab grad din capitolul 2 e mai tare decât cel mai bun din capitolul 1 (și tot așa). Formula în `rollItem` (comentariul „v0.156”).
