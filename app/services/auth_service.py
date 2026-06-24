from app.services.otp_service import verify_otp as check_otp

async def verify_otp(email: str, otp: str):

    is_valid = check_otp(email, otp)

    if is_valid:

        return {
            "success": True,
            "message": "OTP Verified Successfully"
        }

    return {
        "success": False,
        "message": "Invalid OTP"
    }