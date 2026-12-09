# Semestrální práce ZS 2026
Účelem semestrální práce je vyzkoušet si vyřešit malý datově-analytický problém, ve kterém použijete některý z postupů a technik řešených na cvičeních.

## Cíle
- Zvolit nebo nalézt dataset související s definovaným řešitelným problémem.
- Data vhodně předzpracovat a zvážit případně přidání dalších zdrojů nebo tvorbu sekundárních atributů (feature engineering), které by mohly pomoci v analýze.
- Zvolit a aplikovat vhodné metody analýzy nebo dolování dat.
Prezentovat výsledky s důrazem na metodologii, interpretaci výsledků a získané poznatky.

## Struktura práce
### Formulace problému
Na začátku práce je potřeba definovat, jaký problém vás zajímá a chcete se pokusit ho vyřešit. Můžete **(A)** vycházet z konkrétních dat a vytvořit hypotézu, kterou budete chtít ověřit. Případně můžete **(B)** nejprve stanovit otázku ke zkoumání a vhodná data vyhledat až následně.

Např. pro přístup **(B)** si lze položit hypotetickou otázku, zda délka názvu předmětu na VŠ souvisí s úspěšností u zkoušky. To by vedlo k potřebě získat data o výsledcích zkoušek a názvech předmětů. Následně by mohlo být podstatné nález porovnat s další univerzitou a zjistit, zda je výsledek obecný nebo specifický pro danou školu.

### Výběr/získání dat
Dle zvoleného přístupu buď **(A)** již máte primární dataset a můžete zkusit dohledat další, který by přidal relevantní informaci pro zpracování, nebo **(B)** budete muset veškerá data vyhledat na základě zvolené otázky.

Pokud byste potřebovali k volbě datasetu/otázky inspiraci, zkuste se podívat např. na:

- Kaggle.com — kde jsou jednak zajímavé datasety s náměty na zpracování, případně tam bývají vypisované i soutěže pro řešení Data Science problémů.
- **API u vaší oblíbené služby**/aplikace/hry — poměrně často lze získat nějaká data o vaší aktivitě, případně anonymizovaná data o ostatních uživatelích. Je možné, že by tam bylo něco zajímavého k dalšímu zpracování.
? Data by měla být veřejná nebo eticky získaná s příslušnou licencí vhodnou pro naše použití. Pokud máte vlastní citlivá data, zvažte, do jaké míry je bude potřeba anonymizovat, a v projektu používejte až anonymizovanou verzi.

### Předzpracování dat
V této fázi budete řešit klasické transformace pro očištění dat od chybějících hodnot, diskretizaci numerických hodnot, normalizaci/standardizaci, redukci dimenzionality atd. Kromě toho zvažte, zda by nebylo vhodné vytvořit i nějaká sekundární data, např.:

- Pokud máte data snapshot charakteru (v podstatě aktuální stav v DB, který se průběžně mění), zvažte, jestli nepoužít data z různých časových okamžiků a nevytvořit časové řady nebo odvodit např. aktivitu uživatelů (pokud se mezi snapshoty změní atribut jako počet odehraných her, poslední přihlášení nebo oblíbené položky, lze usoudit, že uživatel byl někdy v mezičase aktivní).
- Pokud pracujete s časovými řadami, můžete potřebovat vytvořit odvozené hodnoty lag a lead intervalů. Např. u meteorologických dat byste pro záznam s aktuální teplotou přidali atribut teploty z předchozího dne nebo třeba z příslušného období minulého roku.

### Analytický postup
Zde je potřeba individuálně zvolit statistickou techniku nebo machine learningový model, který může vyřešit vaši otázku nebo nějakým způsobem pomoci v analýze. Zvažte hlavně koncepty z první půlky semestru, ale není problém řešit otázku i jinými způsoby nebo alternativními knihovnami.

Nezapomeňte v dokumentaci zdůvodnit výběr metody a uvést, co od zvoleného postupu očekáváte.

Součástí analýzy je i vyhodnocení, nakolik výsledky odpovídají na původní otázku a jaká mají omezení. Vysvětlete, čím jsou nalezené výsledky užitečné, co podporuje jejich věrohodnost a na co si dát pozor při jejich interpretaci.

### Prezentace výsledků
Chápejte prezentaci jako prostor, kde se pokusíte **srozumitelně vysvětlit hlavní zjištění i posluchačům, kteří vaše data neznají.** Nejde jen o to, ukázat výsledky, ale i vysvětlit, co znamenají a jak by mohly být využity. K tomu může sloužit pomocná ilustrace nebo dobře sestavený podpůrný slide.

Kromě toho mě bude zajímat technická část, tj. vysvětlení metodologie, kterou jste použili, jak jste se k výsledkům dostali, a jaké výzvy jste museli řešit.