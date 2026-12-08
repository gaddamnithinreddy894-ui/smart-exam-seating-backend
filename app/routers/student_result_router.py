from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.student_result import StudentResult

router = APIRouter()


@router.get("/student-result/{hallticket}")
def get_student_result(
    hallticket: str,
    link: str,
    db: Session = Depends(get_db)
):

    results = (
        db.query(StudentResult)
        .filter(
            StudentResult.hallticket == hallticket,
            StudentResult.result_link == link
        )
        .all()
    )

    if not results:
        return {
            "message":
            "Student Not Found"
        }

    return results