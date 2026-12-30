# Métodos estatísticos de previsão: cesta básica
# Statistical forecasting methods: food basket

**[Português](#português)** | **[English](#english)**

[![Reprodução / Reproduction](https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica-Food-basket-forecasting-methods/actions/workflows/reproduce.yml/badge.svg)](https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica-Food-basket-forecasting-methods/actions/workflows/reproduce.yml)
![Python](https://img.shields.io/badge/Python-3.13-257de0)
![statsmodels](https://img.shields.io/badge/statsmodels-ARIMA%20%7C%20SARIMA-257de0)

---

## Português

Séries temporais aplicadas a 30 anos de preços da cesta básica em São João del-Rei (MG), com dados coletados pelo NEPE/UFSJ.

**A pergunta:** um modelo estatístico prevê o custo da cesta melhor do que simplesmente repetir o último valor?

**A resposta:** depende do modelo. O ARIMA(1,1,1), escolhido pelo critério AIC, praticamente empata com repetir o último valor. Quando a sazonalidade entra no modelo (SARIMA), o erro cai 22% na previsão para seis meses à frente.

É como prever o trânsito. Dizer "amanhã será igual a hoje" funciona bem, e só vale trocar essa regra por um modelo que saiba algo a mais, como o dia da semana. Aqui, o que o modelo sabe a mais é a época do ano.

![Erro de previsão por horizonte](figures/pt/fig2_forecast_error.png)

### Resultados em números

| Previsão para | Repetir o último valor | ARIMA(1,1,1) | SARIMA |
|:--|--:|--:|--:|
| 1 mês | 3,1% | 3,1% | 2,9% |
| 3 meses | 5,8% | 5,6% | **4,8%** |
| 6 meses | 7,6% | 7,3% | **6,0%** |
| 12 meses | 6,8% | 6,9% | 6,5% |

Erro percentual absoluto médio (MAPE), de ago/2018 a nov/2024. Em negrito, diferença significativa a 5% em relação a repetir o último valor (teste de Diebold-Mariano).

- **Custo real em alta:** descontada a inflação, a cesta subiu 41% entre janeiro de 1995 e julho de 2024.
- **Época do ano importa:** em média, a cesta fica 2,5% acima da tendência em março e 3,3% abaixo em setembro.
- **Peso dos itens:** carne, pão e tomate somavam 57% do custo em 2009.

Tabelas completas em [`results/pt`](results/pt): [raiz unitária](results/pt/table1_unit_roots.md), [seleção do modelo](results/pt/table2_information_criteria.md), [estimativas](results/pt/table3_arima_estimates.md), [erro de previsão](results/pt/table4_forecast_accuracy.md) e [quatro meses seguintes](results/pt/table5_holdout.md).

<details>
<summary><b>Ver os outros gráficos</b></summary>

![Custo real da cesta, 1995 a 2024](figures/pt/fig1_real_cost.png)
![Previsão e valores observados](figures/pt/fig3_forecast.png)
![Padrão sazonal](figures/pt/fig4_seasonality.png)
![Composição do custo em 2009](figures/pt/fig5_composition.png)

</details>

### O que o projeto demonstra

| Competência | Onde ver |
|:--|:--|
| Extração de dados de documentos Word e conferência com a série | [`src/parse_bulletins.py`](src/parse_bulletins.py) |
| Tratamento: valores ausentes e correção pela inflação | [`src/build_data.py`](src/build_data.py) |
| Séries temporais: raiz unitária, seleção de modelos e diagnóstico | [`src/analysis.py`](src/analysis.py) |
| Validação de previsões com origem móvel e modelo de referência | [`src/backtest.py`](src/backtest.py) |
| Testes automáticos | [`tests/`](tests/test_project.py) |

### Como reproduzir

```bash
git clone https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica-Food-basket-forecasting-methods.git
cd Metodos-estatisticos-de-previsao-cesta-basica-Food-basket-forecasting-methods
python -m venv .venv && source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/run_all.py   # refaz dados, tabelas e gráficos
pytest -q               # roda as conferências
```

Para uma leitura guiada, abra o [notebook em português](notebooks/analise.ipynb).

### Estrutura

```text
data/raw/         custo mensal, IPCA e boletins originais do NEPE
data/processed/   série deflacionada e custo por item (CSV)
src/              tratamento, modelos, validação e gráficos
tests/            conferências automáticas
results/          tabelas em português (pt) e inglês (en)
figures/          gráficos em português (pt) e inglês (en)
notebooks/        leitura guiada nos dois idiomas
docs/             dados e método
```

### Dados e método

São 355 meses, de janeiro de 1995 a julho de 2024, mais quatro meses divulgados depois do estudo. A série está em reais de janeiro de 1995, corrigida pelo IPCA. Como conferência, a soma dos 13 itens dos boletins originais bate com a série em 146 dos 147 meses comparados. Detalhes em [dados](docs/dados.md) e [método](docs/metodologia.md).

### Limites

- **Meses sem coleta:** 32 dos 355 meses foram interpolados. Eles ficam fora da avaliação das previsões.
- **Salto em janeiro de 2018:** a cesta sobe 34% em um único mês. Os arquivos não explicam o motivo, que pode ser uma mudança na coleta.
- **Escolha do SARIMA:** a especificação foi definida com a série completa, o que pode favorecê-lo um pouco no teste.
- **Resíduos não normais:** os intervalos de previsão são aproximados.

### Créditos e contato

Os preços são coletados pelo [NEPE, do Departamento de Ciências Econômicas da UFSJ](https://ufsj.edu.br/dceco/cesta_basica.php). O IPCA é do IBGE.

**Lucas Duarte Virtuoso**, economista e mestrando em Economia na UFU: [LinkedIn](https://www.linkedin.com/in/lucasduartevirtuoso) · [GitHub](https://github.com/LucasDVirtuoso) · [ORCID](https://orcid.org/0009-0004-3900-3767)

---

## English

Time series applied to 30 years of food basket prices in São João del-Rei, Brazil, using data collected by NEPE/UFSJ.

**The question:** does a statistical model forecast the basket cost better than simply repeating the last value?

**The answer:** it depends on the model. ARIMA(1,1,1), the choice of the AIC criterion, practically ties with repeating the last value. Once seasonality enters the model (SARIMA), the error falls by 22% for forecasts six months ahead.

It is like predicting traffic. Saying "tomorrow will be like today" works well, and it is only worth replacing with a model that knows something more, such as the day of the week. Here, what the model knows is the time of year.

![Forecast error by horizon](figures/en/fig2_forecast_error.png)

### Results in numbers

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

### What this project shows

| Skill | Where to look |
|:--|:--|
| Extracting data from Word documents and checking them against the series | [`src/parse_bulletins.py`](src/parse_bulletins.py) |
| Data preparation: missing values and inflation adjustment | [`src/build_data.py`](src/build_data.py) |
| Time series: unit roots, model selection and diagnostics | [`src/analysis.py`](src/analysis.py) |
| Forecast validation with a rolling origin and a benchmark | [`src/backtest.py`](src/backtest.py) |
| Automated tests | [`tests/`](tests/test_project.py) |

### How to reproduce

```bash
git clone https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica-Food-basket-forecasting-methods.git
cd Metodos-estatisticos-de-previsao-cesta-basica-Food-basket-forecasting-methods
python -m venv .venv && source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/run_all.py   # rebuilds data, tables and charts
pytest -q               # runs the checks
```

For a guided read, open the [English notebook](notebooks/analysis.ipynb).

### Structure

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

### Data and method

There are 355 months, from January 1995 to July 2024, plus four months released after the study. The series is in January 1995 reais, adjusted by the IPCA consumer price index. As a check, the 13 items in the original bulletins add up to the series in 146 of the 147 months compared. See [data](docs/data.md) and [method](docs/methodology.md).

### Limits

- **Months without collection:** 32 of the 355 months were interpolated. They are left out of the forecast evaluation.
- **Jump in January 2018:** the basket rises 34% in a single month. The files do not explain why; it may be a change in data collection.
- **Choice of the SARIMA:** its specification was set using the full series, which may favour it slightly in the test.
- **Non-normal residuals:** forecast intervals are approximate.

### Credits and contact

Prices are collected by [NEPE, at the Department of Economics of UFSJ](https://ufsj.edu.br/dceco/cesta_basica.php). The IPCA index comes from IBGE.

**Lucas Duarte Virtuoso**, economist and master's student in Economics at UFU, Brazil: [LinkedIn](https://www.linkedin.com/in/lucasduartevirtuoso) · [GitHub](https://github.com/LucasDVirtuoso) · [ORCID](https://orcid.org/0009-0004-3900-3767)
