from pydantic import BaseModel, Field

class CartItem(BaseModel):
    product_id: str
    quantity: int = Field(gt=0)

class CartUpdate(BaseModel):
    quantity: int = Field(gt=0)