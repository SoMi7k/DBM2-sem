# Hypotéza B: Výhoda pořadatele

Notebook: [src/hypoteza_B.ipynb](src/hypoteza_B.ipynb) · grafy: [figures/hypoteza_B/](figures/hypoteza_B/)

> **Stav:** hotová je první část, rozklad výhody pořadatele. Event study celkového efektu s fixními efekty zemí a her a srovnání sportů hodnocených rozhodčími a měřitelných sportů zatím chybí.

## Hypotéza

> Pořadatel získává víc medailí než obvykle. Výhoda se projevuje už před hrami a přetrvává i po nich.

**Rozsah:** letní olympijské hry, pořadatelé 1960–2020 (16 her, 15 se základnou pro srovnání).

## Motivace z hypotézy A

- V hypotéze A získá pořadatel asi **o 77 % víc medailí**, než odpovídá jeho velikosti a bohatství.
- Efekt zmizí, když model zohlední počet sportovců. Pořadatel jich ale díky automatické kvalifikaci posílá 1,75× víc, kdežto disciplín má jen asi 1,37× víc.
- **Větší výprava sama o sobě neznamená víc medailí.** Pořadatel posílá sportovce i do disciplín, kde by se jinak nekvalifikoval a kde má malou šanci. V jedné disciplíně navíc nemůže získat víc medailí, než kolik se jich rozdává: tři cyklisté mají tři možné medaile, deset cyklistů také jen tři.
- Proto se díváme, **odkud** výhoda pořadatele pochází.

## 1. Rozklad podílu medailí

### 1.1 Starty a možné medaile

Pro každou zemi a disciplínu na hrách:
- **start:** jednotlivec = sportovec, tým = jeden start. Dva týmy jedné země (beach volejbal, debly) jsou dva starty, pokud aspoň jeden získal medaili.
- **možné medaile** = min(počet startů země, počet medailí rozdaných v disciplíně). Box, judo a zápas rozdávají dva bronzy, takže mají 4 medailové pozice.
- Medaile jsou spočítané ze stejné tabulky výsledků (`Olympic_Athlete_Event_Results.csv`), aby rozklad platil přesně. Za roky 1960–2020 to dává 12 242 medailí proti 12 243 v oficiálním medailovém pořadí.

### 1.2 Tři složky

Podíl medailí země na hrách se dá beze zbytku rozložit:

```
podíl medailí = šíře × hloubka × úspěšnost

šíře      = D / ΣD                  podíl země na všech startech „země × disciplína“
hloubka   = (S / D) / (ΣS / ΣD)     možné medaile na disciplínu vůči průměru her
úspěšnost = (M / S) / (ΣM / ΣS)     proměněné možné medaile vůči průměru her
```

D = počet disciplín, S = možné medaile, M = medaile země. Součty jsou přes všechny země na daných hrách.

- **Šíře** odpovídá na otázku „v kolika disciplínách země startuje“.
- **Hloubka** odpovídá na otázku „kolik možných medailí má v každé disciplíně“.
- **Úspěšnost** odpovídá na otázku „kolik z možných medailí opravdu získá“.

Po zlogaritmování se složky **sčítají**. Lze tedy přesně říct, jaká část změny podílu medailí jde z které složky.

**Příklad, hry 2016:**

| Země | Disciplíny | Možné medaile | Medaile | Úspěšnost (1 = průměr) |
|---|---|---|---|---|
| USA | 245 | 431 | 121 | 2,71 |
| Velká Británie | 198 | 298 | 67 | 2,17 |
| Čína | 209 | 321 | 70 | 2,11 |
| Německo | 218 | 333 | 42 | 1,22 |
| Austrálie | 194 | 292 | 29 | 0,96 |

Německo a Austrálie mají podobný záběr jako Velká Británie, ale proměňují mnohem menší část svých šancí.

## 2. Metoda: pořadatelé kolem roku pořádání

- Pro každého pořadatele sledujeme hry **t−2 … t+2** (t = hry, které pořádá).
- **Základna** = průměr logaritmu složky na hrách t−5 … t−3. Vynecháváme z ní:
  - hry, které země sama pořádala (USA 1996 by se jinak srovnávaly s domácími hrami 1984)
  - bojkotové hry 1980 a 1984
- **NSR 1972** základnu nemá, protože do roku 1964 startovalo společné německé družstvo. Je vynechaná.
- Průměr přes pořadatele má **95% interval z bootstrapu** (5 000 výběrů pořadatelů s vracením), protože pořadatelů je jen 15.

## 3. Výsledky

![Rozklad výhody pořadatele](figures/hypoteza_B/01_rozklad_poradatele.png)

### 3.1 Rok pořádání

V roce pořádání má pořadatel v průměru **2,67× vyšší podíl medailí** než na hrách 12–20 let předtím (95% IS 1,80–4,07).

| Složka | Násobek v roce t | 95% IS | Podíl na výhodě |
|---|---|---|---|
| šíře (disciplíny) | **1,74** | 1,36–2,27 | **57 %** |
| hloubka (starty na disciplínu) | 1,06 | 1,00–1,12 | 6 % |
| úspěšnost | **1,45** | 1,17–1,87 | **38 %** |

