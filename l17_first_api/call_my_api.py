import requests

BASE_URL = "http://127.0.0.1:8000"

def get_status():
    response = requests.get(f"{BASE_URL}/health", timeout=10)
    response.raise_for_status()
    result = response.json()
    return result


def get_laptops_with_limit():
    response = requests.get(f"{BASE_URL}/laptops", params={"limit": 2}, timeout=10)
    response.raise_for_status()
    result = response.json()
    return result


def get_laptop_ninety_nine():
    response = requests.get(f"{BASE_URL}/laptops/99", timeout=10)
    response.raise_for_status()
    result = response.json()
    return result


if __name__ == "__main__":
    print(get_status())
    print(get_laptops_with_limit())
    try:
        print(get_laptop_ninety_nine())
    except requests.RequestException as error:
        print("Error:", error)
