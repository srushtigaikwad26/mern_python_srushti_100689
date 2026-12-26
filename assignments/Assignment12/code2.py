
import asyncio

async def get_faculty():
    print("Fetching faculty information...")
    await asyncio.sleep(3)

    faculty = ["Amit", "Rahul", "Sneha"]
    return faculty


async def main():
    print("Application Started")

    result = await get_faculty()

    print("Faculty:", result)

    print("Application Completed")


asyncio.run(main())
