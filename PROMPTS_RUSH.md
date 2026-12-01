# BOSS RUSH – monștrii refăcuți de la zero (1 dec 2026)

Marius (1 dec): „facem boss rush”. Boss Rush = la fiecare stage câțiva minioni + un boss, HP-ul eroului rămâne între lupte (`RUSH_BOSSES`, `RUSH_MIN` în index.html). Acum toți sunt înlocuiți cu goblin/orc/boss din cap. 1 (v0.129, pozele vechi șterse; originalele pixel în `art/rush/old_*.webp`).
- 3 BOSS-I (se rotesc): **MOLTEN TITAN** (`lgolem`, skill MAGMA ERUPTION: lavă din pământ + DEF −50 % 5 s) · **MALZAREK, THE VOID LORD** (`demon`, VOID BEAM: silence 4 s + ULT −30 %) · **CAPTAIN DREADTIDE** (`pirate`, PHANTOM SHIP: șterge scutul + orbire 4 s).
- 3 MINIONI: frost wolf (`fwolf`), crystal lizard (`clizard`), void scorpion (`vscorp`).

Rețeta (ca la monștrii cap. 1, `PROMPTS_HERO.md` „Cum continuăm cu monștrii”): concept → walk 8 → attack 8 (impact cadrul 5) → skill 8 → hit 2 + death 6. Privesc spre STÂNGA, fond verde, culoarea lor nu verde.
Ordinea: #B1-#B5 Molten Titan → #B6-#B10 Malzarek → #B11-#B15 Dreadtide → minionii (#B16…). Referințe: `tools/make_ref_rush.py`.

## #B1 – MOLTEN TITAN CONCEPT (trimis 1 dec) – referință `art/ref/B1_lgolem_concept_ref.jpg`
1536x1024, fond verde, 3 poze + fața, spre STÂNGA. Boss mare (în joc ~1,6 × eroul, ca Warchief Grak).
```
#B1 – MOLTEN TITAN CONCEPT – Eternal Ascent. Character concept sheet for a 2D mobile RPG, glossy painted dark-fantasy style, chibi-heroic proportions, exactly the same art style, line quality and shading as the new chapter 1 boss and the young knight hero in the reference. A huge Boss Rush boss, the MOLTEN TITAN: a massive living lava golem made of dark volcanic rock plates with glowing orange-red magma cracks, burning eyes in a heavy rocky head, big red lava crystals growing from its shoulders and back, gold-bronze armor bands and a torn red cloth banner at the waist, giant rock fists, holding a huge molten stone hammer (idea from the old pixel golem in the reference, but redrawn in the new style, more epic). No green anywhere on it.
Size 1536x1024, flat pure green #00FF00 background. Show 3 full-body poses side by side, all facing LEFT: 1 standing idle with the hammer, 2 walking heavily, 3 slamming the hammer into the ground with a burst of lava and magma crystals (MAGMA ERUPTION); plus a small face close-up in the top-left corner. Same size in all poses, every pose fully inside the image, feet on the same ground line. No text, no ground, no shadow, no other objects.
```
