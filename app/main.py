from fastapi import FastAPI
from .database import init_db

app = FastAPI(title="Large User System")

@app.on_event("startup")
def on_startup():
    init_db()

@app.get("/")
def root():
    return {"status": "ok"}