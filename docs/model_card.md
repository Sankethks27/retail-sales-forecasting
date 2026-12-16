# Model Card – Retail Sales Forecasting

## Details
- Version: 1.0.0
- Task: fixed-origin supervised time series forecasting; sales quantity.
- Locked champion: lightgbm (day7_tuned).
- Selected ML configuration: lightgbm (day7_tuned); 46 feature columns; log1p target and inverse transform for ML.
- Statistical reference: weekday_mean_4w.
- Model bundle role: champion. The saved model is the selected ML estimator; for a baseline champion the authoritative forecast uses the baseline column.
- Source: [Kaggle Store Sales](https://www.kaggle.com/competitions/store-sales-time-series-forecasting).

## Data and validation
Training uses chronological information only, with a 365-calendar-day fitting window for ML and a 16-day forecast. Final ML training: 2016-08-16 through 2017-08-15; 648,648 observations. July 15–30 was used for model selection. July 31–August 15 was the independent holdout; parameters and champion were not changed using holdout scores.

| Metric | Independent holdout champion |
| --- | --- |
| RMSLE | 0.406670 |
| MAE | 67.7399 |
| RMSE | 231.6500 |
| WAPE (%) | 14.5009 |
| Bias (%) | 3.8870 |

## Inputs and outputs
Calendar, known promotions, categorical store/family attributes and historical sales lags/rolling statistics. At least 16-day target-history delays avoid using unknown within-horizon sales. The final output covers August 16–31 across 1,782 series (28,512 records). Future actuals are unknown.

## Intended use
Education, portfolio demonstration and relative planning analysis for the historical dataset.

## Out of scope
Present-day or arbitrary-date prediction, certified or automated operational buying decisions, guaranteed demand or revenue, other markets without evaluation.

## Limitations and monitoring
Historical, geographic, temporal and promotion-distribution shift; no calibrated uncertainty intervals; unusual demand spikes and stockouts may not be represented adequately. Assess forecast error by horizon, store and family and retrain only with verified recent data. No causal claims.

## Deployment and artifacts
Local model bundle: models/final_retail_sales_model.joblib. Dashboard displays precomputed forecasts; it does not load the model or retrain.
[Live Streamlit dashboard](https://sanketh-retail-sales-forecasting.streamlit.app/) — manually verified on Day 9; current uptime not independently checked.
