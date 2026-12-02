# Pozele pentru ce s-a făcut din cod în v0.165.0 (sugestiile Discord)

Marius (2 dec): „ce ai făcut din cod – trebuie să păstrăm aceeași temă, nu să avem multe chestii diferite. Butoane etc. la fel peste tot.”
Același stil ca paginile #R4 / #R6 (piatră mov-negru, metal închis, ramă aurie, gemuri roșii mici, rune mov) – plăcile GOALE, textul îl pune codul.
Un prompt odată, pe rând.

## Lista (ordinea)
1. ✅ **#SS1 pagina SELECT STAGE** (pe tot ecranul) – primit 2 dec → ✅✅ v0.166.0 în joc – referința `art/ref/SS1_stage_select_ref.jpg` (`tools/make_ref_stage.py`)
2. ✅ **#SS2 butoanele de etapă + săgețile rotunde** (pe verde): pătratul de etapă în 5 stări (trecută, curentă, următoarea, blocată cu lacăt, BOSS) + butonul rotund ◀ / ▶ + placa selectorului „MINE LV.” – folosite și în SELECT STAGE, și în Resource Dungeon.
3. ✅ **#T1 tutorialul** (pe verde): fereastra de explicație, mânuța care arată, butonul SKIP.
4. ✅ **#PC1 rama de PC** – **TOATE 4 GATA** (pe verde, interiorul verde = jocul): rama aurie de telefon + fundalul lateral.

## #SS1 – PAGINA SELECT STAGE pe tot ecranul
1024x1536, pagina = ecran de telefon ~708x1536 în mijloc, margini negre (se taie). Înlocuiește `.ss` din cod: titlu, X, placa capitolului cu 2 butoane rotunde, fereastra mare cu etapele (grila 5 coloane din cod), placa de explicație, butonul auriu CONTINUE.
```
#SS1 SELECT STAGE PAGE – Eternal Ascent. Mobile game UI full-screen background, follow the attached layout sketch exactly (same plates, same positions). Image size 1024x1536, but the page itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside it are plain pure black #000000 (they will be cut). The page fills its whole tall area from top to bottom.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game, matching a chibi knight hero in black-gold armor with a red cape. Top: wide ornate title plate with a small old map / scroll emblem, small round X close button on its right. Under it: a wide rounded chapter plate with one round gold button at each end. Then a very big dark window for the stage grid (dark, almost plain inside so the stage buttons are easy to see). Under it: a thin wide empty plate. At the bottom: a big gold button.
IMPORTANT: ALL plates and buttons EMPTY – no text, no numbers, no letters, no arrows, no icons (the game adds them). Clean edges, high detail, no watermark.
```

✅ #SS1 primit (`art/res/SS1_stage_select.png`, tăiat x 152–873 → `assets/ui/ss_bg.webp` 721×1536). **v0.166.0:** pagina SELECT STAGE pe poză (`.ss`, pozițiile în % din poză, blocul CSS „v0.166 (#SS1)”): titlul, X, CHAPTER + titlul capitolului între butoanele rotunde aurii (◀ ▶ din cod), grila etapelor în fereastra mare, explicația, CONTINUE pe butonul auriu. Pătratele etapelor încă din cod → #SS2.

## #SS2 – BUTOANELE DE ETAPĂ + PLACA SELECTORULUI (TRIMIS 2 dec) – referința `art/ref/SS2_stage_buttons_ref.jpg` (`tools/make_ref_ss2.py`)
1024x1024 pe verde. 5 pătrate de etapă (trecută, curentă, următoarea, blocată cu lacăt, BOSS) + placa „MINE LV.” cu 2 butoane rotunde aurii (Resource Dungeon).
```
#SS2 STAGE BUTTONS + SELECTOR PLATE – Eternal Ascent. Mobile game UI sprite sheet, 1024x1024, follow the attached layout sketch exactly (same items, same positions, same sizes). Pure flat green #00FF00 background everywhere around the items; the items themselves fully opaque, no shadow on the green.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game (matching a chibi knight hero in black-gold armor with a red cape).
Top row, 5 square stage buttons with rounded corners, same size, dark inside: 1 = gold rim (stage beaten); 2 = bright purple glowing inside with a shining gold rim (current stage); 3 = gold rim with a soft green magic glow around it (next stage to beat); 4 = dark dull iron rim, darker inside, with ONE small closed padlock in the middle (locked); 5 = blood-red and gold rim with a small horned skull at the top edge (boss stage).
Under them: 6 = one wide rounded selector plate (dark purple stone with gold frame), with one round gold button at each end, the middle empty.
IMPORTANT: no text, no numbers, no letters, no arrows (the game adds them); only the padlock on button 4 and the small skull on button 5. Clean edges, high detail, no watermark.
```

✅ #SS2 primit (`art/res/SS2_stage_buttons.png`, verdele scos cu `key()` din `cut_free.py` (MON=1), celule fixe 244×284 în jurul centrelor x 147/387/627/867/1111 → `assets/ui/ss_done|ss_cur|ss_next|ss_lock|ss_boss.webp` 183×213; placa → `ss_sel.webp` 800×200). **v0.168.0:** pătratele din SELECT STAGE pe poze (trecută / curentă / următoarea (+ strălucire verde din CSS, verdele pictat s-a pierdut la decupare) / blocată / BOSS; boss blocat = boss estompat) + selectorul MINE LV. din Resource Dungeon pe placa nouă (◀ ▶ pe cercurile aurii).

## #T1 – TUTORIALUL (TRIMIS 2 dec) – referința `art/ref/T1_tutorial_ref.jpg` (`tools/make_ref_t1.py`)
1024x1024 pe verde: fereastra de explicație (cu plăcuța de titlu), mânuța care arată în sus, butonul SKIP.
```
#T1 TUTORIAL PIECES – Eternal Ascent. Mobile game UI sprite sheet, 1024x1024, follow the attached layout sketch exactly (same items, same positions, same sizes). Pure flat green #00FF00 background everywhere around the items; the items themselves fully opaque, no shadow on the green.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game (matching a chibi knight hero in black-gold armor with a red cape).
1 = a wide dialog window: dark purple stone inside, ornate gold frame with small red gems, with a small ornate gold title plate sitting on its top edge; the inside almost plain so text is easy to read.
2 = a pointing hand in a black-and-gold knight gauntlet, index finger pointing straight UP, glossy, clear outline.
3 = a small rounded dark button with a gold rim (pill shape).
IMPORTANT: no text, no numbers, no letters, no icons on the window and the buttons (the game adds the text). Clean edges, high detail, no watermark.
```

✅ #T1 primit (`art/res/T1_tutorial.png`). ChatGPT a pus mânuța pe un cartonaș → mânuța decupată din fundalul mov (pixelii mov = fundal, cea mai mare bucată rămasă) → `assets/ui/tut_hand.webp` 96×190; fereastra → `tut_box.webp` 800×422, SKIP → `tut_skip.webp` 240×81 (verdele scos). **v0.170.0:** tutorialul pe poze: „1 / 7” în plăcuța de sus, titlul + textul în fereastră, mânuța de metal (întoarsă când butonul e jos), SKIP pe butonul nou (blocul CSS „v0.169 (#T1)”).

## #PC1 – RAMA DE PC (TRIMIS 2 dec) – referința `art/ref/PC1_frame_ref.jpg` (`tools/make_ref_pc1.py`)
1024x1024, interiorul verde. Se folosește ca „9-slice” (`border-image`): colțurile rămân, laturile se întind pe înălțimea ecranului (rama e 9:19,5, ChatGPT nu face poze așa înalte).
```
#PC1 GAME FRAME – Eternal Ascent. Square ornate frame, 1024x1024, follow the attached layout sketch exactly. The INSIDE of the frame is pure flat green #00FF00 and everything outside the frame is also pure flat green #00FF00.
Style: dark fantasy RPG UI, polished glossy 2D game art, dark metal and deep purple-black stone with thick gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game (matching a chibi knight hero in black-gold armor with a red cape).
The frame border has the SAME thickness all around (about 90 px). The 4 corners are richly decorated and all 4 alike (gold filigree with a red gem). In the middle of the top border and of the bottom border: one small red diamond gem. Between the corners the border is SIMPLE and uniform (plain gold-trimmed dark metal), so it can be stretched.
IMPORTANT: no text, no letters, no icons. Clean straight edges, high detail, no watermark.
```

