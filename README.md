# World Cup Analytics 2026

Development quick-start

1. Local Python env (recommended): create and activate a virtualenv, then install:

```bash
python -m venv .venv
source .venv/bin/activate   # Linux / macOS
.venv\Scripts\activate     # Windows PowerShell
pip install -r requirements.txt
```

2. Run backend locally:

```bash
uvicorn backend.app.main:app --reload --host 127.0.0.1 --port 8000
```

3. Run frontend (from `frontend/`):

```bash
cd frontend
npm install
npm run dev
```

Docker (dev):

```bash
docker-compose up --build
# After db is up, load schema into the DB container:
docker compose exec db psql -U postgres -d mundial_db -f /app/schema.sql
```
