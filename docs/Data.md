# Data ke stažení

Datasety jsou dohromady moc velké (asi 138 MB), proto nejsou součástí odevzdané práce. Tady jsou odkazy a postup, jak je stáhnout a kam je uložit.

## Data potřebná ke spuštění

| Dataset | Odkaz | Potřebné soubory | Kam uložit |
|---|---|---|---|
| Olympic Historical Dataset From Olympedia.org (1896–2022) | [Kaggle](https://www.kaggle.com/datasets/josephcheng123456/olympic-historical-dataset-from-olympediaorg) | `Olympic_Athlete_Event_Results.csv`, `Olympic_Games_Medal_Tally.csv`, `Olympics_Games.csv`, `Olympics_Country.csv` | `data/Olympic_1/` |
| Maddison Project Database 2023 | [stránka projektu](https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023) (verze pro Excel), [DOI: 10.34894/INZBF2](https://doi.org/10.34894/INZBF2) | `mpd2023_web.xlsx` | `data/MADDISON/` |
| Pořadatelé her | není ke stažení, je přiložen k práci | `poradatel.csv` | `data/` |

Stažení z Kaggle může vyžadovat přihlášení (účet je zdarma).

## Postup

1. Stáhněte oba datasety z odkazů v tabulce a archiv z Kaggle rozbalte.
2. Soubory uložte podle struktury níže. Názvy souborů a složek musí přesně souhlasit.
3. Spusťte notebooky ze složky `src/` (viz README).

```
data/
  poradatel.csv
  MADDISON/
    mpd2023_web.xlsx
  Olympic_1/
    Olympic_Athlete_Event_Results.csv
    Olympic_Games_Medal_Tally.csv
    Olympics_Country.csv
    Olympics_Games.csv
```

## Kontrola stažených souborů

Datasety se mohou časem aktualizovat. Práce vznikla s touto verzí:

| Soubor | Řádků (bez hlavičky) | Sloupců | Velikost |
|---|---|---|---|
| `Olympic_Athlete_Event_Results.csv` | 316 834 | 11 | 32,3 MB |
| `Olympic_Games_Medal_Tally.csv` | 1 807 | 9 | 93 kB |
| `Olympics_Games.csv` | 64 | 11 | 10 kB |
| `Olympics_Country.csv` | 235 | 2 | 4 kB |
| `mpd2023_web.xlsx` (list „Full data“) | 131 144 | 6 | 4,9 MB |
| `poradatel.csv` | 54 | 5 | 2 kB |

## Další data (ke spuštění nejsou potřeba)

| Dataset | Odkaz | Složka | Poznámka |
|---|---|---|---|
| 120 years of Olympic history: athletes and results (1896–2016) | [Kaggle](https://www.kaggle.com/datasets/heesoo37/120-years-of-olympic-history-athletes-and-results) | `data/Olympic_2/` | Nepoužito: týmová medaile je v něm započítaná za každého člena týmu. |
| Světová banka, Population, total (SP.POP.TOTL) | [stránka ukazatele](https://data.worldbank.org/indicator/SP.POP.TOTL), [přímo CSV](https://api.worldbank.org/v2/en/indicator/SP.POP.TOTL?downloadformat=csv) | `data/POP/` | Z první verze analýzy, nahrazeno databází Maddison. |

Dataset z Olympedie obsahuje i soubory `Olympic_Athlete_Bio.csv` a `Olympic_Results.csv`. Práce je nepoužívá.

## Citace

Bolt, J. a van Zanden, J. L. (2024). Maddison style estimates of the evolution of the world economy: A new 2023 update. *Journal of Economic Surveys*. Licence dat: CC BY 4.0.
