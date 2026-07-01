import datetime
import enum

from sqlalchemy import JSON, DateTime, Enum, ForeignKey, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Difficulty(str, enum.Enum):
    EASY = "Easy"
    MEDIUM = "Medium"
    HARD = "Hard"


class Category(str, enum.Enum):
    ARRAYS = "Arrays"
    LINKED_LISTS = "Linked Lists"
    TREES = "Trees"


class ProgressStatus(str, enum.Enum):
    ATTEMPTED = "Attempted"
    DEFEATED = "Defeated"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    level: Mapped[int] = mapped_column(default=1)
    current_xp: Mapped[int] = mapped_column(default=0)
    titles: Mapped[str] = mapped_column(String(100), default="Novice")

    progress: Mapped[list["UserProgress"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class Problem(Base):
    __tablename__ = "problems"

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(200))
    difficulty: Mapped[Difficulty] = mapped_column(
        Enum(Difficulty, values_callable=lambda enum_cls: [member.value for member in enum_cls])
    )
    category: Mapped[Category] = mapped_column(
        Enum(Category, values_callable=lambda enum_cls: [member.value for member in enum_cls])
    )
    description: Mapped[str] = mapped_column(Text)
    visual_metaphor_prompt: Mapped[str] = mapped_column(Text)

    progress: Mapped[list["UserProgress"]] = relationship(
        back_populates="problem", cascade="all, delete-orphan"
    )


class UserProgress(Base):
    __tablename__ = "user_progress"
    __table_args__ = (UniqueConstraint("user_id", "problem_id", name="uq_user_problem"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    problem_id: Mapped[int] = mapped_column(ForeignKey("problems.id"))
    status: Mapped[ProgressStatus] = mapped_column(
        Enum(ProgressStatus, values_callable=lambda enum_cls: [member.value for member in enum_cls]),
        default=ProgressStatus.ATTEMPTED,
    )
    completed_at: Mapped[datetime.datetime | None] = mapped_column(DateTime, nullable=True)
    best_damage_dealt: Mapped[int] = mapped_column(default=0)

    user: Mapped["User"] = relationship(back_populates="progress")
    problem: Mapped["Problem"] = relationship(back_populates="progress")


class StudyModule(Base):
    __tablename__ = "study_modules"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    data_structure_type: Mapped[str] = mapped_column(String(100))
    conceptual_breakdown: Mapped[str] = mapped_column(Text)
    interactive_quiz_data: Mapped[dict] = mapped_column(JSON)
