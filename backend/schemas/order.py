from pydantic import BaseModel, Field
from typing import List


class OrderItem(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)


class OrderCreate(BaseModel):
    items: List[OrderItem]
    shipping_address: str
from typing import Literal

class OrderStatusUpdate(BaseModel):
    status: Literal["Confirmed", "Shipped", "Delivered"]