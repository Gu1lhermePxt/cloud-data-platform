from pathlib import Path

# Diretório raiz do projeto
BASE_DIR = Path(__file__).resolve().parents[2]

# Pasta de dados
DATA_DIR = BASE_DIR / "data"

# Camadas do projeto
EXTERNAL_DATA_DIR = DATA_DIR / "external" / "olist"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"