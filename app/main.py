from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import SessionLocal, init_db
from app.engine import execute_submission, get_health_status
from app.routes import arena, auth, study
from app.schemas import CodeSubmission, ExecutionResponse, HealthCheck
from app.seed import seed_initial_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    db = SessionLocal()
    try:
        seed_initial_data(db)
    finally:
        db.close()
    yield


app = FastAPI(title="ArcCode", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(study.router)
app.include_router(arena.router)


@app.get("/")
def root() -> dict:
    return {
        "name": "ArcCode",
        "status": "running",
        "docs": "/docs",
        "endpoints": [
            "/health",
            "/submit",
            "/api/auth/register",
            "/api/auth/login",
            "/api/auth/me",
            "/api/study/modules",
            "/api/study/progress-by-category",
            "/api/arena/problems",
            "/api/arena/progress",
            "/api/arena/submit",
        ],
    }


@app.get("/health", response_model=HealthCheck)
def health() -> HealthCheck:
    return get_health_status()


# Legacy unauthenticated endpoint kept for the existing frontend; prefer
# POST /api/arena/submit, which requires login and tracks XP/progress.
@app.post("/submit", response_model=ExecutionResponse)
def submit(submission: CodeSubmission) -> ExecutionResponse:
    return execute_submission(submission)
