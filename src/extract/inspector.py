"""
CSV inspection module.
"""

from pathlib import Path

import pandas as pd

from src.utils.logger import get_logger

logger = get_logger(__name__)


class CSVInspector:
    """Inspect CSV files."""

    def inspect(self, file_path: Path) -> None:
        """Display basic information about a CSV file."""

        dataframe = pd.read_csv(file_path)

        rows = dataframe.shape[0]
        columns = dataframe.shape[1]
        size_mb = file_path.stat().st_size / (1024 * 1024)

        logger.info("=" * 50)
        logger.info("File: %s", file_path.name)
        logger.info("Rows: %s", rows)
        logger.info("Columns: %s", columns)
        logger.info("Size: %.2f MB", size_mb)