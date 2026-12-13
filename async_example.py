import asyncio

async def example():

    print("Starting task")

    await asyncio.sleep(2)

    print("Task completed")

asyncio.run(example())