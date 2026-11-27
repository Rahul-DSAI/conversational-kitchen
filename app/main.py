from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Conversational Kitchen Demo",
    description="A synthetic recipe, pantry, and chat API for portfolio demonstration.",
    version="1.0.0",
)
app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok", "mode": "demo"}
