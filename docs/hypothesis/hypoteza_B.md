# Hypotéza B: Výhoda pořadatele v čase a podle typu sportu

Notebook: [src/hypoteza_B.ipynb](../../src/hypoteza_B.ipynb) · grafy: [figures/hypoteza_B/](../../figures/hypoteza_B/)

## Hypotéza

> 1. Pořadatel získává na domácích hrách víc medailí, než odpovídá jeho obvyklé úrovni. Výhoda se projevuje už na hrách před pořádáním a doznívá i po nich.
> 2. Výhoda není jen důsledkem automatické kvalifikace a větší výpravy. Pořadatel také lépe proměňuje své šance.
> 3. Výhoda je větší ve sportech hodnocených rozhodčími než ve sportech s objektivně měřitelným výsledkem.

**Rozsah:** letní olympijské hry 1952–2020, pořadatelé 1960–2020 (16 her). Zimní hry 1952–2022 jsou nezávislý kontrolní vzorek (17 pořadatelů).

## Výsledky ve zkratce

1. **V roce pořádání získá pořadatel 1,61× víc medailí** než ve svých ostatních letech (95% IS 1,29–2,02). Náhodně vybraní „falešní pořadatelé“ podobné síly takový efekt téměř nikdy nemají (permutační p = 0,002).
2. **Náběh před hrami je slabý** (t−1: ×1,18, nevýznamné). **Doznívání je patrné:** na dalších hrách ×1,34 (permutační p = 0,04).
3. **Zimní hry to nezávisle potvrzují:** ×1,52 v roce pořádání (permutační p = 0,002), ale bez náběhu a doznívání.
4. **Asi 57 % výhody jde ze šíře záběru.** Díky automatické kvalifikaci startuje pořadatel v mnohem víc disciplínách. **Asi 38 % výhody je vyšší úspěšnost**, tedy lepší proměňování šancí. Při stejném počtu disciplín zůstává pořadateli **×1,20** (p = 0,008).
5. **Ve sportech hodnocených rozhodčími je výhoda větší:** ×2,17 proti ×1,44 v měřitelných sportech. Rozdíl je na hranici významnosti (permutační p = 0,057).
6. **Rozdíl nese úspěšnost.** Šíře záběru roste v obou skupinách stejně (×1,40 a ×1,42). Úspěšnost roste jen v hodnocených sportech (×1,63), v měřitelných skoro vůbec (×1,07).

**Verdikt:** Hypotéza je potvrzena **z velké části**.
- Efekt pořadatele je velký, robustní a potvrzený i na zimních hrách.
- Zhruba třetina výhody nejde přes automatickou kvalifikaci.
- V hodnocených sportech je výhoda větší a nese ji úspěšnost. Rozdíl proti měřitelným sportům je ale jen na hranici statistické významnosti.
- **Náběh před hrami se neprokázal**, doznívání ano.

---

## 1. Návaznost na hypotézu A

- V modelu A získá pořadatel asi **o 77 % víc medailí**, než odpovídá jeho velikosti a bohatství.
- Efekt zmizí, když model zohlední počet sportovců. Pořadatel jich ale díky automatické kvalifikaci posílá 1,75× víc, kdežto disciplín má jen asi 1,37× víc.
- **Větší výprava sama o sobě neznamená víc medailí.** Pořadatel posílá sportovce i do disciplín, kde by se jinak nekvalifikoval a kde má malou šanci. V jedné disciplíně navíc nemůže získat víc medailí, než kolik se jich rozdává: tři cyklisté mají tři možné medaile, deset cyklistů také jen tři.
- Hypotéza B se proto ptá, **jak výhoda vypadá v čase, odkud pochází a ve kterých sportech je**.

## 2. Data a předzpracování

| Zdroj | Soubor | Co z něj bereme |
|---|---|---|
| Olympedia (Olympic_1) | `Olympic_Athlete_Event_Results.csv` | starty a medaile země v každé disciplíně |
| Olympedia (Olympic_1) | `Olympics_Games.csv` | pořadatelé a roky her |

