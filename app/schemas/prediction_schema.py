from pydantic import BaseModel

class PredictionOutput(BaseModel):
    prob_evasao: float
    classe_prevista: int
    threshold: float = 0.5