from pathlib import Path
import joblib

# Caminho para o diretório raiz do projeto
ROOT_DIR = Path(__file__).resolve().parents[2]

# Caminho REAL do modelo
MODEL_PATH = ROOT_DIR / "model" / "logistic_model.pkl"

def load_model():
    try:
        model = joblib.load(MODEL_PATH)
        return model
    except Exception as e:
        print(f"Erro ao carregar o modelo: {e}")
        raise

def predict_proba(model, features: dict):
    """
    Recebe dicionário de features e retorna probabilidade (float).
    """
    import pandas as pd
    df = pd.DataFrame([features])
    prob = model.predict_proba(df)[0][1]
    return prob
