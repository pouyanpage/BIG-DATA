
from typing import Any

from src.infrastructure.repositories.product_repository import ProductRepository
from src.shared.logger import get_logger

logger = get_logger(__name__)


class ProductService:
    def __init__(self):
        self.product_repository = ProductRepository()

    def create_product(self, product: dict[str, Any]) -> str:
        if not isinstance(product, dict):
            raise ValueError("Product must be a dictionary.")

        required_fields = [
            "product_id",
            "name",
            "price",
            "stock"
        ]

        missing_fields = [
            field for field in required_fields
            if field not in product
        ]

        if missing_fields:
            raise ValueError(
                f"Missing product fields: {missing_fields}"
            )

        if isinstance(product["product_id"], bool) or not isinstance(product["product_id"], int):
            raise ValueError("Product ID must be an integer.")

        if not isinstance(product["name"], str) or not product["name"].strip():
            raise ValueError("Product name must be a non-empty string.")

        price = product["price"]

        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise ValueError("Product price must be numeric.")

        if price <= 0:
            raise ValueError("Product price must be greater than zero.")

        stock = product["stock"]

        if isinstance(stock, bool) or not isinstance(stock, int):
            raise ValueError("Product stock must be an integer.")

        if stock < 0:
            raise ValueError("Product stock cannot be negative.")

        if self.product_repository.exists_by_product_id(product["product_id"]):
            raise ValueError(
                f"Product ID already exists: {product['product_id']}"
            )

        product_id = self.product_repository.insert_one(product)

        logger.info(
            "Product created successfully. ID: %s",
            product_id
        )

        return product_id
