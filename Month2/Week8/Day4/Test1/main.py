from fastapi import FastAPI
from .database import Base, engine
from .routers.user import router as user_router

app = FastAPI()

app.include_router(user_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"status": "ok"}