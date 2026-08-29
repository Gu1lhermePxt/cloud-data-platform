from pathlib import Path
import shutil

from src.utils.logger import get_logger

logger = get_logger(__name__)


class FileManager:
    """Manage file operations."""

    def copy_file(self, source: Path, destination: Path) -> None:
        """Copy a file to the destination if it does not already exist."""

        destination.parent.mkdir(parents=True, exist_ok=True)

        if destination.exists():
            logger.info(
                "File already exists. Skipping copy: %s",
                destination.name,
            )
            return

        shutil.copy2(source, destination)

        logger.info(
            "File copied successfully: %s -> %s",
            source.name,
            destination,
        )