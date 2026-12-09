# Kontrola: jen sporty, kde je olympiáda vrchol

Skript: [src/kontrola_vrchol.py](../src/kontrola_vrchol.py) · celý výstup: [kontrola_vrchol_vystup.txt](kontrola_vrchol_vystup.txt)

## Otázka

Mění se výsledky hypotéz A a B, když počítáme jen sporty, kde na olympiádě soutěží ti nejlepší?

## Postup

- Vyřazené sporty určuje `src/sport_groups.py` (viz `docs/notes.md`). Sport je vyřazený, když mu `assign_group` vrátí `None`.
- **Letní hry:** box, silniční cyklistika, tenis, basketbal (i 3x3), fotbal, baseball, softball, golf a ragby 7.
  Vypadnou i nové sporty od roku 2020 (karate, skateboarding, surfing, lezení, BMX freestyle).
  - Celkem je to **10,5 % medailí 1960–2020** (1 287 z 12 242).
  - Z toho tvoří 57 % box (739 medailí).
- **Zimní hry:** lední hokej a curling, tedy **3,9 % medailí** (120 z 3 112).
- **Ve variantě „vrchol“ se všechno počítá jen z ponechaných sportů:** medaile, celkový počet medailí her (jmenovatel podílu), velikost výpravy, počet disciplín i lag.
- **Hypotéza A:** medaile se místo z medailového pořadí počítají z výsledků (týmová medaile = 1).
  - Abych ověřil, že rozdíl nezpůsobuje jiný zdroj dat, spočítal jsem i variantu „všechny sporty z výsledků“.
  - Ta dává s původní verzí totožné koeficienty i pořadí zemí (Spearman = 1,000).
- **Hypotéza B:** stejný kód jako v notebooku, jen s vyfiltrovanými výsledky. Původní čísla se reprodukují.

## Výsledky ve zkratce

**Hypotéza A se prakticky nemění.** Hypotéza B se mění jen v jednom bodě: **rozdíl mezi sporty hodnocenými rozhodčími a měřitelnými sporty z velké části zmizí.** Ten rozdíl totiž nesl hlavně box.

### Hypotéza A (letní hry 1960–2020)

| | původní | jen vrchol |
|---|---|---|
| Zdvojnásobení populace | ×1,57 | ×1,58 |
| Zdvojnásobení HDP na obyvatele | ×2,46 | ×2,51 |
| Pořadatel (M1) | ×1,77 [1,41–2,23] | ×1,71 [1,36–2,14] |
| Příští pořadatel (M1) | ×1,27, p < 0,05 | ×1,28, p < 0,05 |
| Pořadatel (M2, + sportovci) | ×0,94, n. s. | ×0,95, n. s. |
| Pořadatel (M2, + disciplíny) | ×1,15, p = 0,052 | ×1,15, **p = 0,028** |
| Komunistický režim (M1) | ×4,70 | ×4,67 |
| Postkomunistický režim (M1) | ×3,98 | ×4,04 |
| R² na testu 2012–2020: M1 / M3 | 0,11 / 0,94 | 0,18 / 0,93 |
| Výprava pořadatele / minulé hry | ×1,74 | ×1,51 |

- **Pořadí zemí nad a pod očekáváním zůstává** (Spearman 0,98).
- **Kuba klesne z 12,6× na 9,3×.** Ze 229 medailí jí vypadne 84: 78 z boxu, zbytek z baseballu.
  - Na prvním místě je teď **Jamajka (9,8×)**, Kuba je druhá.
  - Následují Keňa, Severní Korea, Maďarsko, Gruzie a Bulharsko.
- **Pod očekáváním zůstávají stejné země:** Indie (0,08), Rakousko, Brazílie, Japonsko i USA (0,88).
- **Komunistická výhoda v čase mizí stejně:** ze zhruba 3,3× do roku 1988 na úroveň ostatních zemí v roce 2020.
- **Výprava pořadatele naroste méně (×1,51 místo ×1,74).** Část nafouknutí výpravy tvořila automatická kvalifikace v týmových sportech typu fotbal a basketbal.
  - Kontrola přes disciplíny je proto čistší. Pořadateli zůstává **×1,15 a nově je to statisticky významné** (p = 0,03).
  - Závěr „malá čistá výhoda pořadatele zůstává“ je tedy po vyřazení o něco silnější.

