# Drona Eternal Ascent – refăcută de la zero (1 dec 2026)

Cerut de Marius (1 dec): „remake la dronă” – la fel ca petul (`PROMPTS_PET.md`): pagină, animații, atac, tot.
Metoda: întâi CONCEPT, apoi planșele pe rând, un prompt odată, poza de referință numerotată în `art/ref/`, pozele lui în `art/drone/`.

## Acum în joc (vechi)
- 4 forme (`DRONE_FORMS` în index.html): Arcane Sphere (Lv.1) → Arcane Drone (Lv.50) → Arcane Exemplar (Lv.100) → Arcane Overdrive (Lv.150), max Lv.300.
- Planșe `assets/drone1..4_sheet.webp` = 9 cadre pe un rând (plutire + tragere), animate în `droneStep` (forma 4 doar 6 cadre).
- Plutește în spatele eroului (`#droneW`, înălțime `--cellh × s`, s = .55 … .72), bob sus-jos din cod.
- Skilluri (`DRONE_SK`): ARCANE BOLT (la 2,2 s → 1,6 s, % din ATK pe monstrul din față + bond ATK), CHAIN SPARK (Lv.50: fiecare al 3-lea bolt sare pe încă 2), FOCUS LENS (Lv.100: crit), ARCANE OVERDRIVE (Lv.150: raza pe toți la 12 s, +25 % ult). Proiectilul `.dbolt` și raza `.dbeam` = desenate din CSS (de înlocuit cu pozele lui).
- Pagina DRONES (`renderDrones`, `drone_bg`), DRONE SKILLS (`openPanel` cu iconițe SVG `DSK_ICON`), poster NEW DRONE (`drone_poster`).

## Planul (schimbat 1 dec, Marius: „prima dată modificăm formele și pagina – remake total”)
#D1 cele 4 FORME noi într-o singură poză → #D2 fundalul paginii DRONES nou (remake total, gol, elementele puse din cod) → #D3 poster NEW DRONE → #D4 iconițele skillurilor → apoi animațiile forma 1: idle (plutire), atac ARCANE BOLT, proiectilul (negru), impactul pe monstru (negru), CHAIN SPARK → formele 2-4, raza OVERDRIVE.
Mecanica (damage, cooldown, niveluri) rămâne. Drona zboară → nu are „run”.

## #D1 – DRONE FORMS 1-4 (trimis 1 dec) – referință `art/ref/D1_drone_forms_ref.jpg` (`tools/make_ref_drone.py`)
Mărime: 1536x1024, 4 coloane de 384 px (o formă pe coloană), fond verde, toate spre DREAPTA. În joc drona are ~45-55 % din înălțimea eroului.
Stilul de bază (în toate prompturile): „small cute chibi magic-tech drone, polished silver-white metal body with gold trim, big glowing blue arcane eye-lens core in the front, crystal blade-fins (light-blue glass with gold frames), glowing blue energy ring, small blue glowing runes”.
✅ Poza #D1 primită (`art/drone/D1_drone_forms.png`) → `tools/cut_drone_forms.py` → `art/drone/form1..4.png` (transparente, bucățile rupte de la forma vecină scoase). Mărimi: 284×182, 340×314, 397×344, 463×494. **Referința pentru toate animațiile dronei** (forma 1 = `form1.png`). În joc încă nu (vin odată cu pagina / animațiile).

## #D2 – DRONE PAGE nouă (remake total, trimis 1 dec) – referință `art/ref/D2_drone_page_ref.jpg` (`tools/make_ref_drone_page.py`)
Mărime: 1024x1536 (portret). Pagina veche `assets/ui/drone_bg.webp` e 841×1870 (cu „MY DRONES 1/5” – greșit, avem o dronă cu 4 forme) → pagina nouă: titlu, X, vitrina mare cu piedestal (drona pusă din cod, săgeți < > pentru forme), rândul EVOLUȚIEI (4 sloturi rotunde unite), bara de nivel + statistici, panoul UPGRADE (cost + buton mare + MAX), panoul SKILLS (4 sloturi), contorul DRONE GEARS. Toate plăcile GOALE – textul, drona, iconițele le pune codul. Pe telefon: lățimea 100 %, ce rămâne sus/jos se completează din marginile pozei.
✅ Poza #D2 primită (`art/drone/D2_drone_page.png` → `assets/ui/drone_bg2.webp`, 1024×1535).
✅✅ **v0.86.0 (1 dec): drona nouă în joc** – cele 4 forme (`assets/drone_f1..4.webp`, o poză fiecare, plutirea din cod; în luptă `s` = .42/.58/.62/.74 × `--cellh`) + **pagina DRONES nouă** (`renderDrones`): titlul + stelele, vitrina cu drona pe piedestal (săgeți < >), rândul EVOLUȚIEI (cele 4 forme, apeși = le vezi, cele blocate negre cu Lv.), bara de nivel + ATK / BOLT, UPGRADE (Lv → Lv, cost în gears, butoanele UPGRADE/EVOLVE + MAX), SKILLS (4 rânduri, apeși = detaliile), DRONE GEARS, butonul DRONE HANGAR mutat jos. Planșele vechi `drone1..4_sheet.webp` și `drone_bg.webp` șterse.
Testat pe telefon 360 px (forma 1, forma 3 la EVOLVE, luptă cu toate 4 formele), 0 erori.

