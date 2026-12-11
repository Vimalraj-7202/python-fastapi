from model.user_model import User
from services.user_service import create_user,getall_users,login_user

async def create_user_controller(user:User):
    userData=user.model_dump()
    return await create_user(userData)

async def getall_users_controller():
    return await getall_users()
#login

async def login_controller(email:str,password:str):
    return await login_user(email,password)
