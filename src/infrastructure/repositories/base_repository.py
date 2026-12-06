
from typing import Any

from bson import ObjectId
from pymongo.collection import Collection

from src.infrastructure.database import get_database
from src.shared.logger import get_logger

logger = get_logger(__name__)


class BaseRepository:
    def __init__(self, collection_name: str):
        self.db = get_database()
        self.collection: Collection = self.db[collection_name]

    def insert_one(self, document: dict[str, Any]) -> str:
        result = self.collection.insert_one(document)
        logger.info(
            "Document inserted successfully. Collection: %s, ID: %s",
            self.collection.name,
            result.inserted_id
        )
        return str(result.inserted_id)

    def find_by_id(self, document_id: str):
        return self.collection.find_one(
            {"_id": ObjectId(document_id)}
        )

    def find_all(self, limit: int = 100):
        return list(
            self.collection.find().limit(limit)
        )

    def count(self) -> int:
        return self.collection.count_documents({})

    def delete_by_id(self, document_id: str) -> bool:
        result = self.collection.delete_one(
            {"_id": ObjectId(document_id)}
        )

        if result.deleted_count > 0:
            logger.info(
                "Document deleted successfully. Collection: %s",
                self.collection.name
            )
            return True

        return False
