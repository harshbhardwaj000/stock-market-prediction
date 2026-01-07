# import streamlit as st
# import matplotlib.pyplot as plt
# import numpy as np

# from model import load_data, train_models

# st.set_page_config(page_title="Stock Market Prediction", layout="wide")

# st.title("📈 Stock Market Prediction App")
# st.write("Predict **next-day closing price** using Machine Learning")

# # Sidebar
# stock = st.sidebar.text_input("Enter Stock Symbol", "AAPL")
# model_choice = st.sidebar.selectbox(
#     "Choose Model",
#     ("Linear Regression", "Random Forest")
# )

# if st.sidebar.button("Run Prediction"):
#     with st.spinner("Fetching data & training model..."):
#         data = load_data(stock)
#         lr_model, rf_model, X_test, y_test = train_models(data)

#         if model_choice == "Linear Regression":
#             predictions = lr_model.predict(X_test)
#         else:
#             predictions = rf_model.predict(X_test)

#     st.success("Prediction Complete!")

#     # Plot
#     st.subheader("📊 Actual vs Predicted Prices")
#     fig, ax = plt.subplots(figsize=(10,5))
#     ax.plot(y_test.values, label="Actual Price")
#     ax.plot(predictions, label="Predicted Price")
#     ax.legend()
#     st.pyplot(fig)

#     # Show latest prediction
#     st.subheader("📌 Next Day Predicted Closing Price")
#     st.metric(
#         label="Predicted Price",
#         value=f"${predictions[-1]:.2f}"
#     )

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

from model import load_data, train_models

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="Stock Market Prediction",
    page_icon="📈",
    layout="wide"
)

# ---------------- Title ----------------
st.title("📈 Stock Market Prediction Web App")
st.markdown(
    """
    This application predicts the **next-day closing price** of a stock using  
    **Machine Learning regression models**.
    """
)

# ---------------- Sidebar ----------------
st.sidebar.header("⚙️ Settings")

stock = st.sidebar.selectbox(
    "Select Stock Symbol",
    (
        "AAPL (Apple)",
        "TSLA (Tesla)",
        "INFY (Infosys)",
        "TCS (Tata Consultancy Services)",
        "RELIANCE.NS (Reliance Industries)"
    )
)

# Extract ticker
stock_symbol = stock.split(" ")[0]

model_choice = st.sidebar.selectbox(
    "Select ML Model",
    ("Linear Regression", "Random Forest")
)

run_btn = st.sidebar.button("🚀 Run Prediction")

# ---------------- Main Logic ----------------
if run_btn:
    with st.spinner("Fetching data and training model..."):
        data = load_data(stock_symbol)
        lr_model, rf_model, X_test, y_test = train_models(data)

        if model_choice == "Linear Regression":
            predictions = lr_model.predict(X_test)
        else:
            predictions = rf_model.predict(X_test)

    # ---------------- Metrics ----------------
    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))

    st.success("Prediction completed successfully!")

    st.subheader("📊 Model Performance")
    col1, col2 = st.columns(2)
    col1.metric("Mean Absolute Error (MAE)", f"{mae:.2f}")
    col2.metric("Root Mean Squared Error (RMSE)", f"{rmse:.2f}")

    # ---------------- Plot ----------------
    st.subheader("📈 Actual vs Predicted Closing Price")

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(y_test.values, label="Actual Price")
    ax.plot(predictions, label="Predicted Price")
    ax.set_xlabel("Time")
    ax.set_ylabel("Price")
    ax.legend()
    st.pyplot(fig)

    # ---------------- Final Prediction ----------------
    st.subheader("📌 Next Day Closing Price Prediction")
    st.metric(
        label=f"{stock_symbol} (Predicted)",
        value=f"${predictions[-1]:.2f}"
    )

    # ---------------- Extra Info ----------------
    st.subheader("📄 Dataset Information")
    col3, col4, col5 = st.columns(3)

    col3.write(f"**Total Records:** {data.shape[0]}")
    col4.write(f"**Start Date:** {data.index.min().date()}")
    col5.write(f"**End Date:** {data.index.max().date()}")

    st.subheader("🧠 Model Details")
    st.write(
        f"""
        - **Selected Model:** {model_choice}  
        - **Prediction Type:** Next-day closing price  
        - **Features Used:** Open, High, Low, Close, Volume  
        - **Data Source:** Yahoo Finance  
        """
    )

# ---------------- Footer ----------------
st.markdown("---")
st.markdown(
    "👨‍💻 **Developed by Harsh Bhardwaj & Abhishek Pal** | B.Tech CSE (AI) | Machine Learning Project"
)
