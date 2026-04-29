from pydantic import BaseModel

class Task(BaseModel):
    id: int
    title: str
    completed: bool = False

class TaskUpdate(BaseModel):
    title: str
    completed: bool = False