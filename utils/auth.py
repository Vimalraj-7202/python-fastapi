
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from utils.jwt import verify_token

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    # Extract token
    token = credentials.credentials

    # Verify token
    payload = verify_token(token)

    # Extract email from JWT payload
    email = payload.get("sub")

    return email
