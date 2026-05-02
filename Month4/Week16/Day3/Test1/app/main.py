from fastapi import APIRouter
from .redis_client import redis_client
import json

router = APIRouter()

@router.get("/tasks")
def get_tasks():
    cached_data = redis_client.get("tasks")

    if cached_data:
        return json.loads(cached_data)

    # simulate DB call
    tasks = [
        {"id": 1, "title": "Test task"}
    ]

    redis_client.setex("tasks", 60, json.dumps(tasks))  # cache for 60 sec

    return tasks


