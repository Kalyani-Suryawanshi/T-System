from datetime import datetime, timezone
from database import get_connection
from models import Task, TaskCreate
from exceptions import TaskNotFoundError
from logging import Logger

# Get_all_Tasks

def get_all_tasks():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM tasks"
        ).fetchall()

    tasks = []

    for row in rows:
        task = Task(**dict(row))
        tasks.append(task)

    return tasks

# create Tasks

def create_task(task: TaskCreate):

    created_at = datetime.now().isoformat() # Get current date and time

    connection = get_connection()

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
            created_at
        )
    )

    connection.commit()

    task_id = cursor.lastrowid

    connection.close()

    logger.info(f"Task created: {task_id}")

    new_task = Task(
        id=task_id,
        title=task.title,
        description=task.description,
        status=task.status,
        priority=task.priority,
        created_at=created_at
    )

    return new_task



