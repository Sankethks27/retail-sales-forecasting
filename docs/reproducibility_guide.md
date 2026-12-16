# Reproducibility Guide

## Dataset
[Kaggle – Store Sales Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting).
Download authorized files locally into data/raw: train.csv, test.csv, stores.csv, transactions.csv, oil.csv, holidays_events.csv and sample_submission.csv. Respect dataset/competition permissions; raw data and model bundles are not release assets.

## Environment
Training Python: 3.14.3.
| Package | Training version |
| --- | --- |
| numpy | 2.5.5 |
| pandas | 3.1.2 |
| pyarrow | 26.0.1 |
| scikit-learn | 1.10.0 |
| lightgbm | 4.7.0 |
| catboost | 1.2.10 |
| statsmodels | 0.15.0 |
| joblib | 1.6.0 |
| threadpoolctl | 3.8.0 |

Use an isolated virtual environment with the recorded compatible package versions. Preserve the training requirements and use app/requirements.txt for the dashboard. Cross-version joblib loading is not guaranteed.

## Reproduction order
Run notebooks 01–07 in numeric order. Day 7 chooses the champion using July validation. Day 8 creates the independent holdout and final prediction artifacts, including data/forecast/final_forecast.parquet and the local submission file. Day 9 builds and tests the dashboard and records external deployment only after manual verification. Day 10 audits saved results and generates documentation.

## Dashboard locally
From the project root:
    python -m streamlit run app/app.py

The cloud app only needs app/app.py, app/requirements.txt and four approved compact asset files. Keep raw data, intermediate data, forecasts and model files ignored. If publication is permitted, deploy app/app.py from main and verify all pages and downloads.

## Evaluation
Official primary metric: RMSLE. No test/forecast actuals are present.
| Stage | Method | RMSLE | MAE | RMSE | WAPE (%) |
| --- | --- | --- | --- | --- | --- |
| July validation | day5_baseline | 0.442683 | 65.1357 | 228.6757 | 13.5203 |
| Independent holdout | day5_baseline | 0.531130 | 82.2121 | 291.4624 | 17.5989 |
| July validation | day7_tuned | 0.393321 | 57.8078 | 221.4901 | 11.9992 |
| Independent holdout | day7_tuned | 0.406670 | 67.7399 | 231.6500 | 14.5009 |
| July validation | champion | 0.393321 | 57.8078 | 221.4901 | 11.9992 |
| Independent holdout | champion | 0.406670 | 67.7399 | 231.6500 | 14.5009 |

## Recorded deployment
[Live Streamlit dashboard](https://sanketh-retail-sales-forecasting.streamlit.app/) — manually verified on Day 9; current uptime not independently checked.
