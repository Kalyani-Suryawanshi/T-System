from datetime import datetime, timezone
from database import get_connection
from models import Task, TaskCreate
from exceptions import TaskNotFoundError
from logger import logger

# Get Task 

def get_task(task_id :int): 
    connection = get_connection()

    try:
        row = connection.execute(
            "select * from tasks where id = ?",
            (task_id,)
        ).fetchone()

        if row is None:
            raise TaskNotFoundError(task_id)

    finally:
        connection.close()

    logger.info(f"Task_id : {task_id}")

    return Task(**dict(row))

# Get_all_Tasks

def get_all_tasks():

    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM tasks"
        ).fetchall()

        return [Task(**dict(row)) for row in rows]

    finally:
        connection.close()

# create Tasks

def create_task(task: TaskCreate):

    created_at = datetime.now(timezone.utc) # Get current date and time

    connection = get_connection()

    try:

        cursor = connection.execute(
            """
            INSERT INTO tasks
            (title, description, status, priority, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                task.title,
                task.description,
                task.status.value,
                task.priority.value,
                created_at.isoformat()
            )
        )

        task_id = cursor.lastrowid

        if task_id is None:
            raise ValueError("Task ID was not generated.")

        connection.commit()

    finally:
        connection.close()

    logger.info(f"Task created: {task_id}")

    new_task = Task(
        id = task_id,
        title = task.title,
        description = task.description,
        status = task.status,
        priority = task.priority,
        created_at = created_at
    )

    return new_task

# Update the task

def update_task(task_id, updated_task: TaskCreate):

    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            Update tasks set 
            title = ?,
            description = ?,
            status = ?,
            priority = ?
            where id = ?
            """,
            (
               updated_task.title,
               updated_task.description,
               updated_task.status.value,
               updated_task.priority.value,
               task_id
            )
        )

        if cursor.rowcount == 0:
            raise TaskNotFoundError(task_id)

        row = connection.execute(
            "select * from tasks where id = ?",
            (task_id,)
        ).fetchone()

        connection.commit()

    finally:
        connection.close()

    logger.info(f"Updated task is {task_id}")

    return Task(**dict(row))

# Delete the task

def delete_task(task_id:int):

    connection = get_connection()

    try:
        row = connection.execute(
            "select * from tasks where id = ?",
            (task_id,)
        ).fetchone()

        if row is None:
            raise TaskNotFoundError(task_id)

        connection.execute(
            "Delete from tasks where id = ?",
            (task_id,)
        )

        connection.commit()

    finally:
        connection.close()

    logger.info(f"Deleted task is {task_id}")  

    return Task(**dict(row))

