
from backend.schemas import ProductCreate

product = ProductCreate(
    name="Wireless Mouse",
    description="Wireless Bluetooth Mouse",
    price=25.99,
    category="Electronics",
    stock_quantity=50
)

print(product)
print(product.model_dump())
