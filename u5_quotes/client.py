import asyncio
import time

import httpx2

URL = "http://127.0.0.1:8000/quotes"


async def get_quote(client, quote_id):
    response = await client.get(f"{URL}/{quote_id}")
    return response


IDS = [1, 2, 3, 99]


async def main():
    async with httpx2.AsyncClient(timeout=30) as client:
        responses = await asyncio.gather(
            *[get_quote(client, quote_id) for quote_id in IDS]
        )
    for response in responses:
        print(response.status_code, response.headers["X-Request-ID"], response.json())


start = time.perf_counter()
asyncio.run(main())
end = time.perf_counter()
print(f"Razem: {end - start:.1f} s")
