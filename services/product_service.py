from database.connection import db
from fastapi import HTTPException
product_collection=db["products"]


# CREATE PRODUCT
async def create_product(product_data):
    await product_collection.insert_one(product_data)

    return {
        "message": "Product created successfully"
    }


# GET ALL PRODUCTS
async def getall_products(page:int,limit:int):
    skip=(page-1)*limit
    result = []
    async for product in product_collection.find().skip(skip).limit(limit):
        product["_id"] = str(product["_id"])
        result.append(product)
    return result


# UPDATE PRODUCT
async def update_product(product_id: int, product_data: dict):
    result = await product_collection.update_one(
        {"id": product_id},
        {"$set": product_data}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Product not found")

    return {
        "message": "Product updated successfully"
    }


# DELETE PRODUCT
async def delete_product(product_id: int):
    result = await product_collection.delete_one(
        {"id": product_id}
    )

    if result.deleted_count == 0:
        return {
            "message": "Product not found"
        }

    return {
        "message": "Product deleted successfully"
    }


#get product by_ID
async def getProduct_byId(product_id:int):
    product=await product_collection.find_one({"id":product_id})
    if product is None:
        raise HTTPException(status_code=404,detail="Product not found")
    product["_id"]=str(product["_id"])
    return product