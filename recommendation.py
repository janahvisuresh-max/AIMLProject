import streamlit as st

def show_recommendation(df):

    st.title("💡 AI Investment Recommendation")

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        st.error("No numeric column found.")
        return

    price_col = st.selectbox(
        "Select Price Column",
        numeric_cols
    )

    latest_price = df[price_col].iloc[-1]

    ma5 = df[price_col].rolling(5).mean().iloc[-1]
    ma20 = df[price_col].rolling(20).mean().iloc[-1]

    change = ((latest_price - ma20) / ma20) * 100

    st.subheader("Market Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric("Latest Price", f"{latest_price:.2f}")
    c2.metric("MA5", f"{ma5:.2f}")
    c3.metric("MA20", f"{ma20:.2f}")

    st.markdown("---")

    if latest_price > ma5 and ma5 > ma20:

        st.success("🟢 BUY Recommendation")

        st.write("""
The short-term trend is stronger than the long-term trend.

• Price is above MA5.

• MA5 is above MA20.

This indicates an upward momentum.
""")

    elif latest_price < ma5 and ma5 < ma20:

        st.error("🔴 SELL Recommendation")

        st.write("""
The market is in a downward trend.

• Price is below MA5.

• MA5 is below MA20.

Selling or avoiding new positions may be considered.
""")

    else:

        st.warning("🟡 HOLD Recommendation")

        st.write("""
The market is currently moving sideways.

Waiting for a clearer trend may be a better option.
""")

    st.markdown("---")

    st.subheader("Trend Strength")

    st.progress(min(abs(change) / 20, 1.0))

    st.write(f"Trend Strength : **{abs(change):.2f}%**")