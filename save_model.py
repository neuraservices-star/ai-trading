import pandas as pd
import joblib

from xgboost import XGBClassifier

# Load data
df = pd.read_csv("btc_indicators.csv")

# Better target
future_return = (
    df["Close"].shift(-5) - df["Close"]
) / df["Close"]

df["Target"] = (future_return > 0.01).astype(int)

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

df = df.dropna()

X = df[features]
y = df["Target"]

# Train model
model = XGBClassifier(
    n_estimators=300,
    max_depth=8,
    learning_rate=0.05,
    random_state=42,
    eval_metric="logloss"
)

model.fit(X, y)

# Save model
joblib.dump(model, "trading_model.pkl")

print("AI model saved successfully!")