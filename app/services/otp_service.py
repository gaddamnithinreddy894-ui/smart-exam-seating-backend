from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
import random

# Store OTPs temporarily
otp_store = {}

# Gmail SMTP Configuration
conf = ConnectionConfig(
    MAIL_USERNAME="gaddamnithinreddy894@gmail.com",
    MAIL_PASSWORD="uzme ydas bglm hbsn",
    MAIL_FROM="gaddamnithinreddy894@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
)

def generate_otp(email: str):
    otp = str(random.randint(100000, 999999))
    otp_store[email] = otp
    return otp

async def send_otp_email(email: str, otp: str):
    html_body = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f4f4;
                padding: 20px;
            }}
            .container {{
                max-width: 500px;
                margin: auto;
                background: white;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.1);
                text-align: center;
            }}
            .otp {{
                font-size: 32px;
                font-weight: bold;
                color: #2563eb;
                letter-spacing: 5px;
                margin: 20px 0;
            }}
            .footer {{
                margin-top: 20px;
                font-size: 12px;
                color: gray;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Email Verification</h2>
            <p>Hello,</p>
            <p>Your One-Time Password (OTP) for verification is:</p>

            <div class="otp">{otp}</div>

            <p>This OTP is valid for <b>5 minutes</b>.</p>
            <p>Please do not share this OTP with anyone.</p>

            <div class="footer">
                Smart Exam Seating System
            </div>
        </div>
    </body>
    </html>
    """

    message = MessageSchema(
        subject="🔐 Verify Your Email Address - OTP Code",
        recipients=[email],
        body=html_body,
        subtype="html"
    )

    fm = FastMail(conf)
    await fm.send_message(message)

# Verify OTP
def verify_otp(email: str, otp: str):
    stored_otp = otp_store.get(email)

    if stored_otp is None:
        return {
            "success": False,
            "message": "OTP not found or expired"
        }

    if stored_otp != otp:
        return {
            "success": False,
            "message": "Invalid OTP"
        }

    del otp_store[email]

    return {
        "success": True,
        "message": "OTP Verified Successfully"
    }