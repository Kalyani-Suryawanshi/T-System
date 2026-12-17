from pydantic import BaseModel
from datetime import datetime
from typing import List
from enum import Enum
from database import create_table

class TaskStatus(str, Enum):
    pending = "pending"
    in_progress = "in_progress"
    completed = "completed"

class TaskPriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class TaskCreate(BaseModel):
    title: str
    description: str
    status: TaskStatus
    priority: TaskPriority


class Task(TaskCreate):
    id: int
    created_at: datetime