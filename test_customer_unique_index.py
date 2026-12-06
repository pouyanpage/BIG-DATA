
from src.infrastructure.repositories.customer_repository import CustomerRepository
from src.infrastructure.database import close_connection

repo = CustomerRepository()

try:
    # بررسی شناسه‌های تکراری موجود
    duplicates = list(
        repo.collection.aggregate([
            {
                "$group": {
                    "_id": "$customer_id",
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
        print("Duplicate customer IDs found:", duplicates)
    else:
        # ایجاد محدودیت یکتایی در MongoDB
        index_name = repo.collection.create_index(
            "customer_id",
            unique=True,
            name="unique_customer_id"
        )

        print("Unique index created:", index_name)

    # نمایش ایندکس‌های موجود
    print("Indexes:")
    for index in repo.collection.list_indexes():
        print(index)

finally:
    close_connection()
