import yfinance as yf

# Download Bitcoin data
data = yf.download(
    "BTC-USD",
    period="60d",
    interval="15m"
)

print(data.head())

# Save to CSV
data.to_csv("btc_data.csv")

print("Data downloaded successfully!")