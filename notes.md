Hotovo, jen to shrnu.

Rozdělení jsem přepracoval na 10 skupin pro LOH a 5 pro ZOH. Je v [src/sport_groups.py](../../../../Desktop/DBM2-sem/src/sport_groups.py) a popis v [OLYMPIC_DATA_DESCRIPTION.txt](../../../../Desktop/DBM2-sem/data/docs/OLYMPIC_DATA_DESCRIPTION.txt) jsem aktualizoval. Ověřil jsem to na obou datasetech. Funkce `add_sport_group` přidá sloupce `sport_group` a `games_type` (Summer/Winter).

## LOH – 10 skupin
Počty v tabulce jsou starty sportovců v Olympic_2, hry 1960–2016.

| Skupina | Sporty | Počet | Výška | BMI | Věk |
|---|---|---|---|---|---|
| Gymnastika a estetické | sportovní a moderní gymnastika, trampolína, skoky do vody, synchronizované plavání | 6 013 | 164,6 | 20,6 | 21,5 |
| Rychlost a síla | atletika: sprinty, překážky, štafety, skoky, víceboje; dráhová cyklistika, BMX | 14 915 | 177,3 | 22,0 | 24,4 |
| Silové | atletické vrhy, vzpírání | 6 284 | 176,0 | **28,3** | 26,0 |
| Vytrvalost | atletika 800 m a delší, chůze, maraton, triatlon, moderní pětiboj, horská kola | 10 077 | 172,7 | **20,2** | 26,9 |
| Plavání | plavání, dálkové plavání | 9 905 | 178,5 | 22,0 | **20,7** |
| Veslování a kanoistika | veslování, rychlostní kanoistika, vodní slalom | 11 933 | **182,3** | 23,6 | 25,4 |
| Úpolové | zápas, judo, taekwondo | 9 391 | 173,3 | 25,0 | 25,4 |
| Kolektivní | volejbal, plážový volejbal, házená, vodní pólo, pozemní hokej | 14 724 | 181,6 | 23,4 | 25,8 |
| Raketové a šerm | badminton, stolní tenis, šerm | 6 458 | 175,4 | 22,4 | 26,4 |
| Přesnost | střelba, lukostřelba, jachting, jezdectví | 14 523 | 175,3 | 23,7 | **31,0** |

## ZOH – 5 skupin

| Skupina | Sporty | Počet | Výška | BMI | Věk |
|---|---|---|---|---|---|
| Severská vytrvalost | běžecké lyžování, biatlon, severská kombinace | 5 558 | 174,2 | 21,9 | 25,7 |
| Rychlobruslení | rychlobruslení, short track | 2 869 | 173,4 | 22,8 | 23,8 |
| Sáňkařské sporty | boby, saně, skeleton | 3 270 | 179,2 | 25,8 | 27,0 |
| Alpské a freestyle | sjezdové lyžování, akrobatické lyžování, snowboarding, skoky na lyžích | 6 278 | 173,5 | 23,1 | 23,6 |
| Krasobruslení | krasobruslení | 1 746 | 168,3 | 20,8 | 21,8 |

Výška je známá u 87–98 % sportovců v každé skupině.

## Vyřazené sporty a proč
Tyto sporty mají vrchol jinde než na olympiádě:
- **Fotbal**: mistrovství světa.
- **Tenis a golf**: grandslamy a majors.
- **Basketbal**: NBA a mistrovství světa.
- **Lední hokej**: NHL a Stanley Cup.
- **Box**: profesionální box.
- **Silniční cyklistika**: Tour de France a klasiky.
- **Baseball, softball a ragby**: hlavní soutěže mají jinde.
- **Curling**: malý vzorek a bez výrazného fyzického profilu.

Od roku 1960 to v Olympic_2 znamená zhruba 24 500 vyřazených startů.

**Sporné případy, které stojí za kontrolu:**
- **Box**: pro amatéry je olympiáda vrchol, ale nejlepší boxeři jsou profesionálové. Vyřadil jsem ho.
- **Snowboarding**: konkurencí olympiády jsou X Games. Ponechal jsem ho.
- **Házená a pozemní hokej**: mistrovství světa je srovnatelně prestižní. Ponechal jsem je, protože olympiáda se tam obecně bere jako vrchol.

Přesunout sport mezi skupinami nebo ho vyřadit znamená změnit jeden řádek v `SPORT_TO_GROUP`.