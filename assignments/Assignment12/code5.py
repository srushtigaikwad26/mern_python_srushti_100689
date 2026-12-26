
from fastapi import FastAPI
import time
import asyncio

app = FastAPI()

@app.get("/courses/async")
async def get_courses_async():

    print("Async Request started")

    await asyncio.sleep(3)

    print("Async Request completed")

    return {
        "courses": ["Python", "ReactJS", "MySQL"]
    }
