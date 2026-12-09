"""Společná příprava dat pro oba notebooky (hypoteza_A.ipynb, hypoteza_B.ipynb).

Co tu je:
    nacti_data()        načte CSV soubory z Olympedie
    nacti_ekonomiku()   načte HDP a populaci z Maddison Project Database
    tabulka_zeme_hry()  hlavní tabulka: jeden řádek = jedna země na jedněch hrách
    tabulka_disciplin() podrobnější tabulka: jeden řádek = země v jedné disciplíně
"""
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"

# ---------------------------------------------------------------------------
# Kódy zemí
# ---------------------------------------------------------------------------
# Olympijské kódy (NOC) se u zhruba 100 zemí liší od kódů ISO3, které používá Maddison.
# Pozor na kódy, které existují v obou systémech, ale znamenají jinou zemi:
# CHI = Chile (v ISO Normanské ostrovy), BRN = Bahrajn (v ISO Brunej).
NOC_NA_ISO = {
    "ALG": "DZA", "ANG": "AGO", "ANT": "ATG", "ARU": "ABW", "ASA": "ASM", "BAH": "BHS", "BAN": "BGD",
    "BAR": "BRB", "BER": "BMU", "BHU": "BTN", "BIZ": "BLZ", "BOT": "BWA", "BRN": "BHR", "BRU": "BRN",
    "BUL": "BGR", "BUR": "BFA", "CAM": "KHM", "CAY": "CYM", "CGO": "COG", "CHA": "TCD", "CHI": "CHL",
    "CRC": "CRI", "CRO": "HRV", "DEN": "DNK", "ESA": "SLV", "FIJ": "FJI", "FRG": "DEU", "GAM": "GMB",
    "GBS": "GNB", "GEQ": "GNQ", "GER": "DEU", "GRE": "GRC", "GRN": "GRD", "GUA": "GTM", "GUI": "GIN",
    "HAI": "HTI", "HON": "HND", "INA": "IDN", "IRI": "IRN", "ISV": "VIR", "IVB": "VGB",
    "KSA": "SAU", "KUW": "KWT", "LAT": "LVA", "LBA": "LBY", "LES": "LSO", "MAD": "MDG", "MAS": "MYS",
    "MAW": "MWI", "MGL": "MNG", "MON": "MCO", "MRI": "MUS", "MTN": "MRT", "MYA": "MMR", "NCA": "NIC",
    "NED": "NLD", "NEP": "NPL", "NGR": "NGA", "NIG": "NER", "OMA": "OMN", "PAR": "PRY", "PHI": "PHL",
    "PLE": "PSE", "POR": "PRT", "PUR": "PRI", "RSA": "ZAF", "SAM": "WSM", "SEY": "SYC", "SKN": "KNA",
    "SLO": "SVN", "SOL": "SLB", "SRI": "LKA", "SUD": "SDN", "SUI": "CHE", "TAN": "TZA", "TGA": "TON",
    "TOG": "TGO", "UAE": "ARE", "URU": "URY", "VAN": "VUT", "VIE": "VNM", "VIN": "VCT", "ZAM": "ZMB",
    "ZIM": "ZWE", "LIB": "LBN",
    # zaniklé a složené státy
    "URS": "SUN", "TCH": "CSK", "TPE": "TWN",
}
# Země, které Maddison nemá (hlavně NDR). VNM je v NOC Jižní Vietnam.
BEZ_DAT = {"GDR", "IOP", "IOA", "EOR", "AHO", "RHO", "UAR", "MAL", "NBO", "WIF", "YAR", "YMD",
           "VNM", "COK", "KOS", "COR"}

# ---------------------------------------------------------------------------
# Politický režim
# ---------------------------------------------------------------------------
KOMUNISTICKE_DODNES = {"CHN", "CUB", "PRK", "VIE", "LAO"}
VYCHODNI_BLOK = {"URS", "GDR", "POL", "HUN", "TCH", "BUL", "ROU", "YUG", "ALB", "MGL"}
POSTKOMUNISTICKE = {"RUS", "EUN", "UKR", "BLR", "KAZ", "UZB", "ARM", "AZE", "GEO", "MDA", "KGZ", "TJK", "TKM",
                    "EST", "LAT", "LTU", "POL", "HUN", "CZE", "SVK", "BUL", "ROU", "ALB", "SRB", "SCG", "YUG",
                    "IOP", "CRO", "SLO", "BIH", "MKD", "MNE", "KOS", "MGL"}


def urci_rezim(noc, rok):
    if noc in KOMUNISTICKE_DODNES or (noc in VYCHODNI_BLOK and rok <= 1988):
        return "komunisticky"
    if noc in POSTKOMUNISTICKE and rok >= 1992:
        return "postkomunisticky"
    return "ostatni"


