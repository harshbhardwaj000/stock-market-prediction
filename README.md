# 📈 Stock Market Prediction Web App

A Machine Learning–based web application that predicts the **next-day closing price** of selected stocks.  
The app fetches **real-time historical data** from Yahoo Finance and provides an **interactive UI** using Streamlit.

---

## 🧠 Project Objective

The objective of this project is to:
- Predict the **next trading day’s closing price** of a stock
- Compare the performance of **Linear Regression** and **Random Forest Regressor**
- Provide a **user-friendly web interface** for stock selection and visualization

---

## 🛠️ Tech Stack

- **Language:** Python  
- **Web Framework:** Streamlit  
- **Machine Learning:** Scikit-learn  
- **Data Handling:** Pandas, NumPy  
- **Visualization:** Matplotlib  
- **Data Source:** Yahoo Finance (`yfinance`)

---

## 📂 Project Structure

```
stock-market-prediction/
│
├── app.py # Streamlit web application
├── model.py # Data loading & ML model logic
├── requirements.txt # Project dependencies
└── README.md # Project documentation
```

---

## ⚙️ Features

- 📊 Predicts **next-day closing price**
- 🔽 Dropdown stock selection:
  - AAPL (Apple)
  - TSLA (Tesla)
  - INFY (Infosys)
  - TCS (Tata Consultancy Services)
  - RELIANCE (Reliance Industries)
- 🤖 Machine Learning models:
  - Linear Regression
  - Random Forest Regressor
- 📈 Actual vs Predicted price visualization
- 📉 Model evaluation metrics:
  - MAE (Mean Absolute Error)
  - RMSE (Root Mean Squared Error)
- 🌐 Real-time data fetching (no CSV files required)

---

## 🔄 How Prediction Works

1. User selects a stock and ML model
2. Historical data is fetched from Yahoo Finance
3. Features used:
   - Open
   - High
   - Low
   - Close
   - Volume
4. Target variable:
   - Next-day closing price
5. Model is trained and evaluated
6. Prediction and visualization are displayed

---

## 🚀 Installation & Run

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/stock-market-prediction.git
cd stock-market-prediction

```
**pip install -r requirements.txt**

**python -m streamlit run app.py**

http://localhost:8501

## 📊 Model Evaluation

- **MAE (Mean Absolute Error)** – Measures the average absolute prediction error  
- **RMSE (Root Mean Squared Error)** – Penalizes larger prediction errors  

Random Forest generally performs better due to its ability to capture **non-linear patterns** in stock price data.

---

## 📌 Important Note

- This project uses **live stock market data**
- Predictions are intended for **educational purposes only**
- This project **does not provide financial or investment advice**

---

## 🧪 Sample Screenshot

_Add screenshots of the running application here_

---

## 🔮 Future Enhancements

- Add technical indicators (Moving Average, RSI, MACD)
- Add date range selection
- Deploy the application on **Streamlit Cloud**
- Add sentiment analysis using financial news data
- Upgrade the model to **LSTM (Deep Learning)** for time-series prediction

---

## 👨‍💻 Author

**Harsh Bhardwaj**  
B.Tech – Computer Science (Artificial Intelligence)  
Galgotias University  

---

## 📄 License

This project is open-source and available for learning and educational use.

