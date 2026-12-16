# Changelog

All notable project changes will be documented in this file.

## [0.1.0] - 2026-12-15

### Added

- Initial professional project structure.
- Python virtual environment configuration.
- Core project dependencies.
- Dataset acquisition instructions.
- Historical sales data understanding notebook.
- Dataset inventory and schema validation.
- Data dictionary.
- Missing value analysis.
- Duplicate record analysis.
- Historical calendar gap analysis.
- Store-product forecasting series analysis.
- Target variable analysis.
- Promotion analysis.
- Dataset relationship validation.
- Initial sales visualizations.
- Day 1 validation dashboard.
- Machine-readable Day 1 summary report.
- Initial project README.

## [0.2.0] - Day 2

### Added

- Historical and future sales preprocessing.
- Raw dataset SHA-256 integrity validation.
- Calendar gap investigation.
- Zero-sales preservation.
- Store metadata standardization.
- Daily oil price preprocessing.
- Transferred holiday handling.
- Geographic holiday matching.
- Transaction coverage analysis.
- Validated supplementary dataset integration.
- Deterministic calendar features.
- Chronological development and evaluation partitions.
- Aggregated daily sales datasets.
- Parquet storage support.
- Memory optimization.
- Data leakage prevention documentation.
- Final preprocessing validation dashboard.
- Machine-readable Day 2 summary.

### Changed

- Project version updated to 0.2.0.
- Updated project dependencies with PyArrow.
- Updated README with preprocessing documentation.

## [0.3.0] - Day 3

### Added

- Development-only exploratory data analysis.
- Sales target distribution analysis.
- Historical sales trend analysis.
- Rolling average analysis.
- Monthly and yearly sales analysis.
- Weekly and annual seasonality analysis.
- Calendar seasonality heatmap.
- Store and product-family performance analysis.
- Product-family Pareto analysis.
- Geographical sales analysis.
- Store type and cluster analysis.
- Promotion and holiday analysis.
- Payday and weekend analysis.
- Oil price and transaction correlation analysis.
- Robust STL seasonal decomposition.
- Trend and seasonal strength estimation.
- Augmented Dickey-Fuller stationarity tests.
- First-order and seasonal differencing.
- Autocorrelation and partial autocorrelation.
- Unusual historical demand detection.
- Intermittent demand analysis.
- Automated business insight generation.
- Forecasting feature recommendations.
- Exploratory analysis documentation.
- Day 3 validation dashboard.
- Machine-readable Day 3 summary.

### Changed

- Project version updated to 0.3.0.
- Added Statsmodels to project dependencies.
- Updated README with exploratory analysis findings.

## Day 4 – Time Series Feature Engineering

### Added

- Forecast-safe feature engineering pipeline.
- Calendar and cyclical features.
- Promotional features.
- Store and product-family predictors.
- Six historical sales lag features.
- Sixteen historical rolling statistics.
- Four chronological machine learning datasets.
- Feature dictionary and data type documentation.
- Historical feature missingness analysis.
- Forecast cutoff validation.
- Synthetic feature engineering tests.
- Forecast-origin leakage tests.
- Thirteen reports and four visualization outputs.

### Improved

- Calendar-aware historical sales alignment.
- Distinction between missing observations and zero sales.
- Memory-efficient processing through store-level batches.
- Reproducible forecasting feature schema.

## Day 5 – Baseline and Statistical Forecasting

### Added

- Five simple forecasting benchmarks.
- Simple exponential smoothing forecasting.
- Holt-Winters additive statistical forecasting.
- Fixed-origin 16-day validation forecasts.
- RMSLE, MAE, RMSE, WAPE and bias evaluation.
- Forecasting model ranking.
- Store and product-family error analysis.
- Forecast horizon performance evaluation.
- Zero-sales and positive-sales performance analysis.
- Statistical model fit diagnostics.
- Six forecasting visualizations.
- Sixteen forecasting reports.
- Two local forecasting artifacts.

### Improved

- Chronological forecasting evaluation.
- Transparent handling of statistical model failures.
- Forecasting benchmark reproducibility.
- Prevention of negative sales predictions.

## Day 6 – Machine Learning Model Development

### Added

- Histogram Gradient Boosting forecasting.
- LightGBM forecasting.
- CatBoost forecasting.
- Training-only categorical mappings.
- Logarithmic target transformation.
- Fixed-origin chronological validation.
- Day 5 baseline performance comparison.
- Forecast horizon and segment error analysis.
- Permutation feature importance.
- Three trained machine learning model bundles.
- One local validation forecast artifact.
- Fifteen machine learning reports.
- Six visualization outputs.

### Improved

- Forecasting model reproducibility.
- Memory-conscious model training.
- Model artifact validation.
- Predictor schema consistency.

## Day 7 – Hyperparameter Tuning and Model Evaluation

### Added

- Automatic selection of the Day 6 machine learning candidate.
- Three chronological rolling-origin validation folds.
- Three model-specific hyperparameter configurations.
- Nine controlled hyperparameter tuning experiments.
- Fold-specific categorical preprocessing.
- Cross-validation score and runtime comparison.
- Selected configuration refitting.
- Baseline, untuned and tuned model comparison.
- Forecast horizon, store and product family evaluation.
- Model selection decision for Day 8.
- Sixteen reports and six visualization outputs.
- Three local forecasting and model artifacts.

### Improved

- Chronological model selection.
- Hyperparameter reproducibility.
- Independent forecasting evaluation.
- Preservation of the strongest existing model.

## Day 8 – Final Forecasting Model and Business Insights

### Added

- Independent chronological holdout evaluation.
- Final forecasting model refit.
- Sixteen-day retail sales forecasts.
- Kaggle-compatible submission file.
- Store and product-family forecasting reports.
- Six business and evaluation visualizations.
- Final model persistence and deployment metadata.
- Automated artifact and forecasting validation.

### Completed

Day 8 – Final Forecasting Model and Business Insights.

## Day 9 – Streamlit Application and Cloud Deployment

### Added

- Six-page interactive Streamlit dashboard.
- Sales forecast exploration with interactive filters.
- Store-level and product-family insights.
- Model performance visualization.
- Downloadable forecast reports.
- Automated application page and interaction tests.
- Lightweight deployment assets.
- Application deployment documentation.
- Cloud deployment verification script.

<!-- day10-final-completion -->
## Day 10 – Project Completion and Portfolio Documentation (v1.0.0)
- Reproduced actual independent holdout results.
- Validated final forecasts, submission and dashboard artifacts.
- Generated model card, executive summary, reproducibility guide and portfolio material.
- Prepared release notes and final README.
- Deployment: Streamlit Community Cloud (user-verified on Day 9).
<!-- /day10-final-completion -->
