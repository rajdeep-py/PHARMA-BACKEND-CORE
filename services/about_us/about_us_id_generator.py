
from __future__ import annotations

from datetime import datetime, timezone


def generate_about_us_id() -> str:
	# Generate unique About Us ID in the pattern: ABOUT + UTC timestamp
	ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
	# Return the final about_us_id string
	return f"ABOUT{ts}"

