import streamlit as st

def show_assistant(df):

    st.title("💬 AI Financial Assistant")

    if df is None:
        st.warning("Please upload a dataset first.")
        return

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        st.error("No numeric columns found.")
        return

    price_col = st.selectbox(
        "Select Price Column",
        numeric_cols
    )

    question = st.text_input(
        "Ask me anything about your stock dataset..."
    )

    if st.button("Ask AI"):

        q = question.lower()

        if "highest" in q or "maximum" in q:

            st.success(
                f"Highest Stock Price : ₹ {df[price_col].max():.2f}"
            )

        elif "lowest" in q or "minimum" in q:

            st.success(
                f"Lowest Stock Price : ₹ {df[price_col].min():.2f}"
            )

        elif "average" in q or "mean" in q:

            st.success(
                f"Average Price : ₹ {df[price_col].mean():.2f}"
            )

        elif "rows" in q:

            st.success(
                f"Dataset contains {df.shape[0]} rows."
            )

        elif "columns" in q:

            st.success(
                f"Dataset contains {df.shape[1]} columns."
            )

        elif "latest" in q or "last price" in q:

            st.success(
                f"Latest Price : ₹ {df[price_col].iloc[-1]:.2f}"
            )

        elif "buy" in q:

            ma5 = df[price_col].rolling(5).mean().iloc[-1]
            ma20 = df[price_col].rolling(20).mean().iloc[-1]
            latest = df[price_col].iloc[-1]

            if latest > ma5 > ma20:
                st.success("🟢 BUY Recommendation")
            elif latest < ma5 < ma20:
                st.error("🔴 SELL Recommendation")
            else:
                st.warning("🟡 HOLD Recommendation")

        elif "predict" in q:

            st.info(
                "Please open the Prediction module to predict future prices."
            )

        else:

            st.warning("I couldn't understand the question.")