"""EN: Out-of-sample forecast evaluation with a rolling origin.

At each month of the test period every model is re-estimated with the data available
up to that month and forecasts the next 12 months. Forecasts are compared with what
happened in the SAME months, and with a naive forecast that repeats the last value.

PT: Avaliação das previsões fora da amostra, com origem móvel.

Em cada mês do período de teste, todos os modelos são reestimados com os dados disponíveis
até ali e preveem os 12 meses seguintes. As previsões são comparadas com o que ocorreu nos
MESMOS meses e com uma previsão ingênua, que repete o último valor.
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.tsa.arima.model import ARIMA

from analysis import ORDER, SEASONAL
from common import LANGS, SAMPLE_END, load_series, number, p_value, save_table

warnings.filterwarnings("ignore")
# EN: 80% of the 355 months, as in the original split
# PT: 80% dos 355 meses, como na divisão original
FIRST_ORIGIN = 284
STEPS = 12
HORIZONS = (1, 3, 6, 12)
MODELS = ("naive", "seasonal_naive", "arima", "sarima")


def forecast(y: pd.Series, model: str, steps: int = STEPS) -> np.ndarray:
    if model == "naive":
        return np.repeat(y.iloc[-1], steps)
    if model == "seasonal_naive":
        return np.resize(y.iloc[-12:].values, steps)
    fit = ARIMA(y, order=ORDER, seasonal_order=SEASONAL if model == "sarima" else (0, 0, 0, 0)).fit()
    return fit.forecast(steps).values


def rolling_origin(df: pd.DataFrame) -> pd.DataFrame:
    """EN: One row per origin, model and horizon. Interpolated months are never used as origin or target.
    PT: Uma linha por origem, modelo e horizonte. Meses interpolados nunca são origem nem alvo.
    """
    y, ok = df["cost_real"], df["interpolated"].eq(0).values
    rows = []
    for t in range(FIRST_ORIGIN, len(y)):
        if not ok[t - 1]:
            continue
        steps = min(STEPS, len(y) - t)
        for model in MODELS:
            f = forecast(y.iloc[:t], model, steps)
            rows += [(y.index[t - 1], y.index[t + h], h + 1, model, y.iloc[t + h], f[h]) for h in range(steps) if ok[t + h]]
    return pd.DataFrame(rows, columns=["origin", "target", "horizon", "model", "actual", "forecast"])


def diebold_mariano(e1: np.ndarray, e2: np.ndarray, h: int) -> float:
    """EN: Two-sided p-value for equal absolute loss, with the Harvey-Leybourne-Newbold correction.
    PT: P-valor bilateral para perda absoluta igual, com a correção de Harvey-Leybourne-Newbold.
    """
    d = np.abs(e1) - np.abs(e2)
    n, c = len(d), d - d.mean()
    # EN: Bartlett weights keep the variance positive | PT: os pesos de Bartlett mantêm a variância positiva
    var = (c @ c + 2 * sum((1 - k / h) * (c[k:] @ c[:-k]) for k in range(1, h))) / n
    stat = d.mean() / np.sqrt(var / n) * np.sqrt((n + 1 - 2 * h + h * (h - 1) / n) / n)
    return float(2 * stats.t.sf(abs(stat), n - 1))


def accuracy(fc: pd.DataFrame) -> list[dict]:
    fc = fc.assign(e=fc["actual"] - fc["forecast"])
    out = []
    for h in HORIZONS:
        g = {m: d.sort_values("origin") for m, d in fc[fc["horizon"] == h].groupby("model")}
        base = g["naive"]["e"].values
        for m in MODELS:
            e = g[m]["e"].values
            out.append({"horizon": h, "model": m, "n": len(e), "mape": float((np.abs(e) / g[m]["actual"]).mean() * 100),
                        "rmse": float(np.sqrt((e**2).mean())), "mae_ratio": float(np.abs(e).mean() / np.abs(base).mean()),
                        "dm_p": None if m == "naive" else diebold_mariano(e, base, h)})
    return out


def holdout(df: pd.DataFrame) -> dict:
    """EN: The four months released after the original study (August to November 2024).
    PT: Os quatro meses divulgados depois do estudo original (agosto a novembro de 2024).
    """
    y = df["cost_real"]
    train, test = y.loc[:SAMPLE_END], y.loc[SAMPLE_END:].iloc[1:]
    out = {"months": [d.strftime("%Y-%m") for d in test.index], "actual": test.round(2).tolist(), "forecast": {}, "mape": {}}
    for m in MODELS:
        f = forecast(train, m, len(test))
        out["forecast"][m] = np.round(f, 2).tolist()
        out["mape"][m] = float(np.mean(np.abs(test.values - f) / test.values) * 100)
    return out


def run() -> tuple[dict, pd.DataFrame]:
    df = load_series()
    fc = rolling_origin(df)
    return {"accuracy": accuracy(fc), "holdout": holdout(df)}, fc


TEXT = {
    "pt": {"m": {"naive": "Ingênuo (repete o último valor)", "seasonal_naive": "Ingênuo sazonal", "arima": "ARIMA(1,1,1)", "sarima": "SARIMA(1,1,1)(0,1,1)₁₂"},
           "t4": "Tabela 4 – Erro de previsão fora da amostra", "c4": ["Horizonte (meses)", "Modelo", "Previsões", "MAPE (%)", "RMSE", "Erro relativo ao ingênuo", "p-valor DM"],
           "n4": "Origem móvel, de ago/2018 a nov/2024, com reestimação a cada mês. RMSE em reais de jan/1995. Erro relativo abaixo de 1 indica erro absoluto médio menor que o do "
                 "modelo ingênuo. DM = teste de Diebold-Mariano, H0: mesma precisão que o ingênuo. Meses interpolados não entram na avaliação.",
           "t5": "Tabela 5 – Previsão para os quatro meses seguintes ao estudo", "c5": ["Mês", "Observado"], "l5": "MAPE (%)",
           "n5": "Modelos estimados até jul/2024. Valores em reais de jan/1995."},
    "en": {"m": {"naive": "Naive (repeats the last value)", "seasonal_naive": "Seasonal naive", "arima": "ARIMA(1,1,1)", "sarima": "SARIMA(1,1,1)(0,1,1)₁₂"},
           "t4": "Table 4 – Out-of-sample forecast error", "c4": ["Horizon (months)", "Model", "Forecasts", "MAPE (%)", "RMSE", "Error relative to naive", "DM p-value"],
           "n4": "Rolling origin, Aug 2018 to Nov 2024, re-estimated every month. RMSE in January 1995 reais. A relative error below 1 means a smaller mean absolute error than the "
                 "naive model. DM = Diebold-Mariano test, H0: same accuracy as naive. Interpolated months are left out of the evaluation.",
           "t5": "Table 5 – Forecasts for the four months after the study", "c5": ["Month", "Actual"], "l5": "MAPE (%)",
           "n5": "Models estimated up to Jul 2024. Values in January 1995 reais."},
}


def write_tables(r: dict) -> None:
    for lang in LANGS:
        x = TEXT[lang]
        rows = [[a["horizon"], x["m"][a["model"]], a["n"], number(a["mape"], 1, lang), number(a["rmse"], 2, lang), number(a["mae_ratio"], 2, lang),
                 "–" if a["dm_p"] is None else p_value(a["dm_p"], lang)] for a in r["accuracy"]]
        save_table(pd.DataFrame(rows, columns=x["c4"]), "table4_forecast_accuracy", lang, x["t4"], x["n4"])
        h = r["holdout"]
        rows = [[m, number(a, 2, lang)] + [number(h["forecast"][k][i], 2, lang) for k in MODELS] for i, (m, a) in enumerate(zip(h["months"], h["actual"]))]
        rows.append([x["l5"], ""] + [number(h["mape"][k], 1, lang) for k in MODELS])
        save_table(pd.DataFrame(rows, columns=x["c5"] + [x["m"][k] for k in MODELS]), "table5_holdout", lang, x["t5"], x["n5"])
