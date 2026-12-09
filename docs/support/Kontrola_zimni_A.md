# Hypotéza A (zimní hry): Kdo získává víc medailí, než by měl?

Notebook: [src/hypoteza_A_zimni.ipynb](../../src/hypoteza_A_zimni.ipynb) · grafy: [figures/hypoteza_A_zimni/](../../figures/hypoteza_A_zimni/) · letní verze: [hypoteza_A.md](../hypothesis/hypoteza_A.md)

## Hypotéza

> Podíl medailí země na zimních olympijských hrách lze z velké části vysvětlit její velikostí (populací) a bohatstvím (HDP na obyvatele).
> Pořadatelství má kladný efekt i po zohlednění těchto faktorů.

**Rozsah:** zimní olympijské hry 1960–2022 (17 her, 932 řádků země × hry, 109 zemí).
Postup je **stejný jako u letních her** (stejná data, proměnné, modely M0–M3, validace na posledních třech hrách).
Příprava dat je v notebooku zabalená do funkce `priprav(sezona, ...)`, takže se stejným kódem znovu spočítají i letní hry a srovnání je přímé.

Rozdíly v přípravě dat oproti letním hrám:
- Rusko startuje samostatně už od roku 1994 (lag RUS 1994 = EUN 1992). V letech 2018 a 2022 startovalo jako `ROC`.
- `COR` (společný korejský hokejový tým 2018) je bez ekonomických dat.
- Validace: trénink 1960–2010, test 2014–2022.
- Pokrytí ekonomickými daty je v 70. a 80. letech jen 77–87 % medailí, protože chybí NDR.

## Výsledky ve zkratce

| | letní OH | zimní OH |
|---|---|---|
| Dvojnásobná populace (M1) | 1,57× víc medailí | 1,32× |
| Dvojnásobné HDP na obyvatele (M1) | 2,5× | **5,8×** |
| Pořadatel (M1) | **1,77×** (p < 0,001) | 1,25× (p = 0,31, nevýznamné) |
| Příští pořadatel (M1) | 1,27× (p = 0,04) | 0,98× (nevýznamné) |
| Pořadatel po zohlednění výpravy (M2) | 0,94× (n.s.) | 0,84× (n.s.) |
| Výprava pořadatele oproti minulým hrám (medián) | 1,74× | 1,61× |
| Komunistický režim (M1) | 4,7× | 7,7× |
| Postkomunistický režim (M1) | 4,0× | 3,5× |
| Pseudo-R² M0 / M1 / M2 / M3 | 0,73 / 0,78 / 0,89 / 0,92 | 0,32 / 0,55 / 0,78 / 0,88 |
| R² na testu: M1 / M3 / naivní lag | 0,11 / 0,94 / 0,94 | 0,45 / 0,87 / 0,84 |

![Srovnání léto vs. zima](../../figures/hypoteza_A_zimni/06_srovnani_leto_zima.png)

### Co vyšlo stejně
1. **Populace i bohatství jsou významné, bohatství víc než velikost.**
2. **Efekt pořadatele zmizí po zohlednění velikosti výpravy.** Pořadatel posílá v obou sezónách výrazně větší tým.
3. **Komunistické země jsou silně nad očekáváním.** Do roku 1988 asi 3,3× v létě i v zimě. Výhoda postkomunistických zemí v čase klesá (v zimě 2,5× v 90. letech → 1,4× po roce 2010).
4. **Nejlepší předpovědí je minulý výsledek země**, strukturní model sám na predikci nestačí.
5. **Pořadí zemí je mezi sezónami podobné:** Spearman ρ = 0,56 mezi poměry skutečnost/očekávání. 42 z 59 zemí je v obou sezónách na stejné straně (18 nad očekáváním v obou, 24 pod).

### Co vyšlo jinak
1. **Bohatství je v zimě mnohem důležitější** (intervaly spolehlivosti s letním odhadem se nepřekrývají). Zimní sporty potřebují drahé vybavení a sportoviště a malé chudé země je skoro nedělají.
2. **Ekonomika vysvětluje v zimě mnohem méně** (pseudo-R² M1 0,55 vs. 0,78). Chybí zeměpis: nad očekáváním jsou Rakousko (3,3×), Norsko (2,9×) a Finsko (2,9×), zatímco bohaté teplé země (Hongkong, Irsko, Izrael, Tchaj-wan, Řecko) nemají ani jednu zimní medaili.
3. **Efekt pořadatele v zimě po zohlednění populace a bohatství prokázat nejde.** Medián poměru skutečnost/očekávání u pořadatelů je 0,96 (v létě 2,08). Bez rozdělení HDP na populaci a bohatství (M0) vyjde 1,83× (p = 0,03), výsledek je tedy citlivý na specifikaci. Zimních pořadatelů je jen 17 a medailí málo.
4. **Jiné země nad očekáváním:** v zimě SSSR (7,9×), Rusko (4,5×), Rakousko, Norsko a Finsko. V létě Kuba, Jamajka, Severní Korea a Keňa. V obou top 15 jsou jen SSSR, Bělorusko a Ukrajina.

**Verdikt:** U zimních her je hypotéza potvrzena **slaběji než u letních**. Bohatství a populace jsou významné, ale efekt pořadatele po zohlednění ekonomiky neprokazujeme. Kromě politického režimu je druhým velkým zdrojem nadvýkonnosti **zeměpis (klima a hory)**, který model neobsahuje. To je přirozený kandidát na rozšíření modelu (např. zeměpisná šířka nebo podíl horského území).

## Grafy

| | |
|---|---|
| ![](../../figures/hypoteza_A_zimni/01_hdp_vs_medaile.png) | ![](../../figures/hypoteza_A_zimni/02_koeficienty.png) |
| ![](../../figures/hypoteza_A_zimni/03_predikce_test.png) | ![](../../figures/hypoteza_A_zimni/05_rezim_v_case.png) |

![Rezidua po zemích](../../figures/hypoteza_A_zimni/04_rezidua_zeme.png)
