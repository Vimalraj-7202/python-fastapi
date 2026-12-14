import mailtrap as mt
import os
from dotenv import load_dotenv
load_dotenv()

MAILTRAP_KEY = os.getenv("MAILTRAP_KEY")
MAILTRAP_INBOX_ID = int(os.getenv("MAILTRAP_INBOX_ID"))
def sendEmail(useremail:str,username:str):
    mail=mt.Mail(
        sender=
            mt.Address(
                email="hello@example.com"
            ),to=[
            mt.Address(
                email=useremail,
                name=username
            )
        ],
        subject="You got a new Email!",
        text=f"Hello {username}!"
    )
    client=mt.MailtrapClient(
        token=MAILTRAP_KEY,
        sandbox=True,
        sandbox_id=MAILTRAP_INBOX_ID

    )
    client.send(mail)

