from pydantic import BaseModel

class Plant(BaseModel):
    plant_id:int
    name:str
    location:str|None=None

PLANT_COLLECTION="plants"