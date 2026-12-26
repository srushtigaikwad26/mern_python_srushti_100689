from fastapi import FastAPI
app = FastAPI()

from fastapi import FastAPI
app = FastAPI()

@app.get("/faculty")
def get_faculty():
    return {
        "faculty": [
            {"id": 1, "name": "Amit", "subject": "Python"},
            {"id": 2, "name": "Rahul", "subject": "ReactJS"},
            {"id": 3, "name": "Sneha", "subject": "MySQL"}
        ]
    }

@app.get("/schedules")
def get_schedules():
    return {
        "schedules": [
            {"id": 1, "course": "Python", "time": "09:00 AM"},
            {"id": 2, "course": "ReactJS", "time": "11:00 AM"},
            {"id": 3, "course": "MySQL", "time": "02:00 PM"}
        ]
    }
