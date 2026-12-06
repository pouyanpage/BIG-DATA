
from src.infrastructure.repositories.base_repository import BaseRepository


class CustomerRepository(BaseRepository):
    def __init__(self):
        super().__init__("customers")

    def find_by_customer_id(self, customer_id: int):
        return self.collection.find_one(
            {"customer_id": customer_id}
        )

    def exists_by_customer_id(self, customer_id: int) -> bool:
        return self.find_by_customer_id(customer_id) is not None
