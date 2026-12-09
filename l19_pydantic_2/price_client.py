import requests

URL = "http://127.0.0.1:8000/price"

laptop = {"brand": "Dell", "ram_gb": 4, "condition": "new"}

try:
    response = requests.post(URL, json=laptop, timeout=5)
except requests.exceptions.ConnectionError:
    print("Serwer nie odpowiada. Czy uvicorn działa?")
    raise SystemExit(1)
except requests.exceptions.Timeout:
    print("Serwer odpowiada za długo.")
    raise SystemExit(1)

if response.status_code == 200:
    print("Cena:", response.json()["price_pln"])
else:
    print("Błąd:", response.status_code, response.json()["detail"])