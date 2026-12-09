# Návod na sem. práci z DBM2

Postup je níže. Jedna věc předem: A a B se z velké části překrývají, protože B zkoumá do hloubky proměnnou „pořadatel“, která je už v modelu A. Doporučuju je spojit do jedné linie: **A postaví model, B ho použije jako výchozí srovnání (baseline)**. C stojí samostatně.

---

## 0. Společné předzpracování (pro všechny hypotézy)

1. **Načtení a filtrování:** `athlete_events.csv` + `noc_regions.csv`, období od roku 1960. Od té doby má Světová banka data a odpovídá to i hypotéze C. Letní a zimní hry analyzujte zvlášť, nebo jen letní.
2. **Pozor, data končí rokem 2016.** Na Kaggle existují rozšířené verze až do let 2022/2024 (hledejte „Olympic historical dataset“). Pro C je to důležité, viz níže.
3. **Týmové medaile, nejčastější chyba v tomhle datasetu:** každý člen týmu má vlastní řádek. Zlato v basketbalu se tak započítá 12×. Pro počty medailí za zemi je potřeba odstranit duplicity podle `(Games, Event, NOC, Medal)`.
4. **Normalizace:** počet disciplín v čase roste, takže místo počtu medailí použijte **podíl na všech medailích daných her**.

---

## Hypotéza A: Kdo získává víc medailí, než by měl

**Formulace:** Napište ji jako testovatelné tvrzení, ne jako otázku. Například: *„Podíl medailí země lze vysvětlit HDP a populací. Pořadatelství má významný kladný efekt i po zohlednění těchto faktorů.“*

**Postup:**
1. **Doplnění dat:** HDP a populace ze Světové banky (balíček `wbgapi` nebo CSV).
   - **Párování kódů:** NOC kódy se neshodují s ISO3 (GER/DEU, NED/NLD, SUI/CHE…), takže si udělejte ruční převodní tabulku.
   - **Historické státy** (URS, GDR, FRG, TCH, YUG, EUN) nemají data Světové banky. Buď je vyřaďte, nebo to doplňte z jiného zdroje (Maddison Project). Rozhodnutí popište v omezeních.
2. **Tabulka pořadatelů:** v datech není, je potřeba ji vytvořit ručně (asi 15 řádků pro letní hry od roku 1960).
3. **Výsledná tabulka:** jeden řádek = země × hry. Sloupce:
   - `podil_medaili` (cíl)
   - `log_HDP`, `log_populace`
   - `pocet_sportovcu` (velikost výpravy)
   - `podil_lag1` (podíl na předchozích hrách)
   - `poradatel`, `poradatel_pristi`
   - `vychodni_blok`
4. **Dvě varianty modelu.** Tohle je důležité koncepční rozhodnutí, popište ho v práci:
   - **bez lagu:** rezidua ukazují *strukturní* nadvýkonnost („Kuba dlouhodobě vyhrává víc, než odpovídá její ekonomice“)
   - **s lagem:** lag vysvětlí většinu rozptylu a rezidua pak ukazují *nečekanou změnu* oproti minulým hrám
5. **Metody:** lineární regrese na log nebo podílu jako výchozí model, k tomu Poissonova nebo negativně binomická regrese (hodně zemí má 0 medailí) a Random Forest pro srovnání.
6. **Validace:** rozdělte data **podle času, ne náhodně**. Například trénink do roku 2008 a test na letech 2012 a 2016. Při náhodném rozdělení by model „viděl“ stejnou zemi v sousedních letech, což je únik informace (leakage). Metriky: MAE, RMSE, R².
7. **Analýza reziduí:** průměrné reziduum každé země přes všechny hry, graf s 10 nejvyššími a 10 nejnižšími. Tohle je hlavní výstup pro prezentaci.

## Hypotéza B: Výhoda pořadatele v čase a podle typu sportu

**Postup (tzv. event study, tedy sledování vývoje kolem události):**
1. Pro každého pořadatele určete časovou osu her: t−2, t−1, **t (pořadatel)**, t+1, t+2.
2. Za každý bod spočítejte **odchylku od očekávání**, buď reziduum z modelu A, nebo rozdíl oproti průměru země v t−3 a dřív.
3. Vyneste průměrný průběh přes všechny pořadatele s intervaly spolehlivosti. Z jednoho grafu jsou vidět obě dílčí otázky: náběh před pořádáním i to, co se děje potom.
4. Formálně jde o regresi `podil ~ pred1 + poradatel + po1 + po2 + fixní efekt země + fixní efekt her`.
5. **Rozhodčí vs. měřitelné sporty:**
   - Sporty ručně rozdělte do skupin:
     - *hodnocené rozhodčími:* gymnastika, skoky do vody, box, synchronizované plavání, drezura
     - *měřitelné:* atletika, plavání, vzpírání, veslování, střelba
   - Spočítejte efekt pořadatele zvlášť pro každou skupinu, nebo jako interakci `poradatel × hodnoceny_rozhodcimi`.
6. Kontrola - týmy/jednotlivci, vyřazené sporty

**Pasti, které uveďte v omezeních:**
- **Pořadatel má automatickou kvalifikaci a výrazně větší výpravu.** Část výhody je jen „víc startujících“. Kontrolujte proto `pocet_sportovcu`, případně jako alternativu sledujte medaile na jednoho sportovce. Je to silný bod pro diskusi.
- **Malý vzorek:** jen asi 15 pořadatelů. Proto použijte bootstrap nebo permutační test, ne jen p-hodnotu z regrese. Přidáním zimních her vzorek zdvojnásobíte.

## Hypotéza C: Roste věk medailistů od roku 1960?

**Formulace:** *Průměrný věk medailistů od roku 1960 roste. Vysvětlením může být profesionalizace a delší kariéry.*

**Postup:**
1. **Duplicity:** sportovce započítejte jednou za hry, i když startoval ve více disciplínách.
2. **Celkový trend:** průměr a medián věku medailistů podle let, zvlášť pro muže a ženy.
3. **Medailisté vs. všichni účastníci:** jádro analýzy.
   - Pokud stárnou všichni stejně, jde o obecný posun sportu.
   - Pokud se rozdíl mezi medailisty a ostatními mění, vypovídá to něco o tom, kdo vyhrává.
4. **Regrese:** `vek ~ rok + pohlavi + sport + medailista + rok × medailista`. Interakce `rok × medailista` přímo testuje, jestli medailisté stárnou rychleji než ostatní.
5. **Trend podle sportů:** sklon `vek ~ rok` pro každý sport zvlášť, seřazený v jednom grafu. Hned je vidět, kde se stárne nejvíc (pravděpodobně střelba, jachting, plavání?) a kde je trend opačný.
6. **Gymnastky jako ilustrace:** minimální věk 16 let od roku 1997 dělá v grafu viditelný skok. Hodí se jako ukázka, že trend mohou ovlivnit i změny pravidel, nejen profesionalizace.

**Omezení:**
- U části starších záznamů věk chybí, uveďte kolik.
- Skladba sportů se v čase mění (přibývají a ubývají), proto je potřeba v regresi kontrolovat sport.
- Jde o korelaci. Že za trendem stojí profesionalizace, je interpretace, ne prokázaný závěr.

Rozšířený dataset do roku 2024 už nutně nepotřebujete, protože důvodem pro něj byly hlavně nové sporty v C2. Pokud ho najdete, delší časová řada C1 přesto pomůže.