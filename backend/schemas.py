from pydantic import BaseModel, Field, ConfigDict


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str
    price: float = Field(..., gt=0)
    category: str
    stock_quantity: int = Field(..., ge=0)


class ProductResponse(ProductCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)