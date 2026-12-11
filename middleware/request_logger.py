from fastapi import Request
from datetime import datetime

async def log_requests(request: Request):

    current_time = datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")

    print(f"[{current_time}] {request.method} {request.url.path}")