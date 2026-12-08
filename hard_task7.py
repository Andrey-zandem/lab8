import asyncio


async def employee_1(name: str) -> None:
    print(f"{name}: задача началась")
    await asyncio.sleep(3)
    print(f"{name}: задача завершилась")


async def employee_2(name: str) -> None:
    print(f"{name}: задача началась")
    await asyncio.sleep(2)
    print(f"{name}: задача завершилась")


async def employee_3(name: str) -> None:
    print(f"{name}: задача началась")
    await asyncio.sleep(1)
    print(f"{name}: задача завершилась")


async def main() -> None:
    await asyncio.gather(
        employee_1("Первая"),
        employee_2("Вторая"),
        employee_3("Третья")
    )


asyncio.run(main())
