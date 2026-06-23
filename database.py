from pymongo import MongoClient
from config import MONGO_URI

client = MongoClient(MONGO_URI)

db = client["ecommerce_db"]

users = db["users"]

products = db["products"]

cart = db["cart"]

orders = db["orders"]

print("MongoDB Connected Successfully")