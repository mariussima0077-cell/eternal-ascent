# Pozele pentru ce s-a făcut din cod în v0.165.0 (sugestiile Discord)

Marius (2 dec): „ce ai făcut din cod – trebuie să păstrăm aceeași temă, nu să avem multe chestii diferite. Butoane etc. la fel peste tot.”
Același stil ca paginile #R4 / #R6 (piatră mov-negru, metal închis, ramă aurie, gemuri roșii mici, rune mov) – plăcile GOALE, textul îl pune codul.
Un prompt odată, pe rând.

## Lista (ordinea)
1. ⏳ **#SS1 pagina SELECT STAGE** (pe tot ecranul) – TRIMIS 2 dec – referința `art/ref/SS1_stage_select_ref.jpg` (`tools/make_ref_stage.py`)
2. **#SS2 butoanele de etapă + săgețile rotunde** (pe verde): pătratul de etapă în 5 stări (trecută, curentă, următoarea, blocată cu lacăt, BOSS) + butonul rotund ◀ / ▶ + placa selectorului „MINE LV.” – folosite și în SELECT STAGE, și în Resource Dungeon.
3. **#T1 tutorialul** (pe verde): fereastra de explicație, mânuța care arată, butonul SKIP.
4. **#PC1 rama de PC** (pe verde, interiorul verde = jocul): rama aurie de telefon + fundalul lateral.

## #SS1 – PAGINA SELECT STAGE pe tot ecranul
1024x1536, pagina = ecran de telefon ~708x1536 în mijloc, margini negre (se taie). Înlocuiește `.ss` din cod: titlu, X, placa capitolului cu 2 butoane rotunde, fereastra mare cu etapele (grila 5 coloane din cod), placa de explicație, butonul auriu CONTINUE.
```
#SS1 SELECT STAGE PAGE – Eternal Ascent. Mobile game UI full-screen background, follow the attached layout sketch exactly (same plates, same positions). Image size 1024x1536, but the page itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside it are plain pure black #000000 (they will be cut). The page fills its whole tall area from top to bottom.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing purple runes, exactly the same style as the other pages of this game, matching a chibi knight hero in black-gold armor with a red cape. Top: wide ornate title plate with a small old map / scroll emblem, small round X close button on its right. Under it: a wide rounded chapter plate with one round gold button at each end. Then a very big dark window for the stage grid (dark, almost plain inside so the stage buttons are easy to see). Under it: a thin wide empty plate. At the bottom: a big gold button.
IMPORTANT: ALL plates and buttons EMPTY – no text, no numbers, no letters, no arrows, no icons (the game adds them). Clean edges, high detail, no watermark.
```
