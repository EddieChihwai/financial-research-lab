CREATE TABLE crypto_data (
    date DATE,
    btc_price NUMERIC,
    eth_price NUMERIC,
    btc_volume NUMERIC,
    btc_market_cap NUMERIC
);

CREATE TABLE market_data (
    date DATE,
    sp500 NUMERIC,
    gold NUMERIC,
    dollar_index NUMERIC
);

CREATE TABLE macro_data (
    date DATE,
    interest_rate NUMERIC,
    cpi NUMERIC,
    money_supply_m2 NUMERIC,
    fed_balance_sheet NUMERIC,
    ten_year_yield NUMERIC
);