**Starty a možné medaile.** Jeden řádek = země × disciplína × hry.
- **Start:** jednotlivec = sportovec, tým = jeden start. Dva týmy jedné země (beach volejbal, debly) jsou dva starty, pokud aspoň jeden získal medaili.
- **Možné medaile** = min(počet startů země, počet medailí rozdaných v disciplíně). Box, judo a zápas rozdávají dva bronzy, takže mají 4 medailové pozice.
- **Medaile** jsou spočítané ze stejné tabulky, aby rozklad v části 4 platil přesně. Týmová medaile je jedna. Za roky 1960–2020 to dává 12 242 medailí proti 12 243 v oficiálním medailovém pořadí.
- Rusko na OH 2020 (`ROC`) je sjednocené na `RUS`.

## 3. Výhoda pořadatele v čase (event study)

### 3.1 Model

Panel země × hry, Poissonova regrese s **fixními efekty zemí a her**:

```
log E[medaile_it] = α_i + γ_t + β₋₂·D(t−2) + β₋₁·D(t−1) + β₀·D(t) + β₊₁·D(t+1) + β₊₂·D(t+2)
```

- **Fixní efekt země** `α_i` zachytí obvyklou úroveň země. Pořadatel se tedy srovnává **sám se sebou** v ostatních letech, takže odpadá potřeba HDP a populace.
- **Fixní efekt her** `γ_t` zachytí, kolik medailí se na hrách rozdává.
- `exp(β_k)` je násobek medailí oproti obvyklé úrovni země k her od pořadatelství.
- Země, které nikdy nezískaly medaili, se vypouštějí, protože k odhadu nic nepřispívají. Výsledek: **1 894 řádků, 147 zemí, 18 her**.
- Směrodatné chyby jsou cluster-robustní podle země.

**Permutační test.** Pořadatelů je jen 16, takže p-hodnota z regrese nemusí být spolehlivá.
- Pro každé hry vybereme náhodně „falešného pořadatele“ z 30 nejúspěšnějších zemí předchozích her (bez skutečného pořadatele). Pořadatelé bývají silné země, proto nebereme všechny země.
- Model odhadneme znovu, celkem 2 000×. p-hodnota = podíl náhodných přiřazení, kde vyšel efekt aspoň tak velký jako skutečný.
- Kvůli rychlosti používáme vlastní odhad Poissonova modelu s fixními efekty (`ppml_fe`). Dává stejné koeficienty jako `statsmodels` (rozdíl pod 10⁻¹⁰).

### 3.2 Výsledky

![Event study](../../figures/hypoteza_B/01_event_study.png)

| Hry | Násobek | 95% IS | p (regrese) | p (permutace) |
|---|---|---|---|---|
| t−2 | 1,10 | 1,00–1,21 | 0,056 | 0,34 |
| t−1 | 1,18 | 0,98–1,42 | 0,077 | 0,22 |
| **t (pořadatel)** | **1,61** | **1,29–2,02** | **< 0,001** | **0,002** |
| t+1 | 1,34 | 0,94–1,91 | 0,10 | 0,038 |
| t+2 | 1,21 | 0,94–1,55 | 0,14 | 0,15 |

Průměr let t−1 … t+1 je také významný (permutační p = 0,027). Falešní pořadatelé mají v mediánu násobek 1,00.

**Interpretace:**
- **Efekt pořadatele je velký a jednoznačný.** Na domácích hrách získá země asi o 60 % víc medailí než obvykle.
- **Náběh se neprokázal.** Hodnoty t−2 a t−1 jsou mírně nad 1, ale v rozsahu, který vychází i falešným pořadatelům.
- **Doznívání je patrné.** Na hrách po pořádání má pořadatel ještě asi o třetinu víc medailí. Odpovídá to investicím do sportu, které před hrami proběhly.
- **Proti hypotéze A je efekt menší** (×1,61 proti ×1,77). Fixní efekt země pořadatele srovnává s ním samým, ne s jinými zeměmi stejného bohatství.

