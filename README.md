# Mirryu

Your career, reflected back at you.

## Getting Started

### Prerequisites
- Python 3.11+
- Node 20+
- Docker (for local Postgres)

### Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
# edit .env with your values
uvicorn main:app --reload
```

API runs at http://localhost:8000
Docs at http://localhost:8000/docs

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Runs at http://localhost:5173

### Database

```bash
docker-compose up -d
```

Starts Postgres on port 5432. The backend creates tables automatically on first run.
