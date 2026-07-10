from pydantic import BaseModel


class ProductRequest(BaseModel):
    name: str
    price: float


class ProductResponse(ProductRequest):
    id: int
