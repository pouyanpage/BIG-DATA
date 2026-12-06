
from pathlib import Path

from configs.settings import (
    DATA_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    EXTERNAL_DATA_DIR,
    MODEL_DIR,
)
from src.shared.logger import get_logger


logger = get_logger(__name__)


def create_project_directories() -> None:
    directories = [
        DATA_DIR,
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        EXTERNAL_DATA_DIR,
        MODEL_DIR,
    ]

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)

    logger.info("Project directories checked successfully.")


def get_data_path(filename: str, category: str = "raw") -> Path:
    directories = {
        "raw": RAW_DATA_DIR,
        "processed": PROCESSED_DATA_DIR,
        "external": EXTERNAL_DATA_DIR,
    }

    if category not in directories:
        raise ValueError(f"Invalid data category: {category}")

    if Path(filename).name != filename:
        raise ValueError("Filename must not contain directory paths.")

    return directories[category] / filename
