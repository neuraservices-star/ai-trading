import pandas as pd

from ta.trend import EMAIndicator, MACD
from ta.momentum import RSIIndicator
from ta.volatility import BollingerBands

# Load data
df = pd.read_csv("btc_data.csv", header=[0,1])

# Fix columns
df.columns = [col[0] for col in df.columns]
df = df.loc[:, ~df.columns.duplicated()]

# Convert numeric columns
numeric_cols = ["Close", "High", "Low", "Open", "Volume"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# EMA
df["EMA_9"] = EMAIndicator(df["Close"], window=9).ema_indicator()
df["EMA_21"] = EMAIndicator(df["Close"], window=21).ema_indicator()

# RSI
df["RSI"] = RSIIndicator(df["Close"], window=14).rsi()

# MACD
macd = MACD(df["Close"])

df["MACD"] = macd.macd()
df["MACD_SIGNAL"] = macd.macd_signal()

# Bollinger Bands
bb = BollingerBands(df["Close"])

df["BB_HIGH"] = bb.bollinger_hband()
df["BB_LOW"] = bb.bollinger_lband()

# Price change
df["PRICE_CHANGE"] = df["Close"].pct_change()

# Save
df.to_csv("btc_indicators.csv", index=False)

print(df.tail())

print("Advanced indicators added successfully!")