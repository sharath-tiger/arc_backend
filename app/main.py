from fastapi import FastAPI
from app.router import filters
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

origins = [
    "http://localhost:5173", 

]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,          
    allow_credentials=True,       
    allow_methods=["*"],            
    allow_headers=["*"],            
)

@app.get("/")
def root():
    return {"message": "welcome to arc"}

app.include_router(filters.router)