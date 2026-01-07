import yfinance as yf
import pandas as pd
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split


def load_data(stock):
    data = yf.download(stock, start="2018-01-01")
    data['Target'] = data['Close'].shift(-1)
    data.dropna(inplace=True)
    return data


def train_models(data):
    X = data[['Open', 'High', 'Low', 'Close', 'Volume']]
    y = data['Target']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    lr = LinearRegression()
    rf = RandomForestRegressor(n_estimators=100, random_state=42)

    lr.fit(X_train, y_train)
    rf.fit(X_train, y_train)

    return lr, rf, X_test, y_test
