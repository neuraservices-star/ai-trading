import pandas as pd

# Load indicator data
df = pd.read_csv("btc_indicators.csv")

# Get latest market row
latest = df.iloc[-1]

# Trading logic
if latest["EMA_9"] > latest["EMA_21"] and latest["RSI"] > 55:
    signal = "BUY"

elif latest["EMA_9"] < latest["EMA_21"] and latest["RSI"] < 45:
    signal = "SELL"

else:
    signal = "HOLD"

# Output
print("\n===== AI SIGNAL =====")

print(f"Close Price: {latest['Close']}")
print(f"EMA 9: {latest['EMA_9']}")
print(f"EMA 21: {latest['EMA_21']}")
print(f"RSI: {latest['RSI']}")

print(f"\nSIGNAL: {signal}")