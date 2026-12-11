from fastapi import APIRouter
from database.connection import db
from controller.plant_controller import create_Plant_controller,getallplants_controller
from model.plant_model import Plant
plant_collection=db["plant"]

router=APIRouter()

@router.post("/create_plant")
async def create_plant(plant:Plant):
    return await create_Plant_controller(plant)

@router.get("/getall_plants")
async def getallplants():
    return await getallplants_controller()
