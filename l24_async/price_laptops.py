import asyncio

import httpx2

URL = "http://127.0.0.1:8000/predict"

LAPTOPS = [
    {"age_years": 1, "ram_gb": 16, "storage_gb": 512, "brand": "Dell", "condition": "good"},
    {"age_years": 3, "ram_gb": 8, "storage_gb": 256, "brand": "Acer", "condition": "worn"},
    {"age_years": 0, "ram_gb": 32, "storage_gb": 1024, "brand": "Lenovo", "condition": "excellent"},
]


async def get_price(client, laptop):
    response = await client.post(URL, json=laptop)
    return response.json()["price_pln"]


async def main():
    async with httpx2.AsyncClient(timeout=30) as client:
        prices = await asyncio.gather(
            *[get_price(client, laptop) for laptop in LAPTOPS]
        )
    print(prices)


asyncio.run(main())