✅ #PC1 primit (`art/res/PC1_frame.png`). Verdele scos, rama recompusă la 9:19,5 (1179×2554 → `assets/ui/pc_frame.webp` 560×1213): cele 4 colțuri (300 px) + piatra din mijloc sus/jos neatinse, laturile simple întinse. **v0.171.0:** `frame.html` folosește rama ca strat peste joc (`.frame::after`), jocul în interior (`padding` 8,2 % din lățime). **Toate elementele făcute din cod în v0.165 au acum pozele lui Marius.**

## #PF1 – FEREASTRA PROFILE (✅ primit 2 dec) – referința `art/ref/PF1_profile_ref.jpg` (`tools/make_ref_pf1.py`)
Discord (Sisyphus): apăsând pe avatar apărea pagina veche, goală (poza `profile_bg` ștearsă în v0.129). **v0.180.0:** PROFILE refăcut din cod în aceeași temă (avatar, numele cu RENAME ✎ – numele se poate schimba, Level / Power / Best stage, MUSIC, SETTINGS, TITLE SCREEN, RESET PROGRESS). Poza #PF1 îl înlocuiește.
```
#PF1 PROFILE WINDOW – Eternal Ascent. Mobile game UI popup window, 1024x1536, follow the attached layout sketch exactly (same plates, same positions). Pure flat green #00FF00 background AROUND the window (outside it), the window itself fully opaque.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frame with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game (matching a chibi knight hero in black-gold armor with a red cape). Inside the window: an ornate title plate at the top with a small round red X button on its right; under it a big ornate ROUND gold portrait frame whose inside is pure green #00FF00 (the hero face is added by code); a wide rounded name plate with a small round gold button at its right end; a row of 3 small plates; one wide empty row plate; two wide dark buttons with gold rims; one wide dark-red button with a gold rim at the bottom.
IMPORTANT: ALL plates and buttons EMPTY – no text, no numbers, no letters, no icons; the inside of the round portrait frame is pure green. Clean edges, high detail, no watermark.
```

✅ #PF1 primit (`art/res/PF1_profile.png`, verdele scos, și gaura portretului e transparentă → `assets/ui/pf_bg.webp` 923×1500). **v0.181.0:** PROFILE pe poză (blocul CSS „v0.181 (#PF1)”): titlul, X pe butonul roșu, fața eroului (`av_hero`) în spatele ramei rotunde, numele + ✎ pe butonul auriu, Level / Power / Best stage în cele 3 plăci, MUSIC, SETTINGS, TITLE SCREEN, RESET PROGRESS (roșu, două atingeri).

## #RB1 – BADGE-URILE DE RANG (promotion) (✅ primit 2 dec) – referința `art/ref/RB1_rank_badges_ref.jpg` (`tools/make_ref_rb1.py`)
Marius (2 dec): „promotion schimbă numele – să fie separat de numele nostru, cu niște badge cu animații”. **v0.183.0:** numele jucătorului nu mai e clasa (fără nume ales = „Hero”); clasa = RANG, badge `rkBadge()` lângă nume (bara de sus – doar scutul; pagina eroului „LV.x + badge + KNIGHT”; PROFILE sub portret), 5 trepte de culoare (bronz, argint, aur, dragon roșu, celest) × 3 stele, luciu care trece peste scut, treptele 4-5 pulsează; la PROMOTE animația „PROMOTED!” (raze care se rotesc, badge-ul mare sare). Badge-urile sunt deocamdată din cod → pozele #RB1.
1024x1536 pe verde, 15 badge-uri (3 pe rând × 5 rânduri), fiecare treaptă = un rând.
```
#RB1 RANK BADGES – Eternal Ascent. Game UI icon sheet, 1024x1536, follow the attached layout sketch exactly: 15 rank badges, 3 per row, 5 rows, same positions; each badge a little bigger and richer than the one before it. Pure flat green #00FF00 background everywhere around the badges, the badges fully opaque, no shadow on the green.
Style: dark fantasy RPG, polished glossy 2D game art, ornate heraldic shield emblems with a dragon motif, exactly the same style as the other UI of this game (deep purple-black, gold trim, red gems; matching a chibi knight hero in black-gold armor with a red cape).
Row 1 BRONZE (worn bronze shields: 1 plain, 2 with a small sword, 3 with crossed swords). Row 2 SILVER (polished silver shields with a small dragon head, growing wings at the sides). Row 3 GOLD (shining gold shields with red gems and a dragon crest, bigger wings). Row 4 CRIMSON DRAGON (blood-red and black dragon-scale shields with gold horns, fiery glow). Row 5 CELESTIAL (white-gold and violet shields with glowing purple crystals, halo and big radiant wings; the last one is the most epic, with a crown).
IMPORTANT: no text, no letters, no numbers on the badges. Clean edges, high detail, no watermark.
```

