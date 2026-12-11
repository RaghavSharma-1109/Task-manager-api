from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI()
class Task(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True,extra="forbid")
    title: str = Field(min_length=1, max_length=100)

class Task_patch(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True, extra="forbid")
    title: str =Field(default=None, min_length=1,max_length=100)
    done: bool = None


tasks={}
next_id=0
@app.get('/tasks',status_code=200)
def get_tasks(done: bool|None=None):
    if done is None:
        return list(tasks.values())
    req=[]
    for value in tasks.values():
        if value['done'] == done:
            req.append(value)
    return req


@app.get('/tasks/{task_id}', status_code=200)
def get_task_by_id(task_id: int):
    task=tasks.get(task_id)
    if task is None:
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

@app.delete('/tasks/{task_id}', status_code=200)
def delete_task_by_id(task_id:int):
    entry=tasks.get(task_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="No task found")
    del tasks[task_id]
    return {'message':'Task deleted successfully'}

@app.patch('/tasks/{task_id}', status_code=200)
def update_task_by_id(task_id:int,task:Task_patch):         
    req = task.model_dump(exclude_unset=True)
    entry=tasks.get(task_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="No task found")
    if not req:
        raise HTTPException(status_code=422, detail='Missing fields')

    for item in req:
        entry[item] = req[item] 

    tasks[task_id] = entry
    return {'message':'Task Updated'}
    