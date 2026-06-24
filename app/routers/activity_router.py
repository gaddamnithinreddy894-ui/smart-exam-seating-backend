from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.student_activity import StudentActivity

router = APIRouter()


@router.get("/activity/{email}")
def get_activity(
    email: str,
    db: Session = Depends(get_db)
):

    activities = (
        db.query(StudentActivity)
        .filter(StudentActivity.email == email)
        .all()
    )

    return [
        {
            "date": item.date,
            "count": item.count
        }
        for item in activities
    ]
@router.get("/test-activity")
def test_activity(
    db: Session = Depends(get_db)
):

    activity = StudentActivity(
        email="test@gmail.com",
        date="2026-06-24",
        count=1
    )

    db.add(activity)
    db.commit()

    return {
        "message": "Inserted"
    }