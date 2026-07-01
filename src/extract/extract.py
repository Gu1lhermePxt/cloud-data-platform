from pathlib import Path

from src.config.settings import EXTERNAL_DATA_DIR


def extract_data():

    print("=" * 50)
    print("Cloud Data Platform")
    print("=" * 50)

    csv_files = list(EXTERNAL_DATA_DIR.glob("*.csv"))

    print(f"\nCSV files found: {len(csv_files)}\n")

    for file in csv_files:
        print(f"- {file.name}")