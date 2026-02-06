"""
Tests voor de MCP recordbeheertools.

Deze module test de MCP-tools voor het manipuleren van Grist-records.
"""

import pytest
from unittest.mock import AsyncMock, MagicMock, patch

from mcp_server_grist.tools.records import (
    add_grist_records,
    add_grist_records_safe,
    update_grist_records,
    delete_grist_records
)


@pytest.mark.asyncio
async def test_add_grist_records(mock_grist_client, mock_ctx):
    """Test de add_grist_records tool."""
    # Invoergegevens
    doc_id = "doc1"
    table_id = "table1"
    records = [
        {"name": "Test 1", "value": 100},
        {"name": "Test 2", "value": 200}
    ]
    
    # Mockconfiguratie
    mock_grist_client.add_records.return_value = [1, 2]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await add_grist_records(doc_id, table_id, records, mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "2 records toegevoegd" in result["message"]
    assert result["record_ids"] == [1, 2]
    
    # Verifieer dat de methode is aangeroepen met de juiste parameters
    mock_grist_client.add_records.assert_called_once_with(doc_id, table_id, records)


@pytest.mark.asyncio
async def test_add_grist_records_error(mock_grist_client, mock_ctx):
    """Test de add_grist_records tool met een fout."""
    # Invoergegevens
    doc_id = "doc1"
    table_id = "table1"
    records = [
        {"name": "Test 1", "value": 100},
        {"name": "Test 2", "value": 200}
    ]
    
    # Mockconfiguratie om een uitzondering op te werpen
    mock_grist_client.add_records.side_effect = ValueError("API Error")
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await add_grist_records(doc_id, table_id, records, mock_ctx)
    
    # Verificaties
    assert result["success"] is False
    assert "Fout bij toevoegen van records" in result["message"]
    assert result["record_ids"] == []


@pytest.mark.asyncio
async def test_add_grist_records_safe_success(mock_grist_client, mock_ctx):
    """Test de add_grist_records_safe tool met succes."""
    # Invoergegevens
    doc_id = "doc1"
    table_id = "table1"
    records = [
        {"name": "Test 1", "value": 100},
        {"name": "Test 2", "value": 200}
    ]
    
    # Mockconfiguratie
    mock_grist_client.validate_table_exists.return_value = {"exists": True}
    mock_grist_client.validate_columns_exist.return_value = {"valid": True}
    mock_grist_client.add_records.return_value = [1, 2]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await add_grist_records_safe(doc_id, table_id, records, mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "2 records succesvol toegevoegd na validatie" in result["message"]
    assert result["record_ids"] == [1, 2]


@pytest.mark.asyncio
async def test_add_grist_records_safe_invalid_table(mock_grist_client, mock_ctx):
    """Test add_grist_records_safe met een ongeldig tabel."""
    # Invoergegevens
    doc_id = "doc1"
    table_id = "invalid_table"
    records = [{"name": "Test"}]
    
    # Mockconfiguratie voor een niet-bestaande tabel
    mock_grist_client.validate_table_exists.return_value = {
        "exists": False,
        "error": "Table 'invalid_table' not found",
        "available_tables": ["table1", "table2"],
        "suggestion": "table1"
    }
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await add_grist_records_safe(doc_id, table_id, records, mock_ctx)
    
    # Verificaties
    assert result["success"] is False
    assert "Table 'invalid_table' not found" in result["message"]
    assert "available_tables" in result
    assert "suggestion" in result
    assert result["suggestion"] == "table1"


@pytest.mark.asyncio
async def test_update_grist_records(mock_grist_client, mock_ctx):
    """Test de update_grist_records tool."""
    # Invoergegevens
    doc_id = "doc1"
    table_id = "table1"
    records = [
        {"id": 1, "name": "Updated 1", "value": 150},
        {"id": 2, "name": "Updated 2", "value": 250}
    ]
    
    # Mockconfiguratie
    mock_grist_client.update_records.return_value = [1, 2]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await update_grist_records(doc_id, table_id, records, mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "2 records bijgewerkt" in result["message"]
    assert result["record_ids"] == [1, 2]
    
    # Verifieer dat de methode is aangeroepen met de juiste parameters
    mock_grist_client.update_records.assert_called_once_with(doc_id, table_id, records)


@pytest.mark.asyncio
async def test_update_grist_records_missing_id(mock_grist_client, mock_ctx):
    """Test update_grist_records met een record zonder ID."""
    # Invoergegevens met een record zonder ID
    doc_id = "doc1"
    table_id = "table1"
    records = [
        {"id": 1, "name": "Updated 1"},
        {"name": "Missing ID"}  # Geen ID
    ]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await update_grist_records(doc_id, table_id, records, mock_ctx)
    
    # Verificaties
    assert result["success"] is False
    assert "heeft geen ID" in result["message"]
    assert result["record_ids"] == []
    
    # Verifieer dat de methode niet is aangeroepen
    mock_grist_client.update_records.assert_not_called()


@pytest.mark.asyncio
async def test_delete_grist_records(mock_grist_client, mock_ctx):
    """Test de delete_grist_records tool."""
    # Invoergegevens
    doc_id = "doc1"
    table_id = "table1"
    record_ids = [1, 2, 3]
    
    # Mockconfiguratie
    mock_grist_client.delete_records.return_value = None
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await delete_grist_records(doc_id, table_id, record_ids, mock_ctx)
    
    # Verificaties
    assert result["success"] is True
    assert "3 records verwijderd" in result["message"]
    
    # Verifieer dat de methode is aangeroepen met de juiste parameters
    mock_grist_client.delete_records.assert_called_once_with(doc_id, table_id, record_ids)


@pytest.mark.asyncio
async def test_delete_grist_records_invalid_id(mock_grist_client, mock_ctx):
    """Test delete_grist_records met een ongeldig ID."""
    # Invoergegevens met een niet-integer ID
    doc_id = "doc1"
    table_id = "table1"
    record_ids = [1, "invalid", 3]
    
    # Patch de get_client functie om onze mock terug te geven
    with patch("mcp_server_grist.tools.records.get_client", return_value=mock_grist_client):
        result = await delete_grist_records(doc_id, table_id, record_ids, mock_ctx)
    
    # Verificaties
    assert result["success"] is False
    assert "is geen geheel getal" in result["message"]
    
    # Verifieer dat de methode niet is aangeroepen
    mock_grist_client.delete_records.assert_not_called()
