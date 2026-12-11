from pydantic import BaseModel


class User(BaseModel):
    username: str
    email: str
    password: str
    age: int


USER_COLLECTION = "users"
