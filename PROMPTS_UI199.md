# Ultimele bucăți desenate din cod → pe poze (v0.199, 2 dec 2026)
Marius (2 dec): „verifică sistemele… dacă îmi trebuie poze îți faci singur… să nu mai fie nimic din cod”.
Ce mai era desenat din cod: rândurile cu socluri / orbs / bonds (Companion Gear), bara de nivel, cutiile skill-urilor (Lumi / Blade), bara FEED a dragonului, cercurile de culoare ale dragonului, sloturile sintezei.

## #UI5 – SMALL UI PLATES – 1536x1024 – referință `art/ref/UI5_plates_ref.jpg` (+ pagina jocului pentru stil)
```
#UI5 SMALL UI PLATES – Eternal Ascent. Generate an image. Mobile game UI pieces, glossy painted dark-fantasy RPG style, the same style as the attached game page (deep purple-black stone and dark metal, gold trim, small red gems). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch exactly for positions and sizes, green space between all pieces: 1 ROW PLATE – wide horizontal dark purple-black plate with a thin gold edge, small gem ornament only at the left and right ends, the long middle plain and even. 2 PROGRESS BAR FRAME – long thin rounded gold-rimmed bar, inside empty and very dark. 3 BAR FILL – long thin rounded glowing gold liquid-light bar, no frame. 4 BOX – square dark purple slot with a thin gold frame, small gold corner accents, inside plain dark. 5 SOCKET – round empty gem socket, gold ring with tiny prongs, inside dark hollow. 6 TAB DARK – small dark purple plate with thin gold frame. 7 TAB GOLD – small shiny polished gold plate. All pieces empty: no text, no letters, no numbers, no icons, crisp clean edges, high detail, no watermark.
```

## #UI6 – ROUND BUTTONS – 1536x1024 – referință `art/ref/UI6_round_ref.jpg` (+ pagina jocului pentru stil)
```
#UI6 ROUND BUTTONS – Eternal Ascent. Generate an image. Mobile game UI buttons, glossy painted dark-fantasy RPG style, the same style as the attached game page (gold trim, red gems, deep purple). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch for positions and sizes (each about 500x500 px, centered, green space around): 1 CLOSE BUTTON – round glossy crimson-red gem button with a thick ornate gold rim and a bold carved white-gold X symbol in the center. 2 RING – an empty round ornate gold-and-dark-metal ring frame with four tiny red gems at top, bottom, left and right; the whole inside of the ring is flat pure green #00FF00 (hollow, a picture will go inside). No text, no letters, no numbers, crisp clean edges, high detail, no watermark.
```

## ✅ Rezultat (2 dec, v0.199.0)
Ambele primite din prima (`art/ui199/`), tăiate cu `tools/cut_ui199.py` → `assets/ui/ui199/`: `row, bar, fill, box, socket, tab_dark, tab_gold, close, ring` (.webp).
În joc (blocurile CSS „v0.199”): rândurile Soul Orbs / socluri / FEED dragon = `row` (9-slice), bond-urile + cutiile Lumi/Blade + sloturile sintezei = `box`, bara de nivel = `bar` + `fill`, cercurile de culoare ale dragonului = `socket`, taburile de grad din sinteză = `tab_dark` / `tab_gold`, toate butoanele rotunde ✕ (`.xbtn`, `.cg-px`) = `close`, butoanele rotunde GEAR / LUMI / BLADE = `ring`.

## #UI7 – SMALL ICONS – 1536x1024 – referință `art/ref/UI7_icons_ref.jpg` (+ pagina jocului pentru stil)
```
#UI7 SMALL ICONS – Eternal Ascent. Generate an image. Mobile game UI icons, glossy painted dark-fantasy RPG style, the same style as the attached game page (polished gold, red gems, deep purple). Size 1536x1024, flat pure green #00FF00 background, follow the attached sketch: 4 separate icons in one row, each about 300x300 px, centered, lots of green space between them, simple bold readable shapes with a dark outline: 1 PADLOCK – a closed ornate gold padlock with a small red gem. 2 CHECK – a bold glossy green check mark with a thin gold edge. 3 LIGHTNING – a bold golden lightning bolt with a soft glow. 4 EQUIPPED BADGE – a small round gold medallion with a red gem center and a tiny laurel. No text, no letters, no numbers, crisp clean edges, high detail, no watermark.
```
✅ v0.202.0: primit din prima → `assets/ui/ui199/lock, check, bolt, eqb` (96×96). Înlocuiesc simbolurile 🔒 ✓ ⚡ și insigna „E”: Companion Gear (lacăt, echipat), butonul LOCK, Pet Skills, Lumi, Pets (bifele EVOLVE, forma curentă = medalionul, formele viitoare = soclul), Drone, Compare (POWER), fereastra obiectului (Type = iconița slotului, Rarity = rama, Chapter = cartea, Power = fulgerul).
