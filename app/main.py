from fastapi import FastAPI
from app.routes import items, users

app = FastAPI(
    title="Demo API",
    version="1.0.0",
    description="Simple FastAPI scaffolding demo",
)

app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(users.router, prefix="/users", tags=["users"])


@app.get("/")
def health_check():
    return {"status": "ok", "message": "API is running"}
