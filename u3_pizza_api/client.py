import requests

URL = "http://127.0.0.1:8000/order"

data = {
    "customer": {"name": "Ola", "city": "Gdynia"},
    "pizza": "pepperoni",
    "quantity": 2,
}

try:
    response = requests.post(URL, json=data, timeout=5)
except requests.exceptions.ConnectionError:
    print("Serwer nie odpowiada. Czy uvicorn działa?")
    raise SystemExit(1)
except requests.exceptions.Timeout:
    print("Serwer odpowiada za długo.")
    raise SystemExit(1)

if response.status_code == 200:
    print("Do zapłaty:", response.json()["total_pln"], "zł.")
else:
    print("Błąd:", response.status_code, response.json()["detail"][0]["msg"])
