# Hypotéza A: Kdo získává víc medailí, než by měl?

Notebook: [src/hypoteza_A.ipynb](../../src/hypoteza_A.ipynb) · grafy: [figures/hypoteza_A/](../../figures/hypoteza_A/)

## Hypotéza

> Podíl medailí země na letních olympijských hrách lze z velké části vysvětlit její velikostí (populací) a bohatstvím (HDP na obyvatele).
> Pořadatelství má kladný efekt i po zohlednění těchto faktorů.
> Rezidua modelu ukazují, které země dlouhodobě získávají víc nebo méně medailí, než odpovídá jejich velikosti a bohatství.

**Rozsah:** letní olympijské hry 1960–2020 (16 her). 2020 jsou poslední hry s medailovým pořadím v datasetu Olympic_1.

## Výsledky ve zkratce

1. **Bohatství rozhoduje víc než velikost.**
   - Dvojnásobná populace znamená asi **1,6× víc medailí**.
   - Dvojnásobné HDP na obyvatele znamená asi **2,5× víc medailí**.
   - Model postavený jen na těchto faktorech ale na nových hrách předpovídá špatně (R² na testu je 0,11). Nejlepší předpovědí je výsledek země na minulých hrách.
2. **Pořadatel získá zhruba o 77 % víc medailí, než odpovídá jeho velikosti a bohatství** (p < 0,001). **Efekt zmizí, když model zohlední počet sportovců.** Pořadatel jich ale díky automatické kvalifikaci posílá 1,75× víc, kdežto disciplín má jen asi 1,37× víc. Když velikost měříme počtem disciplín nebo možných medailí, zůstává výhoda asi **13–15 %** na hranici významnosti (část 4.9). Výhoda pořadatele tedy jde z velké části, ale ne celá, přes automatickou kvalifikaci a širší záběr.
3. **Efekt je vidět už na hrách před pořádáním.** Příští pořadatel získá asi o 27 % víc medailí (p = 0,036). Po zohlednění výpravy efekt opět mizí.
4. **Výrazně nad očekáváním jsou komunistické a postkomunistické země.**
   - SSSR získal **3× víc medailí**, než odpovídá jeho velikosti a bohatství, tedy o 81 medailí víc na každých hrách.
   - Kuba 12,6×, Severní Korea 7,2×, Maďarsko 6,2× a Bulharsko 5,9×.
   - Mimo východní blok vyčnívají Jamajka (8,3×), Keňa (7,2×) a Etiopie (4,2×), které se specializují na sprint a vytrvalostní běh.
5. **Komunistická výhoda v čase mizí.** Komunistické země byly do roku 1988 asi **3,3× nad očekáváním**, v roce 2020 už jen na úrovni ostatních zemí. Postkomunistické země jsou ale pořád asi 2× nad očekáváním.
6. **Nejvíc pod očekáváním jsou Indie (9 % očekávaných medailí), Japonsko, Saúdská Arábie, Mexiko, Brazílie a Indonésie.** Mírně pod očekáváním jsou i USA (91 %): model od nejbohatší velké země čeká ještě víc.
7. **Výsledky jsou robustní** vůči bojkotům 1980 a 1984 i vůči volbě modelu (negativně binomický místo Poissonova). Pořadí zemí nad a pod očekáváním se nemění (část 4.8).

**Verdikt:** Hypotéza je potvrzena **částečně**.
- Populace i bohatství jsou významné faktory a efekt pořadatele existuje.
- Na predikci ale nestačí.
- Efekt pořadatele se dá z velké části vysvětlit větší výpravou a širším záběrem. Malá „čistá“ výhoda domácího prostředí ale zůstává, když velikost měříme disciplínami místo sportovců. Rozkladem výhody se podrobně zabývá hypotéza B.
- **Největším zdrojem nadvýkonnosti je politický systém.** Ten v hypotéze původně nebyl.

---

## 1. Data

| Zdroj | Soubor | Co z něj bereme |
|---|---|---|
| Olympedia (Olympic_1) | `Olympic_Games_Medal_Tally.csv` | počet medailí země na hrách |
| Olympedia (Olympic_1) | `Olympic_Athlete_Event_Results.csv` | seznam zúčastněných zemí, velikost výpravy |
| Olympedia (Olympic_1) | `Olympics_Games.csv` | pořadatel, roky her |
| Maddison Project Database 2023 | `MADDISON/mpd2023_web.xlsx` | HDP na obyvatele (mezinárodní USD 2011, PPP) a populace |

