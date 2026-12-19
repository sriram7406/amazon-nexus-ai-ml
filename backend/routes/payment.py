
from fastapi import APIRouter, Depends, HTTPException
from bson import ObjectId
from datetime import datetime, timezone

from database.connection import db
from database.jwt_handler import get_current_user
from schemas.payment import PaymentCreate

router = APIRouter(prefix="/payments", tags=["Payments"])

payments_collection = db["payments"]
orders_collection = db["orders"]


@router.post("/create")
def create_payment(
    payment: PaymentCreate,
    current_user: dict = Depends(get_current_user)
):
    if not ObjectId.is_valid(payment.order_id):
        raise HTTPException(status_code=400, detail="Invalid order ID")

    order = orders_collection.find_one({
        "_id": ObjectId(payment.order_id),
        "user_id": current_user["_id"]
    })

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if order["status"] == "Cancelled":
        raise HTTPException(status_code=400, detail="Order is cancelled")

    existing_payment = payments_collection.find_one({
        "order_id": ObjectId(payment.order_id),
        "user_id": current_user["_id"]
    })

    if existing_payment:
        raise HTTPException(
            status_code=400,
            detail="Payment already exists for this order"
        )

    new_payment = {
        "order_id": ObjectId(payment.order_id),
        "user_id": current_user["_id"],
        "amount": order["total_amount"],
        "payment_method": payment.payment_method,
        "status": "Success",
        "created_at": datetime.now(timezone.utc)
    }

    result = payments_collection.insert_one(new_payment)

    return {
        "message": "Simulated payment successful",
        "payment_id": str(result.inserted_id),
        "order_id": payment.order_id,
        "amount": order["total_amount"],
        "payment_method": payment.payment_method,
        "status": "Success"
    }


@router.get("/my-payments")
def get_my_payments(
    current_user: dict = Depends(get_current_user)
):
    payments = list(payments_collection.find({
        "user_id": current_user["_id"]
    }))

    for payment in payments:
        payment["_id"] = str(payment["_id"])
        payment["order_id"] = str(payment["order_id"])
        payment["user_id"] = str(payment["user_id"])

    return {
        "message": "Payments retrieved successfully",
        "payments": payments
    }
