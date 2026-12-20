import requests
import xmltodict

CBR_URL = "https://www.cbr.ru/scripts/XML_daily.aspap"
TIMEOUT_SECONDS = 5


def get_usd_rate() -> dict | None:
    try:
        response = requests.get(CBR_URL, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()

        data = xmltodict.parse(response.content)
        valutes = data["ValCurs"]["Valute"]

        usd = next(item for item in valutes if item["CharCode"] == "USD")

        rate = float(usd["Value"].replace(",", ".")) / int(usd["Nominal"])

        return {
            "usd_rate": rate,
            "rate_date": data["ValCurs"]["@Date"],
        }
    except Exception:
        return None