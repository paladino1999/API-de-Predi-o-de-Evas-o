from fastapi import APIRouter
from app.schemas.student_schema import StudentInput
from app.schemas.prediction_schema import PredictionOutput
from app.controllers.prediction_controller import predict_single

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok", "model_loaded": True}

@router.post("/predict", response_model=PredictionOutput)
def predict(student: StudentInput):
    return predict_single(student.dict())