from fastapi import FastAPI
from sqlalchemy import text
from app.db.database import engine

app=FastAPI(title="PennySplit API")

@app.get("/")
def home():
    return {"message":"Welcome to PennySplit"}

@app.get("/health/db")
def database_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))
    return{"database":"connected"}