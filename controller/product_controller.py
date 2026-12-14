from model.product_model import Product
from services.product_service import create_product,getall_products,update_product,delete_product,getProduct_byId

async def create_product_controller(product:Product):
    product_data=product.model_dump()
    return await create_product(product_data)

async def get_all_products_controller(page:int,limit:int):
    return await getall_products(page,limit)

async def update_product_controller(product_id:int,product:Product):
    product_data=product.model_dump()
    return await update_product(product_id,product_data)

async def delete_product_controller(product_id:int):
    product_data=await delete_product(product_id)
    return {
        "message":"Product deleted successfully"
    }
async def getproduct_byId_controller(product_id:int):
    product_data=await getProduct_byId(product_id)
    return product_data