✅ #RB1 primit (`art/res/RB1_rank_badges.png`). Verdele scos, fiecare badge tăiat după coloanele lui (aripile lungi), pus pe pătrat → `assets/ui/rank/rk1..rk15.webp` 192×192. **v0.185.0:** badge-urile din cod înlocuite cu pozele (`--rk` pe `.rkb-ic`), luciul trece doar peste badge (mască = aceeași poză), treptele 4-5 pulsează în continuare; în animația PROMOTED! badge-ul mare.

## #ST1 – FEREASTRA SETTINGS (TRIMIS 2 dec) – referința `art/ref/ST1_settings_ref.jpg` (`tools/make_ref_st1.py`)
Marius (2 dec): „pagina de Settings trebuie alta, nu din cod” + „scoate MUSIC din pagina nouă (PROFILE), apare deja la Settings”. **v0.186.0:** rândul MUSIC scos din PROFILE – placa lui tăiată din poză (`assets/ui/pf_bg2.webp` 923×1366, originalul în `art/res/pf_bg_v181.webp`), pozițiile mutate. SETTINGS e încă pagina veche din cod → poza #ST1.
Plan după poză: titlul + X, panglica SOUND (MUSIC ⏻, VOLUME slider, SOUND EFFECTS ⏻), panglica GRAPHICS (FPS 30/60/90/120/MAX, QUALITY LOW/MEDIUM/HIGH, CHARACTERS SMOOTH/SHARP), apoi ANIMATIONS, SCREEN SHAKE, DAMAGE NUMBERS, SHOW FPS ⏻. Apoi #ST2: întrerupătorul ON/OFF + butonul ales / neales + bila sliderului.
```
#ST1 SETTINGS WINDOW – Eternal Ascent. Mobile game UI popup window, 1024x1536, follow the attached layout sketch exactly (same plates, same positions, same sizes). Pure flat green #00FF00 background AROUND the window (outside it), the window itself fully opaque.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frame with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game (matching a chibi knight hero in black-gold armor with a red cape). Inside the window: an ornate title plate at the top with a small round red X button on its right; a small dark-red ribbon banner; 3 wide row plates (the 1st and 3rd with a small dark recessed pill-shaped socket at the right end, the 2nd with a long thin dark recessed groove on its right half); a second small dark-red ribbon banner; 3 taller plates, each with a row of small dark recessed button sockets in its lower half (5 sockets, then 3, then 2); 4 more wide row plates, each with the small dark recessed pill-shaped socket at the right end.
IMPORTANT: ALL plates, ribbons, sockets and buttons EMPTY – no text, no numbers, no letters, no icons, no switches or knobs inside the sockets. Clean edges, high detail, no watermark.
```

✅ #ST1 primit (`art/res/ST1_settings.png`, verdele scos → `assets/ui/st_bg.webp` 944×1518). **v0.188.0:** SETTINGS pe poză (blocul CSS „v0.187 (#ST1)”, `openSettings` nou, aceleași setări). Întrerupătoarele, butonul ales și sliderul încă din cod → #ST2. DEVELOPER BUTTONS = 5 atingeri pe titlul SETTINGS.