### 3.3 Kontroly

| Hry | Základní | Bez her 1980 a 1984 | Při stejném záběru |
|---|---|---|---|
| t−2 | 1,10 | 1,09 | 1,11 |
| t−1 | 1,18 | 1,18 | 1,09 |
| **t** | **1,61** | **1,64** | **1,20** (1,05–1,38, p = 0,008) |
| t+1 | 1,34 | 1,32 | 1,18 |
| t+2 | 1,21 | 1,13 | 1,12 |

- **Bez bojkotových her:** SSSR 1980 a USA 1984 pořádaly hry, které druhý blok bojkotoval. Po vypuštění celých her 1980 a 1984 se výsledek nemění.
- **Při stejném záběru:** model navíc obsahuje logaritmus podílu země na startech „země × disciplína“. Pořadateli zůstává **×1,20**, tedy výhoda, která nejde přes víc disciplín. Je to asi 38 % logaritmu celkového efektu, stejně jako v rozkladu níže.

## 4. Odkud výhoda pochází: šíře, hloubka, úspěšnost

### 4.1 Rozklad

Podíl medailí země na hrách se dá beze zbytku rozložit na tři složky:

```
podíl medailí = šíře × hloubka × úspěšnost

šíře      = D / ΣD                  podíl země na všech startech „země × disciplína“
hloubka   = (S / D) / (ΣS / ΣD)     možné medaile na disciplínu vůči průměru her
úspěšnost = (M / S) / (ΣM / ΣS)     proměněné možné medaile vůči průměru her
```

D = počet disciplín, S = možné medaile, M = medaile země. Součty jsou přes všechny země na daných hrách.

- **Šíře:** v kolika disciplínách země startuje.
- **Hloubka:** kolik možných medailí má v každé disciplíně.
- **Úspěšnost:** kolik z možných medailí opravdu získá.

Šíře a hloubka jsou mechanický efekt automatické kvalifikace. **Úspěšnost** je část výhody, kterou kvalifikace nevysvětlí: domácí prostředí, rozhodčí, cílená příprava a financování před hrami. Po zlogaritmování se složky **sčítají**, takže lze přesně říct, kolik výhody jde z které složky.

**Příklad, hry 2016:**

| Země           | Disciplíny | Možné medaile | Medaile | Úspěšnost (1 = průměr) |
| -------------- | ---------- | ------------- | ------- | ---------------------- |
| USA            | 245        | 431           | 121     | 2,71                   |
| Velká Británie | 198        | 298           | 67      | 2,17                   |
| Čína           | 209        | 321           | 70      | 2,11                   |
| Německo        | 218        | 333           | 42      | 1,22                   |
| Austrálie      | 194        | 292           | 29      | 0,96                   |

Německo a Austrálie mají podobný záběr jako Velká Británie, ale proměňují mnohem menší část svých šancí.

### 4.2 Metoda

- Pro každého pořadatele sledujeme hry t−2 … t+2.
- **Základna** = průměr logaritmu složky na hrách t−5 … t−3. Vynecháváme z ní:
  - hry, které země sama pořádala (USA 1996 by se jinak srovnávaly s domácími hrami 1984)
  - bojkotové hry 1980 a 1984
- **NSR 1972** základnu nemá, protože do roku 1964 startovalo společné německé družstvo. Je vynechaná.
- Interval spolehlivosti je z bootstrapu (5 000 výběrů pořadatelů s vracením).
- Event study v části 3 srovnává pořadatele s průměrem **všech** jeho let. Tady se srovnává jen s hrami před pořádáním, takže hodnoty jsou vyšší: zachytí i dlouhodobý vzestup země (Jižní Korea, Čína).

### 4.3 Výsledky

