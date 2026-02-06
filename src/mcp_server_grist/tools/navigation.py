"""
Navigatietools voor de Grist API.

Deze module bevat MCP-tools om te navigeren door de hiërarchische structuur van Grist:
organisaties, werkruimten, documenten, tabellen, kolommen en records.
"""

import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client
from ..models import MCP_Response

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")

def register_navigation_tools(mcp_server):
    """
    Registreert alle navigatietools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    # Registratie van tools op de MCP-server
    mcp_server.tool()(list_organizations)
    mcp_server.tool()(describe_organization)
    mcp_server.tool()(list_workspaces)
    mcp_server.tool()(describe_workspace)
    mcp_server.tool()(list_documents)
    mcp_server.tool()(describe_document)
    mcp_server.tool()(list_tables)
    mcp_server.tool()(list_columns)
    mcp_server.tool()(list_records)
    mcp_server.tool()(get_table_schema)


async def list_organizations(ctx) -> Dict[str, Any]:
    """
    Geeft een lijst met alle toegankelijke Grist-organisaties.
    
    Vereisten:
        Geen - deze tool is het hoofdingangspoint voor navigatie.
    
    Typische werkstroom:
        1. list_organizations() → alle beschikbare org_id's ophalen
        2. list_workspaces(org_id) → werkruimten verkennen
    
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - organizations (List): Lijst met beschikbare organisaties
    """
    logger.info("Tool called: list_organizations")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "organizations": []
            }
        
        orgs = await client.list_orgs()
        
        return {
            "success": True,
            "message": f"Found {len(orgs)} organizations",
            "organizations": [org.model_dump() for org in orgs]
        }
    except Exception as e:
        logger.error(f"Error listing organizations: {e}")
        return {
            "success": False,
            "message": f"Error listing organizations: {str(e)}",
            "organizations": []
        }


async def describe_organization(org_id: Union[int, str], ctx) -> Dict[str, Any]:
    """
    Haalt gedetailleerde informatie over een specifieke organisatie op.
    
    Vereisten:
        - list_organizations: Om een geldige org_id te verkrijgen
    
    Typische werkstroom:
        1. list_organizations() → organisatie identificeren
        2. describe_organization(org_id) → details ophalen
    
    Args:
        org_id: De ID van de organisatie om te beschrijven
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - organization (Dict): Details van de organisatie
    """
    logger.info(f"Tool called: describe_organization with org_id: {org_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        org_details = await client.describe_org(org_id)
        
        return {
            "success": True,
            "message": f"Found organization details for {org_id}",
            "organization": org_details
        }
    except Exception as e:
        logger.error(f"Error describing organization: {e}")
        return {
            "success": False,
            "message": f"Error describing organization {org_id}: {str(e)}"
        }


async def list_workspaces(org_id: Union[int, str], ctx) -> Dict[str, Any]:
    """
    Geeft een lijst met alle werkruimten in een Grist-organisatie.
    
    Vereisten:
        - list_organizations: Om een geldige org_id te verkrijgen
        
    Typische werkstroom:
        1. list_organizations() → org_id kiezen
        2. list_workspaces(org_id) → workspace_id ophalen
        3. list_documents(workspace_id) → navigeren in documenten
    
    Zie ook:
        - create_workspace: Voor het maken van een nieuwe werkruimte
        - describe_workspace: Om werkruimtedetails op te halen
        - modify_workspace_access: Voor het beheren van machtigingen
    
    Args:
        org_id: De ID van de organisatie (geheel getal of subdomein tekenreeks)
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - workspaces (List): Lijst met werkruimten
    """
    logger.info(f"Tool called: list_workspaces with org_id: {org_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "workspaces": []
            }
        
        workspaces = await client.list_workspaces(org_id)
        
        return {
            "success": True,
            "message": f"Found {len(workspaces)} workspaces in organization {org_id}",
            "workspaces": [workspace.model_dump() for workspace in workspaces]
        }
    except Exception as e:
        logger.error(f"Error listing workspaces: {e}")
        return {
            "success": False,
            "message": f"Error listing workspaces for organization {org_id}: {str(e)}",
            "workspaces": []
        }


async def describe_workspace(workspace_id: int, ctx) -> Dict[str, Any]:
    """
    Haalt gedetailleerde informatie over een specifieke werkruimte op.
    
    Vereisten:
        - list_workspaces: Om een geldige workspace_id te verkrijgen
    
    Typische werkstroom:
        1. list_organizations() → organisatie identificeren
        2. list_workspaces(org_id) → werkruimte identificeren
        3. describe_workspace(workspace_id) → details ophalen
    
    Args:
        workspace_id: De ID van de werkruimte om te beschrijven
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - workspace (Dict): Details van de werkruimte
    """
    logger.info(f"Tool called: describe_workspace with workspace_id: {workspace_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        workspace_details = await client.describe_workspace(workspace_id)
        
        return {
            "success": True,
            "message": f"Found workspace details for {workspace_id}",
            "workspace": workspace_details
        }
    except Exception as e:
        logger.error(f"Error describing workspace: {e}")
        return {
            "success": False,
            "message": f"Error describing workspace {workspace_id}: {str(e)}"
        }


async def list_documents(workspace_id: int, ctx) -> Dict[str, Any]:
    """
    Geeft een lijst met alle documenten in een Grist-werkruimte.
    
    Vereisten:
        - list_workspaces: Om een geldige workspace_id te verkrijgen
        
    Typische werkstroom:
        1. list_workspaces(org_id) → workspace_id ophalen
        2. list_documents(workspace_id) → doc_id ophalen
        3. list_tables(doc_id) → tabellen van het document verkennen
    
    Zie ook:
        - create_document: Voor het maken van een nieuw document
        - describe_document: Om documentdetails op te halen
        - modify_document_access: Voor het beheren van machtigingen
    
    Args:
        workspace_id: De ID van de werkruimte
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - documents (List): Lijst met documenten
    """
    logger.info(f"Tool called: list_documents with workspace_id: {workspace_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "documents": []
            }
        
        documents = await client.list_documents(workspace_id)
        
        return {
            "success": True,
            "message": f"Found {len(documents)} documents in workspace {workspace_id}",
            "documents": [document.model_dump() for document in documents]
        }
    except Exception as e:
        logger.error(f"Error listing documents: {e}")
        return {
            "success": False,
            "message": f"Error listing documents for workspace {workspace_id}: {str(e)}",
            "documents": []
        }


async def describe_document(doc_id: str, ctx) -> Dict[str, Any]:
    """
    Haalt gedetailleerde informatie over een specifiek document op.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Typische werkstroom:
        1. list_documents(workspace_id) → document identificeren
        2. describe_document(doc_id) → volledige details ophalen
    
    Args:
        doc_id: De ID van het document om te beschrijven
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - document (Dict): Details van het document
    """
    logger.info(f"Tool called: describe_document with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        document_details = await client.describe_doc(doc_id)
        
        return {
            "success": True,
            "message": f"Found document details for {doc_id}",
            "document": document_details
        }
    except Exception as e:
        logger.error(f"Error describing document: {e}")
        return {
            "success": False,
            "message": f"Error describing document {doc_id}: {str(e)}"
        }


async def list_tables(doc_id: str, ctx) -> Dict[str, Any]:
    """
    Geeft een lijst met alle tabellen in een Grist-document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
        
    Typische werkstroom:
        1. list_documents(workspace_id) → doc_id ophalen
        2. list_tables(doc_id) → table_id ophalen
        3. list_columns(doc_id, table_id) → structuur verkennen
    
    Zie ook:
        - create_table: Voor het maken van een nieuwe tabel
        - filter_sql_query: Voor het opvragen van tabelgegevens
    
    Args:
        doc_id: De ID van het document
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - tables (List): Lijst met tabellen
    """
    logger.info(f"Tool called: list_tables with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "tables": []
            }
        
        tables = await client.list_tables(doc_id)
        
        return {
            "success": True,
            "message": f"Found {len(tables)} tables in document {doc_id}",
            "tables": [table.model_dump() for table in tables]
        }
    except Exception as e:
        logger.error(f"Error listing tables: {e}")
        return {
            "success": False,
            "message": f"Error listing tables for document {doc_id}: {str(e)}",
            "tables": []
        }


async def list_columns(doc_id: str, table_id: str, ctx) -> Dict[str, Any]:
    """
    Geeft een lijst met alle kolommen in een Grist-tabel.
    
    Vereisten:
        - list_tables: Om een geldige table_id te verkrijgen
        
    Typische werkstroom:
        1. list_tables(doc_id) → table_id ophalen
        2. list_columns(doc_id, table_id) → structuur verkennen
        3. list_records(doc_id, table_id) → gegevens ophalen
    
    Zie ook:
        - create_column: Voor het toevoegen van een nieuwe kolom
        - modify_column: Voor het wijzigen van een bestaande kolom
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - columns (List): Lijst met kolommen
    """
    logger.info(f"Tool called: list_columns with doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "columns": []
            }
        
        columns = await client.list_columns(doc_id, table_id)
        
        return {
            "success": True,
            "message": f"Found {len(columns)} columns in table {table_id}",
            "columns": [column.model_dump() for column in columns]
        }
    except Exception as e:
        logger.error(f"Error listing columns: {e}")
        return {
            "success": False,
            "message": f"Error listing columns for table {table_id} in document {doc_id}: {str(e)}",
            "columns": []
        }


async def list_records(
    doc_id: str, 
    table_id: str, 
    sort: Optional[str] = None,
    limit: Optional[int] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Geeft een lijst met records in een Grist-tabel met optionele sortering en beperking.
    
    Vereisten:
        - list_tables: Om een geldige table_id te verkrijgen
        
    Typische werkstroom:
        1. list_tables(doc_id) → table_id ophalen
        2. list_columns(doc_id, table_id) → structuur begrijpen
        3. list_records(doc_id, table_id, sort="naam", limit=10) → gegevens ophalen
    
    Zie ook:
        - filter_sql_query: Alternatief met geavanceerd filteren
        - add_grist_records: Voor het toevoegen van records
    
    Args:
        doc_id: De ID van het Grist-document
        table_id: De ID van de tabel
        sort: Sorteerkolom (optioneel, formaat: "kolom" of "kolom:asc/desc")
        limit: Maximum aantal records om terug te geven (optioneel)
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - records (List): Lijst met records
            - record_count (int): Totaal aantal teruggegeven records
    """
    logger.info(f"Tool called: list_records with doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "records": [],
                "record_count": 0
            }
        
        records = await client.list_records(doc_id, table_id, sort=sort, limit=limit)
        
        limit_info = f" (limited to {limit})" if limit else ""
        sort_info = f" sorted by {sort}" if sort else ""
        
        return {
            "success": True,
            "message": f"Found {len(records)} records in table {table_id}{sort_info}{limit_info}",
            "records": [record.model_dump() for record in records],
            "record_count": len(records)
        }
    except Exception as e:
        logger.error(f"Error listing records: {e}")
        return {
            "success": False,
            "message": f"Error listing records for table {table_id} in document {doc_id}: {str(e)}",
            "records": [],
            "record_count": 0
        }


async def get_table_schema(doc_id: str, table_id: str, ctx) -> Dict[str, Any]:
    """
    Haalt het gedetailleerde schema van een Grist-tabel op.
    
    Vereisten:
        - list_tables: Om een geldige table_id te verkrijgen
        
    Typische werkstroom:
        1. list_tables(doc_id) → table_id ophalen
        2. get_table_schema(doc_id, table_id) → gedetailleerde structuur ophalen
    
    Zie ook:
        - list_columns: Voor een eenvoudigere lijst met kolommen
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        
    Retourneert:
        Dict met:
            - success (bool): Geeft aan of de bewerking is geslaagd
            - message (str): Bericht van succes of fout
            - schema (Dict): Gedetailleerd schema van de tabel in frictionless-formaat
    """
    logger.info(f"Tool called: get_table_schema with doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        schema = await client.download_table_schema(doc_id, table_id)
        
        return {
            "success": True,
            "message": f"Retrieved schema for table {table_id}",
            "schema": schema
        }
    except Exception as e:
        logger.error(f"Error getting table schema: {e}")
        return {
            "success": False,
            "message": f"Error getting schema for table {table_id} in document {doc_id}: {str(e)}"
        }
