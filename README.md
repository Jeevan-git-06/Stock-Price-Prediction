# 📈 Stock Trend Analysis & Price Prediction Web App

## 🚀 Overview

This project is a machine learning-based web application that analyzes stock market trends and predicts closing prices. It uses historical stock data to visualize trends, generate buy/sell signals, and perform price prediction using a regression model.

The application is built using Streamlit for an interactive user interface.

---

## 🧠 Features

* 📊 Visualizes stock price trends over time
* 📉 Calculates Moving Averages (MA10 & MA50)
* 💰 Generates Buy/Sell signals using crossover strategy
* 🤖 Predicts closing stock price using Linear Regression
* 📈 Compares actual vs predicted prices
* 🌐 Interactive web app using Streamlit

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Scikit-learn
* Streamlit


## 📊 How It Works

### 1. Data Processing

* Loads historical stock data
* Converts date column to datetime format
* Sorts data for time-series analysis

### 2. Trend Analysis

* Computes Moving Averages:

  * MA10 (short-term trend)
  * MA50 (long-term trend)

### 3. Signal Generation

* Buy Signal → MA10 > MA50
* Sell Signal → MA10 < MA50

### 4. Machine Learning Model

* Uses Linear Regression
* Inputs: Open, High, Low prices
* Output: Predicted Close price

---

 Example Usage

* Enter Open, High, Low values
* Click **Predict**
* Get predicted closing price instantly

---

 Future Improvements

* Add LSTM model for better time-series prediction
* Deploy app online (Streamlit Cloud)
* Add multiple stock selection
* Improve UI/UX

📖 Conclusion

This project demonstrates how machine learning and data visualization can be combined to analyze financial data and assist in decision-making.

---


