
from src.application import CustomerService
from src.infrastructure.database import close_connection

service = CustomerService()

customer = {
    "customer_id": 987654,
    "name": "Test User",
    "email": "test987654@example.com"
}

try:
    first_id = service.create_customer(customer)
    print("First customer created:", first_id)

    try:
        service.create_customer(customer)
        print("ERROR: Duplicate was accepted")

    except ValueError as error:
        print("Duplicate rejected:", error)

    print(
        "Deleted:",
        service.customer_repository.delete_by_id(first_id)
    )

finally:
    close_connection()
