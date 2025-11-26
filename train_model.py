import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_curve, auc
)
import matplotlib.pyplot as plt
import joblib

# Leitura dos dados

df = pd.read_csv("data/alunos.csv")   # Ajustar nome do seu arquivo

df = df.copy()
df.fillna(df.median(numeric_only=True), inplace=True)
df.fillna(df.mode().iloc[0], inplace=True)

target = "evasao_ate_1ano"
X = df.drop(columns=[target])
y = df[target]

# Pré-processamento

cat_cols = ["sexo", "tipo_escola_medio"]
num_cols = [c for c in X.columns if c not in cat_cols]

preprocess = ColumnTransformer(
    transformers=[
        ("cat", OneHotEncoder(drop="first"), cat_cols),
        ("num", StandardScaler(), num_cols)
    ]
)

model = LogisticRegression(max_iter=1000)

pipeline = Pipeline(steps=[
    ("preprocess", preprocess),
    ("model", model)
])

# Treino / Teste

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Treinar

pipeline.fit(X_train, y_train)

# Métricas

y_pred = pipeline.predict(X_test)
y_prob = pipeline.predict_proba(X_test)[:, 1]

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

fpr, tpr, _ = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)

print("\n===== MÉTRICAS =====")
print(f"Acurácia:  {accuracy:.3f}")
print(f"Precision: {precision:.3f}")
print(f"Recall:    {recall:.3f}")
print(f"F1-score:  {f1:.3f}")
print(f"AUC-ROC:   {roc_auc:.3f}")

# Curva ROC

plt.figure(figsize=(6, 5))
plt.plot(fpr, tpr, label=f"AUC = {roc_auc:.3f}")
plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("Curva ROC")
plt.legend()
plt.grid(True)
plt.show()

# Salvar modelo

joblib.dump(pipeline, "model/logistic_model.pkl")

print("\nModelo salvo em model/logistic_model.pkl")
