# Tabela 4 – Erro de previsão fora da amostra

| Horizonte (meses) | Modelo | Previsões | MAPE (%) | RMSE | Erro relativo ao ingênuo | p-valor DM |
|:--|--:|--:|--:|--:|--:|--:|
| 1 | Ingênuo (repete o último valor) | 69 | 3,1 | 3,27 | 1,00 | – |
| 1 | Ingênuo sazonal | 69 | 8,3 | 8,64 | 2,66 | < 0,001 |
| 1 | ARIMA(1,1,1) | 69 | 3,1 | 3,31 | 1,01 | 0,711 |
| 1 | SARIMA(1,1,1)(0,1,1)₁₂ | 69 | 2,9 | 3,03 | 0,93 | 0,078 |
| 3 | Ingênuo (repete o último valor) | 66 | 5,8 | 5,95 | 1,00 | – |
| 3 | Ingênuo sazonal | 66 | 8,2 | 8,58 | 1,40 | 0,012 |
| 3 | ARIMA(1,1,1) | 66 | 5,6 | 5,92 | 0,97 | 0,531 |
| 3 | SARIMA(1,1,1)(0,1,1)₁₂ | 66 | 4,8 | 5,08 | 0,83 | 0,002 |
| 6 | Ingênuo (repete o último valor) | 62 | 7,6 | 7,98 | 1,00 | – |
| 6 | Ingênuo sazonal | 62 | 7,7 | 8,06 | 1,01 | 0,935 |
| 6 | ARIMA(1,1,1) | 62 | 7,3 | 7,57 | 0,96 | 0,379 |
| 6 | SARIMA(1,1,1)(0,1,1)₁₂ | 62 | 6,0 | 6,40 | 0,78 | 0,014 |
| 12 | Ingênuo (repete o último valor) | 57 | 6,8 | 7,11 | 1,00 | – |
| 12 | Ingênuo sazonal | 57 | 6,8 | 7,11 | 1,00 | – |
| 12 | ARIMA(1,1,1) | 57 | 6,9 | 7,25 | 1,01 | 0,835 |
| 12 | SARIMA(1,1,1)(0,1,1)₁₂ | 57 | 6,5 | 7,06 | 0,95 | 0,666 |

Origem móvel, de ago/2018 a nov/2024, com reestimação a cada mês. RMSE em reais de jan/1995. Erro relativo abaixo de 1 indica erro absoluto médio menor que o do modelo ingênuo. DM = teste de Diebold-Mariano, H0: mesma precisão que o ingênuo. Meses interpolados não entram na avaliação.
