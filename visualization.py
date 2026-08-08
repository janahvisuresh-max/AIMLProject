import pandas as pd
import plotly.express as px
import streamlit as st


def show_visualization(df):

    st.title("📈 Stock Market Visualization")

    st.markdown("---")

    # 1. Properly set x_axis without coercing integers into 1970 dates
    if "Date" in df.columns:
        # Check if Date contains strings or actual dates vs raw numbers
        if pd.api.types.is_numeric_dtype(df["Date"]):
            x_axis = df["Date"]  # Keep as plain numbers (0, 1, 2...)
        else:
            # Try parsing strings, but revert to numbers if it creates all NaT/epoch dates
            parsed_dates = pd.to_datetime(df["Date"], errors="coerce")
            if parsed_dates.notna().sum() > 0:
                df["Date_Parsed"] = parsed_dates
                x_axis = "Date_Parsed"
            else:
                x_axis = df.index
    else:
        x_axis = df.index

    # 2. Filter out non-price numeric columns from the dropdown choices
    numeric_cols = df.select_dtypes(include="number").columns
    price_options = [
        col
        for col in numeric_cols
        if col.lower()
        not in ["date", "date_parsed", "unnamed: 0", "index", "id"]
    ]

    if not price_options:
        st.error("No numeric price columns found.")
        return

    price_col = st.selectbox("Select Price Column", price_options)

    # 3. Plot Trends using explicit x axis data
    st.subheader("📈 Stock Price Trend")

    fig = px.line(
        df, x=x_axis, y=price_col, title="Stock Price Trend", labels={"x": "Index / Date"}
    )

    st.plotly_chart(fig, use_container_width=True)

    # 4. Moving Average
    st.subheader("📊 Moving Average")

    df_ma = df.copy()
    df_ma["MA5"] = df_ma[price_col].rolling(5).mean()
    df_ma["MA10"] = df_ma[price_col].rolling(10).mean()

    fig2 = px.line(
        df_ma,
        x=x_axis,
        y=[price_col, "MA5", "MA10"],
        title="Price vs Moving Average",
        labels={"x": "Index / Date"},
    )

    st.plotly_chart(fig2, use_container_width=True)

    # 5. Price Distribution
    st.subheader("📉 Price Distribution")

    fig3 = px.histogram(
        df, x=price_col, nbins=30, title=f"Distribution of {price_col}"
    )

    st.plotly_chart(fig3, use_container_width=True)