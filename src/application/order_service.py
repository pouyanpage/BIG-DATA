
from typing import Any

from src.infrastructure.repositories.order_repository import OrderRepository
from src.infrastructure.repositories.customer_repository import CustomerRepository
from src.infrastructure.repositories.product_repository import ProductRepository
from src.shared.logger import get_logger

logger = get_logger(__name__)


class OrderService:
    def __init__(self):
        self.order_repository = OrderRepository()
        self.customer_repository = CustomerRepository()
        self.product_repository = ProductRepository()

    def create_order(self, order: dict[str, Any]) -> str:
        if not isinstance(order, dict):
            raise ValueError("Order must be a dictionary.")

        required_fields = [
            "customer_id",
            "product_id",
            "quantity",
            "status"
        ]

        missing_fields = [
            field for field in required_fields
            if field not in order
        ]

        if missing_fields:
            raise ValueError(
                f"Missing order fields: {missing_fields}"
            )

        customer_id = order["customer_id"]
        product_id = order["product_id"]
        quantity = order["quantity"]

        if isinstance(customer_id, bool) or not isinstance(customer_id, int):
            raise ValueError("Customer ID must be an integer.")

        if isinstance(product_id, bool) or not isinstance(product_id, int):
            raise ValueError("Product ID must be an integer.")

        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise ValueError("Order quantity must be an integer.")

        if quantity <= 0:
            raise ValueError("Order quantity must be greater than zero.")

        if not isinstance(order["status"], str) or not order["status"].strip():
            raise ValueError("Order status must be a non-empty string.")

        if not self.customer_repository.exists_by_customer_id(customer_id):
            raise ValueError(f"Customer not found: {customer_id}")

        product = self.product_repository.find_by_product_id(product_id)

        if product is None:
            raise ValueError(f"Product not found: {product_id}")

        if not self.product_repository.decrease_stock(product_id, quantity):
            raise ValueError("Insufficient product stock.")

        try:
            order_id = self.order_repository.insert_one(order)

        except Exception:
            # اگر ثبت سفارش شکست خورد، موجودی را برمی‌گردانیم.
            self.product_repository.increase_stock(product_id, quantity)
            raise

        logger.info(
            "Order created successfully. ID: %s",
            order_id
        )

        return order_id
