from datetime import datetime
from typing import Any, Optional

from pydantic import BaseModel


class HealthCheck(BaseModel):
    status: str


class CodeSubmission(BaseModel):
    problem_id: str
    language: str
    user_code: str


class TestCaseResult(BaseModel):
    input: Any
    expected: Any
    actual: Any
    passed: bool
    stdout: str


class ExecutionResponse(BaseModel):
    success: bool
    total_tests: int
    passed_tests: int
    damage_dealt: float
    boss_counter_attack: bool
    results: list[TestCaseResult]
    error: Optional[str] = None


class UserCreate(BaseModel):
    username: str
    email: str
    password: str


class UserOut(BaseModel):
    id: int
    username: str
    email: str
    level: int
    current_xp: int
    titles: str

    model_config = {"from_attributes": True}


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProblemOut(BaseModel):
    id: int
    slug: str
    title: str
    difficulty: str
    category: str
    description: str
    visual_metaphor_prompt: str

    model_config = {"from_attributes": True}


class UserProgressOut(BaseModel):
    problem_id: int
    status: str
    completed_at: Optional[datetime]
    best_damage_dealt: int

    model_config = {"from_attributes": True}


class StudyModuleOut(BaseModel):
    id: int
    title: str
    data_structure_type: str
    conceptual_breakdown: str
    interactive_quiz_data: dict

    model_config = {"from_attributes": True}


class ArenaResult(BaseModel):
    execution: ExecutionResponse
    xp_gained: int
    total_xp: int
    level: int
    leveled_up: bool
    problem_status: str
