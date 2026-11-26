import pandas as pd
import time
import io
import requests

ignore_list = {
    "USDT", "USDC", "BUSD", "DAI", "TUSD",
    "UST", "USTC", "FDUSD", "USDE", "USDS", "PYUSD", "FRAX", "USDD",
    "WBTC", "WETH", "STETH", "WSTETH", "WEETH", "CBETH", "RETH", "BTCB"
}

def get_dates(start,end):
    sundays = pd.date_range(start=start, end=end, freq='W-SUN')
    last_sundays = sundays.to_series().groupby([sundays.year, sundays.month]).last()
    return last_sundays.dt.strftime("%Y%m%d").tolist()

def clean(series):
    return series.astype(str).str.replace('$', '', regex=False).str.replace(',', '', regex=False).str.strip().astype(float)

def get_top10_on_date(date):
    url = f'https://coinmarketcap.com/historical/{date}/'
    headers = {'User-Agent': 'Mozilla/5.0'}

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    tables = pd.read_html(io.StringIO(response.text))

    if len(tables) < 3:
        raise ValueError('Not enough data')

    df = tables.pop(2).copy()


    required = ['Rank', 'Name', 'Symbol', 'Market Cap', 'Price']

    missed = set(required) - set(df.columns)
    if missed:
        raise ValueError(f'Missing data: {missed}')

    df = df[required]
    df = df.dropna().copy()
    df['symbol'] = df['Symbol'].astype(str).str.strip()
    df["name"] = df.apply(
        lambda row: str(row["Name"]).replace(str(row["symbol"]), "", 1).strip(),
        axis=1
    )

    df = df.query('symbol not in @ignore_list')

    top10 = df.head(10).copy()

    top10["snapshot_date"] = pd.to_datetime(date, format="%Y%m%d")
    top10["rank"] = top10["Rank"].astype(int)
    top10["market_cap_usd"] = clean(top10["Market Cap"])
    top10["price_usd"] = clean(top10["Price"])
    return top10[['snapshot_date', 'rank','symbol','name', 'market_cap_usd', 'price_usd']].reset_index(drop=True)

def get_top10_on_range(start, end, save_path):
    dates = get_dates(start=start, end=end)
    all_slices = []
    failed_slices = []
    for i, d in enumerate(dates, 1):
        try:
            top10 = get_top10_on_date(d)
            all_slices.append(top10)
            time.sleep(3)
        except Exception as e:
            print(f"[{i}/{len(dates)}] {d}: ОШИБКА — {e}")
            failed_slices.append(d)
    result = pd.concat(all_slices, ignore_index=True)
    result.to_csv(save_path, index=False)
    print(f'ошибок:{len(failed_slices)}')
