from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)


class Config:
    SECRET_KEY = "superhotpepper-local"
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{DATA_DIR / 'superhotpepper.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
