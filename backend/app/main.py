import os
from fastapi import FastAPI

from . import api, models, database

app = FastAPI(title="World Cup Analytics API")


@app.on_event("startup")
def startup_event():
    # Try to ensure tables exist (useful for local dev with sqlite)
    try:
        database.engine.dispose()
    except Exception:
        pass


app.include_router(api.router)


@app.get('/')
def root():
    return {"message": "World Cup Analytics API"}
