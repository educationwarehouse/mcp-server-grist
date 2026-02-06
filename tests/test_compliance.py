"""
MCP-conformiteitstests.

Deze module verifieert dat de MCP-tools voldoen aan MCP-standaarden.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from mcp_server_grist.tools.navigation import list_organizations, list_records
from mcp_server_grist.tools.records import add_grist_records, update_grist_records, delete_grist_records
from mcp_server_grist.tools.queries import filter_sql_query, execute_sql_query


@pytest.mark.asyncio
async def test_navigation_tool_response_format(mock_grist_client, mock_ctx):
    """Verifieert dat de navigatietools het juiste MCP-antwoordformat retourneren."""
    # Mockconfiguratie
    mock_grist_client.list_orgs.return_value = []
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.navigation.get_client", return_value=mock_grist_client):
        result = await list_organizations(mock_ctx)
    
    # Verificatie van het MCP-antwoordformat
    assert isinstance(result, dict), "Het antwoord moet een woordenboek zijn"
    assert "success" in result, "Het antwoord moet een veld 'success' bevatten"
    assert isinstance(result["success"], bool), "Het veld 'success' moet een boolean zijn"
    assert "message" in result, "Het antwoord moet een veld 'message' bevatten"
    assert isinstance(result["message"], str), "Het veld 'message' moet een tekenreeks zijn"


@pytest.mark.asyncio
async def test_records_tool_response_format(mock_grist_client, mock_ctx):
    """Verifieert dat de recordbeheertools het juiste MCP-antwoordformat retourneren."""
    # Mockconfiguratie
    mock_grist_client.add_records.return_value = [1]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await add_grist_records("doc1", "table1", [{"name": "Test"}], mock_ctx)
    
    # Verificatie van het MCP-antwoordformat
    assert isinstance(result, dict), "Het antwoord moet een woordenboek zijn"
    assert "success" in result, "Het antwoord moet een veld 'success' bevatten"
    assert isinstance(result["success"], bool), "Het veld 'success' moet een boolean zijn"
    assert "message" in result, "Het antwoord moet een veld 'message' bevatten"
    assert isinstance(result["message"], str), "Het veld 'message' moet een tekenreeks zijn"
    assert "record_ids" in result, "Het antwoord moet een veld 'record_ids' bevatten"


@pytest.mark.asyncio
async def test_error_response_format(mock_grist_client, mock_ctx):
    """Verifieert dat fouten correct zijn geformatteerd volgens MCP."""
    # Mockconfiguratie om een uitzondering op te werpen
    mock_grist_client.list_orgs.side_effect = ValueError("API Error")
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.navigation.get_client", return_value=mock_grist_client):
        result = await list_organizations(mock_ctx)
    
    # Verificatie van het MCP-foutformat
    assert isinstance(result, dict), "Het foutantwoord moet een woordenboek zijn"
    assert "success" in result, "Het foutantwoord moet een veld 'success' bevatten"
    assert result["success"] is False, "Het veld 'success' moet False zijn in geval van een fout"
    assert "message" in result, "Het foutantwoord moet een veld 'message' bevatten"
    assert isinstance(result["message"], str), "Het veld 'message' moet een tekenreeks zijn"
    assert "Error" in result["message"], "Het bericht moet informatie over de fout bevatten"


@pytest.mark.asyncio
async def test_add_records_response_format(mock_grist_client, mock_ctx):
    """Verifieert specifiek dat add_grist_records een woordenboek en geen lijst retourneert."""
    # Mockconfiguratie
    mock_grist_client.add_records.return_value = [1, 2, 3]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await add_grist_records("doc1", "table1", [{"name": "Test"}], mock_ctx)
    
    # Specifieke verificaties voor add_grist_records
    assert isinstance(result, dict), "add_grist_records moet een woordenboek retourneren"
    assert "success" in result, "Het antwoord moet een veld 'success' bevatten"
    assert "message" in result, "Het antwoord moet een veld 'message' bevatten"
    assert "record_ids" in result, "Het antwoord moet een veld 'record_ids' bevatten"
    assert isinstance(result["record_ids"], list), "record_ids moet een lijst zijn"