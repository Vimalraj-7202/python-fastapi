from fastapi import BackgroundTasks, APIRouter
from utils.background_task import sendEmail
router=APIRouter()

@router.post("/sendEmail")
async def send_email(username:str,useremail:str,background_tasks:BackgroundTasks):
    background_tasks.add_task(sendEmail, useremail, username)
    return{
        "message":"Email sent successfully"
    }
