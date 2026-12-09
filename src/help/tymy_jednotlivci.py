"""Hypotézy A a B zvlášť pro týmové a individuální disciplíny.

Týmová disciplína = soutěžní jednotku tvoří aspoň 2 sportovci (štafety, debly, dvojice,
posádky, kolektivní sporty). Bere se příznak isTeamSport z Olympedie. Ověřeno, že v takové
disciplíně má medailová jednotka (země × medaile) aspoň 2 sportovce. Výjimka je monobob:
má příznak, ale jezdí ho jeden člověk, takže je individuální. Disciplíny bez příznaku,
kde mají 2 sportovci jedné země stejnou medaili, jsou dělená místa (dva bronzy v judu,
shodný čas), takže zůstávají individuální.

Každá analýza se počítá ve dvou variantách:
    vse     všechny sporty (jako notebooky)
    vrchol  jen sporty, kde je olympiáda vrchol (sport_groups.py), viz kontrola_vrchol.py

Spuštění ze složky src:  python tymy_jednotlivci.py > ../docs/tymy_jednotlivci_vystup.txt
"""
from help.kontrola_vrchol import *  # noqa: F401,F403  (data, priprav, fit, panel, permutace, ...)
from help.kontrola_vrchol import (FORMULAS, K, KLAB, N_PERM, bootstrap_k0, fit, fmt, glm_fe, hostitele_L, hry,
                             kolem_poradani, k_matice, name, panel, permutace, pool_silnych, pozice_radku,
                             ppml_fe, priprav, results_all, results_vrchol, rng, slozky, starty, summer,
                             tabulka, winter)

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

# ----------------------------------------------------------------------------
# Označení týmových disciplín
# ----------------------------------------------------------------------------
_flag = results_all.isTeamSport.astype(str).str.lower().eq("true")
_vel = (results_all[results_all.medal.notna()].groupby(["result_id", "noc", "medal"]).athlete_id.nunique()
        .groupby("result_id").max())
TYM = set(results_all.loc[_flag, "result_id"]) - set(_vel[_vel == 1].index)   # bez monobobu apod.
for r in (results_all, results_vrchol):
    r["tym"] = r.result_id.isin(TYM)

SKUPINY = {"jednotlivci": False, "tymy": True}
VARIANTY = {"vse": results_all, "vrchol": results_vrchol}


def podmnozina(results, skupina):
    return results[results.tym == SKUPINY[skupina]]


# ----------------------------------------------------------------------------
# Přehled
# ----------------------------------------------------------------------------
def prehled():
    print("=" * 100)
    print("PŘEHLED: TÝMOVÉ vs. INDIVIDUÁLNÍ DISCIPLÍNY (týmová medaile = 1)")
    print("=" * 100)
    for typ, od, do in [("Summer", 1960, 2020), ("Winter", 1960, 2022)]:
        for var, res in VARIANTY.items():
            st = starty(res, hry(typ))
            st = st[st.year.between(od, do)]
            st["tym"] = st.result_id.isin(TYM)
            t = st.groupby("tym").agg(discipliny=("result_id", "nunique"), medaile=("medaile", "sum"))
            t.index = ["jednotlivci", "týmy"]
            t["podil_medaili_%"] = t.medaile / t.medaile.sum() * 100
            print(f"\n{typ} {od}–{do}, {var}:\n{t.round(1).to_string()}")
        if typ == "Summer":
            st = starty(results_all, hry(typ))
            st["tym"] = st.result_id.isin(TYM)
            st = st[st.year.between(od, do)]
            print("\nPodíl týmových medailí v čase (vse, %):",
                  (st.groupby("year").apply(lambda g: g.loc[g.tym, "medaile"].sum() / g.medaile.sum() * 100)).round(1).to_dict())
            print("\nTýmové medaile podle sportu (letní, vse):\n",
                  st[st.tym].groupby("sport").medaile.sum().sort_values(ascending=False).to_string())


# ----------------------------------------------------------------------------
# Hypotéza A
# ----------------------------------------------------------------------------
VARS = ["log_pop", "log_hdp_obyv", "poradatel", "poradatel_pristi",
        "C(rezim)[T.komunisticky]", "C(rezim)[T.postkomunisticky]"]
F_STACK = {
    "M1": "total ~ (log_pop + log_hdp_obyv + poradatel + poradatel_pristi + C(rezim)) * tym",
    "M2 disc": "total ~ (log_pop + log_hdp_obyv + log_disc + poradatel + poradatel_pristi + C(rezim)) * tym",
}


