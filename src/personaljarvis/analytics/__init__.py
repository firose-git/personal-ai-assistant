"""External anonymous usage analytics.

Sends anonymized events to PostHog so the PersonalJarvis team can measure
setup success, retention, feature usage, and churn — without ever
collecting chat content, prompts, file paths, emails, IPs, or hardware
identifiers.

Distinct from :mod:`personaljarvis.telemetry`, which stores local FLOPs and
energy metrics in a SQLite DB and never leaves the machine.

Disable: set ``[analytics] enabled = false`` in ``~/.personaljarvis/config.toml``.
"""

from personaljarvis.analytics.aggregator import SessionAggregator
from personaljarvis.analytics.bridge import EventBridge
from personaljarvis.analytics.client import AnalyticsClient
from personaljarvis.analytics.identity import (
    get_or_create_anon_id,
    is_analytics_enabled,
    reset_anon_id,
)
from personaljarvis.analytics.redaction import hash_id, redact

__all__ = [
    "AnalyticsClient",
    "EventBridge",
    "SessionAggregator",
    "get_or_create_anon_id",
    "is_analytics_enabled",
    "reset_anon_id",
    "redact",
    "hash_id",
]
