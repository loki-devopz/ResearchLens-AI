from pathlib import Path
from dotenv import load_dotenv
ROOT=Path(__file__).resolve().parents[2]
load_dotenv(ROOT/".env")
DIRS=["data/raw","data/processed","data/sample_papers","data/datasets","models/trained","models/pretrained","vector_store","outputs/reports","outputs/charts"]
def ensure_directories():
 for d in DIRS: (ROOT/d).mkdir(parents=True,exist_ok=True)
