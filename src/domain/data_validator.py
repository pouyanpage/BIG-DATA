
from pyspark.sql import DataFrame
from pyspark.sql import functions as F

from src.shared.logger import get_logger


logger = get_logger(__name__)


def validate_dataframe(
    df: DataFrame,
    required_columns: list[str],
    check_nulls: bool = True
) -> bool:

    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.isEmpty():
        raise ValueError("DataFrame is empty.")

    if len(df.columns) != len(set(df.columns)):
        raise ValueError("DataFrame contains duplicate columns.")

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if check_nulls:
        null_conditions = [
            F.sum(
                F.when(F.col(column).isNull(), 1).otherwise(0)
            ).alias(column)
            for column in required_columns
        ]

        null_counts = df.agg(*null_conditions).first().asDict()

        columns_with_nulls = {
            column: count
            for column, count in null_counts.items()
            if count > 0
        }

        if columns_with_nulls:
            raise ValueError(
                f"Null values detected: {columns_with_nulls}"
            )

    logger.info(
        "DataFrame validation successful. Rows: %s",
        df.count()
    )

    return True
