from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Exam(Base):

    __tablename__ = "exams"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    subject_name = Column(
        String,
        nullable=False
    )

    exam_date = Column(
        String,
        nullable=False
    )

    exam_time = Column(
        String,
        nullable=False
    )

    room_number = Column(
        String,
        nullable=False
    )