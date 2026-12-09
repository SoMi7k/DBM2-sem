# Týmové vs. individuální disciplíny

Skript: [src/tymy_jednotlivci.py](../src/tymy_jednotlivci.py) · celý výstup: [tymy_jednotlivci_vystup.txt](tymy_jednotlivci_vystup.txt)

## Otázka

Platí závěry hypotéz A a B stejně pro týmové disciplíny jako pro jednotlivce?

## Rozdělení

**Týmová disciplína** = soutěžní jednotku tvoří aspoň 2 sportovci.
- Patří sem kolektivní sporty, ale i štafety, debly, dvojice, posádky ve veslování a kanoistice, synchronizované skoky, družstva v šermu a gymnastice.
- Bere se příznak `isTeamSport` z Olympedie. Ověřil jsem, že v takových disciplínách má medailová jednotka (země × medaile) vždy aspoň 2 sportovce.
- Výjimka je monobob: má příznak, ale jezdí ho jeden člověk, takže je individuální.
- Disciplíny bez příznaku, kde mají 2 sportovci jedné země stejnou medaili, jsou dělená místa (dva bronzy v judu, shodný čas). Zůstávají individuální.

Týmová medaile se počítá jednou.

| | disciplíny | medaile | podíl medailí |
|---|---|---|---|
| Letní 1960–2020, jednotlivci | 3 003 | 9 168 | 75 % |
| Letní 1960–2020, týmy | 1 054 | 3 074 | 25 % |
| Zimní 1960–2022, jednotlivci | 808 | 2 346 | 75 % |
| Zimní 1960–2022, týmy | 265 | 766 | 25 % |

- Podíl týmových medailí je v čase stabilní (22–27 %).
- Nejvíc týmových medailí dávají veslování (504), rychlostní kanoistika, plavecké štafety, jachting a šerm.
- Kolektivní míčové sporty tvoří jen menší část.

**Postup:**
- Pro každou skupinu se celý model počítá zvlášť: medaile, jmenovatel podílu, velikost výpravy, disciplíny i lag jsou jen ze skupiny.
- Rozdíl mezi skupinami testuju:
  - **v A** společným modelem s interakcí `× tym`
  - **v B** permutačním testem se stejnými falešnými pořadateli pro obě skupiny, jako u hodnocených a měřitelných sportů
- Vše je ve dvou variantách:
  - **všechny sporty**
  - **jen sporty s vrcholem na OH:** bez fotbalu, basketbalu, hokeje atd., viz `kontrola_vrchol.md`
- Pokud není řečeno jinak, čísla jsou z varianty se všemi sporty. Varianta „vrchol“ dává stejné závěry.

## Výsledky ve zkratce

1. **Hypotéza A platí pro obě skupiny téměř stejně.** Populace, bohatství, pořadatel i režim mají podobné efekty.
   - Liší se jen vliv bohatství. Na letních hrách hraje v týmech větší roli, na zimních menší.
2. **Země nad očekáváním jsou z velké části stejné** (Spearman 0,68 mezi skupinami).
   - Existují ale „individuální“ země: Kuba, Keňa, Bulharsko, Japonsko, USA.
   - A „týmové“ země: Brazílie, Argentina, Dánsko, Německo, Austrálie, Nový Zéland.
3. **Výhoda pořadatele je v týmech větší (×1,87 proti ×1,53), ale téměř celá je mechanická.**
   - **Šíře** záběru vysvětluje 98 % výhody v týmech. Díky automatické kvalifikaci startuje pořadatel ve víc týmových disciplínách.
   - **Úspěšnost** (proměňování šancí) se v týmech skoro nemění (×1,04).
   - U jednotlivců úspěšnost roste (×1,43) a nese asi 38 % výhody.
   - „Skutečná“ domácí výhoda je tedy hlavně v individuálních disciplínách.
4. **V týmech výhoda trvá déle.** Na hrách po pořádání je pořád významná (t+1 ×1,43, t+2 ×1,34). U jednotlivců není.

## Hypotéza A

