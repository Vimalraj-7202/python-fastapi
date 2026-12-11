from services.plant_service import create_plant,getall_plants
from model.plant_model import Plant

async def create_Plant_controller(plant:Plant):
    plant_data=plant.model_dump()
    return await create_plant(plant_data)

async def getallplants_controller():
    return await getall_plants()