# ---------------------------------------------------------------------------
# Načtení souborů
# ---------------------------------------------------------------------------
def nacti_data():
    """Vrátí hry, medailové pořadí, výsledky sportovců a slovník kód -> název země."""
    slozka = DATA / "Olympic_1"
    hry = pd.read_csv(slozka / "Olympics_Games.csv")
    medaile = pd.read_csv(slozka / "Olympic_Games_Medal_Tally.csv")
    vysledky = pd.read_csv(slozka / "Olympic_Athlete_Event_Results.csv")
    nazvy = dict(pd.read_csv(slozka / "Olympics_Country.csv").values)

    # Rusko startovalo na posledních hrách pod kódem ROC
    medaile["noc"] = medaile.country_noc.replace({"ROC": "RUS"})
    vysledky["noc"] = vysledky.country_noc.replace({"ROC": "RUS"})

    # isHeld je vyplněné jen u zrušených her
    hry = hry[hry.isHeld.isna()].rename(columns={"country_noc": "poradatel_noc"})
    return hry, medaile, vysledky, nazvy


def vyber_hry(hry, sezona):
    """sezona = 'Summer' nebo 'Winter'."""
    return hry.loc[hry.edition.str.endswith(f"{sezona} Olympics"), ["edition", "year", "poradatel_noc"]]


def nacti_ekonomiku():
    """HDP (v paritě kupní síly) a populace. Vrací podíl země na světě v %, kód země a rok."""
    mad = pd.read_excel(DATA / "MADDISON/mpd2023_web.xlsx", sheet_name="Full data")
    mad = mad[mad.year.between(1950, 2022)].dropna(subset=["gdppc", "pop"])
    mad = mad.assign(hdp=mad.gdppc * mad["pop"]).rename(columns={"pop": "populace", "countrycode": "kod"})
    mad = mad[["kod", "year", "hdp", "populace"]]

    def soucet(kody):
        return mad[mad.kod.isin(kody)].groupby("year")[["hdp", "populace"]].sum()

    # Maddison vede SSSR, Československo a Jugoslávii jako celek i po nástupnických státech.
    # Do světového součtu proto bereme nástupce a z celku jen to, co nástupci nepokrývají.
    nastupci = {
        "SUN": ["RUS", "UKR", "BLR", "KAZ", "UZB", "ARM", "AZE", "GEO", "MDA", "KGZ", "TJK", "TKM",
                "EST", "LVA", "LTU"],
        "CSK": ["CZE", "SVK"],
        "YUG": ["SVN", "HRV", "BIH", "SRB", "MNE", "MKD"],
    }
    svet = mad[~mad.kod.isin(nastupci)].groupby("year")[["hdp", "populace"]].sum()
    for celek, staty in nastupci.items():
        zbytek = soucet([celek]) - soucet(staty).reindex(soucet([celek]).index, fill_value=0)
        svet = svet.add(zbytek.clip(lower=0), fill_value=0)

    # Státy, které Maddison nemá, ale jdou složit z jiných
    spolecny_tym_1992 = (soucet(["SUN"]) - soucet(["EST", "LVA", "LTU"])).dropna()
    srbsko_cerna_hora = soucet(["SRB", "MNE"])
    eko = pd.concat([mad,
                     spolecny_tym_1992.reset_index().assign(kod="EUN"),
                     srbsko_cerna_hora.reset_index().assign(kod="SCG")])

    eko["podil_hdp"] = eko.hdp / eko.year.map(svet.hdp) * 100
    eko["podil_populace"] = eko.populace / eko.year.map(svet.populace) * 100
    return eko[["kod", "year", "podil_hdp", "podil_populace"]]


# ---------------------------------------------------------------------------
# Tabulka země × hry (hypotéza A)
# ---------------------------------------------------------------------------
def pridej_minuly_vysledek(df, sezona):
    """Sloupec podil_minule = podíl medailí na posledních hrách, kterých se země zúčastnila.

    Nástupnické státy dostanou výsledek předchůdce: SSSR -> Společný tým -> Rusko, NSR + NDR -> Německo.
    """
    historie = df[["noc", "year", "podil_medaili"]]
    prvni_start_ruska = 1996 if sezona == "Summer" else 1994
    predchudci = [("EUN", 1992, "URS"), ("RUS", prvni_start_ruska, "EUN"),
                  ("GER", 1992, "FRG"), ("GER", 1992, "GDR")]
    prevzate = []
    for nastupce, od_roku, predchudce in predchudci:
        posledni = historie[(historie.noc == predchudce) & (historie.year < od_roku)].nlargest(1, "year")
        prevzate.append(posledni.assign(noc=nastupce))
    historie = pd.concat([historie] + prevzate).groupby(["noc", "year"], as_index=False).sum()
    historie = historie.rename(columns={"year": "rok_minule", "podil_medaili": "podil_minule"})

    # merge_asof najde pro každý řádek nejbližší starší záznam stejné země
    df = pd.merge_asof(df.sort_values("year"), historie.sort_values("rok_minule"), by="noc",
                       left_on="year", right_on="rok_minule", allow_exact_matches=False)
    return df.fillna({"podil_minule": 0})   # první účast = žádné předchozí medaile


