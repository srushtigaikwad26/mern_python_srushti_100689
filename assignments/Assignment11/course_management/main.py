from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def Function():
    return {
        "message": "Welcome to Course Management System"
    }



