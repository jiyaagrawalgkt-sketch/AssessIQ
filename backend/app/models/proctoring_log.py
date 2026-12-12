from datetime import datetime

from sqlalchemy import (
    Integer,
    String,
    DateTime,
    ForeignKey,
    JSON,
    func,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class ProctoringLog(Base):

    __tablename__ = "proctoring_logs"

    __table_args__ = (
        CheckConstraint(
            "event_type IN "
            "('TAB_SWITCH', 'FULLSCREEN_EXIT', "
            "'COPY_ATTEMPT', 'PASTE_ATTEMPT')",
            name="check_proctoring_event"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    attempt_id: Mapped[int] = mapped_column(
        ForeignKey("attempts.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    event_type: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    event_details: Mapped[dict | None] = mapped_column(
        JSON,
        nullable=True
    )

    occurred_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
