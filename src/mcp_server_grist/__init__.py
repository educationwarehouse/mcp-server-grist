"""
MCP Server Grist - Model Context Protocol server voor de Grist API.

Dit pakket biedt een MCP-server die de mogelijkheden
van de Grist API blootstelt aan taalmodellen via het MCP-protocol.
"""

from .version import __version__
from .main import main

__all__ = ["__version__", "main"]