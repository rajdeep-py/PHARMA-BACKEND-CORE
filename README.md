
# PHARMA ERP Backend (FastAPI + PostgreSQL)

## Setup (venv)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Environment

Create/update `.env` with your PostgreSQL credentials:

- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE`

On startup, the backend will:

1. Create the database (`PGDATABASE`) if it doesn't exist
2. Create tables automatically

## Run the server

### Option A (recommended)

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Option B

```bash
python main.py
```

## APIs

- Health: `GET /health`
- Terms & Conditions:
	- `POST /terms-conditions/`
	- `GET /terms-conditions/`
	- `GET /terms-conditions/{term_condition_id}`
	- `PUT /terms-conditions/{term_condition_id}`
	- `DELETE /terms-conditions/{term_condition_id}`
- Privacy Policy:
	- `POST /privacy-policy/`
	- `GET /privacy-policy/`
	- `GET /privacy-policy/{policy_id}`
	- `PUT /privacy-policy/{policy_id}`
	- `DELETE /privacy-policy/{policy_id}`

