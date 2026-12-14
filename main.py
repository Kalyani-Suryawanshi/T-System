from fastapi import FastAPI
from logging import Logger
from models import Task
from typing import List

print("MAIN.PY LOADED")

app = FastAPI()

tasks: List[Task] = []

@app.get("/")
def read_root():
    return{"Message":"Welcome to task code"}

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks

@app.post("/tasks", response_model=Task)
def add_task(task: Task):
    print(task)
    tasks.append(task)
    return task

@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: Task):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            tasks[index] = updated_task
            return updated_task
    return {"error": "Task not found"}

@app.delete("/tasks/{task_id}", response_model=Task)
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task.id == task_id:
            deleted = tasks.pop(index)
            return deleted
    return {"error":"Task not found"}


