# Method

[Português](metodologia.md)

1. **Inflation adjustment.** Each month's cost is divided by accumulated IPCA inflation since January 1995. What remains is the real change.
2. **Unit roots.** The ADF and KPSS tests check whether the series moves around a level or "wanders". In levels, KPSS rejects stationarity; ADF only rejects a unit root when the test includes a trend. In first differences, both agree that the series is stationary. The models therefore use one difference.
3. **Model choice.** Sixteen ARIMA(p,1,q) combinations were compared. AIC picks ARIMA(1,1,1). BIC, stricter on extra parameters, picks the random walk, which amounts to repeating the last value. This disagreement already suggests that the gain from ARIMA is small.
4. **Seasonality.** SARIMA(1,1,1)(0,1,1)₁₂ adds the pattern that repeats every 12 months. Its AIC cannot be compared with that of the ARIMA, because seasonal differencing changes the sample. The fair comparison is the forecast error.
5. **Rolling-origin validation.** In each month of the test, the model sees only the data available up to then, is re-estimated and forecasts the next 12 months. Each forecast is compared with the value for the same month.
6. **Benchmark.** A low MAPE says little by itself, because prices change slowly. The error is therefore compared with that of repeating the last value, and the Diebold-Mariano test shows whether the difference is larger than chance.

The error of the seasonal naive model, which repeats the value from the same month of the previous year, is also in [Table 4](../results/en/table4_forecast_accuracy.md).