**Proč Olympic_1, a ne `athlete_events.csv` (Olympic_2):**
- V medailovém pořadí Olympic_1 je týmová medaile započítaná **jednou**. V `athlete_events.csv` má každý člen týmu vlastní řádek, takže basketbalové zlato by se počítalo 12×.
- Olympic_1 sahá až do roku 2020.

**Proč Maddison, a ne Světová banka:** První verze analýzy používala data Světové banky (`data/GDP`, `data/POP`). Tam ale chyběla ekonomická data pro **17 % všech medailí**:
- Světová banka nevede zaniklé státy (SSSR, Československo, Jugoslávie).
- U většiny komunistických zemí (Polsko, Rumunsko, Bulharsko, Maďarsko) nemá HDP pro roky před 1990.
- Nevede Tchaj-wan a Severní Koreu.

Sečtení nástupnických států by pomohlo jen pro rok 1992, protože jejich HDP začíná kolem roku 1990. Maddison má samostatné řady pro SSSR, Československo i Jugoslávii za celé období. HDP měří v **paritě kupní síly (PPP)**, která je pro srovnání bohatství zemí vhodnější než běžné dolary. Srovnání obou zdrojů je v části 4.7.

## 2. Předzpracování

### 2.1 Tabulka země × hry
- Jeden řádek = jedna země na jedněch letních hrách, kterých se zúčastnila, i když nezískala medaili.
- Země bez medaile má 0. To je důležité, jinak by model viděl jen úspěšné země.
- Výsledek po připojení ekonomických dat: **2 051 řádků, 172 zemí, 16 her**. **53 % řádků má nulu medailí.**

### 2.2 Normalizace na podíly
Počet disciplín roste (461 medailí v roce 1960, 1 080 v roce 2020). Proto pracujeme s **podíly**:
- `podil_medaili` = medaile země / všechny medaile her
- `podil_vypravy` = sportovci země / všichni sportovci her
- `podil_hdp` = HDP země / světové HDP ve stejném roce
- `podil_pop` = populace země / světová populace
- `hdp_obyv_rel` = podil_hdp / podil_pop = HDP na obyvatele vůči světovému průměru (1 = světový průměr)

**Jak se počítá světový úhrn:**
- Maddison vede SSSR, Československo a Jugoslávii zároveň jako celek i po jednotlivých nástupcích (Rusko, Ukrajina…), a to i pro roky před rozpadem.
- Prostý součet by tyto země započítal dvakrát. Do světového úhrnu proto bereme nástupce a z celku jen tu část, kterou nástupci v daném roce nepokrývají (Česko má data až od 1970, Slovensko od 1985).

### 2.3 Sjednocení kódů zemí (NOC → ISO3)
- Olympijské kódy (NOC) se od kódů ISO3 liší asi u 100 zemí. Převodní tabulka je ruční (`NOC2ISO` v notebooku).
- **Past:** některé kódy existují v obou systémech, ale znamenají **jinou zemi**:
  - `CHI` je v NOC Chile, v ISO Normanské ostrovy
  - `BRN` je v NOC Bahrajn, v ISO Brunej
  - `VNM` je v NOC Jižní Vietnam, ISO `VNM` odpovídá NOC `VIE`

  Bez kontroly by se tyto země tiše spojily se špatnými daty.
- **Zaniklé a složené státy:**

  | NOC | Maddison |
  |---|---|
  | `URS` (SSSR) | `SUN` |
  | `TCH` (Československo) | `CSK` |
  | `YUG` (Jugoslávie) | `YUG` |
  | `TPE` (Tchaj-wan) | `TWN` |
  | `EUN` (Společný tým 1992) | SSSR bez Estonska, Lotyšska a Litvy, které startovaly samostatně |
  | `SCG` (Srbsko a Černá Hora 1996–2004) | Srbsko + Černá Hora |

- Rusko na OH 2020 startovalo jako `ROC`. Kód je sjednocený na `RUS`.

### 2.4 Odvozené proměnné (feature engineering)

| Proměnná              | Význam                                                                                           |
| --------------------- | ------------------------------------------------------------------------------------------------ |
| `log_pop`             | logaritmus podílu na světové populaci: **velikost** země                                         |
| `log_hdp_obyv`        | logaritmus HDP na obyvatele vůči světovému průměru: **bohatství** země                           |
| `log_hdp`             | logaritmus podílu na světovém HDP (= `log_pop` + `log_hdp_obyv`), jen pro srovnávací model M0    |
| `log_vyprava`         | logaritmus podílu země na všech sportovcích her                                                  |
| `log_lag`, `lag_nula` | podíl medailí na **posledních hrách, kterých se země zúčastnila**; příznak, že tam nezískala nic |
| `poradatel`           | země hry pořádá                                                                                  |
| `poradatel_pristi`    | země pořádá příští letní hry                                                                     |
| `rezim`               | komunistický (v době her) / postkomunistický (od 1992) / ostatní                                 |

