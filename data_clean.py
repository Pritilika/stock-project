import pandas as pd

# Load data
df = pd.read_csv("stock_data.csv")

# DEBUG
print("Columns:", df.columns)

# Reset index
df.reset_index(inplace=True)

# First column ko Date bana do
df.rename(columns={df.columns[0]: "Date"}, inplace=True)

# Convert Date
df['Date'] = pd.to_datetime(df['Date'])

# ✅ FIX: Convert to numeric
df['Open'] = pd.to_numeric(df['Open'], errors='coerce')
df['Close'] = pd.to_numeric(df['Close'], errors='coerce')

# Fill missing values
df.ffill(inplace=True)

# Daily Return
df['Daily Return'] = (df['Close'] - df['Open']) / df['Open']

# 7-day MA
df['7MA'] = df['Close'].rolling(7).mean()

# Save
df.to_csv("cleaned_data.csv", index=False)

print("✅ Cleaned done successfully!")