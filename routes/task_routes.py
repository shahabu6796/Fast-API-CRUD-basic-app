from fastapi import APIRouter
from fastapi import HTTPException
from schemas import Task
from schemas import TaskUpdate
from services import task_service

router = APIRouter()

@router.post("/task")
def create_task(task: Task):
    return task_service.create_task(task)

@router.get("/tasks")
def get_tasks():
    return task_service.get_tasks()

@router.put("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    updated = task_service.update_task(task_id, task)

    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")

    return updated

@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    isDeleted = task_service.delete_task(task_id)
    if not isDeleted :
        raise HTTPException(status_code= 404, detail= "Task not found")
    return "Task Deleted successfully..."