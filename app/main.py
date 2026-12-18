from fastapi import FastAPI, HTTPException

from app.routes import ask, summarise, delete
from app.database import engine, Base
from app.models import RequestHistory

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Request Management API",
    description="AI-powered Question Answering and Text Summarisation API",
    version="1.0.0" 
)

app.include_router(ask.router, tags=["ASK"])
app.include_router(summarise.router, tags=["SUMMARISE"])
app.include_router(delete.router, tags=["DELETE"])

@app.get("/", tags=["HOME"])
def home():
    return{
        "message": "API IS RUNNING..."
    }