![Rozklad výhody pořadatele](../../figures/hypoteza_B/02_rozklad_poradatele.png)

**Rok pořádání:** podíl medailí **×2,67** oproti hrám 12–20 let předtím (95% IS 1,78–4,05).

| Složka | Násobek v roce t | 95% IS | Podíl na výhodě |
|---|---|---|---|
| šíře (disciplíny) | **1,74** | 1,36–2,28 | **57 %** |
| hloubka (starty na disciplínu) | 1,06 | 1,00–1,12 | 6 % |
| úspěšnost | **1,45** | 1,17–1,86 | **38 %** |

- **Většina výhody pořadatele jde ze šíře záběru.** Pořadatel startuje v mnohem víc disciplínách než obvykle.
- **Hloubka se skoro nemění.** Pořadatel nepřidává víc startů do disciplín, kde už startoval, ale rozšiřuje se do nových.
- **Úspěšnost roste asi 1,45×.** Je to spíš **dolní odhad** „čisté“ výhody: nové disciplíny, kam se pořadatel dostal jen díky kvalifikaci, mají malou šanci na medaili, takže průměrnou úspěšnost snižují.

**Před hrami a po nich:**

| | t−2 | t−1 | **t** | t+1 | t+2 |
|---|---|---|---|---|---|
| podíl medailí | 1,28 | 1,62 | **2,67** | 1,68 | 1,69 |
| šíře | 1,09 | 1,24 | **1,74** | 1,25 | 1,14 |
| hloubka | 1,02 | 1,04 | **1,06** | 1,04 | 1,06 |
| úspěšnost | 1,15 | 1,25 | **1,45** | 1,29 | 1,40 |

Šíře se po hrách vrací k základně rychleji než úspěšnost. Domácí hry tedy zanechávají trvalejší stopu ve výkonnosti než v záběru.

**Jednotliví pořadatelé (rok t, násobek oproti základně):**

| Pořadatel | Podíl medailí | Šíře | Hloubka | Úspěšnost |
|---|---|---|---|---|
| Španělsko 1992 | 11,6 | 2,16 | 0,99 | **5,41** |
| Jižní Korea 1988 | 11,3 | **5,52** | 1,23 | 1,67 |
| Řecko 2004 | 9,5 | **4,06** | 1,22 | 1,91 |
| Mexiko 1968 | 3,6 | **2,93** | 0,98 | 1,25 |
| Austrálie 2000 | 3,3 | 1,51 | 1,19 | 1,84 |
| Kanada 1976 | 3,1 | 1,54 | 1,35 | 1,51 |
| Velká Británie 2012 | 2,9 | 1,29 | 0,99 | **2,23** |
| Japonsko 2020 | 2,0 | 1,50 | 1,02 | 1,29 |
| Čína 2008 | 2,0 | 1,56 | 0,91 | 1,39 |
| Japonsko 1964 | 1,9 | 2,01 | 0,91 | 1,03 |
| SSSR 1980 | 1,6 | 1,40 | 1,08 | 1,05 |
| Brazílie 2016 | 1,4 | 2,03 | 1,06 | 0,67 |
| USA 1984 | 1,4 | 1,07 | 0,99 | 1,34 |
| Itálie 1960 | 1,0 | 0,88 | 1,04 | 1,13 |
| USA 1996 | 0,8 | 0,79 | 1,00 | 0,99 |

- **Španělsko 1992 a Velká Británie 2012** získaly výhodu hlavně úspěšností. U obou předcházel hrám velký program financování vrcholového sportu.
- **Jižní Korea 1988, Řecko 2004 a Mexiko 1968** získaly výhodu hlavně šíří. Šlo o sportovně menší země, kterým automatická kvalifikace otevřela mnoho disciplín.
- **Brazílie 2016** rozšířila záběr, ale úspěšnost měla nižší než obvykle.
- **USA 1996** jsou pod základnou. Ta je kvůli vynechání domácích her 1984 a bojkotu 1980 jen z roku 1976.

