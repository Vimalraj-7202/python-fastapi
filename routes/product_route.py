from fastapi import APIRouter,status,Query,Depends
from model.product_model import Product
from controller.product_controller import (get_all_products_controller,create_product_controller,update_product_controller,delete_product_controller,getproduct_byId_controller)
from database.connection import db
from middleware.request_logger import log_requests

product_collection=db["products"]
router = APIRouter()
@router.get("/getall_products",dependencies=[Depends(log_requests)])
async def get_all_products(
        page:int=Query(1,ge=1),
        limit:int=Query(5,ge=1,le=100)
):
    return await get_all_products_controller(page,limit)

@router.post("/create_product",status_code=status.HTTP_201_CREATED)
async def create_product(product:Product):
    return await create_product_controller(product)

@router.put("/update_product/{product_id}")
async def update_product(product_id:int,product:Product):
    return await update_product_controller(product_id,product)
@router.delete("/delete_product/{product_id}")
async def delete_product(product_id:int):
    return await delete_product_controller(product_id)

@router.get("/getproduct")
async def get_product(product_id:int):
    return await getproduct_byId_controller(product_id)

#search product
@router.get("/searchProduct")
async def search_product(name:str=Query(min_length=3,max_length=20)):
    products=await product_collection.find({
        "name":{
            "$regex":name,
            "$options":"i"
        }
    },{
        "_id":0,
        "name":1,
        "price":1
    }).to_list(length=None)
    return products