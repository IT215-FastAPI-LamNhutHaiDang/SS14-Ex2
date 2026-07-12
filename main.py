from fastapi import FastAPI

from database import Base, engine
from models import Student
from routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    version="1.0.0"
)

app.include_router(router)