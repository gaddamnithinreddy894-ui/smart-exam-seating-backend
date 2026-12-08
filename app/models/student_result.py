from sqlalchemy import Column, Integer, String
from app.core.database import Base


class StudentResult(Base):
    __tablename__ = "student_results"

    id = Column(Integer, primary_key=True, index=True)

    hallticket = Column(String)
    student_name = Column(String)

    subject = Column(String)
    internal = Column(Integer)
    external = Column(Integer)
    grade = Column(String)

    result_type = Column(String)
    branch = Column(String)
    year = Column(String)
    semester = Column(String)
    result_link = Column(String)