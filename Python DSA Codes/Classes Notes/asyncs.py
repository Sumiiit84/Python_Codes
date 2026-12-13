import asyncio
async def main():
    print("hello")
    await asyncio.sleep(3)
    print("okay")
    
asyncio.run(main())
