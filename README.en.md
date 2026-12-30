# Food basket price forecasting

[Português](README.md) | **English**

[![Reproduction](https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica/actions/workflows/reproduce.yml/badge.svg)](https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica/actions/workflows/reproduce.yml)
![Python](https://img.shields.io/badge/Python-3.13-257de0)
![statsmodels](https://img.shields.io/badge/statsmodels-ARIMA%20%7C%20SARIMA-257de0)

Time series applied to 30 years of food basket prices in São João del-Rei, Brazil, using data collected by NEPE/UFSJ.

**The question:** does a statistical model forecast the basket cost better than simply repeating the last value?

**The answer:** it depends on the model. ARIMA(1,1,1), the choice of the AIC criterion, practically ties with repeating the last value. Once seasonality enters the model (SARIMA), the error falls by 22% for forecasts six months ahead.

It is like predicting traffic. Saying "tomorrow will be like today" works well, and it is only worth replacing with a model that knows something more, such as the day of the week. Here, what the model knows is the time of year.

![Forecast error by horizon](figures/en/fig2_forecast_error.png)

## Results in numbers

| Forecast for | Repeat the last value | ARIMA(1,1,1) | SARIMA |
|:--|--:|--:|--:|
| 1 month | 3.1% | 3.1% | 2.9% |
| 3 months | 5.8% | 5.6% | **4.8%** |
| 6 months | 7.6% | 7.3% | **6.0%** |
| 12 months | 6.8% | 6.9% | 6.5% |

Mean absolute percentage error (MAPE), Aug 2018 to Nov 2024. Bold marks a difference from repeating the last value that is significant at 5% (Diebold-Mariano test).

- **Rising real cost:** after inflation, the basket rose 41% between January 1995 and July 2024.
- **Time of year matters:** on average, the basket is 2.5% above trend in March and 3.3% below in September.
- **Weight of each item:** beef, bread and tomatoes made up 57% of the cost in 2009.

Full tables in [`results/en`](results/en): [unit roots](results/en/table1_unit_roots.md), [model selection](results/en/table2_information_criteria.md), [estimates](results/en/table3_arima_estimates.md), [forecast error](results/en/table4_forecast_accuracy.md) and [the next four months](results/en/table5_holdout.md).

<details>
<summary><b>See the other charts</b></summary>

![Real basket cost, 1995 to 2024](figures/en/fig1_real_cost.png)
![Forecast and actual values](figures/en/fig3_forecast.png)
![Seasonal pattern](figures/en/fig4_seasonality.png)
![Cost composition in 2009](figures/en/fig5_composition.png)

</details>

## What this project shows

| Skill | Where to look |
|:--|:--|
| Extracting data from Word documents and checking them against the series | [`src/parse_bulletins.py`](src/parse_bulletins.py) |
| Data preparation: missing values and inflation adjustment | [`src/build_data.py`](src/build_data.py) |
| Time series: unit roots, model selection and diagnostics | [`src/analysis.py`](src/analysis.py) |
| Forecast validation with a rolling origin and a benchmark | [`src/backtest.py`](src/backtest.py) |
| Automated tests | [`tests/`](tests/test_project.py) |

## How to reproduce

```bash
git clone https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica.git
cd Metodos-estatisticos-de-previsao-cesta-basica
python -m venv .venv && source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/run_all.py   # rebuilds data, tables and charts
pytest -q               # runs the checks
```

For a guided read, open the [English notebook](notebooks/analysis.ipynb).

## Structure

```text
data/raw/         monthly cost, IPCA index and original NEPE bulletins
data/processed/   inflation-adjusted series and cost by item (CSV)
src/              data preparation, models, validation and charts
tests/            automated checks
results/          tables in Portuguese (pt) and English (en)
figures/          charts in Portuguese (pt) and English (en)
notebooks/        guided read in both languages
docs/             data and method
```

## Data and method

There are 355 months, from January 1995 to July 2024, plus four months released after the study. The series is in January 1995 reais, adjusted by the IPCA consumer price index. As a check, the 13 items in the original bulletins add up to the series in 146 of the 147 months compared. See [data](docs/data.md) and [method](docs/methodology.md).

## Limits

- **Months without collection:** 32 of the 355 months were interpolated. They are left out of the forecast evaluation.
- **Jump in January 2018:** the basket rises 34% in a single month. The files do not explain why; it may be a change in data collection.
- **Choice of the SARIMA:** its specification was set using the full series, which may favour it slightly in the test.
- **Non-normal residuals:** forecast intervals are approximate.

## Credits and contact

Prices are collected by [NEPE, at the Department of Economics of UFSJ](https://ufsj.edu.br/dceco/cesta_basica.php). The IPCA index comes from IBGE.

**Lucas Duarte Virtuoso**, economist and master's student in Economics at UFU, Brazil: [LinkedIn](https://www.linkedin.com/in/lucasduartevirtuoso) · [GitHub](https://github.com/LucasDVirtuoso) · [ORCID](https://orcid.org/0009-0004-3900-3767)
