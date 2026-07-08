from fastapi import FastAPI, HTTPException

from app.schemas import ProductRequest
from app.services import (
    create_product,
    delete_product,
    get_all_products,
    get_product,
)

app = FastAPI(
    title="Product API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "application": "FastAPI Demo",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "UP"
    }


@app.get("/products")
def list_products():
    return get_all_products()


@app.get("/products/{product_id}")
def product(product_id: int):
    item = get_product(product_id)

    if not item:
        raise HTTPException(404, "Product not found")

    return item


@app.post("/products", status_code=201)
def add_product(request: ProductRequest):
    return create_product(
        request.name,
        request.price
    )


@app.delete("/products/{product_id}")
def remove_product(product_id: int):
    item = delete_product(product_id)

    if not item:
        raise HTTPException(404, "Product not found")

    return {
        "message": "Product deleted successfully"
    }