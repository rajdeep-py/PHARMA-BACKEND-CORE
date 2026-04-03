
from __future__ import annotations

import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from db import init_db
from routes.about_us.about_us_routes import router as about_us_router
from routes.privacy_policy.privacy_policy_routes import router as privacy_policy_router
from routes.terms_conditions.terms_conditions_routes import router as terms_conditions_router


load_dotenv()


app = FastAPI(title="PHARMA ERP Backend")


def _get_cors_origins() -> list[str]:
	# Read allowed CORS origins from .env (comma-separated) or allow all using '*'
	raw = os.getenv("CORS_ORIGINS", "*").strip()
	if raw == "*":
		return ["*"]
	return [o.strip() for o in raw.split(",") if o.strip()]


cors_origins = _get_cors_origins()


app.add_middleware(
	CORSMiddleware,
	# Configure CORS so frontend apps can call the backend
	allow_origins=cors_origins,
	allow_credentials=(cors_origins != ["*"]),
	allow_methods=["*"],
	allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
	# Startup hook: auto-create DB (if missing) and create tables
	init_db()


@app.get("/health")
def health_check():
	# API: Health check endpoint
	return {"status": "ok"}


app.include_router(terms_conditions_router)
app.include_router(privacy_policy_router)
app.include_router(about_us_router)


if __name__ == "__main__":
	import uvicorn

	# Read server port from .env (defaults to 8000)
	port = int(os.getenv("APP_PORT", "8000"))
	# Run the FastAPI server using Uvicorn
	uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)

