# Hyperparameter Tuning – Retail Sales Forecasting

## Overview

Day 7 evaluates alternative hyperparameter configurations
for the strongest Day 6 machine learning model.

## Cross-Validation Strategy

Three rolling-origin forecasting folds are constructed
entirely within the development dataset.

Each fold contains a 365-calendar-day training window
and a 16-day forecasting validation period.

## Search Configurations

- Original Day 6 configuration
- Stronger regularization
- Expanded model capacity

Three configurations are evaluated on three folds,
producing nine tuning experiments.

## Model Selection

The hyperparameter configuration with the lowest mean
cross-validation RMSLE is selected.

The selected configuration is then refitted on the
original Day 6 training window.

## Validation Comparison

The refitted model is evaluated against:

- The Day 5 forecasting baseline
- The original Day 6 machine learning model

The stronger existing machine learning model is retained
if the tuned configuration does not improve validation
performance.

## Leakage Prevention

All categorical mappings are fitted independently
within the respective training partitions.

Forecasting features retain the 16-day history delay.

The holdout and future forecasting partitions remain
unavailable during model selection.

## Results

Cross-validation results:

reports/117_cv_candidate_summary.csv

Validation comparison:

reports/119_validation_model_comparison.csv

Selected hyperparameters:

reports/118_selected_hyperparameters.json

Model selection decision:

reports/126_model_selection_decision.json

## Next Stage

Day 8 evaluates the selected forecasting approach on the
reserved holdout and prepares the final forecasting model
and business insights.