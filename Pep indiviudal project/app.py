import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

# Title
st.title("📈 Stock Price Trend Analysis & Prediction")

# Load dataset
df = pd.read_csv("apple_stock.csv")

# Convert Date
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date')

# Show dataset
st.subheader("Dataset Preview")
st.write(df.head())

# -----------------------------
# 📊 Moving Averages
# -----------------------------
df['MA10'] = df['Close'].rolling(window=10).mean()
df['MA50'] = df['Close'].rolling(window=50).mean()

# Plot graph
st.subheader("Stock Trend with Moving Averages")

fig, ax = plt.subplots()
ax.plot(df['Date'], df['Close'], label="Close Price")
ax.plot(df['Date'], df['MA10'], label="MA10")
ax.plot(df['Date'], df['MA50'], label="MA50")
ax.legend()

st.pyplot(fig)

# -----------------------------
# 💰 Buy/Sell Signal
# -----------------------------
df['Signal'] = 0
df.loc[df['MA10'] > df['MA50'], 'Signal'] = 1
df.loc[df['MA10'] < df['MA50'], 'Signal'] = -1

latest_signal = df['Signal'].iloc[-1]

st.subheader("Market Signal")

if latest_signal == 1:
    st.success("📈 Buy Signal")
elif latest_signal == -1:
    st.error("📉 Sell Signal")
else:
    st.write("Hold")

# -----------------------------
# 🤖 Machine Learning Model
# -----------------------------
X = df[['Open', 'High', 'Low']]
y = df['Close']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

# Show accuracy
error = mean_absolute_error(y_test, predictions)
st.subheader("Model Performance")
st.write(f"Mean Absolute Error: {error:.2f}")

# Plot predictions
st.subheader("Actual vs Predicted Prices")

fig2, ax2 = plt.subplots()
ax2.plot(y_test.values, label="Actual")
ax2.plot(predictions, label="Predicted")
ax2.legend()

st.pyplot(fig2)

# -----------------------------
# 🔮 Prediction Input
# -----------------------------
st.subheader("Predict Closing Price")

open_val = st.number_input("Open Price", min_value=0.0, value=150.0)
high_val = st.number_input("High Price", min_value=0.0, value=155.0)
low_val = st.number_input("Low Price", min_value=0.0, value=148.0)

if st.button("Predict"):
    pred = model.predict([[open_val, high_val, low_val]])
    st.success(f"Predicted Close Price: {pred[0]:.2f}")