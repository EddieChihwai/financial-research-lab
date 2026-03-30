import requests
import pandas as pd
import yfinance as yf
from datetime import datetime

# Create timestamp
today = datetime.today().strftime('%Y-%m-%d')

# -------------------------
# COINGECKO API (CRYPTO)
# -------------------------

url = "https://api.coingecko.com/api/v3/simple/price"
params = {
    'ids': 'bitcoin,ethereum',
    'vs_currencies': 'usd',
    'include_market_cap': 'true',
    'include_24hr_vol': 'true'
}

response = requests.get(url, params=params)
crypto_data = response.json()

btc_price = crypto_data['bitcoin']['usd']
eth_price = crypto_data['ethereum']['usd']
btc_volume = crypto_data['bitcoin']['usd_24h_vol']
btc_market_cap = crypto_data['bitcoin']['usd_market_cap']

crypto_df = pd.DataFrame({
    'date': [today],
    'btc_price': [btc_price],
    'eth_price': [eth_price],
    'btc_volume': [btc_volume],
    'btc_market_cap': [btc_market_cap]
})

# Save crypto data
crypto_df.to_csv('../data/raw/crypto_data.csv', mode='a', header=False, index=False)

print("Crypto data saved.")

# -------------------------
# YAHOO FINANCE (MACRO / MARKETS)
# -------------------------

tickers = {
    "SP500": "^GSPC",
    "Gold": "GC=F",
    "DollarIndex": "DX-Y.NYB"
}

market_data = {}

for name, ticker in tickers.items():
    data = yf.download(ticker, period="5d")
    
    if not data.empty:
        market_data[name] = data['Close'].iloc[-1]
    else:
        market_data[name] = None

market_df = pd.DataFrame({
    'date': [today],
    'sp500': [market_data["SP500"]],
    'gold': [market_data["Gold"]],
    'dollar_index': [market_data["DollarIndex"]]
})

# Save market data
market_df.to_csv('../data/raw/market_data.csv', mode='a', header=False, index=False)

print("Market data saved.")