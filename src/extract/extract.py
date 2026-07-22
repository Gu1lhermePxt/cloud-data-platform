"""
Data extraction module.
"""

from src.config.settings import EXTERNAL_DATA_DIR, RAW_DATA_DIR
from src.extract.inspector import CSVInspector
from src.extract.validator import CSVValidator
from src.storage.file_manager import FileManager
from src.utils.logger import get_logger

logger = get_logger(__name__)


def extract_data() -> None:
    """Discover, validate and store CSV files."""

    validator = CSVValidator()
    inspector = CSVInspector()
    file_manager = FileManager()

    csv_files = list(EXTERNAL_DATA_DIR.glob("*.csv"))

    logger.info("Cloud Data Platform started.")
    logger.info("CSV files found: %s", len(csv_files))

    for file in csv_files:

        is_valid = validator.validate(file)

        if not is_valid:
            logger.warning("Invalid file: %s", file.name)
            continue

        try:
            # Inspeciona o arquivo
            inspector.inspect(file)

            # Define o destino na camada Raw
            destination = RAW_DATA_DIR / file.name

            # Copia o arquivo
            file_manager.copy_file(
                source=file,
                destination=destination,
            )

        except Exception as error:
            logger.error(
                "Failed to process file '%s': %s",
                file.name,
                error,
            )