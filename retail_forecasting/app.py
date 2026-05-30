import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from preprocessing import load_data, preprocess_data
from model import train_arima, forecast

st.set_page_config(page_title="Retail Sales Forecasting", layout="wide")

st.title("📈 Time Series Forecasting for Retail Sales Prediction")

# Upload CSV
uploaded_file = st.file_uploader(
    "Upload Retail Sales CSV File",
    type=["csv"]
)

if uploaded_file:

    # Load and preprocess
    df = load_data(uploaded_file)
    df = preprocess_data(df)

    st.subheader("Historical Sales Data")
    st.dataframe(df)

    # Historical sales chart
    st.subheader("Historical Sales Trend")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(df.index, df["Sales"], color="blue", label="Actual Sales")
    ax.set_xlabel("Date")
    ax.set_ylabel("Sales")
    ax.legend()
    ax.grid(True)

    st.pyplot(fig)

    # Forecast days
    days = st.slider(
        "Select Forecast Duration (Days)",
        min_value=7,
        max_value=90,
        value=30
    )

    if st.button("Generate Forecast"):

        st.info("Training ARIMA model...")

        # Train model
        model_fit = train_arima(df["Sales"])

        # Forecast
        future = forecast(model_fit, steps=days)

        st.success("Forecast generated successfully!")

        # Future dates
        future_dates = pd.date_range(
            start=df.index[-1] + pd.Timedelta(days=1),
            periods=days,
            freq="D"
        )

        forecast_df = pd.DataFrame({
            "Date": future_dates,
            "Forecasted Sales": future
        })

        st.subheader("Forecast Results")
        st.dataframe(forecast_df)

        # Combined graph
        st.subheader("Retail Sales Forecast")

        fig, ax = plt.subplots(figsize=(12, 6))

        ax.plot(
            df.index,
            df["Sales"],
            color="blue",
            linewidth=2,
            label="Actual Sales"
        )

        ax.plot(
            future_dates,
            future,
            color="red",
            linestyle="--",
            linewidth=2,
            label="Forecasted Sales"
        )

        ax.set_title("Retail Sales Forecast")
        ax.set_xlabel("Date")
        ax.set_ylabel("Sales")
        ax.legend()
        ax.grid(True)

        st.pyplot(fig)