# Previsão do custo da cesta básica

**Português** | [English](README.en.md)

[![Reprodução](https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica/actions/workflows/reproduce.yml/badge.svg)](https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica/actions/workflows/reproduce.yml)
![Python](https://img.shields.io/badge/Python-3.13-257de0)
![statsmodels](https://img.shields.io/badge/statsmodels-ARIMA%20%7C%20SARIMA-257de0)

Séries temporais aplicadas a 30 anos de preços da cesta básica em São João del-Rei (MG), com dados coletados pelo NEPE/UFSJ.

**A pergunta:** um modelo estatístico prevê o custo da cesta melhor do que simplesmente repetir o último valor?

**A resposta:** depende do modelo. O ARIMA(1,1,1), escolhido pelo critério AIC, praticamente empata com repetir o último valor. Quando a sazonalidade entra no modelo (SARIMA), o erro cai 22% na previsão para seis meses à frente.

É como prever o trânsito. Dizer "amanhã será igual a hoje" funciona bem, e só vale trocar essa regra por um modelo que saiba algo a mais, como o dia da semana. Aqui, o que o modelo sabe a mais é a época do ano.

![Erro de previsão por horizonte](figures/pt/fig2_forecast_error.png)

## Resultados em números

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

## O que o projeto demonstra

| Competência | Onde ver |
|:--|:--|
| Extração de dados de documentos Word e conferência com a série | [`src/parse_bulletins.py`](src/parse_bulletins.py) |
| Tratamento: valores ausentes e correção pela inflação | [`src/build_data.py`](src/build_data.py) |
| Séries temporais: raiz unitária, seleção de modelos e diagnóstico | [`src/analysis.py`](src/analysis.py) |
| Validação de previsões com origem móvel e modelo de referência | [`src/backtest.py`](src/backtest.py) |
| Testes automáticos | [`tests/`](tests/test_project.py) |

## Como reproduzir

```bash
git clone https://github.com/LucasDVirtuoso/Metodos-estatisticos-de-previsao-cesta-basica.git
cd Metodos-estatisticos-de-previsao-cesta-basica
python -m venv .venv && source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/run_all.py   # refaz dados, tabelas e gráficos
pytest -q               # roda as conferências
```

Para uma leitura guiada, abra o [notebook em português](notebooks/analise.ipynb).

## Estrutura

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

## Dados e método

São 355 meses, de janeiro de 1995 a julho de 2024, mais quatro meses divulgados depois do estudo. A série está em reais de janeiro de 1995, corrigida pelo IPCA. Como conferência, a soma dos 13 itens dos boletins originais bate com a série em 146 dos 147 meses comparados. Detalhes em [dados](docs/dados.md) e [método](docs/metodologia.md).

## Limites

- **Meses sem coleta:** 32 dos 355 meses foram interpolados. Eles ficam fora da avaliação das previsões.
- **Salto em janeiro de 2018:** a cesta sobe 34% em um único mês. Os arquivos não explicam o motivo, que pode ser uma mudança na coleta.
- **Escolha do SARIMA:** a especificação foi definida com a série completa, o que pode favorecê-lo um pouco no teste.
- **Resíduos não normais:** os intervalos de previsão são aproximados.

## Créditos e contato

Os preços são coletados pelo [NEPE, do Departamento de Ciências Econômicas da UFSJ](https://ufsj.edu.br/dceco/cesta_basica.php). O IPCA é do IBGE.

**Lucas Duarte Virtuoso**, economista e mestrando em Economia na UFU: [LinkedIn](https://www.linkedin.com/in/lucasduartevirtuoso) · [GitHub](https://github.com/LucasDVirtuoso) · [ORCID](https://orcid.org/0009-0004-3900-3767)
