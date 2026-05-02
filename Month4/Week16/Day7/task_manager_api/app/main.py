from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models, schemas, crud, cache

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Task Manager API running"}

@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    cached = cache.get_cache("tasks")
    if cached:
        print("FROM CACHE")
        return cached

    print("FROM DB")
    tasks = crud.get_tasks(db)
    cache.set_cache("tasks", tasks)
    return tasks


