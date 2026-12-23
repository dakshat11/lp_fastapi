from fastapi import FastAPI
from core.database import Base, engine

from api.endpoint import router
Base.metadata.create_all(bind= engine)
app = FastAPI(
    title = "Logipool",
    description = "Job ready teaching patform.",
    version = "0.1.0"
)

app.include_router(router, prefix="/api/v1")


@app.get("/health")
def health_check():
    return {"status": "ok"}

