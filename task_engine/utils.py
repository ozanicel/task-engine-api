import random
import logging
import requests
from django.core.mail import send_mail

def generate_otp():
    return str(random.randint(100000, 999999))


logger = logging.getLogger(__name__)

def send_otp_email(email, otp_code):
    api_key = config("BREVO_API_KEY", default="")
    sender_email = config("BREVO_SENDER_EMAIL", default=config("EMAIL_USER", default=""))
    sender_name = config("BREVO_SENDER_NAME", default="Task Engine")

    subject = "Task Engine - E-posta Doğrulama Kodu"
    text_content = (
        f"Sisteme kayit olduğunuz için teşekkürler\n\n"
        f"Doğrulama kodunuz: {otp_code}\n\n"
        f"Bu kodun geçerlilik süresi 5 dakikadir."
    )

    if not api_key or not sender_email:
        logger.error("BREVO_API_KEY or sender email is missing for OTP to %s", email)
        return

    payload = {
        "sender": {"name": sender_name, "email": sender_email},
        "to": [{"email": email}],
        "subject": subject,
        "textContent": text_content,
    }

    headers = {
        "accept": "application/json",
        "api-key": api_key,
        "content-type": "application/json",
    }

    try:
        response = requests.post(
            "https://api.brevo.com/v3/smtp/email",
            json=payload,
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
    except Exception as exc:
        logger.error("Brevo OTP email sending failed for %s: %s", email, exc)
