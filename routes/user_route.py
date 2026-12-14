from fastapi import APIRouter,Depends
from model.user_model import User
from controller.user_controller import (create_user_controller,getall_users_controller,login_controller)
from utils.auth import get_current_user

router=APIRouter()
@router.post("/create_user")
async def create_user(user:User):
    return await create_user_controller(user)
@router.get("/getall_users")
async def get_all_users():
    return await getall_users_controller()

@router.post("/login")
async def login(email:str,password:str):
    return await login_controller(email,password)

@router.get("/profile")
async def get_profile(
    current_user: str = Depends(get_current_user)
):
    return {
        "message": "Authenticated successfully",
        "email": current_user
    }