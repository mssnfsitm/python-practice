import json

import requests

url = "https://api.nbp.pl/api/exchangerates/rates/a/eur/last/5/?format=json"


def get_rates():
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    result = response.json()
    return result


if __name__ == "__main__":
    try:
        data = get_rates()

        for rate in data["rates"]:
            print(f"{rate["effectiveDate"]}: {rate["mid"]} PLN")

        with open("eur_rates.json","w", encoding="utf-8") as file:
                json.dump(data["rates"], file, indent=2, ensure_ascii=False)
    except requests.RequestException as error:
        print("Error:", error)