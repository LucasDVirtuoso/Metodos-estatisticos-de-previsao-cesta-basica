"""EN: Figures in Portuguese and English.
PT: Gráficos em português e inglês.
"""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.seasonal import seasonal_decompose

from analysis import ORDER, SEASONAL
from common import FIGURES, LANGS, PROCESSED, RESULTS, SAMPLE_END, load_series, number

BLUE, ORANGE = "#257de0", "#f47230"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED,
                     "ytick.color": MUTED, "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False, "axes.axisbelow": True, "xtick.major.size": 0, "ytick.major.size": 0})

T = {
    "pt": {
        "months": "jan fev mar abr mai jun jul ago set out nov dez".split(),
        "f1": "Descontada a inflação, a cesta básica subiu {x}% entre jan/1995 e jul/2024",
        "s1": "Custo mensal da cesta em São João del-Rei, em reais de jan/1995. Pontos: meses sem coleta, interpolados",
        "f2": "Considerar a sazonalidade reduz o erro de previsão em até {x}%",
        "s2": "Erro absoluto médio em relação a repetir o último valor (= 1), por horizonte. Teste de ago/2018 a nov/2024",
        "x2": "Meses à frente", "l2": ["ARIMA(1,1,1)", "SARIMA, com sazonalidade", "Repetir o último valor"],
        "f3": "Os quatro meses seguintes ficaram dentro da faixa prevista", "s3": "Previsão do SARIMA feita em jul/2024, com intervalo de 95%. Reais de jan/1995",
        "l3": ["Observado", "Previsto"],
        "f4": "A cesta costuma ficar mais cara no começo do ano e mais barata no segundo semestre", "s4": "Desvio sazonal médio em relação à tendência (%), 1995–2024",
        "f5": "Três itens somavam {x}% do custo da cesta em 2009", "s5": "Participação média de cada item no custo da cesta (%)",
        "items": {"beef": "Carne bovina", "bread": "Pão francês", "tomato": "Tomate", "banana": "Banana", "milk": "Leite", "beans": "Feijão", "potato": "Batata",
                  "coffee": "Café", "rice": "Arroz", "sugar": "Açúcar", "butter_margarine": "Margarina", "oil_lard": "Óleo de soja", "wheat_flour": "Farinha de trigo"}},
    "en": {
        "months": "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(),
        "f1": "After inflation, the food basket rose {x}% between Jan 1995 and Jul 2024",
        "s1": "Monthly basket cost in São João del-Rei, in January 1995 reais. Dots: months without collection, interpolated",
        "f2": "Modelling seasonality cuts the forecast error by up to {x}%",
        "s2": "Mean absolute error relative to repeating the last value (= 1), by horizon. Test period: Aug 2018 to Nov 2024",
        "x2": "Months ahead", "l2": ["ARIMA(1,1,1)", "SARIMA, with seasonality", "Repeat the last value"],
        "f3": "The next four months stayed inside the forecast range", "s3": "SARIMA forecast made in Jul 2024, with 95% interval. January 1995 reais",
        "l3": ["Actual", "Forecast"],
        "f4": "The basket tends to cost more early in the year and less in the second half", "s4": "Average seasonal deviation from trend (%), 1995–2024",
        "f5": "Three items made up {x}% of the basket cost in 2009", "s5": "Average share of each item in the basket cost (%)",
        "items": {"beef": "Beef", "bread": "Bread", "tomato": "Tomatoes", "banana": "Bananas", "milk": "Milk", "beans": "Beans", "potato": "Potatoes",
                  "coffee": "Coffee", "rice": "Rice", "sugar": "Sugar", "butter_margarine": "Margarine", "oil_lard": "Soybean oil", "wheat_flour": "Wheat flour"}},
}


def canvas(title: str, subtitle: str, size=(10, 5), **margins):
    fig, ax = plt.subplots(figsize=size)
    fig.subplots_adjust(**({"left": 0.07, "right": 0.96, "top": 0.82, "bottom": 0.10} | margins))
    fig.text(0.02, 0.975, title, fontsize=13, fontweight="bold", va="top")
    fig.text(0.02, 0.905, subtitle, fontsize=9.5, va="top", color=MUTED)
    return fig, ax


def save(fig, lang: str, name: str) -> None:
    (FIGURES / lang).mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / lang / f"{name}.png", dpi=180, facecolor="white")
    plt.close(fig)


def series(df: pd.DataFrame, lang: str) -> None:
    y, t = df["cost_real"].loc[:SAMPLE_END], T[lang]
    fig, ax = canvas(t["f1"].format(x=number(100 * (y.iloc[-1] / y.iloc[0] - 1), 0, lang)), t["s1"])
    ax.plot(y.index, y, color=BLUE, lw=1.8)
    gap = y[df["interpolated"].loc[:SAMPLE_END] == 1]
    ax.plot(gap.index, gap, "o", ms=4.5, color=ORANGE, mec="white", mew=0.6)
    for date, dy in ((y.idxmin(), -5), (y.idxmax(), 5), (y.index[0], 6), (y.index[-1], -13)):
        ax.annotate(f"{number(y[date], 1, lang)} ({t['months'][date.month - 1]}/{date.year})", (date, y[date]), xytext=(date, y[date] + dy),
                    ha="left" if date == y.index[0] else "right" if date == y.index[-1] else "center", va="center", fontsize=9)
    ax.set_ylim(20, 112)
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(fig, lang, "fig1_real_cost")


