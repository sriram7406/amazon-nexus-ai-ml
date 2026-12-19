
from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from datetime import datetime, timezone

from database.connection import db
from database.jwt_handler import get_current_user
from schemas.cart import CartItem, CartUpdate

router = APIRouter(prefix="/cart", tags=["Cart"])

cart_collection = db["carts"]
products_collection = db["products"]


@router.post("/add")
def add_to_cart(
    item: CartItem,
    current_user: dict = Depends(get_current_user)
):
    if not ObjectId.is_valid(item.product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    product = products_collection.find_one({
        "_id": ObjectId(item.product_id)
    })

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.get("stock", 0) < item.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    user_id = current_user["_id"]

    cart = cart_collection.find_one({"user_id": user_id})

    if cart:
        existing_item = next(
            (
                cart_item for cart_item in cart.get("items", [])
                if cart_item["product_id"] == item.product_id
            ),
            None
        )

        if existing_item:
            new_quantity = existing_item["quantity"] + item.quantity

            if new_quantity > product.get("stock", 0):
                raise HTTPException(
                    status_code=400,
                    detail="Insufficient stock"
                )

            cart_collection.update_one(
                {
                    "user_id": user_id,
                    "items.product_id": item.product_id
                },
                {
                    "$inc": {"items.$.quantity": item.quantity},
                    "$set": {"updated_at": datetime.now(timezone.utc)}
                }
            )
        else:
            cart_collection.update_one(
                {"user_id": user_id},
                {
                    "$push": {
                        "items": {
                            "product_id": item.product_id,
                            "name": product["name"],
                            "price": product["price"],
                            "quantity": item.quantity
                        }
                    },
                    "$set": {"updated_at": datetime.now(timezone.utc)}
                }
            )
    else:
        cart_collection.insert_one({
            "user_id": user_id,
            "items": [{
                "product_id": item.product_id,
                "name": product["name"],
                "price": product["price"],
                "quantity": item.quantity
            }],
            "created_at": datetime.now(timezone.utc)
        })

    return {"message": "Product added to cart successfully"}


@router.get("/")
def get_cart(
    current_user: dict = Depends(get_current_user)
):
    cart = cart_collection.find_one({
        "user_id": current_user["_id"]
    })

    if not cart:
        return {
            "message": "Cart retrieved successfully",
            "items": [],
            "total_amount": 0
        }

    total_amount = sum(
        item["price"] * item["quantity"]
        for item in cart.get("items", [])
    )

    cart["_id"] = str(cart["_id"])
    cart["user_id"] = str(cart["user_id"])

    return {
        "message": "Cart retrieved successfully",
        "items": cart.get("items", []),
        "total_amount": total_amount
    }


@router.delete("/remove/{product_id}")
def remove_from_cart(
    product_id: str,
    current_user: dict = Depends(get_current_user)
):
    if not ObjectId.is_valid(product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    result = cart_collection.update_one(
        {"user_id": current_user["_id"]},
        {
            "$pull": {
                "items": {"product_id": product_id}
            },
            "$set": {"updated_at": datetime.now(timezone.utc)}
        }
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Cart not found")

    return {"message": "Product removed from cart successfully"}


@router.put("/update")
def update_cart_quantity(
    item: CartItem,
    current_user: dict = Depends(get_current_user)
):
    if not ObjectId.is_valid(item.product_id):
        raise HTTPException(status_code=400, detail="Invalid product ID")

    product = products_collection.find_one({
        "_id": ObjectId(item.product_id)
    })

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    if product.get("stock", 0) < item.quantity:
        raise HTTPException(status_code=400, detail="Insufficient stock")

    result = cart_collection.update_one(
        {
            "user_id": current_user["_id"],
            "items.product_id": item.product_id
        },
        {
            "$set": {
                "items.$.quantity": item.quantity,
                "updated_at": datetime.now(timezone.utc)
            }
        }
    )

    if result.matched_count == 0:
        raise HTTPException(
            status_code=404,
            detail="Product not found in cart"
        )

    return {"message": "Cart quantity updated successfully"}
