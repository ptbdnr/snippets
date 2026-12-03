import asyncio

import httpx
import requests

URL = "https://httpbin.org"
TIMEOUT = 10


# sync: requests
def sync_get():
    response = requests.get(f"{URL}/get", params={"q": "snippets"}, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


def sync_post():
    response = requests.post(f"{URL}/post", json={"hello": "world"}, timeout=TIMEOUT)
    response.raise_for_status()
    return response.json()


# async alternative: HTTPX
async def async_get(client: httpx.AsyncClient, query: str):
    response = await client.get(f"{URL}/get", params={"q": query})
    response.raise_for_status()
    return response.json()


async def async_concurrent_gets():
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        return await asyncio.gather(*(async_get(client, f"q{i}") for i in range(3)))


if __name__ == "__main__":
    print(sync_get()["args"])
    print(sync_post()["json"])
    print([r["args"] for r in asyncio.run(async_concurrent_gets())])
