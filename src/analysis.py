"""EN: Unit root tests, ARIMA order selection and residual checks (January 1995 to July 2024).
PT: Testes de raiz unitária, escolha da ordem do ARIMA e análise dos resíduos (janeiro de 1995 a julho de 2024).
"""
from __future__ import annotations

import itertools
import warnings

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.diagnostic import acorr_ljungbox, het_arch
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller, kpss

from common import LANGS, SAMPLE_END, load_series, number, p_value, save_table

warnings.filterwarnings("ignore")
ORDER = (1, 1, 1)
SEASONAL = (0, 1, 1, 12)


def unit_roots(y: pd.Series) -> list[dict]:
    """EN: ADF (H0: unit root) and KPSS (H0: stationary) with a constant and with a constant and trend.
    PT: ADF (H0: raiz unitária) e KPSS (H0: estacionária), com constante e com constante e tendência.
    """
    out = []
    for name, x in {"level": y, "log": np.log(y), "diff": y.diff().dropna()}.items():
        for reg in ("c", "ct"):
            a, k = adfuller(x, regression=reg, autolag="AIC"), kpss(x, regression=reg, nlags="auto")
            out.append({"series": name, "terms": reg, "adf": float(a[0]), "adf_p": float(a[1]), "kpss": float(k[0]), "kpss_p": float(k[1])})
    return out


def order_grid(y: pd.Series, top: int = 3) -> list[dict]:
    """EN: AIC and BIC for every ARIMA(p,1,q) with p, q from 0 to ``top``, without drift.
    PT: AIC e BIC de cada ARIMA(p,1,q), com p e q de 0 a ``top``, sem termo de deriva.
    """
    out = []
    for p, q in itertools.product(range(top + 1), repeat=2):
        m = ARIMA(y, order=(p, 1, q)).fit()
        out.append({"order": f"({p},1,{q})", "aic": float(m.aic), "bic": float(m.bic)})
    return out


def estimates(y: pd.Series) -> dict:
    m = ARIMA(y, order=ORDER).fit()
    # EN: the first residual only reflects the start of the filter
    # PT: o primeiro resíduo reflete apenas o início do filtro
    e = m.resid.iloc[1:]
    lb = acorr_ljungbox(e, lags=[12, 24], model_df=2)["lb_pvalue"]
    return {"coef": {k: float(v) for k, v in m.params.items()}, "se": {k: float(v) for k, v in m.bse.items()},
            "p": {k: float(v) for k, v in m.pvalues.items()}, "n": int(m.nobs), "aic": float(m.aic), "bic": float(m.bic),
            "ljung_box_12": float(lb.iloc[0]), "ljung_box_24": float(lb.iloc[1]), "arch_12": float(het_arch(e, nlags=12)[1]),
            "jarque_bera": float(stats.jarque_bera(e).pvalue)}


def run() -> dict:
    y = load_series()["cost_real"].loc[:SAMPLE_END]
    return {"unit_roots": unit_roots(y), "grid": order_grid(y), "arima": estimates(y)}


