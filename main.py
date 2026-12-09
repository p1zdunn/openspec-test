from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()
tasks = []

@app.get("/tasks")
def get_tasks(tag: Optional[str] = None):
    if tag:
        target = tag.strip().lower()
        return [t for t in tasks if target in t.get("tags", [])]
    return tasks

@app.post("/tasks")
def add_task(title: str, tags: Optional[str] = None):
    tag_list = [t.strip().lower() for t in tags.split(",") if t.strip()] if tags else []
    task = {"id": len(tasks) + 1, "title": title, "done": False, "tags": tag_list}
    tasks.append(task)
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            return tasks.pop(i)
    raise HTTPException(status_code=404, detail="Task not found")
