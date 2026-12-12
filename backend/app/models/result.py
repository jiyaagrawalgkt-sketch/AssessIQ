from datetime import datetime

from sqlalchemy import (
    Integer,
    Float,
    DateTime,
    ForeignKey,
    UniqueConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Result(Base):

    __tablename__ = "results"

    __table_args__ = (
        UniqueConstraint(
            "attempt_id",
            name="unique_attempt_result"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    attempt_id: Mapped[int] = mapped_column(
        ForeignKey("attempts.id"),
        nullable=False
    )

    total_questions: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    attempted_questions: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    correct_answers: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    wrong_answers: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False
    )

    score: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    accuracy: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    evaluated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