TEXT = {
    "pt": {
        "t1": "Tabela 1 – Testes de raiz unitária", "c1": ["Série", "Termos", "ADF", "p-valor ADF", "KPSS", "p-valor KPSS"],
        "s": {"level": "Nível", "log": "Logaritmo", "diff": "Primeira diferença"}, "r": {"c": "constante", "ct": "constante e tendência"},
        "n1": "ADF: H0 = raiz unitária. KPSS: H0 = estacionária; o p-valor só é tabelado entre 0,01 e 0,10. Defasagens do ADF escolhidas pelo AIC.",
        "t2": "Tabela 2 – Critérios de informação para ARIMA(p,1,q)", "c2": ["Ordem", "AIC", "BIC", "Posição no AIC", "Posição no BIC"],
        "n2": "Sem termo de deriva, com p e q de 0 a 3. O AIC escolhe o ARIMA(1,1,1); o BIC, que pune mais os parâmetros, escolhe o passeio aleatório (0,1,0).",
        "t3": "Tabela 3 – ARIMA(1,1,1) e testes dos resíduos", "c3": ["Item", "Valor", "Erro-padrão", "p-valor"],
        "i3": ["AR(1)", "MA(1)", "Variância", "Ljung-Box, 12 defasagens", "Ljung-Box, 24 defasagens", "ARCH, 12 defasagens", "Jarque-Bera"],
        "n3": "355 meses, de jan/1995 a jul/2024. Nos testes, a hipótese nula é ausência de autocorrelação (Ljung-Box), variância constante (ARCH) e normalidade (Jarque-Bera)."},
    "en": {
        "t1": "Table 1 – Unit root tests", "c1": ["Series", "Terms", "ADF", "ADF p-value", "KPSS", "KPSS p-value"],
        "s": {"level": "Level", "log": "Log", "diff": "First difference"}, "r": {"c": "constant", "ct": "constant and trend"},
        "n1": "ADF: H0 = unit root. KPSS: H0 = stationary; its p-value is only tabulated between 0.01 and 0.10. ADF lags chosen by AIC.",
        "t2": "Table 2 – Information criteria for ARIMA(p,1,q)", "c2": ["Order", "AIC", "BIC", "AIC rank", "BIC rank"],
        "n2": "No drift term, p and q from 0 to 3. AIC picks ARIMA(1,1,1); BIC, which penalises parameters more, picks the random walk (0,1,0).",
        "t3": "Table 3 – ARIMA(1,1,1) and residual tests", "c3": ["Item", "Value", "Standard error", "p-value"],
        "i3": ["AR(1)", "MA(1)", "Variance", "Ljung-Box, 12 lags", "Ljung-Box, 24 lags", "ARCH, 12 lags", "Jarque-Bera"],
        "n3": "355 months, Jan 1995 to Jul 2024. In the tests the null hypothesis is no autocorrelation (Ljung-Box), constant variance (ARCH) and normality (Jarque-Bera)."},
}


def write_tables(r: dict) -> None:
    for lang in LANGS:
        x = TEXT[lang]
        rows = [[x["s"][u["series"]], x["r"][u["terms"]], number(u["adf"], 2, lang), p_value(u["adf_p"], lang), number(u["kpss"], 2, lang),
                 ("≤ " if u["kpss_p"] <= 0.01 else "≥ " if u["kpss_p"] >= 0.1 else "") + number(u["kpss_p"], 2, lang)] for u in r["unit_roots"]]
        save_table(pd.DataFrame(rows, columns=x["c1"]), "table1_unit_roots", lang, x["t1"], x["n1"])
        g = pd.DataFrame(r["grid"])
        g["ra"], g["rb"] = g["aic"].rank().astype(int), g["bic"].rank().astype(int)
        rows = [[o.order, number(o.aic, 2, lang).replace(".", "") if lang == "pt" else number(o.aic, 2, lang).replace(",", ""),
                 number(o.bic, 2, lang).replace(".", "") if lang == "pt" else number(o.bic, 2, lang).replace(",", ""), o.ra, o.rb]
                for o in g.sort_values("aic").itertuples()]
        save_table(pd.DataFrame(rows, columns=x["c2"]), "table2_information_criteria", lang, x["t2"], x["n2"])
        m = r["arima"]
        rows = [[label, number(m["coef"][k], 3, lang), number(m["se"][k], 3, lang), p_value(m["p"][k], lang)]
                for label, k in zip(x["i3"], ["ar.L1", "ma.L1", "sigma2"])]
        rows += [[label, "", "", p_value(m[k], lang)] for label, k in zip(x["i3"][3:], ["ljung_box_12", "ljung_box_24", "arch_12", "jarque_bera"])]
        save_table(pd.DataFrame(rows, columns=x["c3"]), "table3_arima_estimates", lang, x["t3"], x["n3"])
