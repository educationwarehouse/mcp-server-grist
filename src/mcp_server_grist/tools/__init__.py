"""
MCP-tools voor de Grist API.

Deze module groepeert alle beschikbare MCP-tools om mee te werken
met de Grist API, georganiseerd per functionele categorie.
"""

from .access import register_access_tools
from .administration import register_admin_tools
from .attachments import register_attachment_tools
from .export import register_export_tools
from .navigation import register_navigation_tools
from .queries import register_query_tools
from .records import register_record_tools
from .webhooks import register_webhook_tools


def register_all_tools(mcp_server):
    """
    Registreert alle beschikbare MCP-tools op de server.
    
    Deze functie centraliseert de registratie van alle tools
    om hun beheer en detectie te vergemakkelijken.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    # Navigatie (lezen)
    register_navigation_tools(mcp_server)
    
    # Records (schrijven)
    register_record_tools(mcp_server)
    
    # Query's (SQL-query's)
    register_query_tools(mcp_server)
    
    # Beheer
    register_admin_tools(mcp_server)
    
    # Toegangsbeheer
    register_access_tools(mcp_server)
    
    # Export en downloaden
    register_export_tools(mcp_server)
    
    # Bijlagen
    register_attachment_tools(mcp_server)
    
    # Webhooks
    register_webhook_tools(mcp_server)
