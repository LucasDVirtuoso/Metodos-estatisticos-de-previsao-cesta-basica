"""EN: Read the 13 item costs in the NEPE/UFSJ yearly bulletins (Word files, 1995-2009).

Needs LibreOffice (soffice) and Poppler (pdftotext). The output is already in
data/processed/basket_items.csv, so this only has to run if the bulletins change.
The 2008 and 2010 bulletins are pictures and are not parsed.

PT: Lê o custo dos 13 itens nos boletins anuais do NEPE/UFSJ (arquivos Word, 1995-2009).

Exige LibreOffice (soffice) e Poppler (pdftotext). O resultado já está em
data/processed/basket_items.csv, então só é preciso rodar se os boletins mudarem.
Os boletins de 2008 e 2010 são imagens e não são lidos.

Usage | Uso: python src/parse_bulletins.py
"""
from __future__ import annotations

import re
import subprocess
import tempfile
import unicodedata
from pathlib import Path

import pandas as pd

from common import PROCESSED, RAW

MONTHS = {m: i for i, m in enumerate("JANEIRO FEVEREIRO MARÇO ABRIL MAIO JUNHO JULHO AGOSTO SETEMBRO OUTUBRO NOVEMBRO DEZEMBRO".split(), 1)}
CELL = re.compile(r"([A-Za-zÀ-ú][A-Za-zÀ-ú /]*?(?:\s?tipo \w+|\s?de ?2ª?\.?)?)\s+(\d[\d,.]*\s?(?:kg|g|ml|l|un)\.?)"
                  r"(?:\s+(-|\d[\d,.]*))?(?=\s|$)", re.IGNORECASE)
ITEMS = {"acucar": "sugar", "arroz": "rice", "cafe": "coffee", "farinha": "wheat_flour", "feijao": "beans", "leite": "milk",
         "margarina": "butter_margarine", "manteiga": "butter_margarine", "banha": "oil_lard", "oleo": "oil_lard", "pao": "bread",
         "banana": "banana", "batata": "potato", "tomate": "tomato", "carne": "beef"}
# EN: the September 1998 bulletin prints coffee as "307": the comma is missing
# PT: o boletim de setembro de 1998 traz o café como "307": falta a vírgula
CORRECTIONS = {(1998, 9, "coffee"): 3.07}


def item_code(name: str) -> str:
    word = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower().split()[0]
    return ITEMS[word]


def bulletin_text(path: Path, tmp: str) -> str:
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, str(path)], check=True, capture_output=True)
    return subprocess.run(["pdftotext", "-layout", f"{tmp}/{path.stem}.pdf", "-"], check=True, capture_output=True, text=True).stdout


def parse(text: str, year: int) -> list[tuple]:
    rows, months = [], []
    for line in text.splitlines():
        header = [MONTHS[w] for w in re.findall(r"[A-ZÇ]{4,}", line) if w in MONTHS]
        if header:
            months = header
            continue
        for month, (name, _, value) in zip(months, CELL.findall(line)):
            code = item_code(name)
            cost = None if value in ("", "-") else float(value.replace(".", "").replace(",", "."))
            rows.append((f"{year}-{month:02d}-01", code, CORRECTIONS.get((year, month, code), cost)))
    return rows


def main() -> None:
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for path in sorted((RAW / "nepe_bulletins").glob("*.doc*")):
            rows += parse(bulletin_text(path, tmp), int(path.stem))
    df = pd.DataFrame(rows, columns=["date", "item", "cost_brl"]).dropna()
    df.sort_values(["date", "item"]).to_csv(PROCESSED / "basket_items.csv", index=False)
    print(len(df), "item costs in", df["date"].nunique(), "months")


if __name__ == "__main__":
    main()