**Jak je postavený lag:**
- Bere se poslední hry, **kterých se země zúčastnila**. USA má tedy v roce 1984 lag z roku 1976, ne nulu kvůli bojkotu v roce 1980.
- Nástupnické státy přebírají lag předchůdce: SSSR → Společný tým (1992) → Rusko (1996) a NSR + NDR → Německo (1992).
- Rok nástupnictví je zadaný ručně, protože kódy `GER` a `RUS` existovaly už před válkou.

### 2.5 Pokrytí ekonomickými daty

| Období | Podíl medailí zemí s daty: Světová banka | Podíl medailí zemí s daty: Maddison |
|---|---|---|
| 1960–1968 | 62–64 % | **95–100 %** |
| 1972–1988 | 36–64 % (1984: 90 %) | **79–100 %** |
| 1992–2020 | 83–99 % | **99–100 %** |

**Co zůstává bez dat:**
- **NDR** (409 medailí, 1968–1988): Maddison ji samostatně nevede. Odtud nižší pokrytí v letech 1972–1988.
- **Severní Korea před rokem 1990** (12 medailí).
- **Asi 40 malých států** (Bahamy, Fidži, Grenada, tichomořské ostrovy…), které Maddison nevede. Proto je v analýze 172 zemí místo 202. Dohromady mají jen pár desítek medailí.

## 3. Metoda

### 3.1 Proč Poissonova regrese
- **Cíl je počet medailí.** Je nezáporný a celočíselný, 53 % hodnot je nula a rozdělení je silně zešikmené.
- **Lineární regrese na podílu se nehodí.** Předpovídala by záporné hodnoty a logaritmus nuly neexistuje.
- **Offset převádí model na podíly.** Poissonův GLM s offsetem `log(počet medailí na hrách)` ve skutečnosti modeluje **podíl** medailí.
- **Koeficienty jsou násobky.** Hodnota `exp(b)` říká, kolikrát víc medailí model očekává.
- **Intervaly spolehlivosti jsou cluster-robustní podle země.** Data trpí jevem zvaný _nadměrný rozptyl_ (= je ve statistice situace, kdy mají data větší rozptyl (variabilitu), než jaký předpokládá zvolený statistický model) a stejná země se v nich opakuje až 16×. Bez této úpravy by byly intervaly spolehlivosti příliš úzké.
- **Kontrola: negativně binomický model** nadměrný rozptyl modeluje přímo. Výsledky srovnání jsou v části 4.8.

### 3.2 Varianty modelu

| Model             | Proměnné                                                       | K čemu slouží                                                |
| ----------------- | -------------------------------------------------------------- | ------------------------------------------------------------ |
| **M0 jen HDP**    | celkové HDP, pořadatel, příští pořadatel, režim                | srovnání: co přidá rozdělení HDP na populaci a bohatství     |
| **M1 strukturní** | populace, HDP na obyvatele, pořadatel, příští pořadatel, režim | hlavní model pro interpretaci koeficientů                    |
| **M1 bez režimu** | populace, HDP na obyvatele, pořadatel, příští pořadatel        | **rezidua**: „víc/méně, než odpovídá velikosti a bohatství“  |
| **M2 + výprava**  | M1 + velikost výpravy                                          | kontrola: zůstane efekt pořadatele i při stejně velkém týmu? |
| **M3 + lag**      | M2 + podíl na minulých hrách                                   | predikce; rezidua = „nečekaná změna oproti minulosti“        |

**Proč rezidua počítáme z modelu bez režimu:** Politický režim je jedno z možných *vysvětlení* nadvýkonnosti, ne její součást. Kdyby byl v modelu, rezidua by srovnávala komunistické země jen mezi sebou. Česko by například vyšlo „pod očekáváním“ jen proto, že je pod průměrem postkomunistických zemí včetně Ruska.

**Pozor na M2 a M3.** Velikost výpravy je částečně **důsledkem** síly země: silná země má víc kvalifikovaných sportovců. Pro M2 a M3 je to tzv. „špatná kontrola“, která může pohltit část skutečného efektu. Proto M1 slouží pro interpretaci a M2 a M3 pro kontrolu mechanismu a pro predikci.

