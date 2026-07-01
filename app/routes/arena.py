import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.deps import get_current_user
from app.engine import execute_submission
from app.models import Difficulty, Problem, ProgressStatus, User, UserProgress
from app.schemas import ArenaResult, CodeSubmission, ProblemOut, UserProgressOut

router = APIRouter(prefix="/api/arena", tags=["arena"])

DIFFICULTY_XP: dict[Difficulty, int] = {
    Difficulty.EASY: 50,
    Difficulty.MEDIUM: 100,
    Difficulty.HARD: 200,
}

XP_PER_LEVEL = 500


@router.get("/problems", response_model=list[ProblemOut])
def list_problems(db: Annotated[Session, Depends(get_db)]) -> list[Problem]:
    return db.query(Problem).all()


@router.get("/progress", response_model=list[UserProgressOut])
def my_progress(
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> list[UserProgress]:
    return db.query(UserProgress).filter(UserProgress.user_id == current_user.id).all()


@router.post("/submit", response_model=ArenaResult)
def submit(
    submission: CodeSubmission,
    db: Annotated[Session, Depends(get_db)],
    current_user: Annotated[User, Depends(get_current_user)],
) -> ArenaResult:
    problem = db.query(Problem).filter(Problem.slug == submission.problem_id).first()
    if problem is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Unknown problem '{submission.problem_id}'",
        )

    execution = execute_submission(submission)

    progress = (
        db.query(UserProgress)
        .filter(UserProgress.user_id == current_user.id, UserProgress.problem_id == problem.id)
        .first()
    )
    if progress is None:
        progress = UserProgress(user_id=current_user.id, problem_id=problem.id, best_damage_dealt=0)
        db.add(progress)

    # XP is only awarded for improving on a prior best score, so resubmitting
    # the same solution repeatedly can't be used to farm XP.
    previous_best = progress.best_damage_dealt
    new_best = max(previous_best, int(execution.damage_dealt))
    xp_gained = round(DIFFICULTY_XP[problem.difficulty] * (new_best - previous_best) / 100)
    progress.best_damage_dealt = new_best

    defeated = execution.success and not execution.boss_counter_attack
    if defeated and progress.status != ProgressStatus.DEFEATED:
        progress.status = ProgressStatus.DEFEATED
        progress.completed_at = datetime.datetime.now(datetime.timezone.utc)
    elif progress.status != ProgressStatus.DEFEATED:
        progress.status = ProgressStatus.ATTEMPTED

    previous_level = current_user.level
    current_user.current_xp += xp_gained
    current_user.level = current_user.current_xp // XP_PER_LEVEL + 1

    db.commit()
    db.refresh(progress)
    db.refresh(current_user)

    return ArenaResult(
        execution=execution,
        xp_gained=xp_gained,
        total_xp=current_user.current_xp,
        level=current_user.level,
        leveled_up=current_user.level > previous_level,
        problem_status=progress.status.value,
    )
