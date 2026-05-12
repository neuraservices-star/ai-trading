import pandas as pd

from sklearn.model_selection import TimeSeriesSplit
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Load data
df = pd.read_csv("btc_indicators.csv")

# Create target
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

# Clean data
df = df.dropna()

X = df[features]
y = df["Target"]

# Create model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

# Split and train with TimeSeriesSplit
tscv = TimeSeriesSplit(n_splits=5)

accuracies = []

for train_index, test_index in tscv.split(X):

    X_train, X_test = X.iloc[train_index], X.iloc[test_index]
    y_train, y_test = y.iloc[train_index], y.iloc[test_index]

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    accuracies.append(accuracy)

average_accuracy = sum(accuracies) / len(accuracies)

print(f"\nAverage Accuracy: {average_accuracy * 100:.2f}%")

# Probability predictions
probabilities = model.predict_proba(X_test)

latest_probs = probabilities[-1]

buy_confidence = latest_probs[1] * 100
sell_confidence = latest_probs[0] * 100

print(f"\nBUY Confidence: {buy_confidence:.2f}%")
print(f"SELL Confidence: {sell_confidence:.2f}%")