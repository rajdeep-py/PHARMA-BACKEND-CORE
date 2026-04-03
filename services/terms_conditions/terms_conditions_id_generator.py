
from __future__ import annotations

from datetime import datetime, timezone


def generate_term_condition_id() -> str:
	# Generate unique terms & conditions ID in the pattern: TERM + UTC timestamp
	ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
	# Return the final term_condition_id string
	return f"TERM{ts}"

