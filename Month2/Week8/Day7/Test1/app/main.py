from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from .database import Base, engine
from .models.user import User
from .routers.user import router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router, prefix="/users", tags=["Users"])

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
