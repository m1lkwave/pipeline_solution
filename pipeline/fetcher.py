import aiohttp
import asyncio

#https://jsonplaceholder.typicode.com/posts/{post_id}.


async def fetch_post(session: aiohttp.ClientSession, post_id: int, semaphore: asyncio.Semaphore):
    async with semaphore:
        async with session.get(f"https://jsonplaceholder.typicode.com/posts/{post_id}") as response:
            return await response.json()

async def fetch_all_posts():
    semaphore = asyncio.Semaphore(5)

    async with aiohttp.ClientSession() as session:
        tasks = [
            fetch_post(session, id, semaphore) for id in range(1, 101)
        ]

        return await asyncio.gather(*tasks, return_exceptions=True)

if __name__ == "__main__":
    print(asyncio.run(fetch_all_posts()))


