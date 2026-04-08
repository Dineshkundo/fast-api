from fastapi import FastAPI
from app.database import Base, engine

from app.api import auth, items

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Real FastAPI Backend")

app.include_router(auth.router)
app.include_router(items.router)

@app.get("/")
def root():
    return {"message": "FastAPI Production Ready 🚀"}
