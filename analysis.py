import streamlit as st
import pandas as pd

def show_analysis(df):

    st.title("📊 Data Analysis Dashboard")

    st.markdown("---")

    # Show Dataset
    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.markdown("---")

    # Rows and Columns
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Total Rows", df.shape[0])

    with col2:
        st.metric("Total Columns", df.shape[1])

    st.markdown("---")

    # Select numeric column
    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) > 0:

        price_col = st.selectbox(
            "Select Price Column",
            numeric_cols
        )

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Highest Price", round(df[price_col].max(),2))

        with col2:
            st.metric("Lowest Price", round(df[price_col].min(),2))

        with col3:
            st.metric("Average Price", round(df[price_col].mean(),2))

    st.markdown("---")

    # Missing Values
    st.subheader("Missing Values")

    st.write(df.isnull().sum())

    st.markdown("---")

    # Dataset Information
    st.subheader("Column Data Types")

    st.write(df.dtypes)

    # Date Range
    if "Date" in df.columns:

        st.markdown("---")

        st.subheader("Date Range")

        st.write("Start Date :", df["Date"].min())

        st.write("End Date :", df["Date"].max())