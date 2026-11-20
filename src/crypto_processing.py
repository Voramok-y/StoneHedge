import pandas as pd
import datetime as dt


def get_month_end_dates(
    start_date,
    end_date=dt.date.today(),
):
    dates = pd.date_range(start=start_date, end=end_date, freq="ME")
    return dates


def get_top10():

