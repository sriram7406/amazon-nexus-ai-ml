
from fastapi import APIRouter, HTTPException, Depends
from bson import ObjectId

from database.connection import db
from database.jwt_handler import get_admin_user
from schemas.product import Product

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

products_collection = db["products"]


# ADD PRODUCT - ADMIN ONLY
@router.post("/")
def add_product(
    product: Product,
    current_user: dict = Depends(get_admin_user)
):
    product_data = product.model_dump()
    result = products_collection.insert_one(product_data)

    return {
        "message": "Product added successfully!",
        "product_id": str(result.inserted_id)
    }


# GET ALL PRODUCTS - PUBLIC
@router.get("/")
def get_products():
    products = list(products_collection.find())

    for product in products:
        product["_id"] = str(product["_id"])

    return {
        "message": "Products fetched successfully!",
        "products": products
    }


# GET PRODUCT BY ID - PUBLIC
@router.get("/{product_id}")
def get_product_by_id(product_id: str):

    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    product = products_collection.find_one(
        {"_id": ObjectId(product_id)}
    )

    if not product:
        raise HTTPException(404, "Product not found")

    product["_id"] = str(product["_id"])

    return {
        "message": "Product found",
        "product": product
    }


# UPDATE PRODUCT - ADMIN ONLY
@router.put("/{product_id}")
def update_product(
    product_id: str,
    product: Product,
    current_user: dict = Depends(get_admin_user)
):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    result = products_collection.update_one(
        {"_id": ObjectId(product_id)},
        {"$set": product.model_dump()}
    )

    if result.matched_count == 0:
        raise HTTPException(404, "Product not found")

    return {
        "message": "Product updated successfully!"
    }


# DELETE PRODUCT - ADMIN ONLY
@router.delete("/{product_id}")
def delete_product(
    product_id: str,
    current_user: dict = Depends(get_admin_user)
):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(400, "Invalid product ID")

    result = products_collection.delete_one(
        {"_id": ObjectId(product_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(404, "Product not found")

    return {
        "message": "Product deleted successfully!"
    }
