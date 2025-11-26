from app.services.ml_service import load_model, predict_proba
from app.schemas.prediction_schema import PredictionOutput

model = load_model()

def predict_single(student_dict: dict) -> PredictionOutput:
    prob = predict_proba(model, student_dict)
    classe = 1 if prob >= 0.5 else 0

    return PredictionOutput(
        prob_evasao=prob,
        classe_prevista=classe,
        threshold=0.5
    )