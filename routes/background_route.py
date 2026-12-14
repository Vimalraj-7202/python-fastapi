from fastapi import BackgroundTasks, APIRouter
from utils.email import send_welcome_email

router = APIRouter()

@router.post("/backgroud_task")
async def send_email(
    username: str,
    recipient_email: str,
    background_tasks: BackgroundTasks
):
    background_tasks.add_task(
        send_welcome_email,
        username,
        recipient_email
    )

    return {
        "message": "User created successfully",
        "email": recipient_email
    }