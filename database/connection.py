import os
from dotenv import load_dotenv
from pymongo import AsyncMongoClient


load_dotenv()
Mongo_URL=os.getenv('MONGO_URL')
DATABASE_NAME=os.getenv('DATABASE_NAME')
client=AsyncMongoClient(Mongo_URL)
db=client[DATABASE_NAME]
