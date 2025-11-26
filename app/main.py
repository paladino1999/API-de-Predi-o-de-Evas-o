from fastapi import FastAPI
from app.views.prediction_view import router as prediction_router

app = FastAPI(title="API de Evasão", version="1.0.0")

app.include_router(prediction_router)