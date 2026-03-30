import pandas as pd
from fredapi import Fred
from datetime import datetime
import os
from dotenv import load_dotenv
import time

# Load API key
load_dotenv()
fred = Fred(api_key=os.getenv("FRED_API_KEY"))

today = datetime.today().strftime('%Y-%m-%d')

# FRED Series IDs
series = {
    "interest_rate": "FEDFUNDS",
    "cpi": "CPIAUCSL",
    "money_supply_m2": "M2SL",
    "fed_balance_sheet": "WALCL",
    "ten_year_yield": "GS10"
}

data = {}

for name, series_id in series.items():
    try:
        print(f"Pulling {name}...")
        series_data = fred.get_series(series_id)
        value = series_data.iloc[-1]
        data[name] = value
        time.sleep(1)
    except Exception as e:
        print(f"Error pulling {name}: {e}")
        data[name] = None

macro_df = pd.DataFrame({
    "date": [today],
    "interest_rate": [data["interest_rate"]],
    "cpi": [data["cpi"]],
    "money_supply_m2": [data["money_supply_m2"]],
    "fed_balance_sheet": [data["fed_balance_sheet"]],
    "ten_year_yield": [data["ten_year_yield"]]
})

macro_df.to_csv('../data/raw/macro_data.csv', mode='a', header=False, index=False)

print("Macro data saved.")