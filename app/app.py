
"""Fixed-origin retail forecast dashboard; no retraining or model loading."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Retail Sales Forecasting", page_icon="📊", layout="wide")
ASSETS = Path(__file__).resolve().parent / "assets"
PAGES = ["Overview", "Forecast Explorer", "Store Insights", "Product Family Insights",
         "Model Performance", "About & Downloads"]

@st.cache_data
def load_assets():
    f = pd.read_csv(ASSETS / "forecast.csv", dtype={"family": str}, parse_dates=["date"])
    p = pd.read_csv(ASSETS / "holdout_performance.csv")
    h = pd.read_csv(ASSETS / "holdout_horizon.csv")
    m = json.loads((ASSETS / "metadata.json").read_text(encoding="utf-8"))
    if list(f.columns) != ["date", "store_nbr", "family", "predicted_sales"]:
        raise ValueError("Unexpected forecast schema")
    if len(f) != m["forecast_rows"] or f.duplicated(["date", "store_nbr", "family"]).any():
        raise ValueError("Forecast size or keys are invalid")
    if not np.isfinite(f["predicted_sales"]).all() or f["predicted_sales"].lt(0).any():
        raise ValueError("Invalid sales forecasts")
    if f["date"].min().strftime("%Y-%m-%d") != m["forecast_start"] or f["date"].max().strftime("%Y-%m-%d") != m["forecast_end"]:
        raise ValueError("Forecast dates do not match metadata")
    if p["method"].eq("champion").sum() != 1:
        raise ValueError("Champion performance missing or duplicated")
    return f, p, h, m

try:
    forecast, performance, horizon, meta = load_assets()
except Exception as exc:
    st.error(f"Dashboard assets could not be loaded: {exc}")
    st.stop()

def quantity(x):
    return f"{float(x):,.2f}"

def aggregate(frame, key):
    return frame.groupby(key, as_index=False, observed=True)["predicted_sales"].sum()

def daily_chart(frame):
    daily = aggregate(frame, "date").sort_values("date")
    st.line_chart(daily.set_index("date")[["predicted_sales"]])
    return daily

def ranking(frame, key, n=10):
    return aggregate(frame, key).sort_values("predicted_sales", ascending=False).head(n)

def show_ranking(frame, key, label):
    r = ranking(frame, key).copy()
    r[label] = r[key].astype(str)
    st.bar_chart(r.set_index(label)[["predicted_sales"]])
    st.dataframe(r[[key, "predicted_sales"]], hide_index=True)

def csv_bytes(frame):
    return frame.to_csv(index=False, date_format="%Y-%m-%d").encode("utf-8")

with st.sidebar:
    st.title("Retail Sales Forecasting")
    page = st.radio("Navigate", PAGES, key="navigation")
    st.divider()
    st.caption("Historical forecast window")
    st.write("16–31 August 2017")
    st.caption("Forecasting champion")
    st.write(meta["champion_model_name"])

st.title(page)
st.caption("Corporación Favorita • fixed-origin sales quantity forecasts • August 2017")

if page == "Overview":
    a,b,c,d = st.columns(4)
    a.metric("Forecast sales quantity", quantity(forecast["predicted_sales"].sum()))
    b.metric("Stores", f"{forecast['store_nbr'].nunique():,}")
    c.metric("Product families", f"{forecast['family'].nunique():,}")
    d.metric("Forecast days", f"{forecast['date'].nunique():,}")
    st.subheader("Daily sales forecast")
    daily = daily_chart(forecast)
    st.caption("Point forecasts only. Actual future sales are unavailable.")
    left,right = st.columns(2)
    with left:
        st.subheader("Top product families")
        show_ranking(forecast, "family", "Family")
    with right:
        st.subheader("Top stores")
        show_ranking(forecast, "store_nbr", "Store")
    st.info(f"Selected on July validation: {meta['champion_model_name']}. Independent holdout RMSLE: {meta['holdout_metrics']['RMSLE']:.6f}.")

elif page == "Forecast Explorer":
    stores = ["All stores"] + [str(x) for x in sorted(forecast["store_nbr"].unique())]
    families = ["All families"] + sorted(forecast["family"].unique().tolist())
    dates = sorted(forecast["date"].dt.strftime("%Y-%m-%d").unique().tolist())
    a,b,c,d = st.columns(4)
    store = a.selectbox("Store", stores, key="explorer_store")
    family = b.selectbox("Product family", families, key="explorer_family")
    start = c.selectbox("Start date", dates, key="explorer_start")
    end = d.selectbox("End date", dates, index=len(dates)-1, key="explorer_end")
    if start > end:
        st.warning("Choose an end date on or after the start date.")
    else:
        subset = forecast.loc[forecast["date"].between(pd.Timestamp(start), pd.Timestamp(end))].copy()
        if store != "All stores":
            subset = subset.loc[subset["store_nbr"].eq(int(store))]
        if family != "All families":
            subset = subset.loc[subset["family"].eq(family)]
        a,b = st.columns(2)
        a.metric("Filtered forecast quantity", quantity(subset["predicted_sales"].sum()))
        b.metric("Forecast records", f"{len(subset):,}")
        st.subheader("Filtered daily forecast")
        daily_chart(subset)
        st.dataframe(subset.sort_values(["date","store_nbr","family"]), hide_index=True)
        st.download_button("Download filtered forecasts (CSV)", csv_bytes(subset),
                           file_name="filtered_retail_forecasts.csv", mime="text/csv")

elif page == "Store Insights":
    st.subheader("Highest forecast sales quantities by store")
    show_ranking(forecast, "store_nbr", "Store")
    store = st.selectbox("Select a store", sorted(forecast["store_nbr"].unique().tolist()), key="detail_store")
    selected = forecast.loc[forecast["store_nbr"].eq(store)]
    a,b = st.columns(2)
    a.metric("Store forecast quantity", quantity(selected["predicted_sales"].sum()))
    b.metric("Product families", str(selected["family"].nunique()))
    st.subheader(f"Store {store} daily forecast")
    daily_chart(selected)
    st.subheader("Top product families at this store")
    show_ranking(selected, "family", "Family")

elif page == "Product Family Insights":
    st.subheader("Highest forecast sales quantities by product family")
    show_ranking(forecast, "family", "Family")
    family = st.selectbox("Select a product family", sorted(forecast["family"].unique().tolist()), key="detail_family")
    selected = forecast.loc[forecast["family"].eq(family)]
    a,b = st.columns(2)
    a.metric("Family forecast quantity", quantity(selected["predicted_sales"].sum()))
    b.metric("Stores", str(selected["store_nbr"].nunique()))
    st.subheader(f"{family} daily forecast")
    daily_chart(selected)
    st.subheader("Top stores for this product family")
    show_ranking(selected, "store_nbr", "Store")

elif page == "Model Performance":
    st.caption("Independent holdout: July 31–August 15, 2017. Lower RMSLE is better.")
    champion = performance.loc[performance["method"].eq("champion")].iloc[0]
    a,b,c,d = st.columns(4)
    a.metric("Holdout RMSLE", f"{champion['RMSLE']:.6f}")
    b.metric("Holdout MAE", f"{champion['MAE']:.3f}")
    c.metric("Holdout RMSE", f"{champion['RMSE']:.3f}")
    d.metric("Holdout WAPE", f"{champion['WAPE']:.2f}%")
    st.subheader("Holdout comparison")
    st.bar_chart(performance.set_index("method")[["RMSLE"]])
    st.dataframe(performance, hide_index=True)
    st.caption("The champion row repeats the selected method; the independent holdout did not change the Day 7 decision.")
    st.subheader("RMSLE by horizon day")
    st.line_chart(horizon.pivot(index="horizon_day", columns="method", values="RMSLE"))
    st.write(f"July validation RMSLE of the locked champion: {meta['validation_RMSLE']:.6f}")
    st.info("Future competition targets are unavailable; no future accuracy or calibrated prediction intervals are claimed.")

else:
    st.subheader("Project methodology")
    st.write("Fixed-origin retail time series forecasts based on historical competition data. The dashboard reads precomputed point forecasts and does not retrain or predict arbitrary dates.")
    st.table(pd.DataFrame([
        ["Champion", meta["champion_model_name"]],
        ["Selected variant", meta["champion_variant"]],
        ["Selected ML reference", meta["selected_ml_model"]],
        ["Training period", f"{meta['training_start']} through {meta['training_end']}"],
        ["Forecast window", f"{meta['forecast_start']} through {meta['forecast_end']}"],
        ["Forecast records", f"{meta['forecast_rows']:,}"],
        ["Input predictors", str(meta["predictors"])],
        ["Target", "Sales quantity (not currency)"],
    ], columns=["Field","Value"]))
    st.subheader("Download")
    st.download_button("Download daily forecast totals (CSV)", csv_bytes(aggregate(forecast,"date")),
                       file_name="daily_sales_forecast.csv", mime="text/csv")
    st.download_button("Download holdout metrics (CSV)", csv_bytes(performance),
                       file_name="holdout_model_performance.csv", mime="text/csv")
    st.subheader("Limitations")
    st.write("Historical dataset dates, point estimates only, no current-market validation, no guaranteed demand or revenue, no arbitrary-date prediction. Use for education and relative planning exploration.")
    st.markdown("[Dataset and competition source](https://www.kaggle.com/competitions/store-sales-time-series-forecasting)")
