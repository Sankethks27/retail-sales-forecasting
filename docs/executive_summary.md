# Executive Summary – Retail Sales Forecasting

## Business objective
Forecast unit sales by store, product family and date for the Corporación Favorita historical dataset, supporting exploratory inventory planning and identifying expected volume concentrations.

## Approach
Compare seven statistical baselines and three machine learning families; use rolling-origin tuning inside development data. Choose the champion on July validation, evaluate on an untouched 16-day holdout, then refit using observed history through August 15, 2017.

## Final forecasting method
Champion: **lightgbm** (day7_tuned). Selected ML reference: lightgbm.
The independent holdout is July 31–August 15, 2017.

| Metric | Independent holdout champion |
| --- | --- |
| RMSLE | 0.406670 |
| MAE | 67.7399 |
| RMSE | 231.6500 |
| WAPE (%) | 14.5009 |
| Bias (%) | 3.8870 |

The locked champion reduced holdout RMSLE by 23.43% relative to the Day 5 baseline.

## Forecast findings
- Total forecast sales quantity: 12,177,472.18 over August 16–31, 2017.
- Highest predicted daily quantity: 2017-08-20 (948,567.42).
- Highest predicted store quantity: Store 44 (646,505.52).
- Highest predicted family quantity: GROCERY I (3,602,736.60).
- Use relative forecasts as planning inputs; inventory, stockouts, current conditions and operational constraints require separate evidence.

## Deployment
[Live Streamlit dashboard](https://sanketh-retail-sales-forecasting.streamlit.app/) — manually verified on Day 9; current uptime not independently checked.

## Limitations
The output is historical-period sales quantity, not revenue, guaranteed demand or current retail conditions. Future actuals and calibrated prediction intervals are unavailable. No causal conclusions or external-market validation are established.
