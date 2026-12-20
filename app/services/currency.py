import requests
import xmltodict

url = "https://www.cbr.ru/scripts/XML_daily.asp"

def get_usd_rate() -> dict:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = xmltodict.parse(response.content)

    valutes = data["ValCurs"]["Valute"]

    usd = next(
        item for item in valutes
        if item["CharCode"] == "USD"
    )

    rate = float(usd["Value"].replace(",", ".")) / int(usd["Nominal"])

    return {
        "usd_rate": rate,
        "rate_date": data["ValCurs"]["@Date"]
    }