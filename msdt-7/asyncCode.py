import asyncio
import aiohttp

async def fetch_data(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            print(f"Fetching data from {url}")
            data = await response.read()
            return data.decode('utf-8')  # Декодируем байты в строку

async def process_data(data):
    print("Processing data...")
    await asyncio.sleep(2)  # Симулируем обработку данных
    print("Data processed!")
    return f"Processed: {data}"

async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/posts/2",
        "https://jsonplaceholder.typicode.com/posts/3"
    ]

    # Загружаем данные с нескольких URL параллельно
    fetch_tasks = [fetch_data(url) for url in urls]
    responses = await asyncio.gather(*fetch_tasks)
    
    # Обрабатываем данные параллельно
    process_tasks = [process_data(data) for data in responses]
    results = await asyncio.gather(*process_tasks)
    
    for result in results:
        print(result)

# Запуск асинхронной программы
if __name__ == "__main__":
    asyncio.run(main())
