
from __future__ import annotations

from datetime import datetime, timezone


def generate_policy_id() -> str:
	# Generate unique privacy policy ID in the pattern: POLICY + UTC timestamp
	ts = datetime.now(timezone.utc).strftime("%Y%m%d%H%M%S%f")
	# Return the final policy_id string
	return f"POLICY{ts}"

