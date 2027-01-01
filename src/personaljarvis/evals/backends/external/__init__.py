"""External-framework subprocess backends (Hermes Agent, OpenClaw)."""

from personaljarvis.evals.backends.external.hermes_agent import HermesBackend
from personaljarvis.evals.backends.external.openclaw import OpenClawBackend

__all__ = ["HermesBackend", "OpenClawBackend"]
