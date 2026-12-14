from fastapi import HTTPException
from utils.password import password_hash
from database.connection import db
from utils.jwt import create_access_token,verify_token,create_refresh_token
import os
import mailtrap as mt
from dotenv import load_dotenv
load_dotenv()
MAILTRAP_API_KEY = os.getenv("MAILTRAP_KEY")
MAILTRAP_INBOX_ID = int(os.getenv("MAILTRAP_INBOX_ID"))
user_collection = db["users"]


# add user
async def create_user(user_data):
    user_data["password"]=password_hash.hash(user_data["password"])
    result = await user_collection.insert_one(user_data)
    return {
        "message": "User created successfully"
    }

#getallusers
async def getall_users():
    result = []
    async for user in user_collection.find():
        user["_id"] = str(user["_id"])
        user.pop("password", None)
        result.append(user)

    return result

#user login
async def login_user(email:str,password:str):
    result=await user_collection.find_one({"email":email})
    if result is None:
        raise HTTPException(status_code=404,detail="User not found")

    if not password_hash.verify(password, result["password"]):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )
    access_token = create_access_token(
        data={"sub": result["email"]}
    )
    refresh_token = create_refresh_token(
        data={"sub": result["email"]}
    )
    # Send login notification
    mail = mt.Mail(
        sender=mt.Address(
            email="hello@example.com",
            name="FastAPI Application"
        ),
        to=[mt.Address(email=email)],
        subject="Login Notification",
        text="Your account has been logged in successfully."
    )
    client = mt.MailtrapClient(
        token=MAILTRAP_API_KEY,
        sandbox=True,
        sandbox_id=MAILTRAP_INBOX_ID
    )
    client.send(mail)
    return {
        "message": "Login successful",
        "access_token": access_token,

        "refresh_token": refresh_token,
        "token_type": "bearer"
    }

#generate refresh token
async def refresh_access_token(refresh_token: str):
    payload = verify_token(refresh_token)
    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token"
        )
    email = payload.get("sub")
    if not email:
        raise HTTPException(
            status_code=401,
            detail="Invalid token payload"
        )
    new_access_token = create_access_token(
        data={"sub": email, "type": "access"}
    )
    return {
        "access_token": new_access_token,
        "token_type": "bearer"
    }