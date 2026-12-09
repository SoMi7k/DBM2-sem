# Hypotéza B: Výhoda pořadatele

Výpočty: [src/hypoteza_B.ipynb](../src/hypoteza_B.ipynb)

## Co jsem ověřoval

- **B1:** Pořadatel získá doma víc medailí než obvykle.
- **B2:** Výhoda začíná už před hrami a přetrvá i po nich.
- **B3:** Výhoda není jen v tom, že pořadatel startuje ve více disciplínách.
- **B4:** Výhoda je větší ve sportech, které hodnotí rozhodčí.

**Data:** 16 pořadatelů letních her 1960–2020, pro kontrolu 17 pořadatelů zimních her 1960–2022.

## Metoda

**Srovnání země s ní samou.** Model odhadne obvyklou úroveň každé země a sleduje, o kolik se od ní odchýlí dvoje hry před pořádáním, doma a dvoje hry po něm. HDP ani populace tu proto nejsou potřeba.

**Permutační test.** Pořadatelů je málo, proto ověřuju, jestli výsledek nemohl vzniknout náhodou. 2000× vylosuju místo skutečných pořadatelů jiné silné země a spočítám jejich „výhodu“. p-hodnota je podíl losování, ve kterých vyšla aspoň tak velká jako skutečná.

## B1 a B2: Kdy se výhoda projeví

![Výhoda v čase](obrazky/B1_vyhoda_v_case.png)

| | Léto: násobek | p | Zima: násobek | p |
|---|---|---|---|---|
| 2 hry před | 1,10 | 0,34 | 1,15 | 0,22 |
| 1 hry před | 1,18 | 0,22 | 1,05 | 0,58 |
| **doma** | **1,61** | **0,002** | **1,52** | **0,002** |
| 1 hry po | 1,34 | 0,04 | 0,98 | 0,65 |
| 2 hry po | 1,21 | 0,15 | 1,06 | 0,32 |

p je z permutačního testu.

- **B1: ano.** Doma má země v létě asi o 60 % víc medailí než obvykle a zimní hry to potvrzují.
- **B2: ne.** Před hrami výhoda průkazná není. Po letních hrách je vidět náznak, ale interval z regrese (0,94–1,91) zahrnuje 1 a v zimě se neobjevil.

## B3: Odkud se výhoda bere

Podíl medailí jde přesně rozdělit: **šíře × hloubka × úspěšnost**.

| Složka | Co znamená | Násobek doma | 95% interval | Část výhody |
|---|---|---|---|---|
| šíře | v kolika disciplínách země startuje | 1,69 | 1,39–2,07 | **65 %** |
| hloubka | kolik možných medailí má v jedné disciplíně | 1,03 | 0,98–1,08 | 4 % |
| úspěšnost | jakou část možných medailí získá | 1,29 | 1,10–1,51 | **31 %** |

![Rozklad výhody](obrazky/B2_rozklad.png)

Srovnávám s průměrem stejné země na ostatních hrách 1960–2020. Vynechávám dvoje hry před pořádáním a po něm, další hry, které země pořádala, a bojkotové hry 1980 a 1984.

**B3: ano.** Většinu výhody tvoří disciplíny navíc, které pořadateli přinese automatická kvalifikace. Zhruba třetina je ale vyšší úspěšnost, kterou kvalifikace nevysvětlí. Přesný podíl je nejistý (14–49 %).

## B4: Rozhodčí

| Skupina sportů | Násobek doma | 95% interval | Rozdíl proti měřitelným |
|---|---|---|---|
| hodnocené rozhodčími (gymnastika, skoky do vody, box…) | 2,17 | 1,55–3,05 | p = 0,05 |
| hodnocené bez boxu | 1,88 | 1,40–2,52 | p = 0,20 |
| měřitelné (atletika, plavání, vzpírání…) | 1,44 | 1,11–1,86 | |

![Rozhodčí](obrazky/B3_rozhodci.png)

**B4: neprokázáno.** Směr odpovídá hypotéze, ale výsledek z velké části stojí na boxu. Ten tvoří 739 z 1 958 medailí v hodnocených sportech.

## Omezení

- Pořadatelů je málo, proto jsou intervaly široké.
- Některé země mají málo her pro srovnání. Západní Německo má jen rok 1988.
- Rozdělení sportů na hodnocené a měřitelné je ruční.
- Analýza neříká, proč je úspěšnost doma vyšší. Může jít o publikum, přípravu, peníze i rozhodčí.
