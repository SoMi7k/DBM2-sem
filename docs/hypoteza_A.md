# Hypotéza A: Kdo získává víc medailí, než by měl?

Výpočty: [src/hypoteza_A.ipynb](../src/hypoteza_A.ipynb)

## Co jsem ověřoval

- **A1:** Podíl medailí jde z velké části vysvětlit populací a bohatstvím země.
- **A2:** Pořadatel získá víc medailí, i když zohledním jeho populaci a bohatství.
- **A3:** Některé země jsou dlouhodobě nad očekáváním nebo pod ním.

## Data

Jeden řádek = jedna země na jedněch letních hrách 1960–2020. Celkem je to **2 051 řádků** (172 zemí, 16 her). V 53 % z nich země nezískala žádnou medaili.

- Týmovou medaili počítám jednou, ne za každého člena týmu.
- Místo počtu medailí používám podíl. V roce 1960 se rozdalo 461 medailí, v roce 2020 už 1 080.
- Bohatství = HDP na obyvatele v paritě kupní síly.

## Metoda

**Poissonova regrese.** Předpovídám počet medailí, tedy nezáporné celé číslo, které je často nula. Lineární regrese by předpovídala i záporné počty. Výsledky se čtou jako násobky: 1,77 znamená 1,77× víc medailí.

**Robustní chyby podle země (cluster).** Stejná země je v datech až 16×, takže její řádky nejsou nezávislé. Nastavení to zohlední v intervalech spolehlivosti.

**Minulý výsledek (lag).** Podíl medailí na posledních hrách, kterých se země zúčastnila. Zachytí to, co v datech nemám: tradici, trenéry, sportoviště.

**Ověření na nových hrách.** Model se učí na hrách 1960–2008 a předpovídá roky 2012, 2016 a 2020. Náhodné dělení by nebylo poctivé, protože model by znal sousední hry stejné země.

## A1: Populace a bohatství

Faktory jsem přidával po jednom:

| Model | Vysvětleno (pseudo-R²) | R² na nových hrách | Průměrná chyba (medaile) |
|---|---|---|---|
| 1. populace | 0,40 | 0,15 | 7,0 |
| 2. + bohatství | **0,67** | **0,73** | 4,0 |
| 3. + pořadatel | 0,68 | 0,75 | 4,0 |
| 4. + politický režim | 0,78 | 0,11 | 4,5 |
| 5. + počet sportovců | 0,89 | 0,87 | 2,3 |
| 6. + minulý výsledek | 0,92 | 0,94 | 1,8 |
| bez modelu: „stejně jako minule“ | – | **0,94** | 1,7 |

![Co přidal každý faktor](obrazky/A2_co_pridal_faktor.png)

- **Dvojnásobné HDP na obyvatele znamená 2,5× víc medailí, dvojnásobná populace 1,6×.** (Z modelu 4.)
- **Dva faktory nestačí.** Režim, výprava a minulý výsledek zvednou vysvětlení z 0,67 na 0,92.
- **Propad v kroku 4 způsobila Čína.** Model se naučil, že komunistické země získávají několikanásobek medailí, a Číně předpověděl pro rok 2020 293 medailí místo skutečných 89. Bez Číny má R² 0,70.

**Výsledek: ano, s omezením.** Populace a bohatství vysvětlí velkou část, ale na předpověď je lepší prostě vzít minulý výsledek.

## A2: Pořadatel

![Výhoda pořadatele](obrazky/A3_poradatel.png)

| Co model zohlední | Násobek pořadatele | 95% interval | p |
|---|---|---|---|
| populaci, bohatství a režim | **1,77** | 1,41–2,23 | < 0,001 |
| navíc počet disciplín | 1,15 | 1,00–1,32 | 0,052 |
| navíc počet sportovců | 0,94 | 0,81–1,09 | 0,40 |

Pořadatel má automatickou kvalifikaci. Jeho podíl na všech sportovcích je 1,75× větší než na předchozích hrách, podíl na disciplínách 1,36×.

**Výsledek: ano**, ale většina výhody jde přes větší výpravu. Podrobněji to rozebírá [hypotéza B](hypoteza_B.md).

## A3: Kdo vybočuje

Srovnávám skutečné medaile s těmi, které by země měla mít podle populace, bohatství a pořadatelství.

![Nad a pod očekáváním](obrazky/A4_nad_a_pod_ocekavanim.png)

- **Nad očekáváním:** Kuba 12,6×, Jamajka 8,3×, Severní Korea 7,2×, Keňa 7,2×, Maďarsko 6,2×.
- **Pod očekáváním:** Indie (9 % očekávaných medailí), Saúdská Arábie (3 %), Mexiko (27 %), Japonsko (63 %).

Nad očekáváním jsou hlavně komunistické a postkomunistické země. Výhoda komunistických ale postupně zmizela:

![Režim v čase](obrazky/A5_rezim_v_case.png)

**Výsledek: ano.** Proč země vybočují, data neříkají. Státní podpora nebo tradice jsou možná vysvětlení.

## Zimní hry 1960–2022

| | Léto | Zima |
|---|---|---|
| Dvojnásobné HDP na obyvatele | 2,5× | **5,8×** |
| Dvojnásobná populace | 1,6× | 1,3× |
| Pořadatel | 1,77× | 1,25× (neprůkazné, p = 0,31) |

Bohatství hraje v zimě mnohem větší roli. Nad očekáváním jsou i Rakousko, Norsko a Finsko, protože model nezná sníh a hory.

## Omezení

- Chybí NDR (409 medailí) a asi 40 malých států, které Maddison nevede.
- Západní Německo má přiřazená data celého Německa, takže jeho očekávání je nadsazené.
- HDP komunistických zemí jsou odhady historiků.
- Hry 1980 a 1984 ovlivnil bojkot. V datech jsem je nechal.
- Jde o souvislosti, ne o příčiny.

**Zdroj HDP a populace:** Bolt, J. a van Zanden, J. L. (2024). Maddison style estimates of the evolution of the world economy: A new 2023 update. *Journal of Economic Surveys*.
