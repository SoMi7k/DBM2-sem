"""Pomocné výpočty pro hypotézu B: výhoda pořadatele v čase a permutační test."""
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

# dvoje hry před pořádáním, domácí hry, dvoje hry po nich
OBDOBI = ["pred_2", "pred_1", "doma", "po_1", "po_2"]


def oznac_obdobi(panel, poradatele):
    """Sloupce pred_2 … po_2 mají 1 na hrách, které jsou 2 až 0 her od pořádání dané země."""
    roky = sorted(panel.year.unique())
    radek = {(noc, rok): i for i, (noc, rok) in enumerate(zip(panel.noc, panel.year))}
    X = np.zeros((len(panel), len(OBDOBI)))
    for noc, rok in poradatele:
        for sloupec, posun in enumerate([-2, -1, 0, 1, 2]):
            poradi = roky.index(rok) + posun
            if 0 <= poradi < len(roky) and (noc, roky[poradi]) in radek:
                X[radek[noc, roky[poradi]], sloupec] += 1
    return X


def priprav_panel(discipliny, poradatele, od_roku=1952):
    """Sečte medaile za zemi a hry. Země, které nikdy nic nezískaly, vynechá."""
    panel = discipliny[discipliny.year >= od_roku].groupby(["year", "noc"], as_index=False).agg(
        medaile=("medaile", "sum"), discipliny=("result_id", "nunique"))
    panel["log_discipliny"] = np.log(panel.discipliny / panel.groupby("year").discipliny.transform("sum"))
    panel = panel[panel.groupby("noc").medaile.transform("sum") > 0].reset_index(drop=True)
    panel[OBDOBI] = oznac_obdobi(panel, poradatele)
    return panel


def vyhoda_v_case(panel, navic=""):
    """Poissonova regrese. C(noc) = obvyklá úroveň země, C(year) = kolik se na hrách rozdalo medailí."""
    model = smf.glm("medaile ~ " + " + ".join(OBDOBI) + navic + " + C(noc) + C(year)", data=panel,
                    family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(panel.noc)[0]})
    ci = model.conf_int().loc[OBDOBI]
    return pd.DataFrame({"násobek": np.exp(model.params[OBDOBI]), "od": np.exp(ci[0]), "do": np.exp(ci[1])})


def rychle_nasobky(panel, X):
    """Stejný model jako vyhoda_v_case, ale bez intervalů a mnohem rychleji.

    Permutační test model počítá 2000×, se statsmodels by trval příliš dlouho.
    Úroveň země a úroveň her se střídavě dopočítávají, dokud se výsledek nepřestane měnit.
    """
    y = panel.medaile.to_numpy(float)
    zeme, rok = pd.factorize(panel.noc)[0], pd.factorize(panel.year)[0]
    b, uroven_her = np.zeros(X.shape[1]), np.ones(rok.max() + 1)
    for _ in range(300):
        efekt = np.exp(X @ b)
        uroven_zeme = np.bincount(zeme, y) / np.bincount(zeme, efekt * uroven_her[rok])
        uroven_her = np.bincount(rok, y) / np.bincount(rok, efekt * uroven_zeme[zeme])
        odhad = efekt * uroven_zeme[zeme] * uroven_her[rok]
        # 1e-9 na diagonále: výpočet nespadne, ani když falešní pořadatelé nemají v malé skupině sportů žádnou medaili
        krok = np.linalg.solve((X * odhad[:, None]).T @ X + 1e-9 * np.eye(X.shape[1]), X.T @ (y - odhad))
        b += krok
        if np.abs(krok).max() < 1e-8:
            break
    return np.exp(b)


def falesni_poradatele(panel, poradatele, kolik_zemi, nahoda):
    """Pro každé hry vylosuje místo pořadatele jinou zemi z nejúspěšnějších na předchozích hrách."""
    roky = sorted(panel.year.unique())
    vylosovani = []
    for noc, rok in poradatele:
        predchozi = panel[panel.year == roky[roky.index(rok) - 1]].nlargest(kolik_zemi, "medaile").noc
        ucastnici = set(panel[panel.year == rok].noc) - {noc}
        vylosovani.append(([z for z in predchozi if z in ucastnici], rok))
    while True:
        yield [(nahoda.choice(zeme), rok) for zeme, rok in vylosovani]


def permutacni_test(panely, poradatele, kolik_zemi=30, opakovani=2000):
    """Násobky falešných pořadatelů. Pro každý panel tabulka opakování × období.

    Losuje se podle prvního panelu a stejní falešní pořadatelé se použijí pro všechny panely.
    """
    losovani = falesni_poradatele(panely[0], poradatele, kolik_zemi, np.random.default_rng(42))
    vysledky = [[] for _ in panely]
    for _ in range(opakovani):
        falesni = next(losovani)
        for seznam, panel in zip(vysledky, panely):
            seznam.append(rychle_nasobky(panel, oznac_obdobi(panel, falesni)))
    return [pd.DataFrame(v, columns=OBDOBI) for v in vysledky]
