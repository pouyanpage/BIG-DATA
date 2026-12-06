
from src.application import ProductService
from src.infrastructure.database import close_connection

service = ProductService()

product = {
    "product_id": 987654,
    "name": "Test Laptop",
    "price": 1500,
    "stock": 10
}

try:
    first_id = service.create_product(product)
    print("First product created:", first_id)

    try:
        service.create_product(product)
        print("ERROR: Duplicate was accepted")

    except ValueError as error:
        print("Duplicate rejected:", error)

    print(
        "Deleted:",
        service.product_repository.delete_by_id(first_id)
    )

finally:
    close_connection()
