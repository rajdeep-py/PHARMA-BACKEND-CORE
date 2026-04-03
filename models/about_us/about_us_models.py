
from __future__ import annotations

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from models.base import Base


class AboutUs(Base):
	__tablename__ = "about_us"

	# Primary key identifier for the About Us record
	about_us_id: Mapped[str] = mapped_column(String(64), primary_key=True, index=True)
	# Company name
	company_name: Mapped[str] = mapped_column(String(255), nullable=False)
	# Short company tagline
	company_tagline: Mapped[str] = mapped_column(String(255), nullable=False)
	# Detailed company description
	company_description: Mapped[str] = mapped_column(Text, nullable=False)
	# Primary phone number
	phone_no: Mapped[str] = mapped_column(String(32), nullable=False)
	# Alternative phone number
	alternative_phone_no: Mapped[str] = mapped_column(String(32), nullable=True)
	# Primary contact email
	email: Mapped[str] = mapped_column(String(255), nullable=False)
	# Company address
	address: Mapped[str] = mapped_column(Text, nullable=False)
	# Company website URL
	website: Mapped[str] = mapped_column(String(255), nullable=True)
	# Message from the director
	director_message: Mapped[str] = mapped_column(Text, nullable=True)
	# Director name
	director_name: Mapped[str] = mapped_column(String(255), nullable=True)
	# Timestamp when the record is created (set by DB)
	created_at: Mapped[object] = mapped_column(
		DateTime(timezone=True), nullable=False, server_default=func.now()
	)
	# Timestamp when the record is last updated (auto-updated by DB)
	updated_at: Mapped[object] = mapped_column(
		DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
	)

