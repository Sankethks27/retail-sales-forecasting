# Retail Sales Forecasting

End-to-end time series forecasting and an interactive retail analytics dashboard for historical Corporación Favorita grocery sales.

**Author:** Sanketh | **Version:** 1.0.0

[Live Streamlit dashboard](https://sanketh-retail-sales-forecasting.streamlit.app/) — manually verified on Day 9; current uptime not independently checked.

## Business objective
Forecast store–product-family sales quantities for a 16-day horizon and explore relative inventory-planning priorities.

## Dataset and scope
[Kaggle Store Sales – Time Series Forecasting](https://www.kaggle.com/competitions/store-sales-time-series-forecasting).
54 stores, 33 product families, 1,782 series and 46 model predictors. The forecast period is August 16–31, 2017 with 28,512 predictions. These are quantities, not revenue.

## Methodology
- Data cleaning and exploratory analysis.
- Calendar and promotion features, categorical attributes, delayed sales lags and rolling statistics.
- Seven simple/statistical baselines and three boosted ML models.
- Three rolling-origin tuning folds contained in development data.
- July 15–30 validation for selection, July 31–August 15 independent holdout.
- Final refit through August 15 and 16-day fixed-origin forecasts.

## Final results
**Champion:** lightgbm (day7_tuned). Selected ML reference: lightgbm.

| Metric | Independent holdout champion |
| --- | --- |
| RMSLE | 0.406670 |
| MAE | 67.7399 |
| RMSE | 231.6500 |
| WAPE (%) | 14.5009 |
| Bias (%) | 3.8870 |

The locked champion reduced holdout RMSLE by 23.43% relative to the Day 5 baseline.

![Chronological accuracy comparison](images/77_validation_vs_holdout_rmsle.png)

Full comparison: [final model performance](reports/161_final_model_performance.csv). The champion row duplicates the method chosen before holdout testing; the future period has no actual values.

## Forecast insights
- Total forecast sales quantity: 12,177,472.18 over August 16–31, 2017.
- Highest predicted daily quantity: 2017-08-20 (948,567.42).
- Highest predicted store quantity: Store 44 (646,505.52).
- Highest predicted family quantity: GROCERY I (3,602,736.60).
- Use relative forecasts as planning inputs; inventory, stockouts, current conditions and operational constraints require separate evidence.

![Forecast family mix](images/78_final_forecast_family_mix.png)

## Interactive application
Six pages: Overview, Forecast Explorer, Store Insights, Product Family Insights, Model Performance, and About & Downloads. Includes store/family/date filters, downloadable CSVs and holdout metrics. The app presents saved point forecasts rather than arbitrary-date inference.

[Live Streamlit dashboard](https://sanketh-retail-sales-forecasting.streamlit.app/) — manually verified on Day 9; current uptime not independently checked.

## Project workflow
| Day | Notebook | Purpose |
| --- | --- | --- |
| 1 | notebooks/01_data_understanding.ipynb | Data understanding |
| 2 | notebooks/02_data_cleaning.ipynb | Cleaning |
| 3 | notebooks/03_exploratory_data_analysis.ipynb | Exploratory analysis |
| 4 | notebooks/04_feature_engineering.ipynb | Leakage-aware features |
| 5 | notebooks/05_baseline_forecasting.ipynb | Baseline forecasting |
| 6 | notebooks/06_machine_learning_models.ipynb | ML comparison |
| 7 | notebooks/07_hyperparameter_tuning.ipynb | Rolling-origin tuning |
| 8 | notebooks/08_final_forecasting.ipynb | Independent evaluation and final forecast |
| 9 | notebooks/09_application_deployment.ipynb | Dashboard and deployment |
| 10 | notebooks/10_project_completion.ipynb | Final audit and documentation |

## Run locally
Clone the repository, create and activate a compatible virtual environment, install dashboard dependencies from app/requirements.txt, then launch:

```powershell
python -m pip install -r app/requirements.txt
python -m streamlit run app/app.py
```

For notebook reproduction and authorized dataset acquisition, see [Reproducibility guide](docs/reproducibility_guide.md). Raw data, intermediate datasets, local forecasts and joblib models are intentionally excluded from source control.

## Documentation
- [Executive summary](docs/executive_summary.md)
- [Model card](docs/model_card.md)
- [Deployment guide](docs/deployment_guide.md)
- [Portfolio summary](docs/portfolio_summary.md)
- [Interview preparation](docs/interview_questions.md)
- [Release notes](docs/release_notes_v1.0.0.md)
- [Final project summary](reports/170_day10_summary.json)

## Limitations
Historical Ecuadorian grocery sales only. No present-day validation, calibrated prediction intervals, causal conclusions, or guaranteed demand/revenue. Current business decisions require fresh data and operational context.

## Status
Notebook, forecasting and local application audit complete; deployment: Streamlit Community Cloud (user-verified on Day 9). GitHub release publication is a separate manual step.
