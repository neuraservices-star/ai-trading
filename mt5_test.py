import MetaTrader5 as mt5
import time

# Connect to MetaTrader 5 with retry (fixes IPC timeout -10005)
path = r"C:\Program Files\MetaTrader 5\terminal64.exe"

MAX_RETRIES = 5
RETRY_DELAY = 5  # seconds

connected = False

for attempt in range(1, MAX_RETRIES + 1):
    print(f"Connecting to MT5... (attempt {attempt}/{MAX_RETRIES})")

    if mt5.initialize(path):
        connected = True
        break

    error = mt5.last_error()
    print(f"Failed: {error}")

    if attempt < MAX_RETRIES:
        print(f"Retrying in {RETRY_DELAY} seconds...")
        time.sleep(RETRY_DELAY)

if not connected:
    print("\nMT5 connection failed after all retries.")
    print("Please ensure MetaTrader 5 is open and logged in, then try again.")
    quit()

print("MT5 connected successfully!")

# Get account information
account_info = mt5.account_info()

print(account_info)

# Shutdown MT5 connection
mt5.shutdown()