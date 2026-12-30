# Assignment - Custom Exceptions With a Handler
# Run with: uvicorn custom_exception_handler:app --reload

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()


# 1. Custom exception class inheriting from Exception
class TaskNotFound(Exception):
    def __init__(self, task_id: int):
        self.task_id = task_id


# 2. One handler decides the status and the shape of the answer
@app.exception_handler(TaskNotFound)
def task_not_found_handler(request: Request, exc: TaskNotFound):
    return JSONResponse(
        status_code=404,
        content={
            "error": "Task not found",
            "task_id": exc.task_id,
        },
    )


class TaskUpdate(BaseModel):
    title: str
    done: bool = False


tasks = [
    {"id": 1, "title": "Buy milk", "done": False},
    {"id": 2, "title": "Finish homework", "done": False},
]


# 3. Helper raises TaskNotFound(task_id)
def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise TaskNotFound(task_id)


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    return find_task(task_id)


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated: TaskUpdate):
    task = find_task(task_id)
    task["title"] = updated.title
    task["done"] = updated.done
    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    task = find_task(task_id)
    tasks.remove(task)
    return {"deleted": task}
