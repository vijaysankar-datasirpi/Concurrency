# import asyncio
# import time

# async def task1():
#     print("Task 1 Started....")
#     await asyncio.sleep(10)
#     print("Task 1 Completed...")

# async def task2():
#     print("Task 2 Started...")
#     await asyncio.sleep(10)
#     print("Task 2 Completed")

# async def main():
#     await asyncio.gather(task1(),task2())

# asyncio.run(main())

import asyncio
import time

async def A():
    print("Task 1 Started...")
    await asyncio.sleep(10)
    print("Task 1 Completed...")

async def B():
    print("Task 2 Started...")
    await asyncio.sleep(10)
    print("Task 2 Completed...")

async def C():
    await A()
    await B()

async def D():
    await B()
    await A()

async def E():
    await asyncio.gather(C(),D())

asyncio.run(E())