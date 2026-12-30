"""EN: Build the inflation-adjusted monthly series from the raw files.
PT: Monta a série mensal corrigida pela inflação a partir dos arquivos originais.
"""
from __future__ import annotations

import pandas as pd

from common import PROCESSED, RAW


def build() -> pd.DataFrame:
    df = pd.read_csv(RAW / "basket_nominal.csv").merge(pd.read_csv(RAW / "ipca_index.csv"), on="date", validate="one_to_one")
    df["interpolated"] = df["cost_brl"].isna().astype(int)
    df["cost_brl"] = df["cost_brl"].interpolate(method="linear")
    # EN: real cost in January 1995 reais = nominal cost divided by accumulated IPCA inflation
    # PT: custo real em reais de janeiro de 1995 = custo nominal dividido pela inflação acumulada do IPCA
    df["cost_real"] = df["cost_brl"] / (df["ipca_index"] / df["ipca_index"].iloc[0])
    return df[["date", "cost_brl", "interpolated", "ipca_index", "cost_real"]]


if __name__ == "__main__":
    PROCESSED.mkdir(parents=True, exist_ok=True)
    build().to_csv(PROCESSED / "basket_real.csv", index=False, float_format="%.6f")