def relative_error(fc: pd.DataFrame, lang: str) -> None:
    t = T[lang]
    mae = fc.assign(e=(fc["actual"] - fc["forecast"]).abs()).groupby(["horizon", "model"])["e"].mean().unstack()
    r = mae.div(mae["naive"], axis=0)
    fig, ax = canvas(t["f2"].format(x=number(100 * (1 - r["sarima"].min()), 0, lang)), t["s2"], right=0.76, bottom=0.13)
    ax.axhline(1, color=MUTED, lw=1.4)
    for m, c, label in (("arima", ORANGE, t["l2"][0]), ("sarima", BLUE, t["l2"][1])):
        ax.plot(r.index, r[m], color=c, lw=2.2, marker="o", ms=7, mec="white", mew=1.2)
        ax.text(12.25, r[m].iloc[-1] + (0.012 if m == "arima" else 0), label, va="center", fontsize=9.5)
    ax.text(12.25, 0.988, t["l2"][2], va="center", fontsize=9.5, color=MUTED)
    ax.set_ylim(0.7, 1.08)
    ax.set_xticks(range(1, 13))
    ax.set_xlabel(t["x2"])
    ax.yaxis.set_major_formatter(lambda v, _: number(v, 2, lang))
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(fig, lang, "fig2_forecast_error")


def forecast_fan(df: pd.DataFrame, lang: str) -> None:
    t, y = T[lang], df["cost_real"]
    f = ARIMA(y.loc[:SAMPLE_END], order=ORDER, seasonal_order=SEASONAL).fit().get_forecast(12)
    ci = f.conf_int()
    fig, ax = canvas(t["f3"], t["s3"], right=0.95)
    ax.fill_between(ci.index, ci.iloc[:, 0], ci.iloc[:, 1], color=ORANGE, alpha=0.16, lw=0)
    ax.plot(f.predicted_mean.index, f.predicted_mean, color=ORANGE, lw=2.2, label=t["l3"][1])
    recent = y.loc["2022-01-01":]
    ax.plot(recent.index, recent, color=BLUE, lw=2.2, label=t["l3"][0])
    new = y.loc[SAMPLE_END:].iloc[1:]
    ax.plot(new.index, new, "o", ms=7, color=BLUE, mec="white", mew=1.2)
    ax.axvline(pd.Timestamp(SAMPLE_END), color=MUTED, lw=1, ls=":")
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles[::-1], labels[::-1], frameon=False, loc="upper left", ncol=2)
    ticks = pd.date_range("2022-01-01", "2025-07-01", freq="6MS")
    ax.set_xticks(ticks, [f"{t['months'][d.month - 1]}/{d.year}" for d in ticks])
    ax.grid(axis="y", color=GRID, lw=0.8)
    save(fig, lang, "fig3_forecast")


def seasonality(df: pd.DataFrame, lang: str) -> None:
    t = T[lang]
    s = seasonal_decompose(df["cost_real"].loc[:SAMPLE_END], model="multiplicative", period=12).seasonal.iloc[:12]
    v = 100 * (s.values - 1)
    fig, ax = canvas(t["f4"], t["s4"])
    ax.bar(range(12), v, width=0.62, color=[ORANGE if x > 0 else BLUE for x in v])
    for i, x in enumerate(v):
        ax.text(i, x + (0.18 if x > 0 else -0.18), ("+" if x > 0 else "") + number(x, 1, lang), ha="center", va="bottom" if x > 0 else "top", fontsize=9)
    ax.axhline(0, color=MUTED, lw=1)
    ax.set_xticks(range(12), t["months"])
    ax.set_yticks([])
    ax.set_ylim(v.min() - 1, v.max() + 1)
    ax.spines["bottom"].set_visible(False)
    save(fig, lang, "fig4_seasonality")


def composition(lang: str) -> None:
    t = T[lang]
    i = pd.read_csv(PROCESSED / "basket_items.csv", parse_dates=["date"])
    i = i[i["date"].dt.year == 2009]
    share = (100 * i["cost_brl"] / i.groupby("date")["cost_brl"].transform("sum")).groupby(i["item"]).mean().sort_values()
    fig, ax = canvas(t["f5"].format(x=number(share.iloc[-3:].sum(), 0, lang)), t["s5"], left=0.17, bottom=0.04)
    ax.barh([t["items"][k] for k in share.index], share, height=0.64, color=[GRID.replace("e6", "b8")] * 10 + [BLUE] * 3)
    for y, x in enumerate(share):
        ax.text(x + 0.3, y, number(x, 1, lang), va="center", fontsize=9)
    ax.tick_params(axis="y", labelcolor=INK)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    save(fig, lang, "fig5_composition")


def main() -> None:
    df, fc = load_series(), pd.read_csv(RESULTS / "backtest_forecasts.csv")
    for lang in LANGS:
        series(df, lang)
        relative_error(fc, lang)
        forecast_fan(df, lang)
        seasonality(df, lang)
        composition(lang)


if __name__ == "__main__":
    main()
