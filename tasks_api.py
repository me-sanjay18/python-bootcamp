# Problem 6 — One Helper for Three Endpoints
# Run with: uvicorn tasks_api:app --reload

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class TaskUpdate(BaseModel):
    title: str
    done: bool = False


tasks = [
    {"id": 1, "title": "Buy milk", "done": False},
    {"id": 2, "title": "Finish homework", "done": False},
    {"id": 3, "title": "Read book", "done": True},
]


def find_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")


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