### Letní hry 1960–2020 (model M1 a kontroly)

| | jednotlivci | týmy | týmy / jednotlivci |
|---|---|---|---|
| Zdvojnásobení populace | ×1,56 | ×1,51 | n. s. |
| Zdvojnásobení HDP na obyvatele | ×2,30 | ×2,87 | **×1,38, p < 0,05** |
| Pořadatel (M1) | ×1,77 [1,43–2,18] | ×1,82 [1,34–2,47] | ×1,03, n. s. |
| Příští pořadatel (M1) | ×1,24 (p < 0,1) | ×1,37 (p < 0,05) | n. s. |
| Komunistický režim (M1) | ×4,62 | ×4,86 | n. s. |
| Postkomunistický režim (M1) | ×4,10 | ×3,30 | n. s. |
| Pořadatel při stejném počtu disciplín | **×1,20, p < 0,01** | ×1,01, n. s. | ×0,84 (p < 0,1) |
| Pořadatel s lagem (M3) | ×1,18, p < 0,01 | ×1,08, n. s. | |
| Pseudo-R² M1 / M3 | 0,76 / 0,91 | 0,69 / 0,87 | |

**Bohatství má v týmech větší vliv.**
- Týmové disciplíny jsou na vybavení a infrastrukturu dražší (veslování, jachting, jezdectví, dráhová cyklistika). Navíc vyžadují víc kvalitních sportovců najednou.
- Ve variantě „vrchol“ je rozdíl podobný (×1,31), ale jen na hranici významnosti (p < 0,1).

**Výhoda pořadatele je v obou skupinách stejně velká.**
- V týmech ale zmizí, jakmile model zohlední počet disciplín. Odpovídá to rozkladu v hypotéze B.

**Komunistická nadvýkonnost** je v obou skupinách stejná a stejně v čase mizí.

### Kdo je nad očekáváním (rezidua M1 bez režimu, letní hry)

| | jednotlivci | týmy |
|---|---|---|
| Kuba | **13,7×** | 5,0× |
| Keňa | 8,0× | 0,6× |
| Bulharsko | 6,7× | 2,5× |
| Maďarsko | 5,7× | **6,2×** |
| Rumunsko | 4,0× | 5,0× |
| SSSR | 3,1× | 2,9× |
| Austrálie | 1,9× | 2,7× |
| Německo | 1,3× | 2,1× |
| Nový Zéland | 2,0× | 2,8× |
| USA | 1,00× | 0,77× |
| Japonsko | 0,72× | 0,39× |
| Brazílie | 0,35× | 0,91× |
| Indie | 0,08× | 0,11× |

- **Silné „týmové“ země** (poměr v týmech výrazně vyšší než u jednotlivců):
  - Pákistán: pozemní hokej, kde je to extrém, protože u jednotlivců nemá skoro nic.
  - Argentina, Nigérie, Brazílie: fotbal a další míčové sporty.
  - Dánsko a Německo: veslování, kanoistika, jachting.
- **„Individuální“ země:**
  - Ázerbájdžán, Kazachstán a Írán nemají žádnou týmovou medaili.
  - Kuba a Japonsko jsou v týmech výrazně slabší.
  - USA jsou v týmech pod očekáváním (0,77×) i přes štafety a basketbal.

### Zimní hry 1960–2022

- **Bohatství:** opačný vzorec než v létě. U jednotlivců má velký vliv (zdvojnásobení HDP na obyvatele ×5,9), v týmech menší (×3,7). Rozdíl je významný (×0,51, p < 0,01).
  - Týmové zimní medaile jsou hokej, štafety v běhu na lyžích a biatlonu, boby a curling. Získávají je i méně bohaté země s tradicí: SSSR, Finsko, Lotyšsko.
- **Komunistický režim:** v týmech je nadvýkonnost menší (×4,4 proti ×7,5, rozdíl p < 0,1).
- **Pořadatel:** ani v jedné skupině není v modelu A významný, stejně jako v původní zimní analýze.
- **Země nad očekáváním** jsou stejné jako v původní zimní analýze (Spearman mezi skupinami 0,78).