### 3.3 Validace
- Data jsou rozdělená **podle času**: trénink na hrách 1960–2008, test na hrách 2012, 2016 a 2020 (496 řádků).
- Náhodné rozdělení by bylo zavádějící. Model by viděl stejnou zemi na sousedních hrách, což je únik informace (leakage).
- **Srovnávané modely:**
  - naivní model „stejný podíl jako minule“
  - OLS na `log(podíl + 0,01)`
  - Poisson M0–M3
  - Random Forest se stejnými proměnnými jako M3
- **Metriky:**
  - MAE a RMSE na počtech medailí
  - R²
  - Spearmanovo ρ: jak dobře model seřadí země

## 4. Výsledky

### 4.1 Ekonomika a medaile

![HDP vs medaile](../../figures/hypoteza_A/01_hdp_vs_medaile.png)

- **Silná závislost:** Spearmanovo ρ mezi podílem na světovém HDP a podílem na medailích je 0,65.
- **Pořadatelé (červeně) leží většinou v horní části mraku bodů.**
- **Pás dole:** jsou to země s nulou medailí.

### 4.2 Koeficienty

| Proměnná                                 | M0 jen HDP | M1 strukturní                    | M2 + výprava                | M3 + lag                     |
| ---------------------------------------- | ---------- | -------------------------------- | --------------------------- | ---------------------------- |
| podíl HDP (elasticita)                   | **0,76**   | –                                | –                           | –                            |
| populace (elasticita)                    | –          | **0,65**                         | 0,20                        | 0,07                         |
| HDP na obyvatele (elasticita)            | –          | **1,30**                         | 0,30                        | 0,05 (n. s.)                 |
| pořadatel                                | ×1,85      | **×1,77** (1,41–2,23), p < 0,001 | ×0,94 (0,81–1,09), p = 0,40 | ×1,12 (1,00–1,26), p = 0,056 |
| příští pořadatel                         | ×1,29      | **×1,27** (1,02–1,59), p = 0,036 | ×1,04, n. s.                | ×1,14, n. s.                 |
| komunistický režim                       | ×2,39      | **×4,70** (2,95–7,47)            | ×2,05                       | ×1,35                        |
| postkomunistický                         | ×3,32      | **×3,98** (2,95–5,37)            | ×2,02                       | ×1,34                        |
| velikost výpravy (na jednotku logaritmu) | –          | –                                | ×3,19                       | ×2,02                        |
| pseudo-R² (deviance)                     | 0,73       | 0,78                             | 0,89                        | 0,92                         |

V závorkách je 95% interval spolehlivosti. „n. s.“ znamená statisticky nevýznamné.

![Koeficienty](../../figures/hypoteza_A/02_koeficienty.png)

**Interpretace:**
- **Bohatství je silnější faktor než velikost.**
  - Dvojnásobná populace: 2^0,65 ≈ **1,6× víc medailí**. Výnosy z velikosti jsou klesající.
  - Dvojnásobné HDP na obyvatele: 2^1,30 ≈ **2,5× víc medailí**. Bohatství tedy medaile zvyšuje víc než úměrně.
- **Populace zlepšila model** oproti M0 (pseudo-R² z 0,73 na 0,78). Rozdělení HDP na velikost a bohatství tedy pomáhá.
- **Komunistický režim ×4,7.** Komunistická země získávala téměř pětkrát víc medailí než kapitalistická země stejné velikosti a bohatství.
- **Pořadatel ×1,77 v M1, ale ×0,94 v M2.** Celý efekt pořadatele pohltí velikost výpravy. Pořadatel posílá v mediánu **1,74× víc sportovců** než na předchozí hry (automatická kvalifikace ve všech sportech). Data tedy nevylučují efekt domácího prostředí, ale ukazují, že **největší část výhody jde přes větší tým**. Počet sportovců je ale u pořadatele uměle nafouknutý. S počtem disciplín jako kontrolou zůstává pořadateli ×1,15 (část 4.9).
- **V M3 je efekt pořadatele ×1,12 na hranici významnosti** (p = 0,056). I při stejné výpravě a stejné minulé formě může tedy pořadatel mít malou dodatečnou výhodu kolem 10 %. To je námět pro hypotézu B.
- **Příští pořadatel ×1,27.** Náběh je vidět už 4 roky před pořádáním a jde stejnou cestou, tedy přes větší výpravu.

### 4.3 Validace na hrách 2012–2020

