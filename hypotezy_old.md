# Návod na sem. práci z DBM2

## A) Tělesné typy se v čase od sebe oddalují

### Hypotéza: Rozdíly v průměrné výšce a BMI mezi sporty se v čase zvětšují.

**Postup:**

1) Agregace podle sportu, pohlaví a období: průměr a medián výšky a BMI a počet sportovců n.
2) Vyvážený panel: ponech jen sporty, které jsou na programu ve všech sledovaných obdobích a mají dost sportovců (např. n ≥ 30). Jinak by „divergenci“ mohly vytvořit nově přidané sporty, například basketbal od roku 1936.
3) Pro každé období spočítat míru rozptýlení mezi sporty:
- směrodatnou odchylku průměrů sportů (případně variační koeficient),
- η² z ANOVA (výška ~ sport) pro každé období, tedy jaký podíl variability vysvětluje sport. Je to lepší než samotná SD, protože to nezávisí na celkovém rozptylu.
- vzdálenost těžiště každého sportu od celkového průměru ve standardizovaném prostoru (výška, BMI).
4) Test trendu:
- bootstrap (převzorkování sportovců uvnitř sportu) dá intervaly spolehlivosti pro SD a η² v každém období. 
Překrývají se, nebo ne?
- regrese: |průměr_sportu − průměr_celkový| ~ rok, ideálně jako mixed model s náhodným efektem sportu.
- alternativně OLS s interakcí výška ~ rok * sport. Zajímá tě, jestli se sklony mezi sporty liší.
1) Shlukování: k-means nebo hierarchické shlukování sportů podle profilu (výška, BMI, věk) zvlášť pro každé období. Porovnej silhouette score. Pokud v čase roste, shluky jsou čím dál oddělenější, a to hypotézu podporuje. K vizualizaci použij PCA.
2) Graf do prezentace: „vějíř“ sportů, tedy průměrná výška každého sportu v čase, a scatter výška × váha pro rok 1960 vedle roku 2016.

Na co si dát pozor: celkový růst populace (proto z_vyska), měnící se složení sportů, málo dat u žen před rokem 1960 a výrazně chybějící data u starých her.


## B) Výhoda výšky pro medaili se liší podle sportu

### Hypotéza: Ve většině sportů jsou medailisté vyšší než ostatní účastníci, ale v některých sportech (gymnastika, vzpírání…) je vztah nulový nebo opačný.

**Postup:**

1) Jednotka analýzy je start sportovce v disciplíně na konkrétních hrách.
2) Standardizovat výšku uvnitř disciplíny, her a pohlaví (z-skóre). Medailistu tak srovnáváš jen s jeho soupeři. Bez toho hrozí Simpsonův paradox, protože v sportech s vysokými hráči je obecně víc medailí.
3) Kolektivní sporty: jedna medaile znamená 12 a více řádků, které nejsou nezávislé. Buď je vyřaď, nebo agreguj na úroveň týmu (průměrná výška týmu ~ medaile).
4) Model:
- logistická regrese medaile ~ z_vyska (+ z_BMI + vek) zvlášť pro každý sport, výstupem je odds ratio s 95% intervalem spolehlivosti, 
- nebo jeden společný model s interakcí z_vyska * sport či mixed model s náhodným sklonem pro sport.
5) Korekce na vícenásobné testování (Holm nebo Benjamini–Hochberg), protože testuješ zhruba 30 sportů.
6) Kontrola pomocí confounderu: síla země. Silné země mají vyšší sportovce i víc medailí. Přidej proměnnou země nebo její historický počet medailí.
7) Rozšíření: místo binární medaile můžeš použít umístění pos z Olympedie a spočítat Spearmanovu korelaci výšky s pořadím uvnitř disciplíny. Využiješ tak víc informace.
8) Graf: forest plot, odds ratio pro každý sport seřazené od nejvyššího. Hned je vidět, kde je výška výhodou a kde nevýhodou.

Pozor: u sportů s váhovými kategoriemi (box, judo, vzpírání) měř výšku uvnitř kategorie. V kategorii znamená vyšší postavu za stejnou váhu jiný typ těla.



## C) Věk vrcholu a jeho posun v čase

### Hypotéza: Věk medailistů se v čase zvyšuje (kariéry se s profesionalizací prodlužují), ale v různých sportech různě.

**Postup:**

1) Odvozené atributy na sportovce: věk při první účasti, věk při první medaili, počet her, délka kariéry (poslední hry − první hry).
2) „Věk vrcholu“ = medián věku medailistů pro sport, pohlaví a období. Porovnej ho i s nemedailisty (Mann–Whitney), jestli je medailový věk jiný než věk účastníků.
3) Trend:
- kvantilová regrese (medián) vek ~ rok * sport, protože věk je zešikmený,
- LOESS křivky pro vizualizaci.
4) Délka kariéry jako analýza přežití: Kaplan–Meierova křivka „jak dlouho sportovec na hrách vydrží“. Data z let 2012–2016 jsou cenzurovaná, protože tito sportovci mohou dál pokračovat. Porovnej období pomocí log-rank testu a Coxovou regresí zjisti vliv sportu a období. Je to pěkná metoda navíc.
5) Shlukování sportů podle věkového profilu: „dětské“ sporty (gymnastika, plavání), „pozdní“ sporty (jezdectví, střelba, jachting).

Na co si dát pozor:

Pravidla mění věk uměle: ve fotbale platí od roku 1992 limit U23 (proto tam vyšlo 22 let), v gymnastice minimální věk 16 let od roku 1997. Tyto zlomy v datech nejspíš uvidíš, tak je vysvětli.
Bojkoty v letech 1980 a 1984.
Zimní hry se od roku 1994 konají v jiném cyklu.
Do roku 1988 platil amatérismus, potom přišli profesionálové, což je přirozený bod zlomu pro srovnání.