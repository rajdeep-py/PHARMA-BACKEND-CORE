
from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Generator

from dotenv import load_dotenv
import psycopg2
from psycopg2 import sql
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker


load_dotenv()


def _env(name: str, default: str | None = None) -> str:
	# Read an environment variable and fail fast if it's missing
	value = os.getenv(name, default)
	if value is None or value == "":
		raise RuntimeError(f"Missing required environment variable: {name}")
	return value


def build_database_url(*, dbname: str | None = None) -> str:
	# Build full SQLAlchemy database URL from .env values
	host = _env("PGHOST")
	port = _env("PGPORT", "5432")
	user = _env("PGUSER")
	password = _env("PGPASSWORD")
	database = dbname or _env("PGDATABASE")
	return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"


DATABASE_URL = build_database_url()
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
	# FastAPI dependency that provides a DB session per request
	db = SessionLocal()
	try:
		yield db
	finally:
		db.close()


@contextmanager
def _admin_connection(admin_db: str = "postgres"):
	# Connect to an admin database so we can create the target database if needed
	host = _env("PGHOST")
	port = _env("PGPORT", "5432")
	user = _env("PGUSER")
	password = _env("PGPASSWORD")

	conn = psycopg2.connect(host=host, port=port, user=user, password=password, dbname=admin_db)
	conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
	try:
		yield conn
	finally:
		conn.close()


def ensure_database_exists() -> None:
	# Create the target database (PGDATABASE) if it doesn't exist yet
	target_db = _env("PGDATABASE")
	admin_db = os.getenv("PGADMIN_DB", "postgres")

	if target_db == admin_db:
		return

	with _admin_connection(admin_db=admin_db) as conn:
		with conn.cursor() as cur:
			cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (target_db,))
			exists = cur.fetchone() is not None
			if not exists:
				cur.execute(sql.SQL("CREATE DATABASE {};").format(sql.Identifier(target_db)))


def init_db() -> None:
	# Ensure the database exists and create all tables on startup
	ensure_database_exists()

	# Import models so they're registered with SQLAlchemy metadata
	from models.about_us.about_us_models import AboutUs  # noqa: F401
	from models.privacy_policy.privacy_policy_models import PrivacyPolicy  # noqa: F401
	from models.terms_conditions.terms_conditions_models import TermsConditions  # noqa: F401
	from models.base import create_tables

	create_tables(engine)

