from sqlalchemy.orm import Session
from app import models

def get_tasks(db: Session):
    return db.query(models.TaskModel).all()