| Model | MAE | RMSE | R² | Spearman |
|---|---|---|---|---|
| naivní (stejně jako minule) | **1,70** | **3,50** | **0,943** | **0,882** |
| OLS log-podíl (M3) | 2,29 | 5,78 | 0,845 | 0,880 |
| Poisson M0 jen HDP | 5,04 | 15,61 | −0,127 | 0,735 |
| Poisson M1 strukturní | 4,51 | 13,86 | 0,112 | 0,751 |
| Poisson M2 + výprava | 2,27 | 5,31 | 0,870 | 0,864 |
| Poisson M3 + lag | 1,75 | 3,69 | 0,937 | 0,881 |
| Random Forest (M3) | 1,86 | 4,73 | 0,896 | 0,868 |

![Predikce na testu](../../figures/hypoteza_A/03_predikce_test.png)

**Interpretace:**
- **Nejlepší predikcí je minulý výsledek.** Žádný model naivní lag nepřekonal. Poisson M3 je mu velmi blízko, Random Forest je o něco horší.
- **Random Forest to potvrzuje:** důležitost proměnných je lag 0,87, výprava 0,07, populace 0,05 a HDP na obyvatele 0,01.
- **Modely jen s ekonomikou a populací (M0, M1) na nových hrách předpovídají špatně** (R² −0,13 a 0,11). Velké chyby dělají hlavně u velkých zemí, například u Číny, jejíž ekonomika po roce 2008 rostla rychleji než počet medailí. M1 je proto vhodný na otázku „kdo vybočuje“, ne na předpověď.

### 4.4 Kdo získává víc nebo méně, než odpovídá velikosti a bohatství

Jsou to rezidua modelu M1 bez režimu. Skutečné a očekávané medaile jsou sečtené za roky 1960–2020. Do přehledu jsou zařazené jen země s alespoň 5 hrami a očekáváním alespoň 5 medailí (137 zemí).

![Rezidua zemí](../../figures/hypoteza_A/04_rezidua_zeme.png)

**Nad očekáváním (poměr skutečnost / očekávání):**

| Země          | Her | Medaile | Očekávání | Poměr    |
| ------------- | --- | ------- | --------- | -------- |
| Kuba          | 14  | 229     | 18,2      | **12,6** |
| Jamajka       | 15  | 80      | 9,7       | **8,3**  |
| Severní Korea | 7   | 43      | 6,0       | 7,2      |
| Keňa          | 14  | 113     | 15,8      | 7,2      |
| Maďarsko      | 15  | 335     | 54,2      | 6,2      |
| Bulharsko     | 15  | 218     | 36,9      | 5,9      |
| Gruzie        | 7   | 40      | 7,1       | 5,6      |
| Mongolsko     | 14  | 30      | 5,5       | 5,5      |
| Rumunsko      | 16  | 289     | 65,2      | 4,4      |
| Etiopie       | 13  | 58      | 13,8      | 4,2      |
| Bělorusko     | 7   | 85      | 20,4      | 4,2      |
| Ukrajina      | 7   | 139     | 37,3      | 3,7      |
| SSSR          | 7   | 841     | 275,7     | 3,1      |

**Nad očekáváním (absolutně, medaile na hry):**

| Země      | Medaile na hry nad očekáváním | Poměr |
| --------- | ----------------------------- | ----- |
| SSSR      | **+80,8**                     | 3,1   |
| Rusko     | +45,4                         | 2,8   |
| Maďarsko  | +18,7                         | 6,2   |
| Německo   | +16,5                         | 1,5   |
| Austrálie | +15,5                         | 2,2   |
| Kuba      | +15,1                         | 12,6  |

**Pod očekáváním (absolutně, medaile na hry):**

| Země | Medaile na hry pod očekáváním | Poměr |
|---|---|---|
| Indie | −16,8 | **0,09** |
| Japonsko | −16,7 | 0,63 |
| Saúdská Arábie | −11,0 | **0,03** |
| USA | −10,5 | 0,91 |
| Mexiko | −10,2 | 0,27 |
| Brazílie | −9,4 | 0,49 |
| Indonésie | −9,0 | 0,23 |
| SAE | −7,1 | **0,03** |
| Argentina | −6,4 | 0,29 |
| Tchaj-wan | −6,0 | 0,30 |

