"""Skill source resolvers — Hermes, OpenClaw, generic GitHub."""

from personaljarvis.skills.sources.base import ResolvedSkill, SourceResolver
from personaljarvis.skills.sources.github import GitHubResolver
from personaljarvis.skills.sources.hermes import HERMES_REPO_URL, HermesResolver
from personaljarvis.skills.sources.openclaw import OPENCLAW_REPO_URL, OpenClawResolver

__all__ = [
    "GitHubResolver",
    "HERMES_REPO_URL",
    "HermesResolver",
    "OPENCLAW_REPO_URL",
    "OpenClawResolver",
    "ResolvedSkill",
    "SourceResolver",
]
