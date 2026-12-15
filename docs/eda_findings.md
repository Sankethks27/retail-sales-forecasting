# Exploratory Data Analysis – Retail Sales Forecasting

## Analysis scope
- Development observations: 2,943,864
- Dates: 2013-01-01 to 2017-07-14
- Validation and holdout targets excluded.

## Business insights
- **Demand:** 2,943,864 development observations
- **Weekly Seasonality:** Highest average daily sales: Sunday
- **Annual Seasonality:** Highest seasonal index: month 12.0
- **Store Performance:** Top store: 44
- **Product Performance:** Top family: GROCERY I
- **Sales Concentration:** Top five share: 78.66%
- **Zero Sales:** 31.62% zero sales
- **Seasonality Strength:** 0.6327
- **Trend Strength:** 0.8337
- **Unusual Demand:** 267 observed dates flagged

## Statistical findings
- Weekly seasonal strength: 0.6327
- Trend strength: 0.8337
- Diagnostic interpolated dates: 4

| Series | ADF statistic | P-value | Reject unit root |
|---|---:|---:|---|
| Original | -2.5314 | 0.108014 | False |
| Log1p | -2.4118 | 0.138432 | False |
| First Difference | -11.1729 | 2.6131e-20 | True |
| Weekly Seasonal Difference | -10.9723 | 7.82505e-20 | True |
| Log1p First Difference | -11.0543 | 4.99057e-20 | True |

## Feature recommendations
- **Calendar:** Day of week, month, quarter, week of year. Policy: Known future dates.
- **Cyclical:** Weekly and annual sine/cosine. Policy: Known future dates.
- **Sales Lags:** 1, 7, 14, 16, 21, 28, 56, 364 days. Policy: Origin-safe or recursive.
- **Rolling Statistics:** 7, 14, 28, 56-day mean and standard deviation. Policy: Available historical targets only.
- **Promotions:** Quantity and indicator. Policy: Known schedules only.
- **Store Metadata:** Store, city, state, type, cluster. Policy: Static metadata.
- **Product Family:** Categorical encoding. Policy: Known product information.
- **Holidays:** National, regional, local. Policy: Known events only.
- **Payday:** Mid-month and month-end. Policy: Known calendar.
- **Oil Prices:** Historical lags and rolling averages. Policy: Exclude future realized prices.
- **Transactions:** Historical store-level lags. Policy: Exclude future realized counts.
- **Demand History:** Zero-sales frequency and demand level. Policy: Historical observations only.

## Limitations
- Associations do not establish causality.
- Interpolation is diagnostic only.
- Aggregate patterns may differ from individual series.
- Future realized oil prices and transactions are unavailable.
- Historical conditions may change.

## Validation
- Checks passed: 31/31
- Status: Completed