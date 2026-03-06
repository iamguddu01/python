import asyncio
import time

async def task():
    start = time.time()

    print("Start task:", start)

    # await asyncio.sleep(3)
    # await asyncio.sleep(5) # It will take 8 secs overall to compute 

    await asyncio.gather(
        asyncio.sleep(3),
        asyncio.sleep(5)
    )                           # It will take only five secs bcoz both tasks are running concurrently using gather 

    end = time.time()

    print("Task finished:", end)
    print("Execution time:", end - start, "seconds")

asyncio.run(task())