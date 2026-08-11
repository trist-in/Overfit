"""FastAPI application entrypoint."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import problems, users, progress, sessions
from app.config import settings

app = FastAPI(title="ML Interview Prep API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(problems.router, prefix="/api/problems", tags=["problems"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(progress.router, prefix="/api/progress", tags=["progress"])
app.include_router(sessions.router, prefix="/api/sessions", tags=["sessions"])


@app.get("/health")
def health_check():
    return {"status": "ok"}
