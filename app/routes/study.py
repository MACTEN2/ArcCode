from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.models import Category, Problem, ProgressStatus, StudyModule, User, UserProgress
from app.schemas import StudyModuleOut

router = APIRouter(prefix="/api/study", tags=["study"])


@router.get("/modules", response_model=list[StudyModuleOut])
def list_modules(db: Annotated[Session, Depends(get_db)]) -> list[StudyModule]:
    return db.query(StudyModule).all()


@router.get("/modules/{module_id}", response_model=StudyModuleOut)
def get_module(module_id: int, db: Annotated[Session, Depends(get_db)]) -> StudyModule:
    module = db.get(StudyModule, module_id)
    if module is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Study module not found")
    return module


@router.get("/progress-by-category")
def progress_by_category(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> dict[str, dict[str, int]]:
    summary: dict[str, dict[str, int]] = {category.value: {"total": 0, "defeated": 0} for category in Category}

    progress_by_problem_id = {
        entry.problem_id: entry
        for entry in db.query(UserProgress).filter(UserProgress.user_id == current_user.id).all()
    }

    for problem in db.query(Problem).all():
        bucket = summary[problem.category.value]
        bucket["total"] += 1
        entry = progress_by_problem_id.get(problem.id)
        if entry is not None and entry.status == ProgressStatus.DEFEATED:
            bucket["defeated"] += 1

    return summary