- **Většina výhody pořadatele jde ze šíře záběru.** Pořadatel startuje v mnohem víc disciplínách než obvykle. To je mechanický efekt automatické kvalifikace.
- **Hloubka se skoro nemění.** Pořadatel nepřidává víc startů do disciplín, kde už startoval, ale rozšiřuje se do nových.
- **Úspěšnost roste asi 1,45× a tvoří zhruba 38 % výhody.** To je část, kterou automatická kvalifikace vysvětlit nedokáže: domácí prostředí, rozhodčí, cílená příprava a financování před hrami.
- Úspěšnost je spíš **dolní odhad** „čisté“ výhody. Nové disciplíny, kam se pořadatel dostal jen díky kvalifikaci, mají malou šanci na medaili, takže průměrnou úspěšnost snižují.

### 3.2 Před hrami a po nich

| | t−2 | t−1 | **t** | t+1 | t+2 |
|---|---|---|---|---|---|
| podíl medailí | 1,28 | 1,62 | **2,67** | 1,68 | 1,69 |
| šíře | 1,09 | 1,24 | **1,74** | 1,25 | 1,14 |
| hloubka | 1,02 | 1,04 | **1,06** | 1,04 | 1,06 |
| úspěšnost | 1,15 | 1,25 | **1,45** | 1,29 | 1,40 |

- **Náběh:** úspěšnost i šíře rostou už na hrách před pořádáním.
- **Doznívání:** šíře se po hrách vrací k základně rychleji než úspěšnost. Domácí hry tedy zanechávají trvalejší stopu ve výkonnosti než v záběru, což odpovídá investicím do sportu před hrami.
- Intervaly spolehlivosti na t+1 a t+2 jsou ale široké.

### 3.3 Jednotliví pořadatelé (rok t, násobek oproti základně)

| Pořadatel | Podíl medailí | Šíře | Hloubka | Úspěšnost |
|---|---|---|---|---|
| Španělsko 1992 | 11,6 | 2,16 | 0,99 | **5,41** |
| Jižní Korea 1988 | 11,3 | **5,52** | 1,23 | 1,67 |
| Řecko 2004 | 9,5 | **4,06** | 1,22 | 1,91 |
| Mexiko 1968 | 3,6 | **2,93** | 0,98 | 1,25 |
| Austrálie 2000 | 3,3 | 1,51 | 1,19 | 1,84 |
| Kanada 1976 | 3,1 | 1,54 | 1,35 | 1,51 |
| Velká Británie 2012 | 2,9 | 1,29 | 0,99 | **2,23** |
| Čína 2008 | 2,0 | 1,56 | 0,91 | 1,39 |
| Japonsko 2020 | 2,0 | 1,50 | 1,02 | 1,29 |
| Japonsko 1964 | 1,9 | 2,01 | 0,91 | 1,03 |
| SSSR 1980 | 1,6 | 1,40 | 1,08 | 1,05 |
| Brazílie 2016 | 1,4 | 2,03 | 1,06 | 0,67 |
| USA 1984 | 1,4 | 1,07 | 0,99 | 1,34 |
| Itálie 1960 | 1,0 | 0,88 | 1,04 | 1,13 |
| USA 1996 | 0,8 | 0,79 | 1,00 | 0,99 |

- **Španělsko 1992 a Velká Británie 2012** získaly výhodu hlavně úspěšností. U obou předcházel hrám velký program financování sportu.
- **Jižní Korea 1988, Řecko 2004 a Mexiko 1968** získaly výhodu hlavně šíří. Malé sportovní země, kterým automatická kvalifikace otevřela mnoho disciplín.
- **Brazílie 2016** rozšířila záběr, ale úspěšnost měla nižší než obvykle.
- **USA 1996** jsou pod základnou, ta je ale kvůli vynechání domácích her 1984 a bojkotu 1980 jen z roku 1976.

## 4. Omezení

1. **Malý vzorek:** jen 15 pořadatelů, intervaly spolehlivosti jsou široké. Zimní hry by vzorek zdvojnásobily.
2. **Dlouhodobý trend:** základna je 12–20 let před hrami. Dlouhodobý vzestup země (Čína, Jižní Korea) se proto částečně promítne do „efektu pořadatele“. Event study s fixními efekty zemí a her (další část) to ošetří.
3. **Možná medaile váží všechny starty stejně,** i když šance se liší. Třetí sprinter slabé země má šanci prakticky nulovou. Právě to ale zachycuje složka úspěšnosti.
4. **Dva týmy jedné země bez medaile** se počítají jako jeden start. Jde o drobné podhodnocení hloubky.

## 5. Další kroky

- Event study celkového podílu medailí s fixními efekty zemí a her: `podil ~ pred1 + poradatel + po1 + po2 + FE země + FE her`.
- Stejný rozklad zvlášť pro **sporty hodnocené rozhodčími** a **měřitelné sporty**. Pokud domácí výhodu nesou rozhodčí, měla by úspěšnost růst hlavně v hodnocených sportech.
- Permutační test: rozdělit „pořadatelství“ náhodně mezi země podobné velikosti a porovnat.
- Přidat zimní hry.
