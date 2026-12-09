"""Kontrola robustnosti: hypotézy A a B jen se sporty, kde je olympiáda vrchol.

Vyřazené sporty určuje src/sport_groups.py (assign_group vrací None): fotbal, tenis,
golf, basketbal (i 3x3), baseball, softball, ragby, box, silniční cyklistika, lední hokej,
curling a nové sporty od 2020 (karate, skateboarding, surfing, lezení, BMX freestyle).

Varianty:
    puvodni  - A: medailové pořadí (tally), B: všechny sporty z výsledků (= notebooky)
    vse_vys  - A: medaile spočítané z výsledků, všechny sporty (kontrola, že přepočet sedí)
    vrchol   - medaile, sportovci, disciplíny jen ve sportech s vrcholem na OH

Spuštění ze složky src:  python kontrola_vrchol.py > ../docs/kontrola_vrchol_vystup.txt
"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.stats import spearmanr
from sklearn.metrics import r2_score

from help.sport_groups import add_sport_group

warnings.filterwarnings("ignore")
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", 30)
DATA = Path("../data")
N_PERM = 2000

games = pd.read_csv(DATA / "Olympic_1/Olympics_Games.csv")
tally = pd.read_csv(DATA / "Olympic_1/Olympic_Games_Medal_Tally.csv")
results_all = pd.read_csv(DATA / "Olympic_1/Olympic_Athlete_Event_Results.csv")
countries = pd.read_csv(DATA / "Olympic_1/Olympics_Country.csv")
name = dict(countries.values)
results_all["noc"] = results_all.country_noc.replace({"ROC": "RUS"})
tally["noc"] = tally.country_noc.replace({"ROC": "RUS"})
results_all = add_sport_group(results_all, sport_col="sport", event_col="event")
results_vrchol = results_all[results_all.sport_group.notna()].copy()


def hry(typ):
    g = games[games.edition.str.endswith(f"{typ} Olympics") & games.isHeld.isna()]
    return g[["edition", "year", "country_noc"]].rename(columns={"country_noc": "host_noc"})


def starty(results, hry_df):
    """Země × disciplína × hry: starty, možné medaile, medaile (týmová medaile = 1). Jako v hypotéze B."""
    r = results[results.edition.isin(hry_df.edition)].merge(hry_df[["edition", "year"]], on="edition")
    r["team"] = r.isTeamSport.astype(str).str.lower().eq("true")
    r["unit"] = np.where(~r.team, r.athlete_id.astype(str), np.where(r.medal.notna(), r.medal.astype(str), "T"))
    u = r.drop_duplicates(["year", "result_id", "noc", "unit"])
    sloty = u[u.medal.notna()].groupby(["year", "result_id"]).size().rename("sloty")
    st = u.groupby(["year", "edition", "sport", "result_id", "noc"]).agg(
        starty=("unit", "size"), medaile=("medal", "count")).reset_index()
    st = st.merge(sloty, on=["year", "result_id"], how="left").fillna({"sloty": 0})
    st["mozne"] = np.minimum(st.starty, st.sloty)
    return st


def prehled():
    # ============================================================================
    # Přehled: co vyřazení znamená
    # ============================================================================
    print("=" * 100)
    print("PŘEHLED VYŘAZENÝCH SPORTŮ (medaile 1960–2022, týmová medaile = 1)")
    print("=" * 100)
    for typ, od, do in [("Summer", 1960, 2020), ("Winter", 1960, 2022)]:
        st_ = starty(results_all, hry(typ))
        st_ = st_[st_.year.between(od, do)]
        vyr = set(results_all[results_all.sport_group.isna()].sport)
        s = st_.assign(vyrazeno=st_.sport.isin(vyr))
        print(f"\n{typ}: vyřazeno {s[s.vyrazeno].medaile.sum():.0f} z {s.medaile.sum():.0f} medailí "
              f"({s[s.vyrazeno].medaile.sum() / s.medaile.sum() * 100:.1f} %), "
              f"{s[s.vyrazeno].result_id.nunique()} z {s.result_id.nunique()} disciplín")
        print(s[s.vyrazeno].groupby("sport").agg(medaile=("medaile", "sum"), discipliny=("result_id", "nunique"))
              .sort_values("medaile", ascending=False).to_string())


# ============================================================================
# HYPOTÉZA A
# ============================================================================
mad = pd.read_excel(DATA / "MADDISON/mpd2023_web.xlsx", sheet_name="Full data")
mad = mad[mad.year.between(1950, 2022)].dropna(subset=["gdppc", "pop"]).copy()
mad["gdp"] = mad.gdppc * mad["pop"]
AGREGATY = {
    "SUN": ["RUS", "UKR", "BLR", "KAZ", "UZB", "ARM", "AZE", "GEO", "MDA", "KGZ", "TJK", "TKM", "EST", "LVA", "LTU"],
    "CSK": ["CZE", "SVK"],
    "YUG": ["SVN", "HRV", "BIH", "SRB", "MNE", "MKD"],
}


def soucet(kody):
    return mad[mad.countrycode.isin(kody)].groupby("year")[["gdp", "pop"]].sum()


world = mad[~mad.countrycode.isin(AGREGATY)].groupby("year")[["gdp", "pop"]].sum()
for agg, nastupci in AGREGATY.items():
    a = mad[mad.countrycode == agg].set_index("year")[["gdp", "pop"]]
    world = world.add((a - soucet(nastupci).reindex(a.index, fill_value=0)).clip(lower=0), fill_value=0)
eun = mad[mad.countrycode == "SUN"].set_index("year")[["gdp", "pop"]] - soucet(["EST", "LVA", "LTU"])
scg = soucet(["SRB", "MNE"])
eko = pd.concat([mad[["countrycode", "year", "gdp", "pop"]],
                 eun.dropna().reset_index().assign(countrycode="EUN"),
                 scg.reset_index().assign(countrycode="SCG")])
eko["podil_hdp"] = eko.gdp / eko.year.map(world.gdp) * 100
eko["podil_pop"] = eko["pop"] / eko.year.map(world["pop"]) * 100

NOC2ISO = {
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
    "URS": "SUN", "TCH": "CSK", "YUG": "YUG", "EUN": "EUN", "SCG": "SCG", "TPE": "TWN",
}
BEZ_DAT = {"GDR", "IOP", "IOA", "EOR", "AHO", "RHO", "UAR", "MAL", "NBO", "WIF", "YAR", "YMD",
           "VNM", "COK", "KOS", "COR"}
KOMUNIST_VZDY = {"CHN", "CUB", "PRK", "VIE", "LAO"}
VYCHODNI_BLOK = {"URS", "GDR", "POL", "HUN", "TCH", "BUL", "ROU", "YUG", "ALB", "MGL"}
POSTKOMUNIST = {"RUS", "EUN", "UKR", "BLR", "KAZ", "UZB", "ARM", "AZE", "GEO", "MDA", "KGZ", "TJK", "TKM",
                "EST", "LAT", "LTU", "POL", "HUN", "CZE", "SVK", "BUL", "ROU", "ALB", "SRB", "SCG", "YUG",
                "IOP", "CRO", "SLO", "BIH", "MKD", "MNE", "KOS", "MGL"}


def rezim(noc, year):
    if noc in KOMUNIST_VZDY or (noc in VYCHODNI_BLOK and year <= 1988):
        return "komunisticky"
    if noc in POSTKOMUNIST and year >= 1992:
        return "postkomunisticky"
    return "ostatni"


def priprav(sezona, rok_od, rok_do, varianta, results=None):
    """Stejné jako priprav() v hypoteza_A_zimni.ipynb, jen zdroj medailí a sportovců závisí na variantě."""
    g = hry(sezona)
    if results is None:
        results = results_vrchol if varianta == "vrchol" else results_all
    res_s = results[results.edition.isin(g.edition)]
    # účast a velikost výpravy: země musí mít v analyzovaných sportech aspoň jednoho sportovce
    participation = res_s.groupby(["edition", "noc"]).athlete_id.nunique().rename("sportovci").reset_index()
    if varianta == "puvodni":
        medals = tally[tally.edition.isin(g.edition)].groupby(["edition", "noc"]).total.sum().reset_index()
    else:
        medals = starty(results, g).groupby(["edition", "noc"]).medaile.sum().rename("total").reset_index()
    df = participation.merge(medals, on=["edition", "noc"], how="left").fillna({"total": 0})
    df = df.merge(g, on="edition").sort_values(["noc", "year"]).reset_index(drop=True)
    per_games = df.groupby("year").agg(medaile_celkem=("total", "sum"), sportovci_celkem=("sportovci", "sum"))
    df = df.merge(per_games, on="year")
    df["podil_medaili"] = df.total / df.medaile_celkem * 100
    df["podil_vypravy"] = df.sportovci / df.sportovci_celkem * 100

    prev_share = df[["noc", "year", "podil_medaili"]].copy()
    rus_od = 1996 if sezona == "Summer" else 1994
    succ = {"EUN": (1992, ["URS"]), "RUS": (rus_od, ["EUN"]), "GER": (1992, ["FRG", "GDR"])}
    extra = []
    for new, (first_year, olds) in succ.items():
        for old in olds:
            last = prev_share[(prev_share.noc == old) & (prev_share.year < first_year)].sort_values("year").tail(1)
            extra.append(last.assign(noc=new))
    prev_all = pd.concat([prev_share] + extra).groupby(["noc", "year"], as_index=False).podil_medaili.sum()
    prev_all = prev_all.rename(columns={"year": "lag_rok", "podil_medaili": "lag_podil"})[["noc", "lag_rok", "lag_podil"]]
    df = pd.merge_asof(df.assign(_y=df.year - 1).sort_values("_y"), prev_all.sort_values("lag_rok"),
                       left_on="_y", right_on="lag_rok", by="noc", direction="backward").drop(columns="_y")
    df["lag_podil"] = df.lag_podil.fillna(0)
    df = df.sort_values(["noc", "year"]).reset_index(drop=True)

    gs = g.sort_values("year").reset_index(drop=True)
    next_host = dict(zip(gs.year, gs.host_noc.shift(-1)))
    host_alias = {"FRG": {"FRG", "GER"}, "URS": {"URS"}}
    df["poradatel"] = [int(n in host_alias.get(h, {h})) for n, h in zip(df.noc, df.host_noc)]
    df["poradatel_pristi"] = [int(n == next_host.get(y)) for n, y in zip(df.noc, df.year)]
    df["rezim"] = [rezim(n, y) for n, y in zip(df.noc, df.year)]

    df["kod"] = [None if n in BEZ_DAT else NOC2ISO.get(n, n) for n in df.noc]
    df = df.merge(eko.rename(columns={"countrycode": "kod", "pop": "populace"})[["kod", "year", "podil_hdp", "podil_pop"]],
                  on=["kod", "year"], how="left")
    df["hdp_obyv_rel"] = df.podil_hdp / df.podil_pop
    df["zeme"] = df.noc.map(name)

    m = df[df.year.between(rok_od, rok_do) & df.podil_hdp.notna() & df.podil_pop.notna()].copy()
    m["log_pop"] = np.log(m.podil_pop)
    m["log_hdp_obyv"] = np.log(m.hdp_obyv_rel)
    m["log_vyprava"] = np.log(m.podil_vypravy)
    m["log_lag"] = np.log(m.lag_podil + 0.01)
    m["lag_nula"] = (m.lag_podil == 0).astype(int)
    m["log_celkem"] = np.log(m.medaile_celkem)
    m["rezim"] = pd.Categorical(m.rezim, categories=["ostatni", "komunisticky", "postkomunisticky"])

    # záběr (disciplíny) pro kontrolu 11e
    st_ = starty(results, g)
    zaber = st_.groupby(["year", "noc"]).agg(discipliny=("result_id", "nunique")).reset_index()
    zaber["podil_disc"] = zaber.discipliny / zaber.groupby("year").discipliny.transform("sum") * 100
    m = m.merge(zaber, on=["noc", "year"], how="left")
    m["log_disc"] = np.log(m.podil_disc)
    return df, m


FORMULAS = {
    "M1": "total ~ log_pop + log_hdp_obyv + poradatel + poradatel_pristi + C(rezim)",
    "M2": "total ~ log_pop + log_hdp_obyv + log_vyprava + poradatel + poradatel_pristi + C(rezim)",
    "M3": "total ~ log_pop + log_hdp_obyv + log_vyprava + log_lag + lag_nula + poradatel + poradatel_pristi + C(rezim)",
    "M2 disc": "total ~ log_pop + log_hdp_obyv + log_disc + poradatel + poradatel_pristi + C(rezim)",
}
VARS = ["log_pop", "log_hdp_obyv", "poradatel", "poradatel_pristi", "C(rezim)[T.komunisticky]", "C(rezim)[T.postkomunisticky]"]


def fit(formula, data):
    return smf.glm(formula, data=data, family=sm.families.Poisson(), offset=data.log_celkem).fit(
        cov_type="cluster", cov_kwds={"groups": pd.factorize(data.noc)[0]})


def fmt(f, v, exp=True):
    if v not in f.params:
        return ""
    b, (lo, hi), p = f.params[v], f.conf_int().loc[v], f.pvalues[v]
    hvezda = "***" if p < .001 else "**" if p < .01 else "*" if p < .05 else "." if p < .1 else ""
    if not exp:
        return f"{b:.3f}{hvezda}"
    return f"{np.exp(b):.2f} [{np.exp(lo):.2f}–{np.exp(hi):.2f}]{hvezda}"


def analyza_A(sezona, rok_od, rok_do, test_od):
    print("\n" + "=" * 100)
    print(f"HYPOTÉZA A, {'LETNÍ' if sezona == 'Summer' else 'ZIMNÍ'} HRY {rok_od}–{rok_do}")
    print("=" * 100)
    out = {}
    for var in ["puvodni", "vse_vys", "vrchol"]:
        df, m = priprav(sezona, rok_od, rok_do, var)
        fits = {k: fit(f, m) for k, f in FORMULAS.items()}
        f_rez = fit("total ~ log_pop + log_hdp_obyv + poradatel + poradatel_pristi", m)
        m["pred_M1"] = f_rez.predict(m, offset=m.log_celkem)
        res = m.groupby("noc").agg(her=("year", "nunique"), skutecnost=("total", "sum"), ocekavani=("pred_M1", "sum"))
        res["pomer"] = res.skutecnost / res.ocekavani
        res["rozdil_na_hry"] = (res.skutecnost - res.ocekavani) / res.her
        res["zeme"] = res.index.map(name)
        grp = m.groupby(["year", "rezim"], observed=True)[["total", "pred_M1"]].sum()
        rez_cas = (grp.total / grp.pred_M1).unstack()
        train, test = m[m.year < test_od], m[m.year >= test_od]
        r2 = {k: r2_score(test.total, fit(FORMULAS[k], train).predict(test, offset=test.log_celkem)) for k in ["M1", "M3"]}
        r2["naivni"] = r2_score(test.total, test.lag_podil / 100 * test.medaile_celkem)
        h = m[m.poradatel == 1]
        v = df.sort_values(["noc", "year"]).copy()
        v["lag_v"] = v.groupby("noc").podil_vypravy.shift(1)
        vh = v[(v.poradatel == 1) & v.year.between(rok_od, rok_do)]
        out[var] = dict(m=m, fits=fits, res=res, rez_cas=rez_cas, r2=r2,
                        vyprava=(vh.podil_vypravy / vh.lag_v).median())
        print(f"\n[{var}] {len(m)} řádků, {m.noc.nunique()} zemí, {m.total.sum():.0f} medailí, "
              f"{(m.total == 0).mean() * 100:.0f} % řádků s nulou")

    print("\nKoeficienty jako násobky exp(b) [95% IS]  (*** p<0,001 ** p<0,01 * p<0,05 . p<0,1)")
    rows = []
    for model in ["M1", "M2", "M3", "M2 disc"]:
        for v in VARS:
            rows.append({"model": model, "promenna": v, **{var: fmt(out[var]["fits"][model], v) for var in out}})
    print(pd.DataFrame(rows).to_string(index=False))
    print("\nElasticity M1 (b): ", {var: (round(o["fits"]["M1"].params.log_pop, 3), round(o["fits"]["M1"].params.log_hdp_obyv, 3)) for var, o in out.items()})
    print("Zdvojnásobení populace / HDP na obyv. →",
          {var: (round(2 ** o["fits"]["M1"].params.log_pop, 2), round(2 ** o["fits"]["M1"].params.log_hdp_obyv, 2)) for var, o in out.items()})
    print("Pseudo-R²:", {var: {k: round(1 - f.deviance / f.null_deviance, 3) for k, f in o["fits"].items()} for var, o in out.items()})
    print(f"R² na testu (od {test_od}):", {var: {k: round(x, 3) for k, x in o["r2"].items()} for var, o in out.items()})
    print("Výprava pořadatele / minule (medián):", {var: round(o["vyprava"], 2) for var, o in out.items()})

    print("\nRezidua M1 bez režimu: poměr skutečnost / očekávání (země s ≥5 hrami a ≥5 očekávanými medailemi v původní variantě)")
    ok = out["puvodni"]["res"]
    ok = ok[(ok.her >= 5) & (ok.ocekavani >= 5)].index
    tab = pd.DataFrame({"zeme": ok.map(name)}, index=ok)
    for var in out:
        r = out[var]["res"].reindex(ok)
        tab[f"medaile {var}"] = r.skutecnost
        tab[f"pomer {var}"] = r.pomer
    for var in ["vse_vys", "vrchol"]:
        print(f"Spearman pořadí poměrů {var} vs. puvodni: {spearmanr(tab['pomer puvodni'], tab[f'pomer {var}'], nan_policy='omit').statistic:.3f}")
    tab = tab.sort_values("pomer puvodni", ascending=False)
    print("\nTop 15 nad očekáváním (puvodni):\n", tab.head(15).round(2).to_string())
    print("\nNejvíc pod očekáváním (puvodni, posledních 10):\n", tab.tail(10).round(2).to_string())
    vel = [c for c in ["USA", "URS", "CHN", "GBR", "GER", "FRG", "JPN", "IND", "BRA", "RUS", "NOR", "CAN", "AUT", "SUI"] if c in tab.index]
    print("\nVelké / klíčové země:\n", tab.loc[vel].round(2).to_string())
    print("\nTop 15 nad očekáváním ve variantě vrchol:\n", tab.sort_values("pomer vrchol", ascending=False).head(15).round(2).to_string())
    print("\nNadvýkonnost podle režimu v čase:")
    print(pd.concat({var: o["rez_cas"] for var, o in out.items()}, axis=1).round(2).to_string())
    return out



# ============================================================================
# HYPOTÉZA B
# ============================================================================
rng = np.random.default_rng(42)
K = ["k-2", "k-1", "k0", "k+1", "k+2"]
KLAB = ["t−2", "t−1", "t", "t+1", "t+2"]
SLOZKY = ["podil", "sire", "hloubka", "uspesnost"]


def k_matice(pozice, n, roky, hostitele):
    X = np.zeros((n, len(K)))
    for noc, rok in hostitele:
        i = roky.index(rok)
        for j in range(len(K)):
            radek = pozice.get((noc, roky[i + j - 2])) if 0 <= i + j - 2 < len(roky) else None
            if radek is not None:
                X[radek, j] += 1
    return X


def pozice_radku(p):
    return {(n, y): i for i, (n, y) in enumerate(zip(p.noc, p.year))}


def panel(st, rok_od, hostitele):
    p = st[st.year >= rok_od].groupby(["year", "noc"]).agg(
        D=("result_id", "nunique"), S=("mozne", "sum"), M=("medaile", "sum")).reset_index()
    p["podil_D"] = p.D / p.groupby("year").D.transform("sum")
    roky = sorted(p.year.unique())
    p = p.reset_index(drop=True)
    p[K] = k_matice(pozice_radku(p), len(p), roky, hostitele).astype(int)
    p = p[p.groupby("noc").M.transform("sum") > 0].reset_index(drop=True)
    return p, roky


def ppml_fe(y, Xk, ci, ti, iters=1000, tol=1e-10):
    y, Xk = np.asarray(y, float), np.asarray(Xk, float)
    nc, nt = ci.max() + 1, ti.max() + 1
    b, g = np.zeros(Xk.shape[1]), np.zeros(nt)
    for _ in range(iters):
        xb = Xk @ b
        a = np.log(np.bincount(ci, y, nc) / np.bincount(ci, np.exp(xb + g[ti]), nc))
        g = np.log(np.bincount(ti, y, nt) / np.bincount(ti, np.exp(xb + a[ci]), nt))
        mu = np.exp(xb + a[ci] + g[ti])
        step = np.linalg.solve((Xk * mu[:, None]).T @ Xk, Xk.T @ (y - mu))
        b = b + step
        if np.abs(step).max() < tol:
            break
    return b


def glm_fe(p, cols):
    fe = pd.get_dummies(p[["noc", "year"]].astype(str), drop_first=True, dtype=float)
    X = pd.concat([p[cols].astype(float), fe], axis=1)
    X.insert(0, "const", 1.0)
    return sm.GLM(p.M, X, family=sm.families.Poisson()).fit(cov_type="cluster", cov_kwds={"groups": pd.factorize(p.noc)[0]})


def tabulka(f, cols):
    ci = np.exp(f.conf_int().loc[cols])
    return pd.DataFrame({"nasobek": np.exp(f.params[cols]), "ci_dolni": ci[0], "ci_horni": ci[1], "p": f.pvalues[cols]})


def pool_silnych(p, roky, rok, vyloucit, n=30):
    i = roky.index(rok)
    pred = p[p.year == roky[i - 1]].nlargest(n, "M").noc if i > 0 else p[p.year == rok].noc
    ucast = set(p[p.year == rok].noc)
    return [c for c in pred if c in ucast and c != vyloucit]


def permutace(p, roky, hostitele, n_pool=30, n_perm=N_PERM):
    ci, ti = pd.factorize(p.noc)[0], pd.factorize(p.year)[0]
    pozice = pozice_radku(p)
    pooly = {rok: pool_silnych(p, roky, rok, noc, n_pool) for noc, rok in hostitele}
    out = []
    for _ in range(n_perm):
        fake = [(rng.choice(pooly[rok]), rok) for _, rok in hostitele]
        out.append(ppml_fe(p.M, k_matice(pozice, len(p), roky, fake), ci, ti))
    return pd.DataFrame(out, columns=K)


def slozky(st):
    z = st.groupby(["year", "noc"]).agg(D=("result_id", "nunique"), S=("mozne", "sum"), M=("medaile", "sum")).reset_index()
    z = z.join(z.groupby("year")[["D", "S", "M"]].sum().add_prefix("sum_"), on="year")
    z["podil"] = z.M / z.sum_M
    z["sire"] = z.D / z.sum_D
    z["hloubka"] = (z.S / z.D) / (z.sum_S / z.sum_D)
    z["uspesnost"] = (z.M / z.S) / (z.sum_M / z.sum_S)
    return z


summer, winter = hry("Summer"), hry("Winter")
host_years = summer.groupby("host_noc").year.apply(set).to_dict()
hosts_L = summer[summer.year.between(1960, 2020)]
hostitele_L = [(h.host_noc, h.year) for h in hosts_L.itertuples()]


def kolem_poradani(z, roky):
    log_z = z[z.M > 0].set_index(["noc", "year"])[SLOZKY].apply(np.log)
    rows = []
    for h in hosts_L.itertuples():
        i = roky.index(h.year)
        for k in range(-5, 3):
            if 0 <= i + k < len(roky) and (h.host_noc, roky[i + k]) in log_z.index:
                rows.append({"host": f"{h.host_noc} {h.year}", "noc": h.host_noc, "k": k, "year": roky[i + k],
                             **log_z.loc[(h.host_noc, roky[i + k])].to_dict()})
    es = pd.DataFrame(rows)
    zakl_mask = es.k.between(-5, -3) & ~es.year.isin({1980, 1984}) & ~es.apply(
        lambda x: x.year in host_years.get(x.noc, set()), axis=1)
    zakl = es[zakl_mask].groupby("host")[SLOZKY].mean()
    es = es.merge(zakl, left_on="host", right_index=True, suffixes=("", "_zakl"))
    for c in SLOZKY:
        es["d_" + c] = es[c] - es[c + "_zakl"]
    return es[es.k >= -2]


def bootstrap_k0(es, n=5000):
    v = es[es.k == 0][["d_" + c for c in SLOZKY]].dropna().values
    bs = np.array([v[rng.integers(0, len(v), len(v))].mean(0) for _ in range(n)])
    lo, hi = np.percentile(bs, [2.5, 97.5], axis=0)
    return pd.DataFrame({"n": len(v), "prumer_log": v.mean(0), "nasobek": np.exp(v.mean(0)),
                         "ci_dolni": np.exp(lo), "ci_horni": np.exp(hi)}, index=SLOZKY)


SKUPINY = {
    "hodnocené": ["Artistic Gymnastics", "Rhythmic Gymnastics", "Trampolining", "Diving", "Artistic Swimming",
                  "Equestrian Dressage", "Boxing", "Skateboarding", "Surfing", "Cycling BMX Freestyle"],
    "měřitelné": ["Athletics", "Swimming", "Marathon Swimming", "Weightlifting", "Rowing", "Canoe Sprint", "Canoe Slalom",
                  "Shooting", "Archery", "Cycling Track", "Cycling Road", "Cycling Mountain Bike", "Cycling BMX Racing",
                  "Triathlon", "Modern Pentathlon", "Sailing", "Sport Climbing", "Equestrian Jumping"],
}
sport2sk = {s: k for k, v in SKUPINY.items() for s in v}


def analyza_B(varianta):
    print("\n" + "=" * 100)
    print(f"HYPOTÉZA B, varianta: {varianta}")
    print("=" * 100)
    results = results_vrchol if varianta == "vrchol" else results_all
    st = starty(results, summer)
    print("Medaile 1960–2020:", int(st[st.year.between(1960, 2020)].medaile.sum()))

    p, roky = panel(st, 1952, hostitele_L)
    f_es = glm_fe(p, K)
    es_tab = tabulka(f_es, K)
    perm = permutace(p, roky, hostitele_L)
    es_tab["p_perm"] = (perm >= f_es.params[K]).mean().values
    es_tab.index = KLAB
    print(f"\n2.1–2.2 Event study ({len(p)} řádků, {p.noc.nunique()} zemí):\n", es_tab.round(3).to_string())

    p["log_podil_D"] = np.log(p.podil_D)
    kontroly = {"bez 1980/84": tabulka(glm_fe(p[~p.year.isin([1980, 1984])], K), K),
                "stejný záběr": tabulka(glm_fe(p, K + ["log_podil_D"]), K)}
    print("\n2.3 Kontroly (rok t):")
    for k, t in kontroly.items():
        r = t.loc["k0"]
        print(f"  {k:14s} ×{r.nasobek:.2f} [{r.ci_dolni:.2f}–{r.ci_horni:.2f}] p = {r.p:.3f}")

    z = slozky(st)
    es = kolem_poradani(z, sorted(z.year.unique()))
    b0 = bootstrap_k0(es)
    b0["podil_na_vyhode_%"] = b0.prumer_log / b0.prumer_log["podil"] * 100
    print(f"\n3. Rozklad v roce t ({es.host.nunique()} pořadatelů se základnou):\n", b0.round(3).to_string())

    st["skupina"] = st.sport.map(sport2sk).fillna("ostatní")
    print("\n4. Skupiny (1960–2020):\n", st[st.year.between(1960, 2020)].groupby("skupina").agg(
        sporty=("sport", "nunique"), discipliny=("result_id", "nunique"), medaile=("medaile", "sum")).to_string())
    panely = {}
    for sk in ["hodnocené", "měřitelné", "ostatní"]:
        q, _ = panel(st[st.skupina == sk], 1952, hostitele_L)
        panely[sk] = q
    sk_tab = pd.concat({sk: tabulka(glm_fe(q, K), K) for sk, q in panely.items()})
    sk_tab = sk_tab.rename(index=dict(zip(K, KLAB)), level=1)
    print("\n4.1 Event study podle skupin:\n", sk_tab.round(3).to_string())

    pooly = {rok: pool_silnych(p, roky, rok, noc) for noc, rok in hostitele_L}
    pripr = [(q.M.values, pozice_radku(q), len(q), pd.factorize(q.noc)[0], pd.factorize(q.year)[0])
             for q in (panely["hodnocené"], panely["měřitelné"])]
    perm_hm = []
    for _ in range(N_PERM):
        fake = [(rng.choice(pooly[rok]), rok) for _, rok in hostitele_L]
        perm_hm.append([ppml_fe(y, k_matice(poz, n, roky, fake), ci, ti)[2] for y, poz, n, ci, ti in pripr])
    perm_hm = np.array(perm_hm)
    b_h, b_m = sk_tab.loc[("hodnocené", "t"), "nasobek"], sk_tab.loc[("měřitelné", "t"), "nasobek"]
    rozdil = np.log(b_h) - np.log(b_m)
    print(f"Rok t: hodnocené ×{b_h:.2f}, měřitelné ×{b_m:.2f}, poměr ×{np.exp(rozdil):.2f}, "
          f"permutační p (hodnocené > měřitelné) = {((perm_hm[:, 0] - perm_hm[:, 1]) >= rozdil).mean():.3f}")

    rozklad_sk = {}
    for sk in ["hodnocené", "měřitelné"]:
        zs = slozky(st[st.skupina == sk])
        rozklad_sk[sk] = bootstrap_k0(kolem_poradani(zs, sorted(zs.year.unique())), n=3000)
    print("\n4.2 Rozklad podle skupin, rok t:\n", pd.concat(rozklad_sk).round(3).to_string())

    st_W = starty(results, winter)
    hostitele_W = [(h.host_noc, h.year) for h in winter[winter.year.between(1960, 2022)].itertuples() if h.year in set(st_W.year)]
    pW, roky_W = panel(st_W, 1952, hostitele_W)
    f_W = glm_fe(pW, K)
    es_W = tabulka(f_W, K)
    perm_W = permutace(pW, roky_W, hostitele_W, n_pool=15)
    es_W["p_perm"] = (perm_W >= f_W.params[K]).mean().values
    es_W.index = KLAB
    print(f"\n5. Zimní hry ({len(pW)} řádků, {pW.noc.nunique()} zemí):\n", es_W.round(3).to_string())


if __name__ == "__main__":
    prehled()
    analyza_A("Summer", 1960, 2020, 2012)
    analyza_A("Winter", 1960, 2022, 2014)
    analyza_B("puvodni")
    analyza_B("vrchol")
