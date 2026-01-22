from typing import Union
from fastapi import FastAPI
from app.routes.health import router
from app import db
from app.db import Base, engine
from app.models import feedback
from app.routes import feedback


app = FastAPI()

app.include_router(feedback.router)

Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/health")
def health_check():
    return {"status": "ok"}