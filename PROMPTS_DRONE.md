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
