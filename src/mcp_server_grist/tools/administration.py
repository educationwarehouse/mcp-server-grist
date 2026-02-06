"""
Beheerstools voor de Grist API.

Deze module bevat MCP-tools om administratieve aspecten te beheren
van Grist: objectcreatie en wijziging, toegangsbeheer.
"""

import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_admin_tools(mcp_server):
    """
    Registreert alle beheerstools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    # Organisatie
    mcp_server.tool()(modify_organization)
    mcp_server.tool()(delete_organization)
    
    # Werkruimte
    mcp_server.tool()(create_workspace)
    mcp_server.tool()(modify_workspace)
    mcp_server.tool()(delete_workspace)
    
    # Document
    mcp_server.tool()(create_document)
    mcp_server.tool()(modify_document)
    mcp_server.tool()(delete_document)
    mcp_server.tool()(move_document)
    mcp_server.tool()(force_reload_document)
    mcp_server.tool()(delete_document_history)
    
    # Tabel
    mcp_server.tool()(create_table)
    mcp_server.tool()(modify_table)
    
    # Kolom
    mcp_server.tool()(create_column)
    mcp_server.tool()(modify_column)
    mcp_server.tool()(delete_column)


# --- Organisatiebeheer ---

async def modify_organization(
    org_id: Union[int, str], 
    name: Optional[str] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de eigenschappen van een organisatie.
    
    Vereisten:
        - list_organizations: Om een geldige org_id te verkrijgen
    
    Args:
        org_id: De ID van de organisatie om te wijzigen
        name: Nieuwe naam voor de organisatie (optioneel)
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_organization with org_id: {org_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        org_data = {}
        if name is not None:
            org_data["name"] = name
        
        if not org_data:
            return {
                "success": False,
                "message": "Geen wijzigingsgegevens opgegeven"
            }
        
        await client.modify_org(org_id, org_data)
        
        return {
            "success": True,
            "message": f"Organisatie {org_id} succesvol gewijzigd"
        }
    except Exception as e:
        logger.error(f"Error modifying organization: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van organisatie: {str(e)}"
        }


async def delete_organization(
    org_id: Union[int, str], 
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert een organisatie.
    
    Waarschuwing:
        Deze actie is onomkeerbaar en verwijdert alle werkruimten,
        documenten en gegevens die aan deze organisatie zijn gekoppeld.
    
    Args:
        org_id: De ID van de organisatie om te verwijderen
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: delete_organization with org_id: {org_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.delete_org(org_id)
        
        return {
            "success": True,
            "message": f"Organisatie {org_id} succesvol verwijderd"
        }
    except Exception as e:
        logger.error(f"Error deleting organization: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van organisatie: {str(e)}"
        }


# --- Werkruimtebeheer ---

async def create_workspace(
    org_id: Union[int, str], 
    name: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Maakt een nieuwe werkruimte in een organisatie.
    
    Vereisten:
        - list_organizations: Om een geldige org_id te verkrijgen
    
    Typische werkstroom:
        1. list_organizations() → org_id verkrijgen
        2. create_workspace(org_id, "Naam") → werkruimte maken
        3. list_workspaces(org_id) → creatie controleren
    
    Args:
        org_id: De ID van de organisatie
        name: Naam van de nieuwe werkruimte
        
    Retourneert:
        Dict met status, bericht en ID van gemaakte werkruimte
    """
    logger.info(f"Tool called: create_workspace with org_id: {org_id}, name: {name}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        workspace_data = {"name": name}
        workspace_id = await client.create_workspace(org_id, workspace_data)
        
        return {
            "success": True,
            "message": f"Werkruimte '{name}' succesvol gemaakt",
            "workspace_id": workspace_id
        }
    except Exception as e:
        logger.error(f"Error creating workspace: {e}")
        return {
            "success": False,
            "message": f"Fout bij het maken van werkruimte: {str(e)}"
        }


async def modify_workspace(
    workspace_id: int, 
    name: Optional[str] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de eigenschappen van een werkruimte.
    
    Vereisten:
        - list_workspaces: Om een geldige workspace_id te verkrijgen
    
    Args:
        workspace_id: De ID van de werkruimte om te wijzigen
        name: Nieuwe naam voor de werkruimte (optioneel)
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_workspace with workspace_id: {workspace_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        workspace_data = {}
        if name is not None:
            workspace_data["name"] = name
        
        if not workspace_data:
            return {
                "success": False,
                "message": "Geen wijzigingsgegevens opgegeven"
            }
        
        await client.modify_workspace(workspace_id, workspace_data)
        
        return {
            "success": True,
            "message": f"Werkruimte {workspace_id} succesvol gewijzigd"
        }
    except Exception as e:
        logger.error(f"Error modifying workspace: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van werkruimte: {str(e)}"
        }


async def delete_workspace(
    workspace_id: int, 
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert een werkruimte.
    
    Waarschuwing:
        Deze actie is onomkeerbaar en verwijdert alle documenten
        en gegevens die aan deze werkruimte zijn gekoppeld.
    
    Args:
        workspace_id: De ID van de werkruimte om te verwijderen
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: delete_workspace with workspace_id: {workspace_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.delete_workspace(workspace_id)
        
        return {
            "success": True,
            "message": f"Werkruimte {workspace_id} succesvol verwijderd"
        }
    except Exception as e:
        logger.error(f"Error deleting workspace: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van werkruimte: {str(e)}"
        }


# --- Documentbeheer ---

async def create_document(
    workspace_id: int, 
    name: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Maakt een nieuw document in een werkruimte.
    
    Vereisten:
        - list_workspaces: Om een geldige workspace_id te verkrijgen
    
    Typische werkstroom:
        1. list_workspaces(org_id) → workspace_id verkrijgen
        2. create_document(workspace_id, "Naam") → document maken
        3. list_documents(workspace_id) → creatie controleren
    
    Args:
        workspace_id: De ID van de werkruimte
        name: Naam van het nieuwe document
        
    Retourneert:
        Dict met status, bericht en ID van gemaakt document
    """
    logger.info(f"Tool called: create_document with workspace_id: {workspace_id}, name: {name}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        doc_data = {"name": name}
        doc_id = await client.create_doc(workspace_id, doc_data)
        
        return {
            "success": True,
            "message": f"Document '{name}' succesvol gemaakt",
            "doc_id": doc_id
        }
    except Exception as e:
        logger.error(f"Error creating document: {e}")
        return {
            "success": False,
            "message": f"Fout bij het maken van document: {str(e)}"
        }


async def modify_document(
    doc_id: str, 
    name: Optional[str] = None,
    is_pinned: Optional[bool] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de eigenschappen van een document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document om te wijzigen
        name: Nieuwe naam voor het document (optioneel)
        is_pinned: Vastzettingsstatus van het document (optioneel)
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_document with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        doc_data = {}
        if name is not None:
            doc_data["name"] = name
        if is_pinned is not None:
            doc_data["isPinned"] = is_pinned
        
        if not doc_data:
            return {
                "success": False,
                "message": "Geen wijzigingsgegevens opgegeven"
            }
        
        await client.modify_doc(doc_id, doc_data)
        
        return {
            "success": True,
            "message": f"Document {doc_id} succesvol gewijzigd"
        }
    except Exception as e:
        logger.error(f"Error modifying document: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van document: {str(e)}"
        }


async def delete_document(
    doc_id: str, 
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert een document.
    
    Waarschuwing:
        Deze actie is onomkeerbaar en verwijdert alle gegevens
        die aan dit document zijn gekoppeld.
    
    Args:
        doc_id: De ID van het document om te verwijderen
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: delete_document with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.delete_doc(doc_id)
        
        return {
            "success": True,
            "message": f"Document {doc_id} succesvol verwijderd"
        }
    except Exception as e:
        logger.error(f"Error deleting document: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van document: {str(e)}"
        }


async def move_document(
    doc_id: str, 
    target_workspace_id: int,
    ctx=None
) -> Dict[str, Any]:
    """
    Verplaatst een document naar een andere werkruimte.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
        - list_workspaces: Om een geldige workspace_id te verkrijgen
    
    Args:
        doc_id: De ID van het document om te verplaatsen
        target_workspace_id: De ID van de doelwerkruimte
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: move_document with doc_id: {doc_id}, target_workspace_id: {target_workspace_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.move_doc(doc_id, target_workspace_id)
        
        return {
            "success": True,
            "message": f"Document {doc_id} succesvol verplaatst naar werkruimte {target_workspace_id}"
        }
    except Exception as e:
        logger.error(f"Error moving document: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verplaatsen van document: {str(e)}"
        }


async def force_reload_document(
    doc_id: str, 
    ctx=None
) -> Dict[str, Any]:
    """
    Forceert het herladen van een document.
    
    Handig in geval van inconsistenties of synchronisatieproblemen.
    
    Args:
        doc_id: De ID van het document om opnieuw te laden
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: force_reload_document with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.force_reload_doc(doc_id)
        
        return {
            "success": True,
            "message": f"Document {doc_id} succesvol herladen"
        }
    except Exception as e:
        logger.error(f"Error reloading document: {e}")
        return {
            "success": False,
            "message": f"Fout bij het herladen van document: {str(e)}"
        }


async def delete_document_history(
    doc_id: str, 
    keep: int = 1000,
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert de geschiedenis van een document, waarbij alleen de recentste acties behouden blijven.
    
    Handig voor het reduceren van de grootte van grote documenten.
    
    Args:
        doc_id: De ID van het document
        keep: Aantal recente acties om te behouden (standaard: 1000)
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: delete_document_history with doc_id: {doc_id}, keep: {keep}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.delete_doc_history(doc_id, keep)
        
        return {
            "success": True,
            "message": f"Geschiedenis van document {doc_id} succesvol verwijderd, {keep} recente acties behouden"
        }
    except Exception as e:
        logger.error(f"Error deleting document history: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van documentgeschiedenis: {str(e)}"
        }


# --- Tabelbeheer ---

async def create_table(
    doc_id: str, 
    table_id: str,
    columns: Optional[List[Dict[str, Any]]] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Maakt een nieuwe tabel in een document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Typische werkstroom:
        1. list_documents(workspace_id) → doc_id verkrijgen
        2. create_table(doc_id, "TabelnaamID", columns=[...]) → tabel maken
        3. list_tables(doc_id) → creatie controleren
    
    Args:
        doc_id: De ID van het document
        table_id: ID van de nieuwe tabel (moet uniek zijn in het document)
        columns: Lijst met kolom definities (optioneel)
                Voorbeeld: [{"id": "naam", "type": "Text", "label": "Naam"}]
        
    Retourneert:
        Dict met status, bericht en details van gemaakte tabel
    """
    logger.info(f"Tool called: create_table with doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        table_data = {
            "tables": [
                {
                    "tableId": table_id,
                    "columns": columns or []
                }
            ]
        }
        
        result = await client.create_tables(doc_id, table_data)
        
        return {
            "success": True,
            "message": f"Tabel '{table_id}' succesvol gemaakt",
            "table": result[0] if result else None
        }
    except Exception as e:
        logger.error(f"Error creating table: {e}")
        return {
            "success": False,
            "message": f"Fout bij het maken van tabel: {str(e)}"
        }


async def modify_table(
    doc_id: str, 
    table_id: str,
    new_table_id: Optional[str] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de eigenschappen van een tabel.
    
    Vereisten:
        - list_tables: Om een geldige table_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        table_id: De huidige ID van de tabel
        new_table_id: Nieuwe ID voor de tabel (optioneel)
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_table with doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        table_data = {
            "tables": [
                {
                    "tableId": table_id
                }
            ]
        }
        
        if new_table_id:
            table_data["tables"][0]["newTableId"] = new_table_id
        
        await client.modify_tables(doc_id, table_data)
        
        message = f"Tabel {table_id} succesvol gewijzigd"
        if new_table_id:
            message += f" (hernoemd naar '{new_table_id}')"
        
        return {
            "success": True,
            "message": message
        }
    except Exception as e:
        logger.error(f"Error modifying table: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van tabel: {str(e)}"
        }


# --- Kolombeheer ---

async def create_column(
    doc_id: str, 
    table_id: str,
    column_id: str,
    column_type: str = "Text",
    label: Optional[str] = None,
    formula: Optional[str] = None,
    widget_options: Optional[Dict[str, Any]] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Maakt een nieuwe kolom in een tabel.
    
    Vereisten:
        - list_tables: Om een geldige table_id te verkrijgen
    
    Typische werkstroom:
        1. list_tables(doc_id) → table_id verkrijgen
        2. create_column(doc_id, table_id, "kolom_naam", "Text", "Naam") → kolom maken
        3. list_columns(doc_id, table_id) → creatie controleren
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        column_id: ID van de nieuwe kolom (moet uniek zijn in de tabel)
        column_type: Gegevenstype (Text, Numeric, Bool, Date, enz.)
        label: Weergavelabel van de kolom (optioneel)
        formula: Formule voor berekende kolommen (optioneel)
        widget_options: Weergaveopties (optioneel)
        
    Retourneert:
        Dict met status, bericht en details van gemaakte kolom
    """
    logger.info(f"Tool called: create_column with doc_id: {doc_id}, table_id: {table_id}, column_id: {column_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        column_data = {
            "columns": [
                {
                    "id": column_id,
                    "fields":{
                        "type": column_type
                    }
                }
            ]
        }
        
        # Voeg optionele velden toe indien gegeven
        if label:
            column_data["columns"][0]["fields"]["label"] = label
        if formula:
            column_data["columns"][0]["fields"]["formula"] = formula
            column_data["columns"][0]["fields"]["isFormula"] = True
        if widget_options:
            column_data["columns"][0]["fields"]["widgetOptions"] = widget_options
        
        result = await client.create_columns(doc_id, table_id, column_data)
        
        return {
            "success": True,
            "message": f"Kolom '{column_id}' succesvol gemaakt",
            "column": result[0] if result else None
        }
    except Exception as e:
        logger.error(f"Error creating column: {e}")
        return {
            "success": False,
            "message": f"Fout bij het maken van kolom: {str(e)}"
        }


async def modify_column(
    doc_id: str, 
    table_id: str,
    column_id: str,
    new_column_id: Optional[str] = None,
    column_type: Optional[str] = None,
    label: Optional[str] = None,
    formula: Optional[str] = None,
    widget_options: Optional[Dict[str, Any]] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de eigenschappen van een kolom.
    
    Vereisten:
        - list_columns: Om een geldige column_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        column_id: De huidige ID van de kolom
        new_column_id: Nieuwe ID voor de kolom (optioneel)
        column_type: Nieuw gegevenstype (optioneel)
        label: Nieuw weergavelabel (optioneel)
        formula: Nieuwe formule (optioneel)
        widget_options: Nieuwe weergaveopties (optioneel)
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_column with doc_id: {doc_id}, table_id: {table_id}, column_id: {column_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        column_data = {
            "columns": [
                {
                    "id": column_id,
                    "fields": {} 
                }
            ]
        }
        
        # Voeg velden toe om te wijzigen indien gegeven
        if new_column_id:
            column_data["columns"][0]["newId"] = new_column_id
        if column_type:
            column_data["columns"][0]["fields"]["type"] = column_type
        if label:
            column_data["columns"][0]["fields"]["label"] = label
        if formula is not None:  # Toestaan van leeg maken van formule met lege tekenreeks
            column_data["columns"][0]["fields"]["formula"] = formula
            column_data["columns"][0]["fields"]["isFormula"] = bool(formula)
        if widget_options:
            column_data["columns"][0]["fields"]["widgetOptions"] = widget_options
        
        await client.modify_columns(doc_id, table_id, column_data)
        
        message = f"Kolom '{column_id}' succesvol gewijzigd"
        if new_column_id:
            message += f" (hernoemd naar '{new_column_id}')"
        
        return {
            "success": True,
            "message": message
        }
    except Exception as e:
        logger.error(f"Error modifying column: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van kolom: {str(e)}"
        }


async def delete_column(
    doc_id: str, 
    table_id: str,
    column_id: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert een kolom uit een tabel.
    
    Waarschuwing:
        Deze actie is onomkeerbaar en verwijdert alle gegevens
        die aan deze kolom zijn gekoppeld.
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        column_id: De ID van de kolom om te verwijderen
        
    Retourneert:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: delete_column with doc_id: {doc_id}, table_id: {table_id}, column_id: {column_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.delete_column(doc_id, table_id, column_id)
        
        return {
            "success": True,
            "message": f"Kolom '{column_id}' succesvol verwijderd"
        }
    except Exception as e:
        logger.error(f"Error deleting column: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van kolom: {str(e)}"
        }
