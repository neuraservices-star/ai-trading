import yfinance as yf
import pandas as pd
import joblib

from ta.trend import EMAIndicator, MACD
from ta.momentum import RSIIndicator
from ta.volatility import BollingerBands

# Load AI model
model = joblib.load("trading_model.pkl")

# Download recent BTC data
df = yf.download(
    "BTC-USD",
    period="60d",
    interval="15m"
)

# Fix columns
df.columns = [col[0] for col in df.columns]

# Indicators
df["EMA_9"] = EMAIndicator(df["Close"], window=9).ema_indicator()

df["EMA_21"] = EMAIndicator(df["Close"], window=21).ema_indicator()

df["RSI"] = RSIIndicator(df["Close"], window=14).rsi()

macd = MACD(df["Close"])

df["MACD"] = macd.macd()
df["MACD_SIGNAL"] = macd.macd_signal()

bb = BollingerBands(df["Close"])

df["BB_HIGH"] = bb.bollinger_hband()
df["BB_LOW"] = bb.bollinger_lband()

df["PRICE_CHANGE"] = df["Close"].pct_change()

# Clean
df = df.dropna()

# Latest row
latest = df.iloc[[-1]]

# Features
features = [
    "EMA_9",
    "EMA_21",
    "RSI",
    "MACD",
    "MACD_SIGNAL",
    "BB_HIGH",
    "BB_LOW",
    "PRICE_CHANGE",
    "Volume"
]

X_live = latest[features]

# Prediction
prediction = model.predict(X_live)[0]

probabilities = model.predict_proba(X_live)[0]

buy_confidence = probabilities[1] * 100
sell_confidence = probabilities[0] * 100

# Output
print("\n===== LIVE AI PREDICTION =====")

print(f"BUY Confidence: {buy_confidence:.2f}%")
print(f"SELL Confidence: {sell_confidence:.2f}%")

if prediction == 1:
    print("\nAI SIGNAL: BUY")

else:
    print("\nAI SIGNAL: SELL")