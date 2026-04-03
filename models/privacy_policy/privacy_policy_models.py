
from __future__ import annotations

from sqlalchemy import DateTime, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import func

from models.base import Base


class PrivacyPolicy(Base):
	__tablename__ = "privacy_policy"

	# Primary key identifier generated as POLICY + timestamp
	policy_id: Mapped[str] = mapped_column(String(64), primary_key=True, index=True)
	# Short title/header for the privacy policy
	policy_header: Mapped[str] = mapped_column(String(255), nullable=False)
	# Full privacy policy text/description
	policy_description: Mapped[str] = mapped_column(Text, nullable=False)

	# Timestamp when the record is created (set by DB)
	created_at: Mapped[object] = mapped_column(
		DateTime(timezone=True), nullable=False, server_default=func.now()
	)
	# Timestamp when the record is last updated (auto-updated by DB)
	updated_at: Mapped[object] = mapped_column(
		DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
	)