**Interpretace:**
- **Východní blok dominuje.** Z 13 zemí s nejvyšším poměrem jich 10 je komunistických nebo postkomunistických. SSSR a Rusko získávaly v absolutních číslech nejvíc medailí nad očekávání ze všech zemí. Odpovídá to známé cílené státní podpoře vrcholového sportu.
- **Specializace:** Jamajka, Keňa a Etiopie vyhrávají v jediné oblasti (sprint, vytrvalostní běh), kde mají výjimečnou tradici.
- **Austrálie:** cílené financování (Australian Institute of Sport) a vodní sporty.
- **Bohaté země bez sportovní tradice** (Saúdská Arábie, SAE) získaly jen 3 % očekávaných medailí. Bohatství samo medaile nepřinese.
- **Velké rozvojové a středně příjmové země** (Indie, Indonésie, Mexiko, Brazílie, Argentina) jsou výrazně pod očekáváním. Mají velkou populaci, ale nepřevádějí ji do sportovních výsledků.
- **USA jsou mírně pod očekáváním (91 %).** Model od velké a velmi bohaté země čeká ještě víc. Dvojnásobné bohatství podle modelu znamená 2,5× víc medailí a u nejbohatších zemí to nadsazuje.

### 4.5 Komunistické státy v čase

![Režim v čase](../../figures/hypoteza_A/05_rezim_v_case.png)

Graf ukazuje poměr skutečných a očekávaných medailí (M1 bez režimu) pro tři skupiny zemí.

- **Komunistické státy 1960–1988:** stabilně **3,2–3,9× nad očekáváním**. Vrchol v roce 1980 odpovídá bojkotu západních zemí v Moskvě.
- **Po roce 1990 výhoda klesá:** 2,6× v roce 1992, 1,3× v roce 2004 a **0,9× v roce 2020**. Dnešní komunistické země (hlavně Čína, Kuba, Severní Korea) už získávají zhruba tolik, kolik odpovídá jejich velikosti a bohatství.
- **Postkomunistické země** začínaly v roce 1992 na 3,9× a do roku 2008 klesly na 2×. **Na této úrovni se drží dodnes.** Sportovní tradice a infrastruktura z doby socialismu tedy přetrvávají i po zániku státního systému.
- **Ostatní země** jsou mírně pod 1 (0,5–0,9), protože východní blok jim bral medaile. S ústupem východního bloku se ostatní země blíží jedničce.

### 4.6 Největší překvapení jednotlivých her (rezidua M3)

| Hry | Země | Medaile | Očekávání M3 | Vysvětlení |
|---|---|---|---|---|
| 1984 | USA | 174 | 117 | pořadatel a bojkot východního bloku |
| 1984 | Rumunsko | 53 | 20 | jediná země východního bloku, která bojkot nedodržela |
| 1984 | Čína | 32 | 5 | první účast po 32 letech a bojkot |
| 1960 | SSSR | 103 | 79 | model podcenil už tak velký zisk z roku 1956 (98 medailí) |
| 1968 | NSR | 26 | 4 | první samostatný start (dřív společný německý tým) |
| 1996 | Ukrajina | 23 | 4 | první samostatný start, lag nezná sovětskou minulost |
| 2008 | Rusko | 60 | 90 | výrazný pokles oproti 2004 |
| 1988 | Kanada | 10 | 39 | návrat na běžnou úroveň po bojkotových hrách 1984 (44 medailí) |

Část „překvapení“ jsou artefakty dat (bojkoty, nové státy). U Ukrajiny 1996 by pomohlo napojit lag na Společný tým 1992.

### 4.7 Srovnání: Světová banka vs. Maddison

| | Světová banka | Maddison |
|---|---|---|
| Řádků / zemí | 2 260 / 202 | 2 051 / 172 |
| Medaile bez ekonomických dat | 17 % | 4 % (hlavně NDR) |
| Elasticita populace | 0,68 | 0,65 |
| Elasticita HDP na obyvatele | 0,86 | **1,30** |
| Pořadatel (M1) | ×1,74 | ×1,77 |
| Pořadatel (M2 + výprava) | ×0,88, n. s. | ×0,94, n. s. |

**Výsledky pro pořadatele i populaci jsou robustní, na zdroji dat nezávisí.** Liší se dvě věci:
- **Efekt bohatství je s Maddisonem silnější.** Parita kupní síly lépe zachycuje skutečnou životní úroveň než běžné dolary, které chudé země podhodnocují.
- **Teprve s Maddisonem je vidět skutečný rozsah výhody východního bloku**, protože se do dat dostaly SSSR, Rumunsko, Polsko a Bulharsko i před rokem 1990.

### 4.8 Kontroly robustnosti: bojkoty a negativně binomický model

Notebook, sekce 11.

