from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()
class Task(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True,extra="forbid")
    title: str = Field(min_length=1, max_length=100)

tasks={}
next_id=0
@app.get('/tasks',status_code=200)
def get_tasks():
    new_tasks=list(tasks.values())
    return new_tasks

@app.get('/tasks/{task_id}', status_code=200)
def get_task_by_id(task_id: int):
    task=tasks.get(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="No task found")
    return task

@app.post("/tasks",status_code=201)
def add_task(task: Task):
    title= task.title
    global next_id
    next_id+=1

    new_task = {
        'id':next_id,
        'title':title,
        'done':False
    }
    tasks[next_id] = new_task
    return new_task