from app.models import Product

products = {}
next_id = 1


def get_all_products():
    return list(products.values())


def get_product(product_id: int):
    return products.get(product_id)


def create_product(name: str, price: float):
    global next_id

    product = Product(
        id=next_id,
        name=name,
        price=price
    )

    products[next_id] = product
    next_id += 1

    return product


def delete_product(product_id: int):
    return products.pop(product_id, None)