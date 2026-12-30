# Método

[English](methodology.md)

1. **Correção pela inflação.** O custo de cada mês é dividido pela inflação acumulada do IPCA desde janeiro de 1995. O que sobra é a variação real.
2. **Raiz unitária.** Os testes ADF e KPSS verificam se a série oscila em torno de um nível ou se "caminha". Em nível, o KPSS rejeita estacionariedade; o ADF só rejeita raiz unitária quando há tendência no teste. Na primeira diferença, os dois concordam que a série é estacionária. Por isso, os modelos usam uma diferenciação.
3. **Escolha do modelo.** Foram comparadas 16 combinações ARIMA(p,1,q). O AIC escolhe o ARIMA(1,1,1). O BIC, mais rígido com parâmetros extras, escolhe o passeio aleatório, que equivale a repetir o último valor. A divergência já sugere que o ganho do ARIMA é pequeno.
4. **Sazonalidade.** O SARIMA(1,1,1)(0,1,1)₁₂ acrescenta o padrão que se repete a cada 12 meses. Seu AIC não é comparável ao do ARIMA, porque a diferenciação sazonal muda a amostra. A comparação justa é pelo erro de previsão.
5. **Validação com origem móvel.** Em cada mês do teste, o modelo só vê os dados disponíveis até ali, é reestimado e prevê os 12 meses seguintes. Cada previsão é comparada com o valor do mesmo mês.
6. **Modelo de referência.** Um MAPE baixo sozinho diz pouco, porque preços mudam devagar. Por isso, o erro é comparado com o de repetir o último valor, e o teste de Diebold-Mariano indica se a diferença é maior que o acaso.

O erro do ingênuo sazonal, que repete o valor do mesmo mês do ano anterior, também está na [Tabela 4](../results/pt/table4_forecast_accuracy.md).