def rezidua(m):
    f = fit("total ~ log_pop + log_hdp_obyv + poradatel + poradatel_pristi", m)
    m = m.assign(pred=np.asarray(f.predict(m, offset=m.log_celkem)))
    res = m.groupby("noc").agg(her=("year", "nunique"), skutecnost=("total", "sum"), ocekavani=("pred", "sum"))
    res["pomer"] = res.skutecnost / res.ocekavani
    grp = m.groupby(["year", "rezim"], observed=True)[["total", "pred"]].sum()
    return res, (grp.total / grp.pred).unstack()


def analyza_A(sezona, rok_od, rok_do):
    print("\n" + "=" * 100)
    print(f"HYPOTÉZA A, {'LETNÍ' if sezona == 'Summer' else 'ZIMNÍ'} HRY {rok_od}–{rok_do}: TÝMY vs. JEDNOTLIVCI")
    print("=" * 100)
    for var, res_v in VARIANTY.items():
        print(f"\n######## varianta {var} ########")
        data, fits, rez, rez_cas = {}, {}, {}, {}
        for sk in SKUPINY:
            _, m = priprav(sezona, rok_od, rok_do, "vys", results=podmnozina(res_v, sk))
            data[sk] = m
            fits[sk] = {k: fit(FORMULAS[k], m) for k in ["M1", "M2", "M2 disc", "M3"]}
            rez[sk], rez_cas[sk] = rezidua(m)
            print(f"[{sk}] {len(m)} řádků, {m.noc.nunique()} zemí, {m.total.sum():.0f} medailí, "
                  f"{(m.total == 0).mean() * 100:.0f} % řádků s nulou")

        rows = []
        for model in ["M1", "M2", "M2 disc", "M3"]:
            for v in VARS:
                rows.append({"model": model, "promenna": v, **{sk: fmt(fits[sk][model], v) for sk in SKUPINY}})
        print("\nKoeficienty exp(b) [95% IS]  (*** p<0,001 ** p<0,01 * p<0,05 . p<0,1)")
        print(pd.DataFrame(rows).to_string(index=False))
        print("Zdvojnásobení populace / HDP na obyv. (M1) →",
              {sk: (round(2 ** f["M1"].params.log_pop, 2), round(2 ** f["M1"].params.log_hdp_obyv, 2)) for sk, f in fits.items()})
        print("Pseudo-R²:", {sk: {k: round(1 - x.deviance / x.null_deviance, 3) for k, x in f.items()} for sk, f in fits.items()})

        # test rozdílu: společný model s interakcí × tym (offset = log medailí ve skupině)
        st = pd.concat([data["jednotlivci"].assign(tym=0), data["tymy"].assign(tym=1)], ignore_index=True)
        print("\nRozdíl týmy / jednotlivci (interakce × tym, exp(b) = kolikrát je efekt v týmech větší):")
        for k, f_ in F_STACK.items():
            f = fit(f_, st)
            print(f"  {k:8s}", {v: fmt(f, f"{v}:tym") for v in VARS})

        # rezidua po zemích
        ok = rez["jednotlivci"].index.intersection(rez["tymy"].index)
        tab = pd.DataFrame({"zeme": ok.map(name)}, index=ok)
        for sk in SKUPINY:
            r = rez[sk].loc[ok]
            tab[f"her {sk}"] = r.her
            tab[f"medaile {sk}"] = r.skutecnost
            tab[f"ocek {sk}"] = r.ocekavani
            tab[f"pomer {sk}"] = r.pomer
        stab = tab[(tab["her jednotlivci"] >= 5) & (tab["ocek jednotlivci"] >= 5) & (tab["ocek tymy"] >= 3)]
        rho = spearmanr(stab["pomer jednotlivci"], stab["pomer tymy"])
        print(f"\nRezidua M1 bez režimu, {len(stab)} zemí (≥5 her, očekávání ≥5 indiv. a ≥3 týmových medailí)")
        print(f"Spearman poměrů jednotlivci vs. týmy: {rho.statistic:.2f} (p = {rho.pvalue:.3g})")
        cols = ["zeme", "medaile jednotlivci", "pomer jednotlivci", "medaile tymy", "pomer tymy"]
        print("\nTop 12 jednotlivci:\n", stab.sort_values("pomer jednotlivci", ascending=False)[cols].head(12).round(2).to_string())
        print("\nTop 12 týmy:\n", stab.sort_values("pomer tymy", ascending=False)[cols].head(12).round(2).to_string())
        stab = stab.assign(tymy_vs_indiv=stab["pomer tymy"] / stab["pomer jednotlivci"])
        print("\nNejvíc 'týmové' země (poměr týmy / poměr jednotlivci):\n",
              stab.sort_values("tymy_vs_indiv", ascending=False)[cols + ["tymy_vs_indiv"]].head(10).round(2).to_string())
        print("\nNejvíc 'individuální' země:\n",
              stab.sort_values("tymy_vs_indiv")[cols + ["tymy_vs_indiv"]].head(10).round(2).to_string())
        vel = [c for c in ["USA", "URS", "RUS", "CHN", "GBR", "GER", "JPN", "IND", "BRA", "CUB", "HUN", "AUS", "NOR", "CAN", "NED"] if c in stab.index]
        print("\nVybrané země:\n", stab.loc[vel, cols + ["tymy_vs_indiv"]].round(2).to_string())
        print("\nNadvýkonnost podle režimu v čase:\n", pd.concat(rez_cas, axis=1).round(2).to_string())