## 5. Sporty hodnocené rozhodčími vs. měřitelné sporty

### 5.1 Rozdělení sportů

Pokud domácí výhodu zčásti nesou rozhodčí (vědomě i nevědomě, pod tlakem diváků), měla by být větší ve sportech, kde o výsledku rozhoduje bodování. Sporty jsou rozdělené **předem, podle pravidel**, ne podle dat:

| Skupina                  | Sporty                                                                                                                                                                                                                            |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **hodnocené rozhodčími** | sportovní a moderní gymnastika, skoky na trampolíně, skoky do vody, umělecké plavání, drezura, box, skateboarding, surfing, BMX freestyle                                                                                         |
| **měřitelné**            | atletika, plavání (i dálkové), vzpírání, veslování, kanoistika (rychlostní i slalom), střelba, lukostřelba, cyklistika (dráha, silnice, MTB, BMX závod), triatlon, moderní pětiboj, jachting, sportovní lezení, parkurové skákání |
| **ostatní**              | míčové a týmové sporty, šerm, judo, zápas, taekwondo, karate, tenis, stolní tenis, badminton, všestrannost, golf                                                                                                                  |

- „Ostatní“ jsou souboje a hry, kde rozhodčí výsledek ovlivnit může (judo, zápas, šerm), ale o vítězi rozhoduje skóre.
- Box je mezi hodnocenými, protože výsledek většiny zápasů určují bodové karty rozhodčích.

### 5.2 Event study a rozklad podle skupin

- **Event study:** stejný model jako v části 3, cílem jsou medaile ve skupině sportů. Fixní efekt země je tedy obvyklá úroveň země v hodnocených, resp. měřitelných sportech.
- **Rozdíl skupin** testujeme permutačně: stejní falešní pořadatelé pro obě skupiny, statistika = rozdíl koeficientů pro rok t.
- **Rozklad:** stejný jako v části 4, součty jsou uvnitř skupiny sportů.

![Typ sportu](../../figures/hypoteza_B/03_typ_sportu.png)

**Event study, násobek medailí:**

| Hry | Hodnocené | Měřitelné | Ostatní |
|---|---|---|---|
| t−2 | 1,01 | 1,06 | 1,31 |
| t−1 | 1,07 | 1,18 | 1,32 |
| **t** | **2,17** (1,55–3,05) | **1,44** (1,11–1,86) | **1,70** (1,35–2,15) |
| t+1 | 2,12 | 1,16 | 1,39 |
| t+2 | 1,64 | 1,12 | 1,21 |

- **Rok t:** hodnocené ×2,17, měřitelné ×1,44, poměr **×1,51**. Permutační p = **0,057** (jednostranně).
- Každá skupina zvlášť je významná (permutační p = 0,005 a 0,030).

**Rozklad v roce pořádání:**

| Složka | Hodnocené (12 pořadatelů) | Měřitelné (14 pořadatelů) |
|---|---|---|
| podíl medailí | **2,54** (1,83–3,65) | 1,66 (1,19–2,31) |
| šíře | 1,40 (1,11–1,79) | 1,42 (1,20–1,73) |
| hloubka | 1,11 (0,99–1,27) | 1,09 (1,03–1,16) |
| **úspěšnost** | **1,63** (1,16–2,48) | **1,07** (0,79–1,39) |

Pořadatel bez medaile ve skupině v některém roce z rozkladu té skupiny vypadne (logaritmus nuly), proto je pořadatelů méně než 15.

