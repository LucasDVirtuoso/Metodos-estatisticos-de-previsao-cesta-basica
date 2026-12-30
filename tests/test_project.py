"""EN: Checks on the data, the models and the forecast evaluation.
PT: Conferências dos dados, dos modelos e da avaliação das previsões.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import analysis  # noqa: E402
import backtest  # noqa: E402
from build_data import build  # noqa: E402
from common import SAMPLE_END, load_series  # noqa: E402

df = load_series()
y = df["cost_real"].loc[:SAMPLE_END]


def test_series_shape_and_rebuild():
    """EN: The series has the expected size and can be rebuilt from the raw files.
    PT: A série tem o tamanho esperado e pode ser refeita a partir dos arquivos originais.
    """
    assert len(df) == 359 and len(y) == 355
    assert df["interpolated"].sum() == 32
    assert np.allclose(build()["cost_real"].values, df["cost_real"].values, atol=1e-5)


def test_bulletin_items_add_up_to_the_series():
    """EN: The 13 items in the original bulletins must sum to the basket cost (one known 6-cent gap).
    PT: Os 13 itens dos boletins originais devem somar o custo da cesta (uma diferença conhecida de 6 centavos).
    """
    items = pd.read_csv(ROOT / "data/processed/basket_items.csv")
    total = items.groupby("date")["cost_brl"].agg(["count", "sum"])
    cost = pd.read_csv(ROOT / "data/raw/basket_nominal.csv").set_index("date")["cost_brl"]
    gap = (total["sum"] - cost.reindex(total.index)).abs()
    assert (total["count"] == 13).all() and gap.notna().all()
    assert len(gap) == 147 and list(gap[gap > 0.015].index) == ["2007-10-01"]


def test_order_selection():
    """EN: AIC picks ARIMA(1,1,1) and BIC picks the random walk.
    PT: O AIC escolhe o ARIMA(1,1,1), e o BIC, o passeio aleatório.
    """
    g = pd.DataFrame(analysis.order_grid(y)).set_index("order")
    assert g["aic"].idxmin() == "(1,1,1)" and g["bic"].idxmin() == "(0,1,0)"
    assert g.loc["(1,1,1)", "aic"] == pytest.approx(1772.583, abs=0.01)


def test_arima_estimates_and_residuals():
    """EN: Coefficients match and residuals show no autocorrelation.
    PT: Os coeficientes conferem, e os resíduos não têm autocorrelação.
    """
    m = analysis.estimates(y)
    assert m["coef"]["ar.L1"] == pytest.approx(0.730, abs=0.002)
    assert m["coef"]["ma.L1"] == pytest.approx(-0.847, abs=0.002)
    assert m["ljung_box_12"] > 0.05 and m["ljung_box_24"] > 0.05


def test_differencing_makes_the_series_stationary():
    """EN: One difference is enough for stationarity.
    PT: Uma diferença basta para a estacionariedade.
    """
    u = {(r["series"], r["terms"]): r for r in analysis.unit_roots(y)}
    assert u["level", "c"]["adf_p"] > 0.05 and u["level", "c"]["kpss_p"] < 0.05
    assert u["diff", "c"]["adf_p"] < 0.01 and u["diff", "c"]["kpss_p"] > 0.05


def test_backtest_compares_the_same_months_and_uses_no_future_data():
    """EN: Each forecast is compared with the same month and uses no future data.
    PT: Cada previsão é comparada com o mesmo mês e não usa dados futuros.
    """
    fc = pd.read_csv(ROOT / "results/backtest_forecasts.csv", parse_dates=["origin", "target"])
    ahead = (fc["target"].dt.year - fc["origin"].dt.year) * 12 + fc["target"].dt.month - fc["origin"].dt.month
    assert (ahead == fc["horizon"]).all() and (fc["horizon"] >= 1).all()
    assert np.allclose(fc["actual"], df["cost_real"].reindex(fc["target"]), atol=1e-3)
    naive = fc[fc["model"] == "naive"]
    assert np.allclose(naive["forecast"], df["cost_real"].reindex(naive["origin"]), atol=1e-3)
    assert not df["interpolated"].reindex(fc["target"]).any() and not df["interpolated"].reindex(fc["origin"]).any()


def test_headline_accuracy():
    """EN: The six-month result quoted in the README.
    PT: O resultado de seis meses citado no README.
    """
    fc = pd.read_csv(ROOT / "results/backtest_forecasts.csv", parse_dates=["origin", "target"])
    a = {(r["horizon"], r["model"]): r for r in backtest.accuracy(fc)}
    assert a[6, "sarima"]["mae_ratio"] == pytest.approx(0.78, abs=0.01) and a[6, "sarima"]["dm_p"] < 0.05
    assert a[6, "arima"]["dm_p"] > 0.10


def test_holdout_months():
    """EN: Forecasts for the four months after the study.
    PT: Previsões para os quatro meses seguintes ao estudo.
    """
    h = backtest.holdout(df)
    assert h["months"] == ["2024-08", "2024-09", "2024-10", "2024-11"]
    assert h["forecast"]["sarima"] == pytest.approx([86.27, 86.55, 88.77, 89.80], abs=0.03)
