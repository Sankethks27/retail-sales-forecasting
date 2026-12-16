# Machine Learning Models – Retail Sales Forecasting

## Overview

Day 6 develops three machine learning forecasting models
using the existing forecast-safe feature engineering pipeline.

## Models

- Histogram Gradient Boosting Regressor
- LightGBM Regressor
- CatBoost Regressor

## Training Configuration

The initial models use the most recent 365 calendar
days of the development dataset.

The training period is July 15, 2016 to July 14, 2017.

All models use the same 46 predictors and chronological
16-day validation dataset.

## Feature Preparation

Categorical mappings are learned exclusively from
the development training observations.

Numerical missing values are preserved for native
handling by tree-based models.

## Target Transformation

The models are trained on log-transformed sales.

Predictions are transformed back to the original
sales scale and constrained to non-negative values.

## Evaluation

The primary evaluation metric is RMSLE.

Additional metrics include MAE, RMSE, WAPE and
percentage forecast bias.

All machine learning models are compared against
the selected Day 5 forecasting baseline.

## Model Persistence

Each fitted model is saved with its predictor schema,
category mappings, target transformation and initial
hyperparameter configuration.

## Explainability

Permutation feature importance is calculated for
the highest-performing machine learning candidate.

Feature importance measures predictive reliance
and does not establish causal relationships.

## Results

Actual model comparison results are recorded in:

reports/104_ml_model_comparison.csv

The selected machine learning candidate and
validation results are recorded in:

reports/112_day6_summary.json

## Leakage Prevention

The holdout and future datasets are not evaluated
during Day 6.

The validation dataset is used only to compare the
fixed initial model configurations.

## Next Stage

Day 7 introduces chronological hyperparameter
tuning and advanced model evaluation.