## #ST2 – PIESELE SETTINGS (TRIMIS 2 dec) – referința `art/ref/ST2_settings_parts_ref.jpg` (`tools/make_ref_st2.py`)
1024x1024 pe verde: (1) umplutura ON a întrerupătorului (pastilă mov luminoasă 2,5:1), (2) bila aurie, (3) placa butonului ales (5:1), (4) bara plină a sliderului.
```
#ST2 SETTINGS PARTS – Eternal Ascent. Game UI parts sheet, 1024x1024, follow the attached layout sketch exactly (same 4 parts, same positions, same shapes and proportions). Pure flat green #00FF00 background everywhere around the parts, the parts fully opaque, no shadow on the green.
Style: dark fantasy RPG UI, polished glossy 2D game art, exactly the same style as the other pages of this game (deep purple-black stone, gold trim, red gems, glowing purple runes; matching a chibi knight hero in black-gold armor with a red cape).
Parts: (1) a glowing purple-violet magic pill shape (switch ON fill), thin gold edge, soft inner glow; (2) a round polished gold knob with a small red gem in the center; (3) a wide rounded glowing purple button plate with a thin bright gold rim (the SELECTED option); (4) a long thin glowing purple-violet energy bar with rounded ends (slider fill).
IMPORTANT: no text, no letters, no numbers, no icons. Clean edges, high detail, no watermark.
```

✅ #ST2 primit (`art/res/ST2_settings_parts.png` → `assets/ui/st_on.webp`, `st_knob.webp`, `st_sel.webp`, `st_bar.webp`). **v0.190.0:** întrerupătoarele (umplutura ON + bila), butonul ales (border-image, colțurile păstrate) și sliderul (bara tăiată după volum + bila) pe poze. **SETTINGS gata complet, fără nimic desenat din cod.**

## #CP1 – FEREASTRA COMPARE (✅ primit 2 dec) – referința `art/ref/CP1_compare_ref.jpg` (`tools/make_ref_cp1.py`)
Discord (Sisyphus): comparație înainte de EQUIP. **v0.192.0:** COMPARE pe poza ferestrei itemului (`is_bg2`) + ștampila EQUIPPED! din cod → poza #CP1 (fereastra proprie + ștampila).
1024x1536 pe verde: titlul, rama mare a itemului NOU (verde înăuntru) + eticheta aurie NEW, placa info cu linia și pătratul mic (itemul echipat), tabelul cu 7 dungi (antet + HP, ATK, DEF, CRIT, CRIT DMG, SPEED), placa POWER (fanta luminoasă + pastila mică), butonul auriu EQUIP, cel întunecat CANCEL, jos ștampila separată.
```
#CP1 COMPARE WINDOW – Eternal Ascent. Mobile game UI popup window, 1024x1536, follow the attached layout sketch exactly (same plates, same positions, same sizes). Pure flat green #00FF00 background AROUND the window (outside it), the window itself fully opaque.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frame with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game (matching a chibi knight hero in black-gold armor with a red cape). Inside the window: an ornate title plate at the top; on the left a BIG ornate square gold item frame whose inside is pure green #00FF00 (the item is added by code), with a small shiny gold tag under it; on the right a dark info plate with a thin gold divider line across its middle and, under the line on the left, a SMALL square gold frame whose inside is pure green #00FF00; under them a big dark table plate with 7 thin horizontal row stripes (alternating slightly lighter and darker purple, very subtle); then a power plate with a wide dark recessed glowing slot in the center and a small dark pill under it; at the bottom a big glossy GOLD button on the left and a big dark purple button with a gold rim on the right; under the buttons a separate ornate gold seal / stamp plate with red gems and a magic glow (used as an "EQUIPPED" stamp).
IMPORTANT: ALL plates, buttons, the tag and the stamp EMPTY – no text, no numbers, no letters, no icons; the insides of the two square frames are pure green. Clean edges, high detail, no watermark.
```

✅ #CP1 primit (`art/res/CP1_compare.png`). Verdele scos (și cele 2 rame de item = transparente) → `assets/ui/cp_bg.webp` 956×1523; ștampila de jos decupată (mască aur/roșu) → `assets/ui/cp_stamp.webp` 533×178. **v0.193.0:** COMPARE pe poză (blocul CSS „v0.193 (#CP1)”): COMPARE în placa de sus, itemul NOU în rama mare (fără rama de raritate peste ea, strălucirea în culoarea rarității rămâne), NEW pe eticheta aurie, numele + raritatea sus, ECHIPAT ACUM sub linie cu iconița în pătratul mic, tabelul pe cele 7 dungi, POWER în fanta luminoasă + diferența în pastilă, EQUIP / CANCEL pe butoane, „OLD ITEM GOES BACK TO THE BAG” în placa roșie; la EQUIP ștampila (poza) „EQUIPPED!” intră peste tabel. **COMPARE gata, nimic desenat din cod.**
