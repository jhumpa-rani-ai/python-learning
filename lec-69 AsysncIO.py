import asyncio

async def hello():
    print("Hello")
    await asyncio.sleep(2)
    print("Welcome to Python")

asyncio.run(hello())

# import asyncio

async def task1():
    print("Task 1 Started")
    await asyncio.sleep(2)
    print("Task 1 Completed")

async def task2():
    print("Task 2 Started")
    await asyncio.sleep(1)
    print("Task 2 Completed")

async def main():
    await asyncio.gather(task1(), task2())

asyncio.run(main())