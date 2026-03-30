import yfinance as yf
import pandas as pd

# Stock symbol
symbol = "INFY.NS"

# Fetch data (1 year)
data = yf.download(symbol, period="1y")

# Save with index (IMPORTANT)
data.to_csv("stock_data.csv")

print("Data downloaded successfully!")
