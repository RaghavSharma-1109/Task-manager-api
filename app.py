from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select
from pydantic import BaseModel, ConfigDict, Field
from database import get_db, engine
from models import Base, Task

Base.metadata.create_all(engine)
app = FastAPI()
class Task_create(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True,extra="forbid") 
    title: str = Field(min_length=1, max_length=100)

class Task_patch(BaseModel):
    model_config=ConfigDict(str_strip_whitespace=True, extra="forbid")
    title: str =Field(default=None, min_length=1,max_length=100)
    done: bool = None



@app.get('/tasks',status_code=200)

def get_tasks(done: bool|None=None,db:Session=Depends(get_db)):
    query = select(Task)
    if done is not None:
        query = query.where(Task.done == done)
    return db.scalars(query).all()


@app.get('/tasks/{task_id}', status_code=200)
def get_task_by_id(task_id: int, db: Session=Depends(get_db)):
    task=db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="No task found")
    return task

@app.post("/tasks",status_code=201)
def add_task(task: Task_create , db: Session=Depends(get_db)):
    new_task = Task(title=task.title)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return new_task

@app.delete('/tasks/{task_id}', status_code=200)
def delete_task_by_id(task_id:int, db:Session = Depends(get_db)):
    entry = db.get(Task, task_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="No task found")
    db.delete(entry)
    db.commit()

    return {'message':f'Task with id:{task_id} deleted'}

    

@app.patch('/tasks/{task_id}', status_code=200)
def update_task_by_id(task_id:int,task:Task_patch, db:Session=Depends(get_db)):         
    req = task.model_dump(exclude_unset=True)
    entry=db.get(Task,task_id)
    if entry is None:
        raise HTTPException(status_code=404, detail="No task found")
    if not req:
        raise HTTPException(status_code=422, detail='Missing fields')

    for field in req:
        setattr(entry, field, req[field])       
    db.commit()
    db.refresh(entry)
    return entry    