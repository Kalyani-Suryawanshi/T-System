from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from logger import logger
from models import Task, TaskCreate
from typing import List
from exceptions import TaskNotFoundError
from database import create_table

from task_service import (
    get_task,
    get_all_tasks,
    create_task,
    update_task,
    delete_task
)

app = FastAPI()

create_table()

tasks: List[Task] = []

@app.exception_handler(TaskNotFoundError)
async def task_not_found_handler(
    request: Request,
    exc: TaskNotFoundError
):

    return JSONResponse(
        status_code=404,
        content={"message": exc.message}
    )


@app.exception_handler(Exception)
async def internal_error_handler(
    request: Request,
    exc: Exception
):

    logger.error(
        "Internal server error",
        exc_info=(type(exc), exc, exc.__traceback__)
    )

    return JSONResponse(
        status_code=500,
        content={"message": "Internal Server Error"}
    )


@app.get("/")
def read_root():
    return{"Message":"Welcome to task code"}

@app.get("/tasks", response_model=List[Task])
def get_tasks():
    return get_all_tasks()

@app.get("/tasks/{task_id}", response_model=Task)
def get_t(task_id: int):
    return get_task(task_id)

@app.post("/tasks", response_model=Task)
def add_task(task: TaskCreate):
    return create_task(task)

@app.put("/tasks/{task_id}", response_model=Task)
def edit_task(task_id: int, task : TaskCreate):
    return update_task(task_id, task)

@app.delete("/tasks/{task_id}", response_model=Task)
def remove_task(task_id: int):
    return delete_task(task_id)


