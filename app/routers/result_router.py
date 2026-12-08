from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    Form,
    HTTPException
)
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.result import Result
import shutil
import os

router = APIRouter()


# ==========================
# SAVE RESULT LINK
# ==========================
@router.post("/results/save")
def save_result(
    data: dict,
    db: Session = Depends(get_db)
):
    try:

        result = Result(
            result_type=data["result_type"],
            branch=data["branch"],
            year=data["year"],
            semester=data["semester"],
            result_link=data["result_link"]
        )

        db.add(result)
        db.commit()
        db.refresh(result)

        return {
            "success": True,
            "message": "Result Link Saved Successfully",
            "id": result.id
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================
# UPLOAD EXCEL FILE
# ==========================
@router.post("/results/upload")
async def upload_result(
    result_type: str = Form(...),
    branch: str = Form(...),
    year: str = Form(...),
    semester: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    try:

        os.makedirs(
            "uploads/results",
            exist_ok=True
        )

        filename = file.filename.replace(
            " ",
            "_"
        )

        file_path = (
            f"uploads/results/{filename}"
        )

        with open(
            file_path,
            "wb"
        ) as buffer:
            shutil.copyfileobj(
                file.file,
                buffer
            )

        # Save full URL so it can be opened
        full_url = (
            f"http://127.0.0.1:8000/{file_path}"
        )

        result = Result(
            result_type=result_type,
            branch=branch,
            year=year,
            semester=semester,
            result_link=full_url
        )

        db.add(result)
        db.commit()
        db.refresh(result)

        return {
            "success": True,
            "message": "Excel Uploaded Successfully",
            "result_link": full_url
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================
# GET ALL LINKS
# ==========================
@router.get("/results")
def get_results(
    db: Session = Depends(get_db)
):
    return db.query(Result).all()


# ==========================
# GET ONE RESULT
# ==========================
@router.get("/results/{id}")
def get_result(
    id: int,
    db: Session = Depends(get_db)
):
    result = (
        db.query(Result)
        .filter(Result.id == id)
        .first()
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Result Not Found"
        )

    return result


# ==========================
# DELETE RESULT
# ==========================
@router.delete("/results/{id}")
def delete_result(
    id: int,
    db: Session = Depends(get_db)
):
    result = (
        db.query(Result)
        .filter(Result.id == id)
        .first()
    )

    if not result:
        raise HTTPException(
            status_code=404,
            detail="Result Not Found"
        )

    db.delete(result)
    db.commit()

    return {
        "success": True,
        "message": "Result Deleted"
    }