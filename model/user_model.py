from pydantic import BaseModel

class User(BaseModel):
    username: str
    email: str
    password: str
    age: int
class RefreshTokenRequest(BaseModel):
    refresh_token: str

USER_COLLECTION = "users"
