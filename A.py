
import asyncio
import time

async def fn1():
    print("fn1")
    await asyncio.sleep(4)
    print("fn1 co")

async def fn2():
    print("fn2")
    await asyncio.sleep(1)
    print("fn2 co")

async def main():
    t = time.time()

    await asyncio.gather(fn1(), fn2())

    t1 = time.time()
    print("Total time:", t1 - t)

asyncio.run(main())