def tabulka_zeme_hry(sezona, rok_od, rok_do):
    """Jeden řádek = jedna země na jedněch hrách, i když nezískala medaili."""
    hry, medaile, vysledky, nazvy = nacti_data()
    hry = vyber_hry(hry, sezona).sort_values("year")
    hry["pristi_poradatel_noc"] = hry.poradatel_noc.shift(-1)

    # 1. účast a velikost výpravy
    v = vysledky[vysledky.edition.isin(hry.edition)]
    df = v.groupby(["edition", "noc"]).agg(sportovci=("athlete_id", "nunique"),
                                           discipliny=("result_id", "nunique")).reset_index()
    # 2. medaile (kdo v medailovém pořadí není, má 0)
    df = df.merge(medaile.groupby(["edition", "noc"]).total.sum().rename("medaile").reset_index(),
                  on=["edition", "noc"], how="left").fillna({"medaile": 0})
    df = df.merge(hry, on="edition")

    # 3. podíly v %, protože medailí se na každých hrách rozdává jiný počet
    df["medaile_celkem"] = df.groupby("year").medaile.transform("sum")
    df["podil_medaili"] = df.medaile / df.medaile_celkem * 100
    df["podil_sportovcu"] = df.sportovci / df.groupby("year").sportovci.transform("sum") * 100
    df["podil_disciplin"] = df.discipliny / df.groupby("year").discipliny.transform("sum") * 100
    df = pridej_minuly_vysledek(df, sezona)

    # 4. pořadatel a režim
    df["poradatel"] = (df.noc == df.poradatel_noc).astype(int)
    df["pristi_poradatel"] = (df.noc == df.pristi_poradatel_noc).astype(int)
    df["rezim"] = [urci_rezim(n, r) for n, r in zip(df.noc, df.year)]

    # 5. HDP a populace
    df["kod"] = [None if n in BEZ_DAT else NOC_NA_ISO.get(n, n) for n in df.noc]
    df = df.merge(nacti_ekonomiku(), on=["kod", "year"], how="left")
    df["zeme"] = df.noc.map(nazvy)

    return df[df.year.between(rok_od, rok_do)].sort_values(["noc", "year"]).reset_index(drop=True)


def pridej_logaritmy(df):
    """Vynechá země bez HDP a přidá logaritmy, se kterými pracuje model."""
    m = df.dropna(subset=["podil_hdp", "podil_populace"]).copy()
    m["log_populace"] = np.log(m.podil_populace)
    m["log_bohatstvi"] = np.log(m.podil_hdp / m.podil_populace)   # HDP na obyvatele, 1 = světový průměr
    m["log_sportovci"] = np.log(m.podil_sportovcu)
    m["log_discipliny"] = np.log(m.podil_disciplin)
    m["log_minule"] = np.log(m.podil_minule + 0.01)               # +0,01 kvůli nulám
    m["minule_nula"] = (m.podil_minule == 0).astype(int)
    m["log_celkem"] = np.log(m.medaile_celkem)
    m["rezim"] = pd.Categorical(m.rezim, categories=["ostatni", "komunisticky", "postkomunisticky"])
    return m


# ---------------------------------------------------------------------------
# Tabulka země × disciplína (hypotéza B)
# ---------------------------------------------------------------------------
def tabulka_disciplin(sezona):
    """Jeden řádek = země v jedné disciplíně na jedněch hrách: starty, možné medaile a získané medaile."""
    hry, _, vysledky, _ = nacti_data()
    v = vysledky.merge(vyber_hry(hry, sezona), on="edition")

    # Co je jeden start: u jednotlivců sportovec, u týmů celý tým.
    # Dva medailové týmy jedné země se poznají podle různé medaile.
    tym = v.isTeamSport.astype(str).str.lower() == "true"
    v["start"] = np.where(tym, v.medal.fillna("tým bez medaile"), v.athlete_id.astype(str))
    v = v.drop_duplicates(["result_id", "noc", "start"])

    d = v.groupby(["year", "sport", "result_id", "noc"]).agg(starty=("start", "size"),
                                                             medaile=("medal", "count")).reset_index()
    # Země nemůže získat víc medailí, než kolik se v disciplíně rozdává
    d["rozdano"] = d.groupby("result_id").medaile.transform("sum")
    d["mozne"] = d[["starty", "rozdano"]].min(axis=1)
    return d.drop(columns="rozdano")
