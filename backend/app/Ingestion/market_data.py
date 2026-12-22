#packages: pandas, yfinance

import pandas as pd
import yfinance as yf  
import warnings

tickers = ["AAPL","NVDA","MSFT","AMD"]

def get_market_data(ticker_list, period="1y", interval="1d"):
    #list validation
    if not ticker_list:
        raise ValueError("ticker_list cannot be empty")

    #cleans symbol column and stores valid symbols in tickers
    tickers = list({
        "".join(str(t).split()).upper()
        for t in ticker_list
        if "".join(str(t).split())
    })

    if not tickers:
        raise ValueError("There was no valid ticker entered")

    raw_data = yf.download(
        tickers = tickers,
        period = period,
        interval = interval,
        group_by = "ticker",
        auto_adjust = True,
        actions = True,
        progress = True,
        threads = True,
        multi_level_index = True
    )

    if raw_data is None or raw_data.empty:
        raise RuntimeError("No data was retruned")
    
    #convert multi level columns into rows
    market_df = raw_data.stack(level = 0, future_stack = True).rename_axis(index = ["date","symbol"]).reset_index()

    market_df.columns = [
        str(column).strip().lower().replace(" ","_")
        for column in market_df.columns
    ]

    #standardizing data types
    market_df["date"] = pd.to_datetime(market_df["date"])
    market_df["symbol"] = market_df["symbol"].str.upper()
    
    numeric_colunms = [
        "open","close","volume","dividends","stock_splits"
    ] 

    for column in numeric_colunms:
        if column in market_df.columns:
            market_df[column] = pd.to_numeric(
                market_df[column], 
                errors="coerce"
                )

    #removing duplicates and blanks
    market_df = market_df.dropna(subset=["close"])

    market_df = market_df.drop_duplicates(
        subset=["date","symbol"]
        )

    market_df = market_df.sort_values(
        ["symbol","date"]
    ).reset_index(drop=True)

    returned_tickers = set(market_df["symbol"])
    missing_tickers = set(tickers)-returned_tickers

    if missing_tickers:
        warnings.warn(f"no data found for {missing_tickers}")
    
    return market_df

if  __name__ == "__main__":
    
    report = get_market_data(tickers)

    print("/nDataset information:")
    print(report.info)

    print("/nRecords per company")
    print(report.groupby("symbol").size())
