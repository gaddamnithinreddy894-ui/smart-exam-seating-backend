from sqlalchemy import (
    Column,
    Integer,
    String
)

from app.core.database import Base


class Result(Base):

    __tablename__ = "results"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    result_type = Column(String)

    branch = Column(String)

    year = Column(String)

    semester = Column(String)

    result_link = Column(String)