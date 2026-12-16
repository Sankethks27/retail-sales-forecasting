# Feature Engineering – Retail Sales Forecasting

## Overview

Day 4 transforms cleaned retail sales observations into
machine-learning-ready forecasting datasets.

The forecasting granularity is store, product family
and calendar day.

## Forecast Horizon

The project uses a 16-day forecasting horizon across
1,782 store-family time series.

## Feature Categories

| Category | Predictors |
|---|---:|
| Store and family information | 6 |
| Promotion features | 3 |
| Calendar and cyclical features | 15 |
| Sales lag features | 6 |
| Rolling historical statistics | 16 |
| Total | 46 |

## Calendar Features

Calendar features capture weekly seasonality, monthly
patterns, annual seasonality, weekends, month boundaries
and payday-related purchasing behavior.

Weekly and yearly cyclical patterns are represented using
sine and cosine transformations.

## Lag Features

Sales lags are calculated using 16, 21, 28, 56, 84 and
364 calendar days.

A continuous daily calendar is used to prevent missing
dates from changing lag alignment.

## Rolling Features

Historical rolling features use windows of 7, 14, 28
and 56 calendar days.

The calculated statistics include:

- Mean
- Standard deviation
- Number of observed sales records
- Proportion of observed zero-sales records

## Data Leakage Prevention

All sales-derived features are delayed by at least
16 calendar days.

Forecast features must not use actual sales from within
their corresponding prediction window.

Validation, holdout and future forecasting partitions
are preserved chronologically.

Synthetic tests and forecast-origin perturbation tests
are used to validate historical feature alignment.

## Missing Values

Missing historical observations remain missing.

Observed zero sales are treated as valid values rather
than missing observations.

Learned imputation and categorical encoding are deferred
to the model development stage.

## External Variable Availability

Future oil prices and store transaction counts are excluded
from the initial feature schema.

Holiday and event indicators are deferred until their
point-in-time availability can be established.

Promotion features assume the relevant promotional
information is known at forecast time.

## Generated Datasets

- development_features.parquet
- validation_features.parquet
- holdout_features.parquet
- future_features.parquet

## Feature Documentation

The complete feature dictionary is available in:

reports/71_feature_dictionary.csv

Feature validation results are available in:

reports/80_feature_validation_report.csv

The Day 4 configuration and completion summary are
available in:

reports/81_day4_summary.json

## Next Stage

Day 5 introduces baseline and statistical forecasting
models for chronological performance comparison.