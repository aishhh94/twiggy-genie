from fastapi import FastAPI
from db import Base, engine
import models  # registers the tables

Base.metadata.create_all(engine)
app = FastAPI(title="Twiggy Commerce API")

@app.get("/health")
def health():
    return {"status": "ok"}