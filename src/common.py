"""Shared paths and helpers."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"
LANGS = ("pt", "en")
SAMPLE_END = "2024-07-01"   # last month used to select and estimate the models


def load_series() -> pd.DataFrame:
    """Monthly series, January 1995 to November 2024, indexed by month."""
    return pd.read_csv(PROCESSED / "basket_real.csv", parse_dates=["date"]).set_index("date").asfreq("MS")


def number(x: float, digits: int, lang: str) -> str:
    """Format a number with the decimal and thousands marks of the language."""
    if x is None or np.isnan(x):
        return "–"
    text = f"{x:,.{digits}f}"
    if lang == "pt":
        text = text.replace(",", "§").replace(".", ",").replace("§", ".")
    return text.replace("-", "−")


def p_value(p: float, lang: str) -> str:
    return ("< 0,001" if lang == "pt" else "< 0.001") if p < 0.001 else number(p, 3, lang)


def save_table(df: pd.DataFrame, name: str, lang: str, title: str, note: str) -> None:
    """Write a table as CSV (for reuse) and Markdown (to read on GitHub)."""
    folder = RESULTS / lang
    folder.mkdir(parents=True, exist_ok=True)
    df.to_csv(folder / f"{name}.csv", index=False)
    head = "| " + " | ".join(df.columns) + " |"
    rule = "|" + "|".join([":--"] + ["--:"] * (df.shape[1] - 1)) + "|"
    rows = ["| " + " | ".join(map(str, r)) + " |" for r in df.itertuples(index=False)]
    (folder / f"{name}.md").write_text(f"# {title}\n\n" + "\n".join([head, rule, *rows]) + f"\n\n{note}\n", encoding="utf-8")
