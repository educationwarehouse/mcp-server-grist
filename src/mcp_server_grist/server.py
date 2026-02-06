"""
Configuratie en beheer van de MCP-server voor Grist.

Deze module configureert en initialiseert de MCP-server met de tools
passend om mee te werken met de Grist API.
"""

import logging
import os
from typing import Dict, Optional

from dotenv import load_dotenv
from fastmcp import FastMCP

from .tools import register_all_tools
from .version import __version__

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def init_logging(debug: bool = False):
    """
    Initialiseert de loggingconfiguratie.
    
    Args:
        debug: Indien True, activeert u het DEBUG-logniveau.
    """
    load_dotenv()
    
    log_level_str = os.environ.get("LOG_LEVEL", "INFO").upper()
    log_level = getattr(logging, log_level_str, logging.INFO)
    
    if debug:
        log_level = logging.DEBUG
    
    logging.basicConfig(
        level=log_level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Verminder de breedvoerigheid van logboeken van externe bibliotheken
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)


def create_mcp_server(debug: bool = False, parameters: Optional[Dict[str, str]] = None) -> FastMCP:
    """
    Maakt en configureert een exemplaar van de MCP-server.
    
    Args:
        debug: Indien True, activeert u de debugmodus.
        parameters: MCP-parameters geleverd door Claude Desktop
        
    Returns:
        Het geconfigureerde exemplaar van de MCP-server.
    """
    # Initialiseer de logging
    init_logging(debug)
    
    # Controleer of de Grist API-sleutel aanwezig is
    load_dotenv()
    
    # Prioriteit voor MCP-parameters geleverd door Claude Desktop
    if parameters and "GRIST_API_KEY" in parameters:
        os.environ["GRIST_API_KEY"] = parameters["GRIST_API_KEY"]
    
    if parameters and "GRIST_API_URL" in parameters:
        os.environ["GRIST_API_URL"] = parameters["GRIST_API_URL"]
    
    api_key = os.environ.get("GRIST_API_KEY")
    
    if not api_key:
        logger.warning(
            "GRIST_API_KEY is niet ingesteld. "
            "Stel deze in in het .env-bestand, als omgevingsvariabele, "
            "of in de MCP-configuratie van Claude Desktop."
        )
    
    # Configureer de MCP-server
    mcp = FastMCP(
        name="GristMCP",
        version=__version__
    )
    
    # Recente versies van FastMCP gebruiken set_system_message niet meer
    # We behouden de instructies ter referentie
    # get_mcp_instructions()
    
    # Registreer alle tools op de server
    register_all_tools(mcp)
    
    logger.info(f"MCP Grist server v{__version__} geïnitialiseerd")
    return mcp


def get_mcp_instructions() -> str:
    """
    Geeft de systeeminstructies terug voor modellen die de MCP-server gebruiken.
    
    Returns:
        Geopmaakte systeeminstructies.
    """
    return """
# MCP Grist server

Deze MCP-server stelt u in staat om met de Grist API te interacteren om gegevens
in Grist-documenten te raadplegen en bewerkingen uit te voeren.

## Hiërarchische architectuur

De Grist API is hiërarchisch gestructureerd:
1. Organisatie
2. Werkruimte
3. Document
4. Tabel
5. Kolom
6. Record

## Essentiële werkstromen

Om gegevens te verkennen:
1. `list_organizations()` → org_id verkrijgen
2. `list_workspaces(org_id)` → workspace_id verkrijgen
3. `list_documents(workspace_id)` → doc_id verkrijgen
4. `list_tables(doc_id)` → table_id verkrijgen
5. `list_columns(doc_id, table_id)` → structuur bekijken
6. `list_records(doc_id, table_id)` → gegevens raadplegen

Om gegevens te wijzigen:
1. De structuur verkennen (zoals hierboven)
2. `add_grist_records(doc_id, table_id, records)` → toevoegen
3. `update_grist_records(doc_id, table_id, records)` → wijzigen
4. `delete_grist_records(doc_id, table_id, record_ids)` → verwijderen

Voor geavanceerde query's:
- `filter_sql_query(doc_id, table_id, where_conditions={"status": "actief"})` → filteren
- `execute_sql_query(doc_id, "SELECT * FROM Table1 WHERE status = ?", ["actief"])` → SQL

## Toolcategorieën

1. **Navigatie** - structuur verkennen
2. **Records** - records manipuleren
3. **Query's** - SQL-query's uitvoeren
4. **Beheer** - objecten beheren (werkruimten, docs, enz.)
5. **Bijlagen** - bijlagen beheren
6. **Webhooks** - Grist webhooks beheren

## Belangrijk

- Alle bewerkingen vereisen een geldige `doc_id`
- ID-waarden zijn hoofdlettergevoelig
- Nieuwe gebruikers moeten beginnen met `list_organizations()`
- Gebruik de "safe" tools voor aanvullende validatie
- Fouten bevatten vaak nuttige suggesties
    """