**Bojkot jako proměnná.**
- Podíly medailí se v každých hrách sčítají na 100 %. Když chybí silné země, ostatní dostanou větší podíl.
- `uvolneno` = podíl medailí, který na referenčních hrách získaly země, jež na letošních hrách chybí. Referenční hry jsou předchozí hry, pro rok 1984 jsou to hry 1976, protože v roce 1980 chyběl Západ. Nástupnické státy se nepočítají jako chybějící.
- Vychází **1980: 30 %** a **1984: 51 %**. V ostatních letech je hodnota pod 3 %.
- Do modelu vstupuje `log_bojkot = −log(1 − uvolneno/100)`. Koeficient 1 by znamenal, že se uvolněné medaile rozdělí mezi přítomné země úměrně jejich síle.

| Model | exp(b) pro `log_bojkot` | 95% IS | p |
|---|---|---|---|
| M1 strukturní | 1,55 (b = 0,44) | 1,16–2,07 | 0,003 |
| M2 + výprava | 0,97 (b = −0,03) | 0,73–1,30 | 0,84 |
| M3 + lag | 1,53 (b = 0,42) | 1,27–1,83 | < 0,001 |

- **Uvolněné medaile se rozdělují, ale méně než úměrně** (b ≈ 0,4, tedy méně než 1). V M2 efekt mizí: bojkot se projeví už ve větším podílu na sportovcích, protože chybějící země nemají výpravu.
- **Ostatní koeficienty se nemění** (pořadatel ×1,67 místo ×1,77, režim, populace i HDP prakticky stejně).
- **Tabulka nadvýkonu se nemění.** Pořadí zemí je totožné (Spearman 1,00), Kuba 12,57 → 12,61.
- **Proč je dopad tak malý:** model M1 bez režimu podhodnocuje celé hry 1980 o 49 %, ale hry 1984 jen o 6 %. Model totiž východnímu bloku nadvýkon nepřisuzuje, takže jeho absence v roce 1984 v očekávání „uvolní“ mnohem méně medailí, než kolik jich blok ve skutečnosti získával. Jedna společná proměnná pro oba roky je proto kompromis.

**Negativně binomický model (NB2).**
- Poisson předpokládá, že rozptyl je roven střední hodnotě. Data jsou silně overdispergovaná (odhad `alpha` = 1,25 v M1), takže Poisson dává velkou váhu největším zemím (USA, SSSR, Čína). NB2 jejich vliv snižuje.

| | Poisson M1 | NB M1 | Poisson M3 | NB M3 |
|---|---|---|---|---|
| populace (×, na jednotku logaritmu) | 1,91 | 2,08 | 1,07 | 1,07 |
| HDP na obyvatele | 3,66 | 2,86 | 1,05 | 1,01 |
| pořadatel | ×1,77 | **×2,56** | ×1,12 | ×1,02 |
| příští pořadatel | ×1,27 | ×1,79 | ×1,14 | ×1,28 |
| komunistický režim | ×4,70 | **×8,71** | ×1,35 | ×1,45 |
| postkomunistický | ×3,98 | ×4,33 | ×1,34 | ×1,57 |

- **Efekt pořadatele i režimu je v NB silnější.** Tyto závěry tedy nejsou dané jen několika velkými zeměmi.
- **Pořadí zemí v tabulce nadvýkonu je prakticky totožné** (Spearman 0,9995). Poměry se mění jen málo: Kuba 12,6 → 12,3, Keňa 7,2 → 6,7, SSSR 3,05 → 2,75, Čína 1,10 → 0,94.
- **Na testu 2012–2020 předpovídá NB hůř** (M3: MAE 1,93 proti 1,75, R² 0,91 proti 0,94; M1: R² −4,5). Protože se méně řídí velkými zeměmi, u nich výrazně přestřeluje.
- **Hlavním modelem proto zůstává Poisson.** NB slouží jako kontrola, že závěry nezávisejí na předpokladu o rozptylu.

### 4.9 Kontrola: počet sportovců, nebo záběr?

Notebook, sekce 11e.

**Proč:** větší výprava nemusí znamenat víc medailí. Pořadatel díky automatické kvalifikaci posílá sportovce i do disciplín, kde by se jinak nekvalifikoval a kde má malou šanci. V disciplíně navíc nemůže získat víc medailí, než kolik se rozdává: tři cyklisté mají tři možné medaile, deset cyklistů také jen tři.

**Dvě alternativní měřítka velikosti:**
- `discipliny` = počet disciplín, ve kterých země startovala
- `mozne` = kolik medailí mohla země nejvýš získat: v každé disciplíně min(počet startů, počet rozdaných medailí), sečteno za hry. Tým je jeden start. Box, judo a zápas mají díky dvěma bronzům 4 medailové pozice.

