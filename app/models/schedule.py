
from sqlalchemy import Column, Integer, String

from app.core.database import Base


class Schedule(Base):

    __tablename__ = "schedules"


    id = Column(Integer, primary_key=True, index=True)

    branch = Column(String)

    year = Column(String)

    semester = Column(String)

    subject_code = Column(String)

    subject_name = Column(String)

    exam_date = Column(String)

    exam_time = Column(String)

