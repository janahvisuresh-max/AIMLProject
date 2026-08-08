import streamlit as st
import pandas as pd
from analysis import show_analysis
from visualization import show_visualization
from prediction import show_prediction
from recommendation import show_recommendation
from assistant import show_assistant
# Page Configuration
st.set_page_config(
    page_title="AI Financial Assistant",
    page_icon="📈",
    layout="wide"
)

# Sidebar
st.sidebar.title("📊 Navigation")
option = st.sidebar.selectbox(
    "Choose Module",
    [
        "🏠 Home",
        "📂 Upload Dataset",
        "📊 Data Analysis",
        "📈 Visualization",
        "🤖 Prediction",
        "💡 Recommendation",
        "💬 AI Assistant"
    ]
)

# Home Page
if option == "🏠 Home":

    st.title("📈 AI Financial Assistant")

    st.subheader("Machine Learning Based Stock Market Analysis and Prediction")

    st.markdown("---")

    st.write("""
Welcome to the **AI Financial Assistant**.

This application helps users:

✅ Analyze stock market datasets

✅ Visualize stock price trends

✅ Predict future stock prices

✅ Compare Machine Learning models

✅ Get Buy / Hold / Sell recommendations

✅ Interact using an AI Assistant
""")

    st.image(
        "https://images.unsplash.com/photo-1559526324-593bc073d938?w=1200",
        use_container_width=True
    )

    st.markdown("---")

    st.success("Project Developed using Python, Streamlit, XGBoost, Prophet and Scikit-Learn.")
  

# Upload Dataset Page
elif option == "📂 Upload Dataset":

    st.title("📂 Upload Stock Dataset")

    uploaded_file = st.file_uploader(
        "Choose an Excel or CSV file",
        type=["xlsx", "csv"]
    )

    if uploaded_file is not None:

        # Read file
        if uploaded_file.name.endswith(".xlsx"):
            df = pd.read_excel(uploaded_file)
        else:
            df = pd.read_csv(uploaded_file)

        # Save dataset for other pages
        st.session_state["df"] = df

        st.success("✅ Dataset uploaded successfully!")

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        st.subheader("Dataset Information")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Rows", df.shape[0])

        with col2:
            st.metric("Columns", df.shape[1])

        st.subheader("Column Names")
        st.write(list(df.columns))
elif option == "📊 Data Analysis":

    if "df" not in st.session_state:

        st.warning("⚠ Please upload a dataset first.")

    else:

        show_analysis(st.session_state["df"])

elif option == "📈 Visualization":

    if "df" not in st.session_state:

        st.warning("⚠ Please upload a dataset first.")

    else:

        show_visualization(st.session_state["df"])      

elif option == "🤖 Prediction":

    if "df" not in st.session_state:

        st.warning("⚠ Please upload a dataset first.")

    else:

        show_prediction(st.session_state["df"])  

elif option == "💡 Recommendation":

    if "df" not in st.session_state:

        st.warning("Please upload a dataset first.")

    else:

        show_recommendation(st.session_state["df"])        
        
elif option == "💬 AI Assistant":

    if "df" not in st.session_state:

        st.warning("Please upload a dataset first.")

    else:

        show_assistant(st.session_state["df"])        