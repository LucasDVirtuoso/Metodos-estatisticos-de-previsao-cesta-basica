"""EN: Rebuild the data, tables and figures: python src/run_all.py (about a minute)
PT: Refaz dados, tabelas e gráficos: python src/run_all.py (cerca de um minuto)
"""
import json

import analysis
import backtest
import build_data
import figures
from common import PROCESSED, RESULTS


def main() -> None:
    build_data.build().to_csv(PROCESSED / "basket_real.csv", index=False, float_format="%.6f")
    RESULTS.mkdir(exist_ok=True)
    result = analysis.run()
    analysis.write_tables(result)
    scores, forecasts = backtest.run()
    backtest.write_tables(scores)
    (RESULTS / "results.json").write_text(json.dumps(result | scores, indent=1), encoding="utf-8")
    forecasts.to_csv(RESULTS / "backtest_forecasts.csv", index=False, float_format="%.4f")
    figures.main()
    print("Tables in results/, figures in figures/")


if __name__ == "__main__":
    main()
