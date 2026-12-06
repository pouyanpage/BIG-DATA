
from src.infrastructure.repositories.base_repository import BaseRepository


class ProductRepository(BaseRepository):
    def __init__(self):
        super().__init__("products")

    def find_by_product_id(self, product_id: int):
        return self.collection.find_one(
            {"product_id": product_id}
        )

    def exists_by_product_id(self, product_id: int) -> bool:
        return self.find_by_product_id(product_id) is not None

    def decrease_stock(self, product_id: int, quantity: int) -> bool:
        result = self.collection.update_one(
            {
                "product_id": product_id,
                "stock": {"$gte": quantity}
            },
            {
                "$inc": {"stock": -quantity}
            }
        )
        return result.modified_count == 1

    def increase_stock(self, product_id: int, quantity: int) -> None:
        self.collection.update_one(
            {"product_id": product_id},
            {"$inc": {"stock": quantity}}
        )
