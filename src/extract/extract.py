"""
Data extraction module.
"""
import pandas as pd

from src.config.settings import EXTERNAL_DATA_DIR
from src.extract.validator import CSVValidator
from src.utils.logger import get_logger

logger = get_logger(__name__)


def extract_data() -> None:
    """Discover and validate CSV files."""

    validator = CSVValidator()
    csv_files = list(EXTERNAL_DATA_DIR.glob("*.csv"))

    logger.info("Cloud Data Platform started.")
    logger.info("CSV files found: %s", len(csv_files))

    for file in csv_files:
        is_valid = validator.validate(file)

        if not is_valid:
            logger.warning("Invalid file: %s", file.name)
            continue

    try:
        dataframe = pd.read_csv(file)

        rows = dataframe.shape[0]
        columns = dataframe.shape[1]
        size_mb = file.stat().st_size / (1024 * 1024)

        logger.info("=" * 50)
        logger.info("File: %s", file.name)
        logger.info("Rows: %s", rows)
        logger.info("Columns: %s", columns)
        logger.info("Size: %.2f MB", size_mb)

    except Exception as error:
        logger.error(
            "Failed to process file '%s': %s",
            file.name,
            error
        )