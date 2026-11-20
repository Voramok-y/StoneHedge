
import pandas as pd


def processed_csv_xlsx(
    path,
    value_name,
    start_date=None,
    end_date=None,
    save_path=None,
    skiprows=0,
    date_format=None,
    sheet_name=0,
    date_column="TRADEDATE",
    value_column="CLOSE"
):
    extension = path.split(".")[-1].lower()

    if extension == "csv":
        df = pd.read_csv(
            path,
            decimal=',',
            sep=';',
            encoding='cp1251',
            skiprows=skiprows,
            index_col=False
        )
    elif extension == "xlsx":
        df = pd.read_excel(
            path,
            skiprows=skiprows,
            sheet_name=sheet_name
        )


    df = df[[date_column, value_column]].copy()

    df[date_column] = pd.to_datetime(
        df[date_column],
        format=date_format
    )


    df = df.rename(columns={
        date_column: "date",
        value_column: value_name
    })
    df = df.sort_values("date")

    df = df.set_index("date")

    monthly = df.resample("ME").last()


    if start_date is not None:
        monthly = monthly.loc[start_date:]

    if end_date is not None:
        monthly = monthly.loc[:end_date]

    if save_path is not None:
        monthly.to_csv(
            save_path,
            index=True,
            encoding="utf-8"
        )

    return monthly
