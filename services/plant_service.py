from bson import ObjectId

from database.connection import db
from fastapi.exceptions import HTTPException
plant_collection=db["plants"]

#create plant
async def create_plant(plant_data):
    await  plant_collection.insert_one(plant_data)
    return {
        "message": "Product created successfully"
    }

#getall_plants
async def getall_plants():
    plants= await plant_collection.find().to_list(length=None)
    if len(plants) == 0:
        raise HTTPException(status_code=404, detail="Plants not found")
    for plant in plants:
        plant["_id"] = str(plant["_id"])
        plant["id"] = plant["_id"]

    return {
        "message": "Plant data retrieved successfully",
        "data": plants
    }

#update plant
async def update_plant(plant_id:str,plant_data:dict):
    if not ObjectId.is_valid(plant_id):
        raise HTTPException(status_code=400,detail="Plant not found")
    plants=await plant_collection.update_one({"_id":ObjectId(plant_id)},{"$set":plant_data})
    if plants.matched_count==0:
        raise HTTPException(status_code=404,detail="Plants not found")
    return {
        "message":"Plant updated successfully"
    }