### Hypotéza A, zimní hry 1960–2022

- Beze změny. Koeficienty se liší nejvýš v setinách a Spearman pořadí zemí je 0,995.
- Kanada klesne z 1,60 na 1,45, protože vypadne hokej. Švédsko a Československo klesnou mírně.

### Hypotéza B

| | původní | jen vrchol |
|---|---|---|
| Pořadatel v roce t | ×1,61, perm. p = 0,002 | ×1,52, perm. p = 0,006 |
| t−1 (náběh) | ×1,18, n. s. | ×1,16, n. s. |
| t+1 (doznívání) | ×1,34, perm. p = 0,04 | ×1,25, **perm. p = 0,10** |
| Bez her 1980 a 1984 | ×1,64 | ×1,51 |
| Při stejném záběru | ×1,20, p = 0,008 | ×1,15, p = 0,037 |
| Rozklad: šíře / hloubka / úspěšnost | 57 / 6 / 38 % | 64 / 9 / 27 % |
| Úspěšnost v roce t | ×1,45 [1,17–1,85] | ×1,26 [1,01–1,58] |
| Hodnocené sporty, rok t | ×2,17 | ×1,82 |
| Měřitelné sporty, rok t | ×1,44 | ×1,41 |
| Hodnocené vs. měřitelné | ×1,51, perm. p = 0,05 | ×1,29, **perm. p = 0,21** |
| Úspěšnost v roce t: hodnocené / měřitelné | ×1,63 / ×1,07 | **×1,10** / ×1,03 |
| Zimní hry, rok t | ×1,52, perm. p = 0,002 | ×1,51, perm. p = 0,002 |

**1. Hlavní efekt pořadatele drží.**
- Je jen o něco menší (×1,52) a permutační test je dál jasně významný.
- Zimní hry se nemění.

**2. Doznívání po hrách přestává být významné** (permutační p = 0,10).

**3. Výhoda, která nejde přes kvalifikaci, se zmenšuje, ale zůstává.**
- Úspěšnost dává asi čtvrtinu výhody místo třetiny.
- Při stejném záběru zůstává ×1,15 a je významná.

**4. Rozdíl hodnocené × měřitelné sporty je z velké části dán boxem.**
- Box byl největší hodnocený sport (739 z 1 958 hodnocených medailí 1960–2020).
- Bez něj:
  - Výhoda v hodnocených sportech klesne na ×1,82 a rozdíl proti měřitelným sportům přestane být významný (p = 0,21).
  - Hlavně zmizí zvýšená úspěšnost v hodnocených sportech (×1,63 → ×1,10).
- Box je přitom sport s nejznámějšími kauzami domácích verdiktů (Soul 1988).
- Pozor na velikost vzorku:
  - Bez boxu zbývá v hodnocených sportech jen asi 1 200 medailí.
  - Rozklad má jen 8 pořadatelů se základnou, protože někteří pořadatelé v gymnastice nebo skocích do vody medaile neměli.
  - Intervaly jsou proto velmi široké.

## Co to znamená pro práci

**Hypotéza A:** závěry platí i pro sporty, kde soutěží ti nejlepší. Stačí to uvést jako kontrolu robustnosti.

**Hypotéza B, bod 3 (rozhodčí): doporučuju závěr zmírnit.**
- Výsledek „větší výhoda v hodnocených sportech“ je citlivý na zařazení boxu.
- Box je zároveň sport, kde olympiáda není vrchol, protože nejlepší boxeři jsou profesionálové.
- Dá se to ale číst dvojím způsobem:
  - Buď je efekt artefakt jednoho sportu.
  - Nebo je efekt skutečný a koncentrovaný právě v boxu, kde bodování rozhodčích bylo historicky nejproblematičtější.
- Rozhodnout mezi tím data neumí.
- Do práce bych napsal, že efekt rozhodčích je patrný hlavně v boxu a bez něj se neprokázal.

**Hypotéza B, bod 1 (v čase):** „doznívání“ je slabší, než se zdálo. Hlavní efekt v roce pořádání je robustní.
