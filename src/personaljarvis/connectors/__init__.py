"""Data source connectors for Deep Research."""

from personaljarvis.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from personaljarvis.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import personaljarvis.connectors.obsidian  # noqa: F401

try:
    import personaljarvis.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import personaljarvis.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import personaljarvis.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import personaljarvis.connectors.news_rss  # noqa: F401
except ImportError:
    pass
