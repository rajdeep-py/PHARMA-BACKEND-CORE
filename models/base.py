
from __future__ import annotations

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
	pass


def create_tables(engine) -> None:
	# Create all database tables based on SQLAlchemy models
	Base.metadata.create_all(bind=engine)

