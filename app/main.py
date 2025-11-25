from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="MindsDB Gist Proxy Service")

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/ready")
def ready():
    return {"status": "ready"}
