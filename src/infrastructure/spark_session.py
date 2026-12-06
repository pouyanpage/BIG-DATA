
from pyspark.sql import SparkSession

from configs.settings import SPARK_APP_NAME, SPARK_MASTER
from src.shared.logger import get_logger


logger = get_logger(__name__)

_spark = None


def get_spark_session() -> SparkSession:
    global _spark

    if _spark is None:
        _spark = (
            SparkSession.builder
            .appName(SPARK_APP_NAME)
            .master(SPARK_MASTER)
            .getOrCreate()
        )

        logger.info(
            "Spark session started successfully. Version: %s",
            _spark.version
        )

    return _spark


def stop_spark_session() -> None:
    global _spark

    if _spark is not None:
        _spark.stop()
        _spark = None
        logger.info("Spark session stopped.")
