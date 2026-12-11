from pydantic import BaseModel,Field

class Product(BaseModel):
    id:int=0
    name:str=Field(min_length=3,max_length=20)
    price:float=Field(gt=0)

PRODUCT_COLLECTION="products"