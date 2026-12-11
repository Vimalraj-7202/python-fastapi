from fastapi import FastAPI
from contextlib import asynccontextmanager
from database.connection import client
from routes.product_route import router as product_router
from routes.user_route import router as user_router
from routes.plant_route import router as plant_router
from middleware.request_logger import log_requests
from colorama import Fore, init
from fastapi.middleware.cors import CORSMiddleware

init(autoreset=True)


@asynccontextmanager
async def session(app: FastAPI):
    print(Fore.CYAN + """
    ==========================================
              F A S T   A P I
    ==========================================
    """)

    try:
        await client.admin.command("ping")
        print(Fore.GREEN + "[SUCCESS] MongoDB Connected")

        yield

    finally:
        await client.close()
        print(Fore.YELLOW + "[INFO] MongoDB Disconnected")


app = FastAPI(
    title="Fast API",
    description="Fast_API",
    version="1.0.0",
    lifespan=session
)
app.middleware(log_requests)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"])
app.include_router(product_router)
app.include_router(user_router)
app.include_router(plant_router)