**Interpretace:**
- **Šíře záběru roste v obou skupinách stejně.** Automatická kvalifikace funguje stejně ve všech sportech.
- **Úspěšnost roste jen v hodnocených sportech.** V měřitelných sportech je výhoda pořadatele téměř celá mechanická (víc disciplín). V hodnocených pořadatel navíc výrazně lépe proměňuje šance, což odpovídá vlivu rozhodčích nebo domácího publika na bodování.
- **Ale:** výhoda v hodnocených sportech přetrvává i na t+1 (×2,12) a t+2 (×1,64), kdy už se nesoutěží doma. Čistá zaujatost rozhodčích by po hrách měla zmizet. Část efektu tedy spíš odpovídá investicím do těchto sportů před hrami nebo dlouhodobé „reputaci“ země u rozhodčích.
- Rozdíl skupin je na hranici statistické významnosti (p = 0,057), takže závěr je spíš **náznak** než důkaz.

## 6. Kontrola: zimní hry

Zimní hry jsou nezávislý vzorek pořadatelů (1960–2022). Model i permutační test jsou stejné. Pool falešných pořadatelů tvoří 15 nejúspěšnějších zemí předchozích her, protože medaile na zimních hrách získává méně zemí. Panel: 602 řádků, 44 zemí, 19 her.

| Hry | Násobek | 95% IS | p (permutace) |
|---|---|---|---|
| t−2 | 1,15 | 0,89–1,49 | 0,23 |
| t−1 | 1,05 | 0,88–1,25 | 0,57 |
| **t** | **1,52** | **1,27–1,80** | **0,002** |
| t+1 | 0,98 | 0,77–1,23 | 0,64 |
| t+2 | 1,06 | 0,81–1,38 | 0,31 |

- **Efekt v roce pořádání je téměř stejný jako u letních her** (×1,52 proti ×1,61).
- **Náběh ani doznívání tu nejsou.** Výhoda pořadatele na zimních hrách je čistě „domácí“ a po hrách okamžitě mizí.

## 7. Omezení

1. **Malý vzorek:** 16 letních a 17 zimních pořadatelů. Proto permutační test a bootstrap místo spoléhání na p-hodnotu z regrese.
2. **Fixní efekt země je průměr celého období.** Země s dlouhodobým vzestupem nebo poklesem (Čína, SSSR/Rusko) mohou mít efekt pořadatele zkreslený. Rozklad v části 4 naopak srovnává jen s hrami před pořádáním, takže dlouhodobý vzestup efekt spíš nadhodnocuje. Pravda bude mezi oběma odhady.
3. **Počet disciplín je zčásti důsledkem síly země.** Kontrola „při stejném záběru“ je proto přibližná.
4. **Možná medaile váží všechny starty stejně,** i když šance se liší. Třetí sprinter slabé země má šanci prakticky nulovou. Právě to ale zachycuje složka úspěšnosti.
5. **Rozdělení sportů je ruční.** Hranice mezi „hodnocenými“ a „ostatními“ sporty není ostrá (judo, zápas, taekwondo do roku 2008 s bodováním rozhodčích).
6. **Dva týmy jedné země bez medaile** se počítají jako jeden start. Jde o drobné podhodnocení hloubky.
7. **Jde o korelaci.** Vliv rozhodčích, publika nebo financování jsou možná vysvětlení, ne prokázané příčiny.

## 8. Návrhy na další kroky

- **Vliv rozhodčích přímo:** s daty o známkách jednotlivých rozhodčích (gymnastika, skoky do vody) by šlo srovnat známky rozhodčích z pořádající země a z ostatních zemí.
- **Zimní hry podle typu sportu:** krasobruslení, freestyle a skoky na lyžích (body za styl) proti běžeckému lyžování, biatlonu a rychlobruslení.
- **Doznívání v hodnocených sportech:** sledovat, ve kterých sportech výhoda přetrvá, a srovnat s výdaji na sport před hrami.

## Technické poznámky

- Notebook se spouští ze složky `src/` (cesty `../data`, `../figures`). Celý běh trvá asi minutu.
- Potřebné balíčky: pandas, numpy, matplotlib, statsmodels.
- Náhodné operace (permutace, bootstrap) mají pevné semínko (`default_rng(42)`), výsledky jsou proto opakovatelné.
