# Dress Shop (Streamlit + FastAPI + Postgres)

## 1) Start Postgres

```bash
docker compose up -d
```

Note (PowerShell): use `Set-Location` (not `cd /d`).

## 2) Backend

```bash
cd backend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy ..\.env.example .env
uvicorn app.main:app --reload --port 8000

# (one-time) seed sample dresses
python -c "from app.db import SessionLocal, init_db; from app.services.seed_service import seed_if_empty; init_db(); db=SessionLocal(); seed_if_empty(db); db.close()"
```

Open: http://localhost:8000/docs

## 3) Frontend (Streamlit)

```bash
cd frontend
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
copy ..\.env.example .env
streamlit run app.py
```

Open: http://localhost:8501
