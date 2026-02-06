"""
Configuratie voor de pytest-tests.

Dit bestand bevat de fixtures en algemene configuraties voor alle tests.
"""

import os
import pytest
from unittest.mock import AsyncMock, patch

from mcp_server_grist.client import GristClient


@pytest.fixture
def mock_env_vars(monkeypatch):
    """Configureert de omgevingsvariabelen voor de tests."""
    monkeypatch.setenv("GRIST_API_KEY", "test_api_key")
    monkeypatch.setenv("GRIST_API_HOST", "https://test-api.getgrist.com/api")


@pytest.fixture
def mock_grist_client():
    """Maakt een mock van de Grist-client voor de tests."""
    client = AsyncMock(spec=GristClient)
    client.api_key = "test_api_key"
    client.api_url = "https://test-api.getgrist.com/api"
    client.headers = {
        "Authorization": f"Bearer test_api_key",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    return client


@pytest.fixture
def mock_ctx():
    """Maakt een mock van de MCP-context voor de tests."""
    ctx = AsyncMock()
    return ctx
