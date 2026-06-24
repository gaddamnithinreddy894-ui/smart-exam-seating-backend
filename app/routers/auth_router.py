from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from datetime import date
from app.models.student_activity import StudentActivity

from app.core.database import get_db
from app.models.user import User
from app.schemas.otp_schema import VerifyOTPRequest
from app.services.otp_service import generate_otp, send_otp_email
from app.services import auth_service

router = APIRouter()


# ==========================
# REGISTER
# ==========================

@router.post("/auth/register")
def register(
    name: str,
    email: str,
    password: str,
    db: Session = Depends(get_db)
):
    try:

        existing_user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )

        new_user = User(
            name=name,
            email=email,
            password=password,
            role="student"
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "success": True,
            "message": "Registration Successful"
        }

    except HTTPException:
        raise

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Database Error"
        )

    except Exception as e:
        print("ERROR:", e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
# ==========================
# LOGIN
# ==========================
# ==========================
# LOGIN
# ==========================

@router.post("/auth/login")
def login(
    email: str,
    password: str,
    db: Session = Depends(get_db)
):
    try:

        user = (
            db.query(User)
            .filter(
                User.email == email,
                User.password == password
            )
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Invalid Email or Password"
            )
            

        # ==========================
        # SAVE STUDENT ACTIVITY
        # ==========================

        

        # ==========================
        # LOGIN RESPONSE
        # ==========================

        return {
            "success": True,
            "role": user.role,
            "message": "Login Successful"
        }

    except HTTPException:
        raise

    except Exception as e:

        print("LOGIN ERROR:", e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
# GOOGLE REGISTER
# ==========================

@router.post("/auth/google-register")
def google_register(
    name: str,
    email: str,
    db: Session = Depends(get_db)
):
    try:

        existing_user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        if existing_user:
            return {
                "success": True,
                "message": "User Already Exists"
            }

        new_user = User(
            name=name,
            email=email,
            password="google_login",
            role="student"
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return {
            "success": True,
            "message": "Google User Saved"
        }

    except SQLAlchemyError:

        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Database Error"
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ==========================
# SEND OTP
# ==========================

@router.post("/send-otp")
async def send_otp(email: str):
    try:

        otp = generate_otp(email)

        await send_otp_email(
            email=email,
            otp=otp
        )

        return {
            "success": True,
            "message": "OTP Sent Successfully"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Failed to send OTP: {str(e)}"
        )


# ==========================
# VERIFY OTP
# ==========================

@router.post("/verify-otp")
async def verify_otp(data: VerifyOTPRequest):
    try:

        return await auth_service.verify_otp(
            data.email,
            data.otp
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )