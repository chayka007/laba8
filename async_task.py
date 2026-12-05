import asyncio


async def fetch_data(name, delay):
    print(f"{name}: начало загрузки")
    await asyncio.sleep(delay)
    print(f"{name}: загрузка завершена")
    return f"{name}: результат"


async def main():
    results = await asyncio.gather(
        fetch_data("Задача 1", 2),
        fetch_data("Задача 2", 1),
        fetch_data("Задача 3", 3),
    )
    print(results)


if __name__ == "__main__":
    asyncio.run(main())
