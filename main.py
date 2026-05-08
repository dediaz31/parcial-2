from fastapi import FastAPI
from database import create_all_tables
from routes import router

app = FastAPI(title="Pokemon API", version="1.0.0")

@app.on_event("startup")
def on_startup():
    create_all_tables()

app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Pokemon API"}
