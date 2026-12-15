"""Typed ESPN client for the Crawlora hosted API."""

from .platform import ESPNClient, AsyncESPNClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = ESPNClient
AsyncClient = AsyncESPNClient
__version__ = '0.1.0'
DISPLAY_NAME = 'ESPN'
PLATFORM = 'espn'
CONTRACT_REVISION = 'sha256:010d01119a936fe83fb2d9ae1cb416d213d77275f47f6358d7592926562204bd'

__all__ = [
    "ESPNClient", "AsyncESPNClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