## Urmează: #D3 poster NEW DRONE (fereastra când se deblochează drona, acum `drone_poster.webp` vechi) → #D4 iconițele celor 4 skilluri (acum SVG din cod) → animațiile formei 1 (idle plutire, atac ARCANE BOLT, proiectil, impact).

## #D3 – NEW DRONE POSTER (trimis 1 dec) – referință `art/ref/D3_drone_poster_ref.jpg` (`tools/make_ref_drone_poster.py`)
Mărime: 1536x1024 (ca posterul vechi 960×640, 3:2). Aceeași așezare ca posterul vechi, dar cu dronele noi și nivelurile corecte (vechiul scria Lv.30/60/100 – greșit; corect Lv.1/50/100/150). În joc: fereastra NEW DRONE! (`droneUnlock`, `u-drone_poster`) → fișier nou `assets/ui/drone_poster2.webp`.
✅ Poza #D3 primită (`art/drone/D3_drone_poster.png` → `assets/ui/drone_poster2.webp`, 1152×768; textele corecte Lv.1/50/100/150). ✅✅ **v0.90.0:** posterul nou în fereastra NEW DRONE!, cel vechi șters.

## #D4 – DRONE SKILL ICONS (trimis 1 dec) – referință `art/ref/D4_drone_icons_ref.jpg` (`tools/make_ref_drone_icons.py`)
1024x1024, 2×2 iconițe de 512×512 pe verde, ramă rotundă aurie (ca iconițele petului #P8): 1 ARCANE BOLT, 2 CHAIN SPARK, 3 FOCUS LENS, 4 ARCANE OVERDRIVE. Înlocuiesc SVG-urile din cod (`DSK_ICON`) pe pagina DRONES și în DRONE SKILLS → `assets/ui/drone/dsk_bolt|chain|lens|beam.webp`.
✅ Poza #D4 primită (`art/drone/D4_drone_icons.png`, 1254×1254) → 2×2, verdele scos → `assets/ui/drone/dsk_bolt|chain|lens|beam.webp` (160×160). ✅✅ **v0.92.0:** iconițele noi pe pagina DRONES (rândurile SKILLS) și în fereastra DRONE SKILLS (`DSK_ICON` = pozele, nu mai sunt SVG).

# ANIMAȚIILE DRONEI (forma 1 întâi)
Ordinea: #D5 idle (plutire 8 cadre) → #D6 atac ARCANE BOLT (8 cadre, trage din ochi) → #D7 proiectilul bolt (negru) → #D8 impactul pe monstru (negru) → #D9 CHAIN SPARK (fulgerul, negru) → apoi formele 2-4 (+ raza OVERDRIVE la forma 4). Referințele: `tools/make_ref_drone_anim.py`.

## #D5 – DRONE IDLE (trimis 1 dec) – referință `art/ref/D5_drone_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond verde, spre DREAPTA, `form1.png` în cadrul 1; plutire ușoară, aripioarele de cristal vibrează, inelul se rotește, ochiul pulsează; 8 → 1 buclă.
✅ Poza #D5 primită (`art/drone/D5_drone_idle.png`) → `tools/cut_drone_idle.py` (grilă 4×2, plutirea păstrată, rândul 2 aliniat pe rândul 1) → `art/drone/f1_idle/0-7.png` + `assets/drone_f1_idle.webp` (8 cadre pe un rând, 308×244). ✅✅ **v0.93.0:** forma 1 plutește animat în luptă (`droneStep`, .11 s/cadru) și pe pagina DRONES (`droneSprite` cu `data-nf`). `DRONE_FORMS[0]`: `nf:8`, s .563, ph 268. Formele 2-4 = încă o poză fixă. `drone_f1.webp` șters.

## #D6 – DRONE ATTACK „ARCANE BOLT” (trimis 1 dec) – referință `art/ref/D6_drone_ref.jpg`
1536x1024, 4×2 cadre de 384×512, verde, spre DREAPTA: 1-3 ochiul se încarcă → 4 TRAGE (flash la ochi, mic recul înapoi) → 5-7 revine → 8 = ca 1. Doar flash-ul la ochi, proiectilul = #D7 separat. În joc: la fiecare bolt (`droneBolt`, clasa `fire`), cadrul 4 = pleacă proiectilul.
✅ Poza #D6 primită (`art/drone/D6_drone_attack.png`) → `tools/cut_drone_sheet.py` (idle + atac în aceeași cutie 336×244) → `art/drone/f1_idle/`, `art/drone/f1_atk/`, `assets/drone_f1.webp` (16 cadre: 0-7 idle, 8-15 atac). ✅✅ **v0.96.0:** la fiecare bolt drona face animația de tragere (.065 s/cadru), proiectilul pleacă la cadrul 4 (flash-ul) din ochi (`eye:[.8,.5]`); efectul CSS de recul `fire` nu mai e folosit la forma 1. `DRONE_FORMS[0]`: `nf:16, idle:8, atk:{a:8,n:8,shot:3}`.

## #D7 – ARCANE BOLT proiectilul (trimis 1 dec) – referință `art/ref/D7_drone_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond NEGRU, doar lumină: bolt spre DREAPTA (miez alb-albastru + coadă albastră), buclă de 8 cadre cât zboară. În joc: înlocuiește `.dbolt` (CSS), rotit spre monstru, negru → transparent.
✅ Poza #D7 primită (`art/drone/D7_drone_bolt.png`) → `tools/fx_bolt.py` (negru → transparent, miezul alb aliniat în același punct, ×0,5) → `assets/fx_dbolt.webp` (8 cadre 220×110, miezul la 175,55). ✅✅ **v0.97.0:** `.dbolt` = proiectilul lui Marius (lățime .8 × `--cellh`, rotit spre monstru, miezul în punctul de zbor, 8 cadre în buclă la .24 s), nu mai e linia CSS. La toate formele.

## #D8 – ARCANE BOLT impact pe monstru (trimis 1 dec) – referință `art/ref/D8_drone_ref.jpg` (`tools/make_ref_fx_black.py`)
1536x1024, 4×2 cadre de 384×512, fond NEGRU: 1 atinge → 2 flash → 3-4 explozie rotundă albastră + inel de rune + scântei → 5-7 se stinge → 8 aproape gol. În joc: pe monstru când ajunge boltul (ca MOON CLAW, `petFxOn`).
✅ Poza #D8 primită (`art/drone/D8_drone_impact.png`) → `tools/fx_black.py … 4 2 0.5` → `assets/fx_dhit.webp` (4×2 celule 192×256). ✅✅ **v0.98.0:** impactul pe monstru când ajunge boltul (`DHITFX`, `droneHitFx`, în punctul de lovire, înălțime .95 × monstrul, .05 s/cadru, ca lumină `screen`; grafică LOW = fără). La toate formele.

## #D9 – CHAIN SPARK fulgerul (trimis 1 dec) – referință `art/ref/D9_drone_ref.jpg`
1536x1024, 4×2 cadre de 384×512, fond NEGRU: fulger ORIZONTAL albastru-alb de la marginea STÂNGĂ la cea DREAPTĂ a celulei, la mijloc; 1-2 apare, 3-5 maxim, 6-8 se stinge. În joc: întins și rotit de la primul monstru la următorii 2 (forma 2+, fiecare al 3-lea bolt).
✅ Poza #D9 primită (`art/drone/D9_drone_chain.png`) → `tools/fx_chain.py` (bandă orizontală, capetele la margini, doar sus/jos estompat, ×0,5) → `assets/fx_dchain.webp` (8 cadre 192×150). ✅✅ **v0.99.0:** CHAIN SPARK = fulgerul lui Marius întins și rotit de la primul monstru la următorii 2 (`droneChainFx`, `.dchain`, .045 s/cadru, lumină `screen`), damage 60 % + impactul #D8 pe fiecare. Boltul zboară acum doar spre primul monstru.
**FORMA 1 GATA** (plutire, atac, proiectil, impact, chain).

## Formele 2-4 animate (aceeași metodă: idle + atac pe forma respectivă, cutie comună, `tools/cut_drone_sheet.py`)
## #D10 – ARCANE DRONE (forma 2) IDLE (trimis 1 dec) – referință `art/ref/D10_drone_ref.jpg` (`FORM=art/drone/form2.png tools/make_ref_drone_anim.py`)
✅ Poza #D10 primită (`art/drone/D10_drone2_idle.png`) → `tools/cut_drone_sheet.py assets/drone_f2.webp art/drone/f2 idle=…` (cutie 335×317) → `art/drone/f2_idle/`. ✅✅ **v0.102.0:** forma 2 plutește animat (`DRONE_FORMS[1]`: nf 8, s .586, ph 273). Când vine atacul: din nou `cut_drone_sheet.py … idle=… atk=…` (cutia comună) + `atk:{a:8,n:8,shot:3}`, `nf:16`.

## #D11 – ARCANE DRONE (forma 2) ATTACK (trimis 1 dec) – referință `art/ref/D11_drone_ref.jpg` (cadrul 1 = `art/drone/f2_idle/0.png`)
✅ Poza #D11 primită (`art/drone/D11_drone2_attack.png`) → `cut_drone_sheet.py … idle=D10 atk=D11` (cutie comună 354×317) → `art/drone/f2_atk/`, `assets/drone_f2.webp` (16 cadre). ✅✅ **v0.104.0:** forma 2 trage animat (`atk:{a:8,n:8,shot:3}`, `eye:[.7,.52]`). **FORMA 2 GATA.**

## #D12 – ARCANE EXEMPLAR (forma 3) IDLE (trimis 1 dec) – referință `art/ref/D12_drone_ref.jpg` (cadrul 1 = `form3.png`)
✅ Poza #D12 primită (`art/drone/D12_drone3_idle.png`) → `cut_drone_sheet.py assets/drone_f3.webp art/drone/f3 idle=…` (cutie 345×336). ✅✅ **v0.106.0:** forma 3 plutește animat (`DRONE_FORMS[2]`: nf 8, s .606, ph 293).

## #D13 – ARCANE EXEMPLAR (forma 3) ATTACK (trimis 1 dec) – referință `art/ref/D13_drone_ref.jpg` (cadrul 1 = `art/drone/f3_idle/0.png`)
✅ Poza #D13 primită (`art/drone/D13_drone3_attack.png`) → cutie comună 359×336, `assets/drone_f3.webp` (16 cadre). ✅✅ **v0.109.0:** forma 3 trage animat. **FORMA 3 GATA.**

## #D14 – ARCANE OVERDRIVE (forma 4) IDLE (trimis 1 dec) – referință `art/ref/D14_drone_ref.jpg` (cadrul 1 = `form4.png`)
✅ Poza #D14 primită (`art/drone/D14_drone4_idle.png`) → `cut_drone_sheet.py assets/drone_f4.webp art/drone/f4 idle=…` (cutie 375×411). ✅✅ **v0.113.0:** forma 4 plutește animat (`DRONE_FORMS[3]`: nf 8, s .616, ph 308).

## #D15 – ARCANE OVERDRIVE (forma 4) ATTACK (trimis 1 dec) – referință `art/ref/D15_drone_ref.jpg` (cadrul 1 = `art/drone/f4_idle/0.png`)
Apoi #D16: raza ARCANE OVERDRIVE (`droneBeam`, la 12 s pe toți monștrii, acum `.dbeam` CSS).
✅ Poza #D15 primită (`art/drone/D15_drone4_attack.png`) → cutie comună 388×411, `assets/drone_f4.webp` (16 cadre). ✅✅ **v0.115.0:** forma 4 trage animat. **TOATE CELE 4 FORME ANIMATE** (plutire + atac).

## #D16 – ARCANE OVERDRIVE raza (trimis 1 dec) – referință `art/ref/D16_drone_ref.jpg` (`tools/make_ref_drone_beam.py`)
1536x1024, **2 coloane × 4 rânduri, celule 768×256**, fond NEGRU: rază orizontală de la marginea STÂNGĂ (sursa, ochiul) la marginea DREAPTĂ; 1-2 pornește subțire, 3-5 plină cu inele de rune și scântei, 6-8 se subțiază și dispare. În joc înlocuiește `.dbeam` (`droneBeam`), întinsă de la ochi până la marginea ecranului.
✅ Poza #D16 primită (`art/drone/D16_drone_beam.png`) → `tools/fx_beam.py` (2×4, negru → transparent, doar sus/jos estompat, ×0,5) → `assets/fx_dbeam.webp` (8 cadre 384×128). ✅✅ **v0.118.0:** raza ARCANE OVERDRIVE = poza lui Marius (`.dbeam`, din ochiul dronei, ROTITĂ spre primul monstru și lungită până la marginea ecranului, 8 cadre în .64 s, lumină `screen`).

# ✅✅ DRONA REFĂCUTĂ COMPLET (1 dec 2026, v0.86 → v0.118.0)
Forme noi, pagina DRONES, posterul NEW DRONE, iconițele skillurilor, toate 4 formele animate (plutire + atac), proiectil, impact, CHAIN SPARK, raza OVERDRIVE.

## CE MAI AVEM DE FĂCUT LA DRONĂ (oprit aici la cererea lui Marius, 1 dec 05:40)
1. ~~**DRONE HANGAR**~~ ❌ SCOS (v0.124.0, Marius: „nu am nevoie”) (colecția de drone, butonul roșu de jos pe pagina DRONES, `openCp('drone')` / `cpscreen`) – încă în stilul vechi (iconițele `cd_storm`, `cd_aegis`, `cd_void`) → de refăcut ca pagina nouă (fundal + iconițe noi).
2. **Iconița din meniu** `assets/ui/mn_drones.webp` (Character › Drones) + `assets/ui/hero/hi_drones.webp` – desenul vechi al dronei → iconiță nouă cu forma 1 nouă.
3. **EXPEDITION GEAR** sub pagina DRONES (`egRender('drone')`, `.egw`) – secțiunea veche, nepotrivită cu fundalul nou → de verificat / refăcut.
4. **FOCUS LENS** (forma 3, crit) – nu are niciun efect vizual (e pasiv) → opțional: o mică sclipire pe lovituri critice ale dronei.
5. Mic: la forma 1 impactul apare puțin spre dreapta monstrului (punctul de lovire `t.x+w*.45`) → de reglat dacă deranjează.
6. Curățenie: `tools/cut_drone_idle.py` vechi (înlocuit de `tools/cut_drone_sheet.py`), poza `art/ref/D1_drone_concept_ref.jpg` nu mai există.

## #D17 – PAGINA DRONES PE TOT ECRANUL (✅ primit 2 dec → în joc) – referința `art/ref/D17_drone_page_ref.jpg` (`tools/make_ref_drone_page_tall.py`)
Marius (2 dec): „pagina de drone nu este pe tot ecranul”. `drone_bg2` e 1024×1535 (2:3) → sus/jos rămân benzi goale. Aceeași așezare ca PETS (#P24), ca paginile să semene; sloturile skillurilor PĂTRATE (iconițele `dsk_*` sunt pătrate).
```
#D17 DRONE PAGE – Eternal Ascent. Mobile game UI full-screen background, follow the attached layout sketch exactly (same plates, same positions). Image size 1024x1536, but the page itself is a TALL PHONE SCREEN about 708 px wide and the full 1536 px high, centered; the left and right sides outside the page are plain pure black #000000 (they will be cut). The page fills its whole tall area from top to bottom, no empty space above or below.
Style: dark fantasy RPG UI, polished glossy 2D game art, deep purple-black stone and dark metal frames with gold trim, small red gems and glowing blue arcane crystals, exactly the same style and the same frames as the PETS page of this game, matching a gold-and-silver arcane sphere drone with glowing blue rings. Top: wide ornate title plate with a small gold gear and blue crystal emblem, small round X close button on its right. Center: big tall showcase window – an arcane workshop / hangar with glowing blue crystals, gears and runes, and a glowing blue round pedestal at the bottom (no drone, the drone is added by code); a small name plate at the top of the showcase; small round arrow buttons < and > on the left and right sides. Below: an evolution row of 4 round slot frames joined by a thin gold line, then a wide level bar plate, then 2 panels side by side (left UPGRADE panel with a large gold button and a small red button at its bottom; right SKILLS panel with 4 thin rows, each row with a small SQUARE icon slot on its left), at the very bottom one wide counter plate.
IMPORTANT: ALL plates, buttons and slots EMPTY – no text, no numbers, no letters, no icons, no drone (the game adds them). Clean edges, high detail, no watermark.
```

✅ #D17 primit (`art/drone/D17_drone_page.png`, pagina x 144–879 → `assets/ui/drone_bg3.webp` 736×1536). **v0.177.0:** pagina DRONES pe tot ecranul (`.dn.dn3`, blocul CSS „v0.175 (#D17)”): titlul DRONE, X, numele + stelele în plăcuța din vitrină, drona mai mare deasupra piedestalului, săgețile < >, cele 4 forme în cercuri, bara Lv, UPGRADE (Lv » Lv, cost, butonul auriu + MAX pe cel roșu), skillurile în cele 4 rânduri cu iconițele pătrate în sloturile pătrate, contorul Drone Gears jos. `drone_bg2` nu mai e folosit.
