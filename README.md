# Retail Sales Forecasting

## End-to-End Time Series Forecasting and Machine Learning

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Project](https://img.shields.io/badge/Project-04-purple)
![Version](https://img.shields.io/badge/Version-0.3.0-orange)
![Status](https://img.shields.io/badge/Status-In_Development-yellow)

## Project Overview

This project develops an end-to-end retail sales forecasting
solution using historical sales data, promotions, store
information, holidays and external economic indicators.

The project focuses on time series analysis, statistical
forecasting, machine learning, model evaluation and
interactive application deployment.

## Business Problem

Accurate retail sales forecasting supports inventory
management, demand planning, promotional strategies
and operational decision-making.

## Dataset

Corporacion Favorita Store Sales – Time Series Forecasting.

[Official Dataset](https://www.kaggle.com/competitions/store-sales-time-series-forecasting/data)

| Attribute | Value |
|---|---|
| Historical records | 3,000,888 |
| Future forecasting records | 28,512 |
| Stores | 54 |
| Product families | 33 |
| Store-product series | 1,782 |
| Historical period | January 2013 – August 2017 |
| Forecast horizon | 16 days |
| Target | sales |
| Frequency | Daily |

## Source Datasets

- train.csv
- test.csv
- stores.csv
- transactions.csv
- oil.csv
- holidays_events.csv
- sample_submission.csv

Raw datasets are excluded from version control.
Download the original files from Kaggle and place them
inside `data/raw/`.

Dataset use is subject to the original competition rules.

## Project Objectives

- Understand historical retail sales patterns.
- Analyze trends and seasonality.
- Engineer time series forecasting features.
- Compare statistical forecasting models.
- Develop machine learning forecasting models.
- Prevent temporal data leakage.
- Perform chronological model validation.
- Generate future sales forecasts.
- Deploy an interactive forecasting application.

## Project Roadmap

| Day | Task | Status |
|---|---|---|
| Day 1 | Project setup and data understanding | Completed |
| Day 2 | Data cleaning and preprocessing | Completed |
| Day 3 | Exploratory data analysis | Completed |
| Day 4 | Time series feature engineering | Completed |
| Day 5 | Statistical forecasting | Completed |
| Day 6 | Machine learning forecasting | Completed |
| Day 7 | Hyperparameter optimization | Completed |
| Day 8 | Final evaluation and forecasting | Completed |
| Day 9 | Application development and deployment | Completed |
| Day 10 | Final documentation and completion | Completed |

## Day 1 – Data Understanding

Day 1 includes:

- Project environment configuration.
- Dataset acquisition.
- Source dataset validation.
- Data type analysis.
- Missing value analysis.
- Duplicate analysis.
- Calendar gap analysis.
- Store-product series analysis.
- Target variable analysis.
- Promotion analysis.
- Dataset relationship validation.

### Historical Daily Sales

![Historical Sales](images/01_historical_daily_sales.png)

### Monthly Sales Overview

![Monthly Sales](images/02_monthly_sales_overview.png)

### Top Product Families

![Product Families](images/03_top_product_families.png)

### Forecasting Horizon

![Forecast Horizon](images/06_forecasting_horizon.png)

### Day 1 Validation

![Validation Dashboard](images/07_day1_validation_dashboard.png)

## Day 2 – Data Cleaning and Time Series Preprocessing

Day 2 focuses on preparing clean, validated and
chronologically structured retail sales datasets.

### Preprocessing Activities

- Raw dataset integrity verification using SHA-256.
- Historical sales validation.
- Future forecasting input validation.
- Calendar gap investigation.
- Zero-sales preservation.
- Store metadata cleaning.
- Missing oil price treatment using forward filling.
- Transferred holiday processing.
- Geographic holiday matching.
- Transaction coverage analysis.
- Validated supplementary dataset integration.
- Calendar feature generation.
- Chronological data partitioning.
- Data leakage prevention.
- Memory optimization.
- Parquet dataset generation.

### Chronological Data Partitions

| Partition | Start | End |
|---|---|---|
| Development | 2013-01-01 | 2017-07-14 |
| Validation | 2017-07-15 | 2017-07-30 |
| Independent Holdout | 2017-07-31 | 2017-08-15 |
| Future Forecast | 2017-08-16 | 2017-08-31 |

### Processed Datasets

Twelve processed Parquet datasets support subsequent
exploratory analysis, statistical forecasting and
machine learning development.

### Zero-Sales Analysis

![Zero Sales](images/08_zero_sales_analysis.png)

### Oil Price Cleaning

![Oil Price Cleaning](images/09_oil_price_cleaning.png)

### Holiday and Event Distribution

![Holiday Events](images/10_holiday_event_distribution.png)

### Chronological Partitions

![Chronological Partitions](images/11_chronological_partitions.png)

### Day 2 Validation

![Day 2 Validation](images/13_day2_validation_dashboard.png)

### Data Leakage Prevention

Forecasting inputs must contain only information
available at the forecast origin.

Unknown future transaction counts, realized future
oil prices and future target observations are excluded
from forecasting predictors.

The independent holdout period is reserved for
final model evaluation.

## Day 3 – Exploratory Data Analysis and Seasonality

Day 3 investigates historical retail demand patterns,
business relationships and statistical time series
characteristics.

### Analysis Scope

The exploratory analysis uses only the development
partition containing 2,943,864 historical sales
observations across 54 stores and 33 product families.

Validation and independent holdout targets are excluded
from exploratory feature selection.

### Exploratory Analysis

- Historical sales distribution.
- Daily, monthly and yearly sales trends.
- Seven-day and thirty-day rolling averages.
- Weekly and annual seasonality.
- Store performance analysis.
- Product-family demand analysis.
- Product-family sales concentration.
- Geographical sales analysis.
- Store type and cluster analysis.
- Promotion and holiday relationships.
- Payday and weekend analysis.
- Oil price and transaction relationships.
- Correlation analysis.
- Robust STL seasonal decomposition.
- Trend and seasonal strength estimation.
- Augmented Dickey-Fuller stationarity testing.
- Time series differencing.
- Autocorrelation and partial autocorrelation.
- Unusual demand detection.
- Intermittent demand analysis.

### Historical Sales Trends

![Historical Sales Trend](images/15_historical_sales_trend.png)

### Weekly Seasonality

![Weekly Seasonality](images/18_weekly_seasonality.png)

### Annual Seasonality

![Annual Seasonality](images/19_annual_seasonality.png)

### Seasonality Heatmap

![Seasonality Heatmap](images/20_seasonality_heatmap.png)

### Product-Family Performance

![Product Performance](images/22_product_family_performance.png)

### Promotion Analysis

![Promotion Analysis](images/26_promotion_analysis.png)

### Correlation Analysis

![Correlation Heatmap](images/32_daily_correlation_heatmap.png)

### STL Seasonal Decomposition

![STL Decomposition](images/33_stl_decomposition.png)

### Autocorrelation Analysis

![ACF and PACF](images/36_acf_pacf_analysis.png)

### Intermittent Demand

![Intermittent Demand](images/39_intermittent_demand_analysis.png)

### Business Insights

Detailed data-driven findings are available in:

- [EDA Findings](docs/eda_findings.md)
- [Business Insights](reports/65_day3_business_insights.csv)
- [Feature Recommendations](reports/66_feature_engineering_recommendations.csv)

### Day 3 Validation

![Day 3 Validation](images/40_day3_validation_dashboard.png)

### Forecasting Preparation

Exploratory findings guide the selection of calendar
features, cyclical features, historical sales lags,
rolling statistics, promotions and supplementary
historical variables.

All target-derived features must respect the forecast
origin and the sixteen-day forecasting horizon.

Observational relationships are not interpreted as
causal effects.

## Day 4 – Time Series Feature Engineering

### Status: Completed

Developed a forecast-safe feature engineering pipeline
for the 16-day retail sales forecasting task.

### Implemented Features

- Store and product-family information
- Calendar and cyclical time features
- Promotional activity features
- Historical sales lag features
- Rolling means and standard deviations
- Historical observation counts
- Historical zero-sales proportions

### Feature Summary

| Feature Category | Count |
|---|---:|
| Store and family | 6 |
| Promotion | 3 |
| Calendar | 15 |
| Historical lags | 6 |
| Rolling statistics | 16 |
| Total Predictors | 46 |

### Forecasting Datasets

| Dataset | Records |
|---|---:|
| Development | 2,943,864 |
| Validation | 28,512 |
| Holdout | 28,512 |
| Future Forecast | 28,512 |

### Data Leakage Prevention

Historical sales features use observations at least
16 calendar days before the target date.

The development, validation, holdout and future partitions
remain chronologically separated.

### Feature Engineering Results

![Feature Distribution](images/41_feature_group_distribution.png)

![Sales Lag Availability](images/42_sales_lag_availability.png)

![Rolling Feature Availability](images/43_rolling_feature_availability.png)

### Documentation

- [Feature Engineering Documentation](docs/feature_engineering.md)
- [Feature Dictionary](reports/71_feature_dictionary.csv)
- [Leakage Tests](reports/78_feature_leakage_tests.csv)
- [Validation Report](reports/80_feature_validation_report.csv)
- [Day 4 Summary](reports/81_day4_summary.json)

## Day 5 – Baseline and Statistical Forecasting

### Status: Completed

Developed and evaluated seven forecasting benchmarks
using a fixed 16-day chronological validation window.

### Forecasting Models

| Model | Category |
|---|---|
| Naive | Simple |
| Seasonal Naive | Simple |
| 7-Day Moving Average | Simple |
| 28-Day Moving Average | Simple |
| Weekday Historical Average | Simple |
| Simple Exponential Smoothing | Statistical |
| Holt-Winters | Statistical |

### Evaluation

All forecasting methods are evaluated across
28,512 validation observations.

The primary model selection metric is RMSLE.

Additional metrics include MAE, RMSE, WAPE and
forecast bias.

### Results

Actual model performance and the selected baseline
are documented in the generated forecasting reports.

![RMSLE Comparison](images/45_baseline_rmsle_comparison.png)

![Actual vs Predicted Sales](images/47_baseline_actual_vs_predicted.png)

![Forecast Horizon Performance](images/48_forecast_horizon_performance.png)

### Documentation

- [Baseline Forecasting Documentation](docs/baseline_forecasting.md)
- [Model Comparison](reports/87_baseline_model_comparison.csv)
- [Forecasting Validation](reports/96_baseline_validation_report.csv)
- [Day 5 Summary](reports/97_day5_summary.json)

## Day 6 – Machine Learning Model Development

### Status: Completed

Developed three gradient boosting machine learning models
for multi-series retail sales forecasting.

### Models

- Histogram Gradient Boosting
- LightGBM
- CatBoost

### Feature Configuration

- 46 original predictors
- 6 categorical predictors
- 40 numerical predictors
- Logarithmic target transformation
- Training-only category mappings

### Model Evaluation

All models are evaluated on the same 28,512 chronological
validation observations and compared against the Day 5
winning forecasting benchmark.

### Results and Visualizations

![Machine Learning Comparison](images/51_ml_rmsle_comparison.png)

![Actual vs Predicted](images/53_ml_actual_vs_predicted.png)

![Feature Importance](images/55_ml_feature_importance.png)

### Documentation

- [Machine Learning Models](docs/machine_learning_models.md)
- [Model Comparison](reports/104_ml_model_comparison.csv)
- [Baseline Improvement](reports/105_ml_baseline_improvement.csv)
- [Feature Importance](reports/109_ml_feature_importance.csv)
- [Day 6 Summary](reports/112_day6_summary.json)

## Day 7 – Hyperparameter Tuning and Model Evaluation

### Status: Completed

Conducted chronological hyperparameter tuning for the
strongest machine learning model identified during Day 6.

### Tuning Configuration

| Component | Value |
|---|---:|
| Cross-validation folds | 3 |
| Candidate configurations | 3 |
| Tuning experiments | 9 |
| Forecast horizon | 16 days |
| Original predictors | 46 |

### Model Selection

The hyperparameter configuration is selected using mean
rolling-origin cross-validation RMSLE.

The selected model is compared with the Day 5 baseline
and Day 6 untuned machine learning model.

### Visualizations

![Cross-Validation RMSLE](images/57_tuning_cv_rmsle_comparison.png)

![Fold Performance](images/58_tuning_fold_performance.png)

![Validation Comparison](images/59_tuned_validation_comparison.png)

### Documentation

- [Hyperparameter Tuning Documentation](docs/hyperparameter_tuning.md)
- [Cross-Validation Results](reports/117_cv_candidate_summary.csv)
- [Selected Hyperparameters](reports/118_selected_hyperparameters.json)
- [Model Comparison](reports/119_validation_model_comparison.csv)
- [Model Selection Decision](reports/126_model_selection_decision.json)
- [Day 7 Summary](reports/128_day7_summary.json)

## Day 8 – Final Forecasting Model and Business Insights

### Completed Tasks

- Preserved the forecasting champion selected on Day 7.
- Evaluated the model on an independent 16-day holdout dataset.
- Retrained the selected machine learning configuration.
- Generated final sales forecasts for August 16–31, 2017.
- Produced 28,512 store-family-date forecasts.
- Generated a Kaggle-compatible submission file.
- Analyzed daily, store-level and product-family forecasts.
- Saved the final model and deployment metadata.
- Generated 16 reports and six visualizations.
- Validated forecasting and model persistence artifacts.

### Forecasting Configuration

| Parameter | Value |
|---|---:|
| Stores | 54 |
| Product families | 33 |
| Forecasting series | 1,782 |
| Input predictors | 46 |
| Forecast horizon | 16 days |
| Final forecast rows | 28,512 |
| Primary evaluation metric | RMSLE |

### Results

Actual independent holdout performance and business
forecasting insights are documented in:

- `reports/132_holdout_model_performance.csv`
- `reports/141_final_deployment_metadata.json`
- `reports/144_day8_summary.json`
- `docs/day8_forecasting_summary.md`

### Status

Day 8 – Completed.

## Day 9 – Streamlit Application and Deployment

An interactive retail sales forecasting dashboard was
developed using Streamlit.

### Application Features

- Executive sales forecasting overview
- Interactive store and product-family filters
- Forecast date selection
- Store-level forecasting insights
- Product-family forecasting insights
- Independent holdout model performance
- Downloadable CSV forecasting reports

### Application Configuration

| Parameter | Value |
|---|---:|
| Application pages | 6 |
| Stores | 54 |
| Product families | 33 |
| Forecasting series | 1,782 |
| Forecast days | 16 |
| Forecast records | 28,512 |
| Deployment framework | Streamlit |
| Forecast type | Fixed-origin point forecast |

### Deployment Documentation

- `docs/deployment_guide.md`
- `reports/157_day9_summary.json`
- `reports/158_day9_cloud_deployment.json`

## Technologies

Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn,
Plotly, Scikit-learn, Jupyter Notebook, Git and GitHub.

## Getting Started

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Download the original datasets from Kaggle and place
them inside `data/raw/`.

Open the first notebook:

`notebooks/01_data_understanding.ipynb`

## Author

Sanketh

Project 4 – Data Science and Machine Learning Portfolio

## Disclaimer

This project is intended for educational and portfolio
demonstration purposes. Forecasts should not be used
as guaranteed estimates of future retail demand.