
import re
from typing import Any

from src.infrastructure.repositories.customer_repository import CustomerRepository
from src.shared.logger import get_logger

logger = get_logger(__name__)


class CustomerService:
    def __init__(self):
        self.customer_repository = CustomerRepository()

    def create_customer(self, customer: dict[str, Any]) -> str:
        if not isinstance(customer, dict):
            raise ValueError("Customer must be a dictionary.")

        required_fields = [
            "customer_id",
            "name",
            "email"
        ]

        missing_fields = [
            field for field in required_fields
            if field not in customer
        ]

        if missing_fields:
            raise ValueError(
                f"Missing customer fields: {missing_fields}"
            )

        if not isinstance(customer["name"], str) or not customer["name"].strip():
            raise ValueError("Customer name must be a non-empty string.")

        email = customer["email"]

        if not isinstance(email, str) or not email.strip():
            raise ValueError("Customer email must be a non-empty string.")

        email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        if not re.fullmatch(email_pattern, email.strip()):
            raise ValueError("Invalid email address.")

        if self.customer_repository.exists_by_customer_id(
            customer["customer_id"]
        ):
            raise ValueError(
                f"Customer ID already exists: {customer['customer_id']}"
            )

        customer_id = self.customer_repository.insert_one(customer)

        logger.info(
            "Customer created successfully. ID: %s",
            customer_id
        )

        return customer_id
