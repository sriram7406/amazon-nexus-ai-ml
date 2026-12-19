
from pydantic import BaseModel, Field
from typing import Optional


class Product(BaseModel):
    name: str
    description: str
    price: float = Field(gt=0)
    category: str
    stock: int = Field(ge=0)
    image_url: Optional[str] = None
