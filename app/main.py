from fastapi import FastAPI

from app.database import engine
from app.models import Base

from app.routes import (
    users,
    transactions
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance API",
    description="Professional financial control API built with FastAPI",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(transactions.router)

@app.get("/")
def home():
    return {
        "message": "Finance API running"
    }