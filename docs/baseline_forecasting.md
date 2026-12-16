# Baseline and Statistical Forecasting

## Overview

Day 5 establishes forecasting benchmarks for the
Retail Sales Forecasting project.

Seven forecasting methods are evaluated across
1,782 store-family time series.

## Forecasting Design

- Historical forecast origin: July 14, 2017
- Validation start: July 15, 2017
- Validation end: July 30, 2017
- Forecast horizon: 16 days
- Validation observations: 28,512

All forecasts are generated without updating the
models using actual validation sales.

## Forecasting Methods

1. Last observation naive forecasting
2. Weekly seasonal naive forecasting
3. Seven-day moving average
4. Twenty-eight-day moving average
5. Matching-weekday historical average
6. Simple exponential smoothing
7. Additive Holt-Winters forecasting

## Statistical Model Configuration

Simple exponential smoothing uses a fixed smoothing
coefficient of 0.20.

Holt-Winters incorporates additive trend and weekly
seasonality using the previous 364 calendar days.

Historical missing calendar observations are forward
filled for statistical model fitting.

Failed Holt-Winters fits use a documented seasonal
naive fallback.

Negative forecasts are clipped to zero.

## Evaluation Metrics

- MAE
- RMSE
- RMSLE
- WAPE
- Forecast bias

RMSLE is the primary model selection metric.

WAPE is undefined for groups where total actual
sales equal zero.

## Evaluation Results

The actual model performance comparison is available in:

reports/87_baseline_model_comparison.csv

The selected forecasting benchmark and its metrics are
recorded in:

reports/97_day5_summary.json

## Error Analysis

Forecasting performance is analyzed across:

- Forecast horizon days
- Stores
- Product families
- Zero-sales and positive-sales observations
- Total daily sales

## Leakage Prevention

The development dataset is the only source of
historical sales used to generate forecasts.

The holdout and future forecasting datasets are not
evaluated during Day 5.

## Next Stage

Machine learning models will use the Day 4 feature
schema and compare their validation performance against
the selected Day 5 baseline.