## Hypotéza B

| | jednotlivci | týmy |
|---|---|---|
| t−2 | ×1,05 | ×1,26 (perm. p = 0,13) |
| t−1 | ×1,15 | ×1,27 (perm. p = 0,16) |
| **t (pořadatel)** | **×1,53, perm. p = 0,007** | **×1,87, perm. p < 0,001** |
| t+1 | ×1,31 (perm. p = 0,07) | **×1,43, perm. p = 0,03** |
| t+2 | ×1,16 | ×1,34 (perm. p = 0,05) |
| Rok t při stejném záběru | ×1,21, p = 0,005 | ×1,22, p = 0,049 |
| Rozdíl týmy / jednotlivci v roce t | | ×1,22, perm. p = 0,20 (vrchol: ×1,34, p = 0,07) |
| Rozklad: šíře / hloubka / úspěšnost | 50 / 11 / 38 % | **98 / −3 / 4 %** |
| Úspěšnost v roce t | **×1,43** [1,21–1,74] | ×1,04 [0,75–1,39] |
| Zimní hry, rok t | ×1,54, perm. p = 0,002 | ×1,37, perm. p = 0,048 |

**Týmy mají větší, ale mechanickou výhodu.**
- Pořadatel má v každé týmové disciplíně automaticky místo (kolektivní sporty, štafety, posádky). Jinak by se do řady z nich nekvalifikoval.
- Šíře záběru v týmech vzroste 2,2× a vysvětluje téměř celou výhodu.
- Když už pořadatel tým postaví, nevede si lépe, než je v týmech obvyklé.
- Hloubka je v týmech kolem 1, protože jedna země má v disciplíně obvykle jen jeden tým.

**U jednotlivců je výhoda menší, ale z větší části „skutečná“.**
- Pořadatel lépe proměňuje šance (úspěšnost ×1,43).
- Patří sem domácí prostředí, rozhodčí a cílená příprava jednotlivců.

**Rozdíl mezi event study a rozkladem u týmů:**
- Event study při stejném záběru ukazuje u týmů ×1,22, kdežto rozklad jen ×1,04 na úspěšnosti.
- Obě metody se liší výchozím srovnáním. Event study srovnává se všemi ostatními lety země, rozklad jen s hrami t−5 … t−3. Týmových medailí je navíc málo, takže intervaly jsou široké.
- Závěr „úspěšnost roste hlavně u jednotlivců“ je proto spolehlivější než přesná čísla pro týmy.

**Týmová výhoda trvá i po hrách** (t+1 a t+2), u jednotlivců ne.
- Vysvětlením může být, že pořadatel postaví týmy (často v sportech bez tradice), které pak vydrží několik cyklů.
- Pomoct může i to, že u týmových sportů se o kvalifikaci rozhoduje v regionálních turnajích, kde si země po domácích hrách udrží pozici.

**Náběh před hrami** je v týmech v regresi naznačený (t−2 ×1,26, p = 0,01), ale permutační test ho nepotvrdí.

**Zimní hry:** pořadatel má výhodu v obou skupinách, u jednotlivců větší. Ve variantě „vrchol“ (bez hokeje a curlingu) zimní týmový efekt přestane být významný (×1,33, perm. p = 0,15).

## Co to znamená pro práci

**Hypotéza A:**
- Rozdělení výsledky nemění, model funguje pro obě skupiny.
- Zajímavý doplněk: bohatství pomáhá víc v letních týmových disciplínách. Tabulka „týmových“ a „individuálních“ zemí je dobrý materiál do diskuse.

**Hypotéza B, bod 2** (výhoda není jen kvalifikace) **se dá zpřesnit:**
- V týmových disciplínách výhoda pořadatele je jen kvalifikace.
- V individuálních disciplínách je asi třetina výhody v lepší úspěšnosti.
- Tím se i vysvětluje, proč celkový rozklad dává 57 % šíře a 38 % úspěšnosti.
