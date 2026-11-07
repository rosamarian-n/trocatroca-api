import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app import models
from app.database import Base, engine
from app.routes.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Doação JD Boavista API",
    description="API para conectar doadores e interessados.",
    version="0.3.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        os.getenv("FRONTEND_ORIGIN", "https://<seu-site>.netlify.app"),
        "http://localhost:5500",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy", "version": "0.3.0"}
