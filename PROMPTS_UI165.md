# Pozele pentru ce s-a făcut din cod în v0.165.0 (sugestiile Discord)

Marius (2 dec): „ce ai făcut din cod – trebuie să păstrăm aceeași temă, nu să avem multe chestii diferite. Butoane etc. la fel peste tot.”
Același stil ca paginile #R4 / #R6 (piatră mov-negru, metal închis, ramă aurie, gemuri roșii mici, rune mov) – plăcile GOALE, textul îl pune codul.
Un prompt odată, pe rând.

## Lista (ordinea)
1. ✅ **#SS1 pagina SELECT STAGE** (pe tot ecranul) – primit 2 dec → ✅✅ v0.166.0 în joc – referința `art/ref/SS1_stage_select_ref.jpg` (`tools/make_ref_stage.py`)
2. ⏳ **#SS2 butoanele de etapă + săgețile rotunde** (pe verde): pătratul de etapă în 5 stări (trecută, curentă, următoarea, blocată cu lacăt, BOSS) + butonul rotund ◀ / ▶ + placa selectorului „MINE LV.” – folosite și în SELECT STAGE, și în Resource Dungeon.
3. **#T1 tutorialul** (pe verde): fereastra de explicație, mânuța care arată, butonul SKIP.
4. **#PC1 rama de PC** (pe verde, interiorul verde = jocul): rama aurie de telefon + fundalul lateral.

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
