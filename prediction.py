import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from xgboost import XGBRegressor


def show_prediction(df):

    st.title("🤖 XGBoost Stock Price Prediction")

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) == 0:
        st.error("No numeric column found.")
        return

    price_col = st.selectbox("Select Price Column", numeric_cols)

    if st.button("Train & Predict"):

        data = df[[price_col]].copy()

        # ==========================
        # Feature Engineering
        # ==========================

        for i in range(1, 21):
            data[f"Lag{i}"] = data[price_col].shift(i)

        data["MA5"] = data[price_col].rolling(5).mean()
        data["MA10"] = data[price_col].rolling(10).mean()
        data["MA20"] = data[price_col].rolling(20).mean()

        data["EMA10"] = data[price_col].ewm(span=10).mean()

        data["Diff"] = data[price_col].diff()

        data["STD10"] = data[price_col].rolling(10).std()

        data.dropna(inplace=True)

        # ==========================
        # Prepare Data
        # ==========================

        X = data.drop(price_col, axis=1)
        y = data[price_col]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.10,
            shuffle=False
        )

        # ==========================
        # Scale Features
        # ==========================

        scaler = StandardScaler()

        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)

        # ==========================
        # XGBoost Model
        # ==========================

        model = XGBRegressor(
            objective="reg:squarederror",
            n_estimators=1500,
            learning_rate=0.01,
            max_depth=8,
            min_child_weight=1,
            subsample=0.8,
            colsample_bytree=0.8,
            gamma=0,
            reg_alpha=0.1,
            reg_lambda=1,
            random_state=42
        )

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)

        # ==========================
        # Metrics
        # ==========================

        mae = mean_absolute_error(y_test, predictions)
        rmse = mean_squared_error(y_test, predictions) ** 0.5
        r2 = r2_score(y_test, predictions)

        st.subheader("📊 Model Performance")

        c1, c2, c3 = st.columns(3)

        c1.metric("MAE", f"{mae:.2f}")
        c2.metric("RMSE", f"{rmse:.2f}")
        c3.metric("R² Score", f"{r2:.4f}")

        # ==========================
        # Prediction Table
        # ==========================

        result = pd.DataFrame({
            "Actual Price": y_test.values,
            "Predicted Price": predictions
        })

        st.subheader("Prediction Results")
        st.dataframe(result)

        # ==========================
        # Graph
        # ==========================

        fig, ax = plt.subplots(figsize=(14,6))

        ax.plot(
            result["Actual Price"].values,
            label="Actual",
            linewidth=2
        )

        ax.plot(
            result["Predicted Price"].values,
            label="Predicted",
            linewidth=2
        )

        ax.set_title("Actual vs Predicted Stock Prices")
        ax.set_xlabel("Test Samples")
        ax.set_ylabel("Stock Price")
        ax.grid(True)
        ax.legend()

        st.pyplot(fig)

        # ==========================
        # Next Day Prediction
        # ==========================

        last_row = scaler.transform(X.iloc[-1:].values)

        next_price = model.predict(last_row)[0]

        st.success(f"📈 Predicted Next Day Price : ₹ {next_price:.2f}")