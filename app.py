from flask import Flask, jsonify, request, render_template
import pandas as pd
import yfinance as yf

app = Flask(__name__, template_folder="templates")

# Load cleaned data
df = pd.read_csv("cleaned_data.csv")

# Ensure numeric columns
df['High'] = pd.to_numeric(df['High'], errors='coerce')
df['Low'] = pd.to_numeric(df['Low'], errors='coerce')
df['Close'] = pd.to_numeric(df['Close'], errors='coerce')
df['Open'] = pd.to_numeric(df['Open'], errors='coerce')

# -----------------------------------

# 🏠 Home route
@app.route('/')
def home():
    return render_template("index.html")

# -----------------------------------

# 1️⃣ Companies API
@app.route('/companies')
def companies():
    return jsonify(["INFY", "TCS", "RELIANCE"])

# -----------------------------------

# 2️⃣ Dynamic Data API
@app.route('/data/<symbol>')
def get_data(symbol):
    import yfinance as yf

    stock_symbol = symbol + ".NS"

    # 🔥 ALWAYS fetch 3 months
    data = yf.download(stock_symbol, period="3mo", interval="1d")

    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    data.reset_index(inplace=True)

    # ✅ IMPORTANT: convert properly
    data['Close'] = pd.to_numeric(data['Close'], errors='coerce')

    # 🔥 NOW FIX: period GET karo
    period = request.args.get('period')

    print("PERIOD:", period)

    # 🔥 FORCE slicing
    if period == "1mo":
        data = data.tail(30)
    elif period == "3mo":
        data = data.tail(90)
    else:
        data = data.tail(30)

    print("FINAL ROWS:", len(data))

    return data.to_json(orient='records')
# 3️⃣ Summary API (NOW DYNAMIC ✅)
@app.route('/summary/<symbol>')
def summary(symbol):
    stock_symbol = symbol + ".NS"

    data = yf.download(stock_symbol, period="1y")

    return jsonify({
        "52_week_high": float(data['High'].max()),
        "52_week_low": float(data['Low'].min()),
        "avg_close": float(data['Close'].mean())
    })

# -----------------------------------

# 4️⃣ Compare API
@app.route('/compare')
def compare():
    symbol1 = request.args.get('symbol1')
    symbol2 = request.args.get('symbol2')

    return jsonify({
        "symbol1": symbol1,
        "symbol2": symbol2,
        "message": "Basic comparison done"
    })

# -----------------------------------

# 5️⃣ Top Gainer / Loser (SAFE VERSION ✅)
@app.route('/top')
def top():
    temp_df = df.copy()   # ✅ safe copy

    temp_df['Change'] = temp_df['Close'] - temp_df['Open']

    top_gainer = temp_df.loc[temp_df['Change'].idxmax()]
    top_loser = temp_df.loc[temp_df['Change'].idxmin()]

    return jsonify({
        "top_gainer": float(top_gainer['Close']),
        "top_loser": float(top_loser['Close'])
    })

# -----------------------------------

# Run server
if __name__ == '__main__':
    app.run(debug=True)