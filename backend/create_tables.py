from app.database.base import Base
from app.database.connection import engine

from app.models import (
    User,
    Test,
    Section,
    Question,
    Attempt,
    Answer,
    Result,
    ProctoringLog
)


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("All AssessIQ database tables created successfully!")


if __name__ == "__main__":
    create_tables()
