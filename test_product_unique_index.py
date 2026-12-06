
from src.infrastructure.repositories.product_repository import ProductRepository
from src.infrastructure.database import close_connection

repo = ProductRepository()

try:
    duplicates = list(
        repo.collection.aggregate([
            {
                "$group": {
                    "_id": "$product_id",
                    "count": {"$sum": 1}
                }
            },
            {
                "$match": {
                    "count": {"$gt": 1}
                }
            }
        ])
    )

    if duplicates:
        print("Duplicate product IDs found:", duplicates)
    else:
        index_name = repo.collection.create_index(
            "product_id",
            unique=True,
            name="unique_product_id"
        )
        print("Unique index created:", index_name)

    print("Product exists:", repo.exists_by_product_id(999999))

    print("Indexes:")
    for index in repo.collection.list_indexes():
        print(index)

finally:
    close_connection()
