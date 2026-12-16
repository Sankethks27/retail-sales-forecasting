# Retail Sales Forecasting – Deployment Guide

## Overview
Six-page Streamlit dashboard for the historical August 16–31, 2017 forecast period.
Champion: lightgbm (day7_tuned).
Independent holdout RMSLE: 0.406670.
Forecast records: 28,512. Sales quantities are not revenue.

## Local deployment
From the project root, activate .venv and run:
    python -m streamlit run app/app.py
Verify all six pages, filter a store and family, select a one-day period, and test downloads.
The app reads four CSV/JSON assets and does not load model binaries.

## Cloud deployment
Review the competition terms and confirm permission to share the derived point forecasts and evaluation statistics.
Do not publish the raw training data, submission IDs, raw sales, credentials or model binaries.
Stage app/app.py, app/requirements.txt and exactly the four permitted app/assets files. Review Git status before pushing.
From https://share.streamlit.io create a new app with your actual GitHub repository, main branch and app/app.py entrypoint.
Choose Python 3.14 if available and compatible with the pinned dependencies.
Test the live dashboard, filters and downloads, then run:
    python scripts/record_day9_deployment.py
Enter the actual HTTPS application URL and confirm manual verification. Save a screenshot of the successful live app.

## Limitations
Historical dataset period only; no arbitrary-date inference, future actuals, revenue guarantees or calibrated prediction intervals.
