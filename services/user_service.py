from fastapi import HTTPException

from database.connection import db
user_collection = db["users"]

# add user
async def create_user(user_data):
    result = await user_collection.insert_one(user_data)
    return {
        "message": "User created successfully"
    }


#getallusers
async def getall_users():
    result=[]
    async for user in user_collection.find():
        user["_id"]=str(user["_id"])
        result.append(user)
    return result

#login
async def login_user(email:str,password:str):
    result=await user_collection.find_one({"email":email})
    if result is None:
        raise HTTPException(status_code=404,detail="User not found")
    if result["password"]!=password:
        raise HTTPException(status_code=401,detail="Invalid password")
    return {
        "message": "Login successful",
        "email":result["email"]
    }