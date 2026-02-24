import requests

API_KEY = 'fca_live_IIu0zZ09I9bhySRkCKbECzPMsx81B7ElPI2R66Wh'
BASE_URL = f"https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}"

CURRENCIES = {"USD", "CAD", "EUR", "INR"}

def Convert_currency(base, amount):
    filtered = CURRENCIES - {base}
    currencies = ",".join(filtered)
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"
    try:
        response = requests.get(url)
        data = response.json()
        rates = data["data"]
        converted = {ticker: round(rate * amount, 2) for ticker, rate in rates.items()}
        return converted
    except:
        print("Invalid currency")
        return None