Všechna tři měřítka spolu silně korelují (Spearman 0,97–0,995). U pořadatele se ale chovají jinak:

| oproti předchozím hrám (medián) | podíl sportovců | podíl disciplín | podíl možných medailí |
|---|---|---|---|
| pořadatel | **1,75×** | 1,36× | 1,38× |

**M2 s různými měřítky velikosti:**

| kontrola velikosti | pořadatel | 95% IS | p | pseudo-R² |
|---|---|---|---|---|
| počet sportovců (M2) | ×0,94 | 0,81–1,09 | 0,40 | 0,891 |
| počet disciplín | **×1,15** | 1,00–1,32 | 0,052 | 0,876 |
| možné medaile | **×1,13** | 0,98–1,30 | 0,084 | 0,890 |
| sportovci + možné medaile | ×1,01 | 0,86–1,17 | 0,95 | 0,894 |

- **Závěr „efekt pořadatele zmizí s výpravou“ závisí na měřítku.** S počtem sportovců efekt mizí, s disciplínami nebo možnými medailemi zůstává asi 13–15 % na hranici významnosti.
- Když jsou v modelu sportovci i možné medaile zároveň, efekt opět mizí. Rozhodnout, která kontrola je „správná“, z jednoho modelu nejde: všechny tři měřítka jsou zčásti důsledkem síly země.
- **Hypotéza B** proto výhodu pořadatele přímo rozkládá na šíři záběru, hloubku a úspěšnost. Asi 38 % výhody tvoří vyšší úspěšnost, kterou automatická kvalifikace vysvětlit nedokáže.

## 5. Omezení

1. **NDR v datech chybí** (409 medailí). Byla to jedna z nejúspěšnějších zemí poměrem k velikosti, takže výhoda východního bloku je v letech 1968–1988 spíš podhodnocená.
2. **Chybí asi 40 malých států**, které Maddison nevede (Bahamy, Fidži…). Mají dohromady jen pár desítek medailí.
3. **NSR (1972–1988) je napojená na data sjednoceného Německa.** HDP i populace jsou tedy nadhodnocené a očekávání pro NSR je nadsazené.
4. **Ekonomická data pro komunistické země jsou odhady** historiků. Oficiální statistiky těchto zemí byly nespolehlivé, takže nejistota je u nich větší.
5. **Velikost výpravy je částečně důsledkem síly země.** Pokles efektu pořadatele v M2 proto neznamená, že efekt neexistuje, ale že jde přes větší tým. Stejně tak počet disciplín a možné medaile (část 4.9).
6. **Bojkoty 1980 a 1984** výrazně mění rozdělení medailí. Jsou v datech ponechané. Kontrola s proměnnou bojkotu (část 4.8) ukazuje, že na koeficienty ani na pořadí zemí vliv nemají, ale rezidua jednotlivých zemí v letech 1980 a 1984 je potřeba číst opatrně.
7. **Pořadatelů je málo** (16 her). Intervaly spolehlivosti efektu pořadatele jsou proto široké.
8. **Jde o korelaci.** Vysvětlení reziduí (tradice, státní podpora) jsou interpretace, ne prokázané příčiny.

## 6. Návrhy na další kroky

- **Doplnit NDR** z jiného zdroje, například z historických odhadů HDP Východního Německa.
- **Hypotéza B:** efekt pořadatele zvlášť pro sporty hodnocené rozhodčími a pro měřitelné sporty, a průběh t−2 … t+2. Výsledek M3 (×1,12, p = 0,056) naznačuje malou dodatečnou výhodu domácího prostředí.
- **Zimní hry** jako druhý vzorek pro efekt pořadatele.
- **Sporty východního bloku:** ve kterých sportech získával východní blok nejvíc medailí nad očekávání (vzpírání, zápas, gymnastika?).

## Technické poznámky

- Notebook se spouští ze složky `src/` (cesty `../data`, `../figures`).
- Potřebné balíčky: pandas, numpy, matplotlib, statsmodels, scikit-learn, scipy, openpyxl.
- Data: `data/MADDISON/mpd2023_web.xlsx`, staženo 7. 12. 2026 z Dataverse (doi:10.34894/INZBF2).
- Data Světové banky (`data/GDP`, `data/POP`) notebook už nepoužívá. Zůstávají jen pro srovnání v části 4.7.
- **Citace:** Bolt, J. a van Zanden, J. L. (2024). Maddison style estimates of the evolution of the world economy: A new 2023 update. *Journal of Economic Surveys*. Podmínky citace jsou v listu „Notes“ v souboru.
