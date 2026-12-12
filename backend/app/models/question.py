from datetime import datetime

from sqlalchemy import (
    String,
    Text,
    Integer,
    Float,
    DateTime,
    ForeignKey,
    JSON,
    func,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class Question(Base):

    __tablename__ = "questions"

    __table_args__ = (
        CheckConstraint(
            "marks >= 0",
            name="check_question_marks"
        ),
        CheckConstraint(
            "negative_marks >= 0",
            name="check_negative_marks"
        ),
        CheckConstraint(
            "position > 0",
            name="check_question_position"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    section_id: Mapped[int] = mapped_column(
        ForeignKey("sections.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    question_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    options: Mapped[list[str]] = mapped_column(
        JSON,
        nullable=False
    )

    correct_option: Mapped[str] = mapped_column(
        String(10),
        nullable=False
    )

    explanation: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    marks: Mapped[float] = mapped_column(
        Float,
        default=1.0,
        nullable=False
    )

    negative_marks: Mapped[float] = mapped_column(
        Float,
        default=0.0,
        nullable=False
    )

    position: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
