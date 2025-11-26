from pydantic import BaseModel, Field

class StudentInput(BaseModel):
    idade: int = Field(..., description="Idade do aluno")
    sexo: str = Field(..., description="Sexo: M ou F")
    tipo_escola_medio: str = Field(..., description="publica ou privada")
    nota_enem: float
    renda_familiar: float
    trabalha: int
    horas_trabalho_semana: float
    reprovacoes_1_sem: int
    bolsista: int
    distancia_campus_km: float