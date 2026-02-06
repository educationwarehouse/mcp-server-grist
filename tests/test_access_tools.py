"""
Tests voor de toegangsbeheerstools.

Deze module test de MCP-tools voor het beheren van toegang tot Grist-bronnen.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from mcp_server_grist.tools.access import (
    list_organization_access,
    modify_organization_access,
    list_workspace_access,
    modify_workspace_access,
    list_document_access,
    modify_document_access
)


@pytest.mark.asyncio
async def test_list_organization_access(mock_grist_client, mock_ctx):
    """Test de list_organization_access tool."""
    # Mockconfiguratie
    mock_access_info = {
        "users": {
            "user1@example.com": "owners",
            "user2@example.com": "editors"
        }
    }
    mock_grist_client.list_org_access.return_value = mock_access_info
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.access.get_client", return_value=mock_grist_client):
        result = await list_organization_access("org1", mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "succesvol opgehaald" in result["message"]
    assert result["access"] == mock_access_info
    
    # Verifieer dat de methode is aangeroepen met de juiste parameter
    mock_grist_client.list_org_access.assert_called_once_with("org1")


@pytest.mark.asyncio
async def test_modify_organization_access(mock_grist_client, mock_ctx):
    """Test de modify_organization_access tool."""
    # Mockconfiguratie
    mock_grist_client.modify_org_access.return_value = None
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.access.get_client", return_value=mock_grist_client):
        result = await modify_organization_access("org1", "user@example.com", "editors", mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "succesvol" in result["message"]
    
    # Verifieer dat de methode is aangeroepen met de juiste parameters
    mock_grist_client.modify_org_access.assert_called_once()
    args, kwargs = mock_grist_client.modify_org_access.call_args
    assert args[0] == "org1"
    assert "users" in args[1]
    assert args[1]["users"]["user@example.com"] == "editors"


@pytest.mark.asyncio
async def test_modify_organization_access_invalid_level(mock_grist_client, mock_ctx):
    """Test de modify_organization_access tool met een ongeldig toegangsniveau."""
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.access.get_client", return_value=mock_grist_client):
        result = await modify_organization_access("org1", "user@example.com", "invalid", mock_ctx)
    
    # Verificaties
    assert result["success"] is False
    assert "ongeldig" in result["message"]
    
    # Verifieer dat de methode niet is aangeroepen
    mock_grist_client.modify_org_access.assert_not_called()


@pytest.mark.asyncio
async def test_list_document_access(mock_grist_client, mock_ctx):
    """Test de list_document_access tool."""
    # Mockconfiguratie
    mock_access_info = {
        "users": {
            "user1@example.com": "owners",
            "user2@example.com": "editors"
        }
    }
    mock_grist_client.list_doc_access.return_value = mock_access_info
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.access.get_client", return_value=mock_grist_client):
        result = await list_document_access("doc1", mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "succesvol opgehaald" in result["message"]
    assert result["access"] == mock_access_info
    
    # Verifieer dat de methode is aangeroepen met de juiste parameter
    mock_grist_client.list_doc_access.assert_called_once_with("doc1")
