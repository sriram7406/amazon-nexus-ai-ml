
from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from datetime import datetime, timezone

from database.connection import db
from database.jwt_handler import get_current_user, get_admin_user
from schemas.order import OrderCreate, OrderStatusUpdate

router = APIRouter(prefix="/orders", tags=["Orders"])

orders_collection = db["orders"]
products_collection = db["products"]
cart_collection = db["carts"]


# CREATE ORDER
@router.post("/")
def create_order(
    order: OrderCreate,
    current_user: dict = Depends(get_current_user)
):
    order_items = []
    total_amount = 0

    if not order.items:
        raise HTTPException(400, "Order must contain items")

    for item in order.items:
        if not ObjectId.is_valid(item.product_id):
            raise HTTPException(400, "Invalid product ID")

        product = products_collection.find_one({
            "_id": ObjectId(item.product_id)
        })

        if not product:
            raise HTTPException(404, "Product not found")

        if item.quantity <= 0:
            raise HTTPException(400, "Invalid quantity")

        if product.get("stock", 0) < item.quantity:
            raise HTTPException(400, "Insufficient stock")

        price = product["price"]
        subtotal = price * item.quantity
        total_amount += subtotal

        order_items.append({
            "product_id": item.product_id,
            "name": product["name"],
            "quantity": item.quantity,
            "price": price,
            "subtotal": subtotal
        })

    # Reduce stock
    for item in order_items:
        result = products_collection.update_one(
            {
                "_id": ObjectId(item["product_id"]),
                "stock": {"$gte": item["quantity"]}
            },
            {"$inc": {"stock": -item["quantity"]}}
        )

        if result.modified_count == 0:
            raise HTTPException(
                400,
                "Stock changed; please try again"
            )

    new_order = {
        "user_id": current_user["_id"],
        "items": order_items,
        "shipping_address": order.shipping_address,
        "total_amount": total_amount,
        "status": "Placed",
        "created_at": datetime.now(timezone.utc)
    }

    result = orders_collection.insert_one(new_order)

    cart_collection.delete_one({
        "user_id": current_user["_id"]
    })

    return {
        "message": "Order placed successfully",
        "order_id": str(result.inserted_id),
        "total_amount": total_amount,
        "status": "Placed"
    }


# GET MY ORDERS
@router.get("/my-orders")
def get_my_orders(
    current_user: dict = Depends(get_current_user)
):
    orders = list(orders_collection.find({
        "user_id": current_user["_id"]
    }))

    for order in orders:
        order["_id"] = str(order["_id"])
        order["user_id"] = str(order["user_id"])

    return {"orders": orders}


# GET ORDER BY ID
@router.get("/{order_id}")
def get_order_by_id(
    order_id: str,
    current_user: dict = Depends(get_current_user)
):
    if not ObjectId.is_valid(order_id):
        raise HTTPException(400, "Invalid order ID")

    order = orders_collection.find_one({
        "_id": ObjectId(order_id),
        "user_id": current_user["_id"]
    })

    if not order:
        raise HTTPException(404, "Order not found")

    order["_id"] = str(order["_id"])
    order["user_id"] = str(order["user_id"])

    return {
        "message": "Order retrieved successfully",
        "order": order
    }


# CANCEL ORDER
@router.put("/cancel/{order_id}")
def cancel_order(
    order_id: str,
    current_user: dict = Depends(get_current_user)
):
    if not ObjectId.is_valid(order_id):
        raise HTTPException(400, "Invalid order ID")

    order = orders_collection.find_one({
        "_id": ObjectId(order_id),
        "user_id": current_user["_id"]
    })

    if not order:
        raise HTTPException(404, "Order not found")

    if order["status"] != "Placed":
        raise HTTPException(
            400,
            "Order cannot be cancelled"
        )

    for item in order["items"]:
        products_collection.update_one(
            {"_id": ObjectId(item["product_id"])},
            {"$inc": {"stock": item["quantity"]}}
        )

    orders_collection.update_one(
        {
            "_id": ObjectId(order_id),
            "status": "Placed"
        },
        {"$set": {"status": "Cancelled"}}
    )

    return {
        "message": "Order cancelled successfully",
        "status": "Cancelled"
    }


# UPDATE ORDER STATUS - ADMIN ONLY
@router.put("/admin/{order_id}/status")
def update_order_status(
    order_id: str,
    status_update: OrderStatusUpdate,
    current_user: dict = Depends(get_admin_user)
):
    if not ObjectId.is_valid(order_id):
        raise HTTPException(400, "Invalid order ID")

    order = orders_collection.find_one({
        "_id": ObjectId(order_id)
    })

    if not order:
        raise HTTPException(404, "Order not found")

    allowed_transitions = {
        "Placed": "Confirmed",
        "Confirmed": "Shipped",
        "Shipped": "Delivered"
    }

    new_status = status_update.status

    if allowed_transitions.get(order["status"]) != new_status:
        raise HTTPException(
            400,
            "Invalid order status transition"
        )

    orders_collection.update_one(
        {"_id": ObjectId(order_id)},
        {"$set": {"status": new_status}}
    )

    return {
        "message": "Order status updated successfully",
        "status": new_status
    }
