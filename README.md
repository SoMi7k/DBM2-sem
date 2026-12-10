# Olympijské hry: kdo získává víc medailí, než by měl?

Semestrální práce z předmětu DBM2, ZS 2026. Zadání je v [docs/Zadani.md](docs/Zadani.md).

## O čem práce je

Na olympiádě vyhrávají hlavně velké a bohaté země. Zajímalo mě, **jak moc to platí a kdo z toho pravidla vybočuje**:

- Kolik medailí „by měla“ země získat podle své velikosti a bohatství a které země mají dlouhodobě víc nebo méně?
- Pomáhá pořádání her? A pokud ano, **proč**: jen díky automatické kvalifikaci, nebo i díky lepším výkonům doma?

Práce má dvě hypotézy, které na sebe navazují. **A** postaví model „očekávaného“ počtu medailí. **B** se podrobně podívá na jednu jeho proměnnou, na výhodu pořadatele.

## Data

| Zdroj | Co z něj beru |
|---|---|
| [Olympedia](https://www.olympedia.org/) (Kaggle, `data/Olympic_1`) | medailová pořadí, výsledky každého sportovce v každé disciplíně, pořadatelé |
| [Maddison Project Database 2023](https://www.rug.nl/ggdc/historicaldevelopment/maddison/) (`data/MADDISON`) | HDP na obyvatele (PPP) a populace zemí, i zaniklých (SSSR, Československo, Jugoslávie) |

- **Jednotka analýzy:** jedna země na jedněch hrách, i když nezískala žádnou medaili.
  Letní hry 1960–2020: 2 051 řádků, 172 zemí. Zimní hry 1960–2022: 932 řádků, 109 zemí.
- HDP a populace se berou **z roku konání her** a převádějí se na podíl vůči světu ve stejném roce.
- Hlavní kroky předzpracování: převod olympijských kódů zemí na ISO kódy (ručně, některé kódy znamenají v obou systémech jinou zemi), týmová medaile = 1 medaile, napojení nástupnických států (SSSR → Rusko, NSR + NDR → Německo), podíl medailí místo počtu (počet disciplín v čase roste).

## Hypotézy a výsledky

| | Hypotéza | Metoda | Verdikt |
|---|---|---|---|
| **A** | Podíl medailí lze z velké části vysvětlit velikostí a bohatstvím země. Pořadatel má kladný efekt i po jejich zohlednění. | Poissonova regrese (země × hry), validace na hrách 2012–2020 | **částečně potvrzena** |
| **B** | Pořadatel získá doma víc medailí než obvykle. Výhoda není jen automatická kvalifikace a je větší ve sportech hodnocených rozhodčími. | event study s fixními efekty, rozklad výhody, permutační test | **z velké části potvrzena** |

### Hypotéza A: kdo vybočuje z očekávání

Podrobně: [docs/hypothesis/hypoteza_A.md](docs/hypothesis/hypoteza_A.md) · notebook [src/hypoteza_A.ipynb](src/hypoteza_A.ipynb)

1. **Bohatství rozhoduje víc než velikost.** Dvojnásobná populace znamená asi 1,6× víc medailí, dvojnásobné HDP na obyvatele asi 2,5× víc.
2. **Pořadatel získá asi o 77 % víc medailí**, než odpovídá jeho velikosti a bohatství. Většina výhody ale jde přes větší výpravu (automatická kvalifikace). Když měřím záběr počtem disciplín, zbývá pořadateli malá „čistá“ výhoda kolem 15 %.
3. **Největší zdroj nadvýkonnosti je politický systém**, který v hypotéze původně nebyl. Komunistické země získávaly do roku 1988 asi 3,3× víc medailí, než by odpovídalo jejich velikosti a bohatství. V roce 2020 už jsou na úrovni ostatních. Postkomunistické země jsou stále asi 2× nad očekáváním.
4. **Nad očekáváním:** Kuba (12,6×), Jamajka, Severní Korea, Keňa, Maďarsko, Bulharsko. **Pod očekáváním:** Indie (9 % očekávaných medailí), Saúdská Arábie, Mexiko, Indonésie, Brazílie.
5. **Na předpověď příštích her model s ekonomikou nestačí** (R² na testu 0,11). Nejlepší předpovědí je výsledek země na minulých hrách.

![Země nad a pod očekáváním](figures/hypoteza_A/04_rezidua_zeme.png)

### Hypotéza B: odkud se bere výhoda pořadatele

Podrobně: [docs/hypothesis/hypoteza_B.md](docs/hypothesis/hypoteza_B.md) · notebook [src/hypoteza_B.ipynb](src/hypoteza_B.ipynb)

1. **Pořadatel získá doma 1,6× víc medailí** než ve svých ostatních letech. Náhodně vybraní „falešní pořadatelé“ takový efekt skoro nikdy nemají (permutační p = 0,002). Zimní hry to nezávisle potvrzují (×1,5).
2. **Před hrami se výhoda neprojevuje**, po hrách mírně doznívá.
3. **Asi 57 % výhody je šíře záběru** (pořadatel startuje ve víc disciplínách) a **asi 38 % vyšší úspěšnost** (lépe proměňuje své šance). Třetina výhody tedy není jen kvalifikace.
4. **Ve sportech hodnocených rozhodčími je výhoda větší** (×2,2 proti ×1,4), ale rozdíl je na hranici významnosti a z velké části ho nese box (viz kontroly níže).

![Rozklad výhody pořadatele](figures/hypoteza_B/02_rozklad_poradatele.png)

### Kontroly robustnosti

| Kontrola | Co se ukázalo | Dokument |
|---|---|---|
| Zimní hry jako druhý vzorek pro A | Bohatství je v zimě ještě důležitější, chybí zeměpis (Rakousko, Norsko). Efekt pořadatele se po zohlednění ekonomiky neprokázal. | [Kontrola_zimni_A.md](docs/support/Kontrola_zimni_A.md) |
| Jen sporty, kde je olympiáda vrchol (bez boxu, fotbalu, tenisu…) | A se nemění. V B zmizí rozdíl mezi hodnocenými a měřitelnými sporty: nesl ho hlavně box. | [Kontrola_vrchol_sporty_B.md](docs/support/Kontrola_vrchol_sporty_B.md) |
| Týmové vs. individuální disciplíny | V týmech je výhoda pořadatele téměř celá v kvalifikaci, „skutečná“ domácí výhoda je u jednotlivců. | [Tymy_jednotlivci_B.md](docs/support/Tymy_jednotlivci_B.md) |
| Bojkoty 1980 a 1984, negativně binomický model, Světová banka místo Maddisonu | Závěry ani pořadí zemí se nemění. | [hypoteza_A.md, části 4.7 a 4.8](docs/hypothesis/hypoteza_A.md) |

Všechny grafy na jednom místě: [docs/Grafy.md](docs/Grafy.md).

## Hlavní omezení

- **Jde o korelace.** Státní podpora sportu, tradice nebo vliv rozhodčích jsou možná vysvětlení, ne prokázané příčiny.
- **Pořadatelů je málo** (16 letních, 17 zimních her), proto permutační testy a bootstrap a proto široké intervaly.
- **NDR v ekonomických datech chybí** (409 medailí), takže výhoda východního bloku je v letech 1968–1988 spíš podhodnocená. Chybí i asi 40 malých států.
- **Velikost výpravy i počet disciplín jsou zčásti důsledkem síly země**, ne jen její příčinou. Kontroly přes ně jsou proto přibližné.

Podrobný seznam je v části „Omezení“ každého dokumentu.

## Struktura repozitáře

```        
docs/
  Zadani.md            zadání semestrální práce
  Grafy.md             přehled všech grafů
  Data.md              přehled vstupních dat (Olympedia, Maddison, Světová banka pro srovnání)
  hypothesis/          hlavní dokumenty hypotéz A a B
  support/             podpůrná explorace
  pptx/                prezentace
figures/               grafy uložené z notebooků
src/
  hypoteza_A.ipynb         hypotéza A, letní hry
  hypoteza_A_zimni.ipynb   hypotéza A, zimní hry a srovnání s letními
  hypoteza_B.ipynb         hypotéza B
  help/                    skripty pro podpůrnou exploraci a rozdělení sportů
```

## Jak to spustit

Python 3.15, balíčky: `pandas numpy matplotlib statsmodels scikit-learn scipy openpyxl`.
Nebo je v adrsáři soubor *requirements.txt*, kdy stačí udělat následující kroky.

```powershell
> cd src
> python -m venv .venv
> .\.venv\Scripts\activate
> pip install -r requirements.txt
```

- Notebooky se spouštějí ze složky `src/` (používají cesty `../data` a `../figures`). Grafy se uloží do `figures/`.
- Skripty kontrol se spouštějí také ze `src/` jako moduly, např. `python -m help.kontrola_vrchol`.
- Náhodné operace mají pevné semínko, výsledky jsou opakovatelné.
