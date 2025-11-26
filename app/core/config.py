from pathlib import Path

class Settings:
    API_VERSION = "1.0.0"
    ROOT_DIR = Path(__file__).resolve().parents[2]
    MODEL_PATH = ROOT_DIR / "model" / "logistic_model.pkl"

settings = Settings()