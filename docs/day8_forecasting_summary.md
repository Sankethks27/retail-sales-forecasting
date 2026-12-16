# Day 8 – Final Forecasting and Business Insights

## Method
Day 7 champion: lightgbm (day7_tuned). No holdout-based reselection.
Independent holdout: July 31–August 15, 2017. Final fit uses observations through August 15.

## Independent holdout performance
| Metric | Champion |
|---|---:|
| RMSLE | 0.406670 |
| MAE | 67.739936 |
| RMSE | 231.650000 |
| WAPE (%) | 14.5009 |
| Bias (%) | 3.8870 |

## Future forecast
August 16–31, 2017; 28,512 store-family-date forecasts across 54 stores and 33 product families.
Total forecast sales quantity: 12,177,472.18.
Highest predicted family: GROCERY I.
Highest predicted store: 44.0.
These forecasts can support relative inventory planning priorities, but are not observed revenue, guaranteed demand, or present-day sales. No calibrated prediction intervals or future accuracy are available.

## Artifacts
See reports 129–144, six charts 63–68, and the local final forecast and submission files.
Validation: 141/141 checks passed.
