# Kdo na olympiádě vyhrává víc, než by měl?

Semestrální práce z DBM2, ZS 2026. Autor: David Wimmer.

Zkoumám dvě otázky na datech z olympijských her od roku 1960:

- **Hypotéza A:** Dá se počet medailí země vysvětlit její velikostí a bohatstvím? Kdo z toho vybočuje?
- **Hypotéza B:** Jakou výhodu má pořadatel a odkud se bere?

## Jak hypotézy dopadly

| | Tvrzení | Výsledek | Proč |
|---|---|---|---|
| **A1** | Populace a bohatství vysvětlují velkou část medailí | ano, s omezením | vysvětlí 67 %, na nových hrách R² 0,73; minulý výsledek země ale předpovídá lépe (0,94) |
| **A2** | Pořadatel má víc medailí, než odpovídá jeho velikosti a bohatství | ano, v létě | 1,77× víc, hlavně díky větší výpravě; v zimě neprokázáno |
| **A3** | Některé země dlouhodobě vybočují | ano | Kuba 12,6× nad očekáváním, Indie má jen 9 % očekávaných medailí |
| **B1** | Pořadatel získá doma víc medailí než obvykle | ano | 1,61× v létě, 1,52× v zimě |
| **B2** | Výhoda začíná už před hrami a přetrvá po nich | ne | před hrami nic, po hrách jen náznak v létě |
| **B3** | Výhoda není jen ve větším počtu disciplín | ano | asi 65 % jsou disciplíny navíc, asi 31 % vyšší úspěšnost |
| **B4** | Výhoda je větší ve sportech s rozhodčími | neprokázáno | p = 0,05, bez boxu p = 0,20 |

## Jak jsem postupoval

1. **Data:** medaile a výsledky z Olympedie, HDP a populace z Maddison Project Database. Světovou banku jsem zkusil jako první, ale chyběla v ní data pro 17 % medailí (SSSR, Československo…).
2. **Příprava:** tabulka, kde jeden řádek je jedna země na jedněch hrách. Medaile převádím na podíl, protože se jich na každých hrách rozdává jiný počet.
3. **Hypotéza A:** Poissonova regrese, do které postupně přidávám faktory (populace, bohatství, pořadatel, režim, výprava, minulý výsledek) a sleduju, co který přinesl.
4. **Hypotéza B:** pořadatele srovnávám s jeho vlastními výsledky na jiných hrách. Že nejde o náhodu, ověřuju losováním falešných pořadatelů.

## Co je kde

| Soubor | Obsah |
|---|---|
| [docs/hypoteza_A.md](docs/hypoteza_A.md), [docs/hypoteza_B.md](docs/hypoteza_B.md) | shrnutí postupu a výsledků (**začít tady**) |
| [src/hypoteza_A.ipynb](src/hypoteza_A.ipynb), [src/hypoteza_B.ipynb](src/hypoteza_B.ipynb) | výpočty krok po kroku |
| [src/priprava_dat.py](src/priprava_dat.py) | načtení a spojení dat |
| [src/vypocty_poradatel.py](src/vypocty_poradatel.py) | pomocné výpočty pro hypotézu B |
| [docs/hypotezy_new.md](docs/hypotezy_new.md) | plán analýzy před začátkem práce |
| [docs/zadani.md](docs/zadani.md) | zadání |

## Spuštění

```
pip install pandas numpy scipy matplotlib statsmodels scikit-learn openpyxl jupyter
cd src
jupyter notebook
```

## Co se změnilo proti prezentaci

- **A1:** v prezentaci jsem uvedl, že model na nových hrách selhává (R² 0,11). Platí to ale jen pro model s politickým režimem a může za to jediná země, Čína. Populace a bohatství samy mají R² 0,73.
- **B2:** doznívání výhody po hrách jsem v prezentaci bral jako potvrzené. Je to jen náznak: interval z regrese zahrnuje 1 a na zimních hrách se neobjevilo.
- **B4:** doplnil jsem kontrolu bez boxu, po které rozdíl mezi sporty není průkazný.
