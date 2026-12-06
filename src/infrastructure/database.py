
from pymongo import MongoClient
from pymongo.database import Database

from configs.settings import MONGODB_URI, MONGODB_DATABASE
from src.shared.logger import get_logger


logger = get_logger(__name__)

_client = None


def get_database() -> Database:
    global _client

    if _client is None:
        _client = MongoClient(
            MONGODB_URI,
            serverSelectionTimeoutMS=5000
        )

        _client.admin.command("ping")
        logger.info("MongoDB connection established successfully.")

    return _client[MONGODB_DATABASE]


def close_connection() -> None:
    global _client

    if _client is not None:
        _client.close()
        _client = None
        logger.info("MongoDB connection closed.")
