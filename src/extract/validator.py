"""
CSV file validation.
"""

from pathlib import Path


class CSVValidator:
    """Validate CSV files before processing."""

    def validate(self, file_path: Path) -> bool:
        """
        Validate if the CSV file can be processed.
        """

        if not file_path.exists():
            return False

        if file_path.stat().st_size == 0:
            return False

        return True