from pydantic import BaseModel
from typing import Literal


class PaymentCreate(BaseModel):
    order_id: str
    payment_method: Literal["UPI", "Card", "NetBanking", "Cash"]