# ----------------------------------------------------------------------------
# Hypotéza B
# ----------------------------------------------------------------------------
def analyza_B():
    print("\n" + "=" * 100)
    print("HYPOTÉZA B: TÝMY vs. JEDNOTLIVCI")
    print("=" * 100)
    for var, res_v in VARIANTY.items():
        print(f"\n######## varianta {var} ########")
        st = starty(res_v, summer)
        st["tym"] = st.result_id.isin(TYM)
        p_all, roky = panel(st, 1952, hostitele_L)        # pool falešných pořadatelů jako v notebooku
        panely, es_tab = {}, {}
        for sk, tym in SKUPINY.items():
            q, _ = panel(st[st.tym == tym], 1952, hostitele_L)
            panely[sk] = q
            f = glm_fe(q, K)
            t = tabulka(f, K)
            perm = permutace(q, roky, hostitele_L)
            t["p_perm"] = (perm >= f.params[K]).mean().values
            t.index = KLAB
            es_tab[sk] = t
            q["log_podil_D"] = np.log(q.podil_D)
            z = tabulka(glm_fe(q, K + ["log_podil_D"]), K).loc["k0"]
            print(f"\n[{sk}] event study ({len(q)} řádků, {q.noc.nunique()} zemí, {q.M.sum():.0f} medailí od 1952):\n",
                  t.round(3).to_string())
            print(f"  při stejném záběru, rok t: ×{z.nasobek:.2f} [{z.ci_dolni:.2f}–{z.ci_horni:.2f}] p = {z.p:.3f}")

        # rozdíl v roce t: stejní falešní pořadatelé pro obě skupiny
        pooly = {rok: pool_silnych(p_all, roky, rok, noc) for noc, rok in hostitele_L}
        pripr = [(q.M.values, pozice_radku(q), len(q), pd.factorize(q.noc)[0], pd.factorize(q.year)[0])
                 for q in (panely["tymy"], panely["jednotlivci"])]
        perm = []
        for _ in range(N_PERM):
            fake = [(rng.choice(pooly[rok]), rok) for _, rok in hostitele_L]
            perm.append([ppml_fe(y, k_matice(poz, n, roky, fake), ci, ti)[2] for y, poz, n, ci, ti in pripr])
        perm = np.array(perm)
        b_t, b_j = es_tab["tymy"].loc["t", "nasobek"], es_tab["jednotlivci"].loc["t", "nasobek"]
        d = np.log(b_t) - np.log(b_j)
        print(f"\nRok t: týmy ×{b_t:.2f}, jednotlivci ×{b_j:.2f}, poměr ×{np.exp(d):.2f}, "
              f"permutační p oboustranně = {(np.abs(perm[:, 0] - perm[:, 1]) >= abs(d)).mean():.3f}")

        rozklad = {}
        for sk, tym in SKUPINY.items():
            zs = slozky(st[st.tym == tym])
            b = bootstrap_k0(kolem_poradani(zs, sorted(zs.year.unique())), n=3000)
            b["podil_na_vyhode_%"] = b.prumer_log / b.prumer_log["podil"] * 100
            rozklad[sk] = b
        print("\nRozklad v roce t (vůči t−5 … t−3):\n", pd.concat(rozklad).round(3).to_string())

        st_W = starty(res_v, winter)
        st_W["tym"] = st_W.result_id.isin(TYM)
        hostitele_W = [(h.host_noc, h.year) for h in winter[winter.year.between(1960, 2022)].itertuples()
                       if h.year in set(st_W.year)]
        for sk, tym in SKUPINY.items():
            pW, roky_W = panel(st_W[st_W.tym == tym], 1952, hostitele_W)
            f = glm_fe(pW, K)
            t = tabulka(f, K)
            t["p_perm"] = (permutace(pW, roky_W, hostitele_W, n_pool=15) >= f.params[K]).mean().values
            t.index = KLAB
            print(f"\nZimní hry, {sk} ({len(pW)} řádků, {pW.M.sum():.0f} medailí):\n", t.round(3).to_string())


if __name__ == "__main__":
    prehled()
    analyza_A("Summer", 1960, 2020)
    analyza_A("Winter", 1960, 2022)
    analyza_B()
