"""
Recordbeheertools voor de Grist API.

Deze module bevat MCP-tools om records te manipuleren
in Grist-tabellen: toevoegen, bijwerken en verwijderen.
"""

import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_record_tools(mcp_server):
    """
    Registreert alle recordbeheertools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    # Registratie van tools op de MCP-server
    mcp_server.tool()(add_grist_records)
    mcp_server.tool()(add_grist_records_safe)
    mcp_server.tool()(update_grist_records)
    mcp_server.tool()(delete_grist_records)


async def add_grist_records(
    doc_id: str, 
    table_id: str, 
    records: List[Dict[str, Any]], 
    ctx=None
) -> Dict[str, Any]:
    """
    Voegt records toe aan een Grist-tabel.
    
    Args:
        doc_id: De ID van het Grist-document
        table_id: De ID van de tabel
        records: Lijst met records om toe te voegen. Elk record is een woordenboek
                waarbij de sleutels kolomnamen zijn en waarden de gegevens.
                Voorbeeld: [{"naam": "Dupont", "voornaam": "Jan", "leeftijd": 35}]
                
    Retourneert:
        Dict met status, bericht en ID's van gemaakte records:
        {
            "success": True/False,
            "message": "Bericht van succes of fout",
            "record_ids": [1, 2, 3]  # ID's van gemaakte records
        }
    """
    logger.info(f"Tool called: add_grist_records for doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "record_ids": []
            }
            
        record_ids = await client.add_records(doc_id, table_id, records)
        
        return {
            "success": True,
            "message": f"{len(record_ids)} records succesvol toegevoegd",
            "record_ids": record_ids
        }
    except Exception as e:
        logger.error(f"Error in add_grist_records: {str(e)}")
        return {
            "success": False,
            "message": f"Fout bij het toevoegen van records: {str(e)}",
            "record_ids": []
        }


async def add_grist_records_safe(
    doc_id: str, 
    table_id: str, 
    records: List[Dict[str, Any]], 
    ctx=None
) -> Dict[str, Any]:
    """
    Voegt records toe met voorafgaande validatie van de structuur.
    
    Deze veilige versie valideert het bestaan van de tabel en kolommen
    voordat records worden toegevoegd, en stelt correcties voor indien nodig.
    
    Vereisten:
        - list_tables, list_columns: automatisch intern uitgevoerd
    
    Typische werkstroom:
        1. get_table_schema(doc_id, table_id) → typen begrijpen
        2. add_grist_records_safe(doc_id, table_id, records) → gevalideerde invoering
        3. list_records(doc_id, table_id, limit=5) → resultaat controleren
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        records: Lijst met records om toe te voegen
        
    Retourneert:
        Dict met status, bericht, mogelijke correctiesuggesties,
        en ID's van gemaakte records als de bewerking is geslaagd
    """
    logger.info(f"Tool called: add_grist_records_safe for doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "record_ids": []
            }
        
        # Validatie 1: Controleer of de tabel bestaat
        table_validation = await client.validate_table_exists(doc_id, table_id)
        if not table_validation.get("exists", False):
            return {
                "success": False,
                "message": table_validation.get("error", f"Table '{table_id}' not found"),
                "available_tables": table_validation.get("available_tables", []),
                "suggestion": table_validation.get("suggestion"),
                "record_ids": []
            }
        
        # Validatie 2: Controleer kolomnamen als records worden gegeven
        if records and isinstance(records, list) and len(records) > 0:
            # Extraheer alle gebruikte kolomnamen
            column_names = set()
            for record in records:
                column_names.update(record.keys())
            
            # Valideer het bestaan van kolommen
            columns_validation = await client.validate_columns_exist(doc_id, table_id, list(column_names))
            if not columns_validation.get("valid", True) and "error" not in columns_validation:
                return {
                    "success": False,
                    "message": f"Some columns do not exist in table '{table_id}'",
                    "missing_columns": columns_validation.get("missing_columns", []),
                    "suggestions": columns_validation.get("suggestions", {}),
                    "available_columns": columns_validation.get("available_columns", []),
                    "record_ids": []
                }
        
        # Voeg records toe als alles geldig is
        record_ids = await client.add_records(doc_id, table_id, records)
        
        return {
            "success": True,
            "message": f"{len(record_ids)} records succesvol toegevoegd na validatie",
            "record_ids": record_ids
        }
    except Exception as e:
        logger.error(f"Error in add_grist_records_safe: {str(e)}")
        return {
            "success": False,
            "message": f"Fout bij veilig toevoegen van records: {str(e)}",
            "record_ids": []
        }


async def update_grist_records(
    doc_id: str, 
    table_id: str, 
    records: List[Dict[str, Any]], 
    ctx=None
) -> Dict[str, Any]:
    """
    Werkt bestaande records bij in een Grist-tabel.
    
    Vereisten:
        - list_records: Om ID's van records om bij te werken te verkrijgen
    
    Typische werkstroom:
        1. list_records(doc_id, table_id) → ID's verkrijgen
        2. update_grist_records(doc_id, table_id, records_with_id) → bijwerking
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        records: Lijst met records om bij te werken. 
                Elk record moet een veld 'id' bevatten
                Voorbeeld: [{"id": 1, "naam": "Dupont", "voornaam": "Jan"}]
                
    Retourneert:
        Dict met status, bericht en ID's van bijgewerkte records
    """
    logger.info(f"Tool called: update_grist_records for doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "record_ids": []
            }
        
        # Controleer of alle records een ID hebben
        for i, record in enumerate(records):
            if "id" not in record:
                return {
                    "success": False,
                    "message": f"Record op index {i} heeft geen ID. Elk record moet een 'id'-veld bevatten.",
                    "record_ids": []
                }
        
        record_ids = await client.update_records(doc_id, table_id, records)
        
        return {
            "success": True,
            "message": f"{len(record_ids)} records succesvol bijgewerkt",
            "record_ids": record_ids
        }
    except Exception as e:
        logger.error(f"Error in update_grist_records: {str(e)}")
        return {
            "success": False,
            "message": f"Fout bij het bijwerken van records: {str(e)}",
            "record_ids": []
        }


async def delete_grist_records(
    doc_id: str, 
    table_id: str, 
    record_ids: List[int], 
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert records uit een Grist-tabel.
    
    Vereisten:
        - list_records: Om ID's van te verwijderen records te verkrijgen
    
    Typische werkstroom:
        1. list_records(doc_id, table_id) → ID's verkrijgen
        2. delete_grist_records(doc_id, table_id, record_ids) → verwijdering
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        record_ids: Lijst met ID's van records om te verwijderen
                
    Retourneert:
        Dict met status en bevestigingsbericht
    """
    logger.info(f"Tool called: delete_grist_records for doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        # Controleer of alle ID's gehele getallen zijn
        for i, record_id in enumerate(record_ids):
            if not isinstance(record_id, int):
                return {
                    "success": False,
                    "message": f"ID op index {i} ({record_id}) is geen geheel getal. Alle ID's moeten gehele getallen zijn."
                }
        
        await client.delete_records(doc_id, table_id, record_ids)
        
        return {
            "success": True,
            "message": f"{len(record_ids)} records succesvol verwijderd"
        }
    except Exception as e:
        logger.error(f"Error in delete_grist_records: {str(e)}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van records: {str(e)}"
        }
