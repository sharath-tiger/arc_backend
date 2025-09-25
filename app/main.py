from fastapi import FastAPI
from app.router import filters

app = FastAPI()


@app.get("/")
def root():
    return {"message": "welcome to arc"}

app.include_router(filters.router)