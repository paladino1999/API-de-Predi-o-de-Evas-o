# Projeto de Predição de Evasão com FastAPI e Regressão Logística

# Descrição
Este projeto realiza a predição de evasão estudantil usando Regressão Logística e disponibiliza um endpoint FastAPI seguindo arquitetura MVC.

# Como rodar o projeto

1. Criar ambiente virtual
python -m venv venv

2. Ativar ambiente
venv\Scripts\activate

3. Instalar dependências
pip install -r requirements.txt

4. Rodar a API
uvicorn app.main:app --reload

Acesse em:

Swagger UI: http://127.0.0.1:8000/docs

Página inicial: http://127.0.0.1:8000/