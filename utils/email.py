
import os
import mailtrap as mt
from dotenv import load_dotenv

load_dotenv()

MAILTRAP_API_KEY = os.getenv("MAILTRAP_KEY")
MAILTRAP_INBOX_ID = int(os.getenv("MAILTRAP_INBOX_ID"))

def send_welcome_email(username: str, recipient_email: str):

    mail = mt.Mail(
        sender=mt.Address(
            email="hello@example.com",
            name="FastAPI Application"
        ),
        to=[
            mt.Address(
                email=recipient_email,
                name=username
            )
        ],
        subject="Welcome to Our Application!",
        text=f"Hello {username}, welcome to our application!"
    )

    client = mt.MailtrapClient(
        token=MAILTRAP_API_KEY,
        sandbox=True,
        sandbox_id=MAILTRAP_INBOX_ID
    )

    client.send(mail)
