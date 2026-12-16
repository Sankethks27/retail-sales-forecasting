# Interview Preparation – Retail Sales Forecasting

1. **Why use a chronological split?** Random splitting can expose future information. Chronological validation approximates the actual forecasting scenario.
2. **Why RMSLE?** Kaggle uses log-scale squared errors. It reduces the domination of large quantities relative to raw-scale RMSE and handles zero sales via log1p.
3. **What was the final champion?** lightgbm (day7_tuned), selected before holdout evaluation.
4. **How did it perform?** Independent holdout RMSLE 0.406670, MAE 67.7399, RMSE 231.6500. The 28,512 future labels are unavailable, so future accuracy is not claimed.
5. **How was leakage prevented?** Forecast horizons are fixed at 16 days. Sales lags and rolling inputs have history cutoff no later than forecast origin; no unknown future oil or transactions were used.
6. **Why compare statistical baselines?** Simple seasonal and moving-average methods provide a credible performance benchmark. A stronger baseline is allowed to remain champion.
7. **Why log-transform target?** The ML model learns log1p(sales); inverse predictions are clipped nonnegative and restored with expm1.
8. **Why not change the model after holdout testing?** A holdout is for independent evaluation, not repeated model selection. Changing it would undermine the independent performance claim.
9. **How was the final model refit?** After scoring, observed holdout history becomes eligible for the production fit through August 15; the selected method and parameters are unchanged.
10. **How does deployment work?** The six-page Streamlit dashboard reads compact precomputed forecast and evaluation assets, not raw training data or a live inference model.
11. **What are the business uses?** Explore relative sales-volume priorities by store, date and family; do not interpret quantities as revenue or guarantee demand.
12. **What improvements would you make?** External-period evaluation, newer authorized data, drift monitoring, calibrated uncertainty and inventory constraints.
