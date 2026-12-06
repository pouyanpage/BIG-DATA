import os
from pathlib import Path
from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Data directories
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"

# Model directory
MODEL_DIR = BASE_DIR / "models"

# MongoDB configuration
MONGODB_URI = os.getenv(
    "MONGODB_URI",
    "mongodb://localhost:27017"
)

MONGODB_DATABASE = os.getenv(
    "MONGODB_DATABASE",
    "ecommerce"
)

# Spark configuration
SPARK_APP_NAME = os.getenv(
    "SPARK_APP_NAME",
    "EcommerceBigData"
)

SPARK_MASTER = os.getenv(
    "SPARK_MASTER",
    "local[*]"
)

# Project configuration
PROJECT_NAME = "Ecommerce Demand Forecasting"