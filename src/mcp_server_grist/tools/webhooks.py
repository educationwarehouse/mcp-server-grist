"""
Webhookbeheertools voor de Grist API.

Deze module bevat MCP-tools om webhooks te beheren
in Grist-documenten: weergave, creatie, wijziging, verwijdering.
"""

import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_webhook_tools(mcp_server):
    """
    Registreert alle webhookbeheertools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    mcp_server.tool()(list_webhooks)
    mcp_server.tool()(create_webhook)
    mcp_server.tool()(modify_webhook)
    mcp_server.tool()(delete_webhook)
    mcp_server.tool()(clear_webhook_queue)


async def list_webhooks(doc_id: str, ctx=None) -> Dict[str, Any]:
    """
    Geeft een lijst met webhooks van een Grist-document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        
    Returns:
        Dict met status, bericht en lijst met webhooks
    """
    logger.info(f"Tool called: list_webhooks with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "webhooks": []
            }
        
        webhooks = await client.list_webhooks(doc_id)
        
        return {
            "success": True,
            "message": f"{len(webhooks)} webhooks gevonden in document {doc_id}",
            "webhooks": webhooks
        }
    except Exception as e:
        logger.error(f"Error listing webhooks: {e}")
        return {
            "success": False,
            "message": f"Fout bij het ophalen van webhooks voor document {doc_id}: {str(e)}",
            "webhooks": []
        }


async def create_webhook(
    doc_id: str,
    url: str,
    table_id: Optional[str] = None,
    event_types: Optional[List[str]] = None,
    memo: Optional[str] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Maakt een webhook voor een Grist-document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
        - list_tables: Om een geldige table_id te verkrijgen (indien opgegeven)
    
    Args:
        doc_id: De ID van het document
        url: URL van de webhook (waar meldingen worden verzonden)
        table_id: ID van de tabel om te bewaken (optioneel, alles indien niet opgegeven)
        event_types: Types van te bewaken gebeurtenissen (optioneel, alles indien niet opgegeven)
                    Mogelijke waarden: ["add", "update", "delete"]
        memo: Beschrijvende notitie voor de webhook (optioneel)
        
    Returns:
        Dict met status, bericht en ID van de gemaakte webhook
    """
    logger.info(f"Tool called: create_webhook with doc_id: {doc_id}, url: {url}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        # Valideer de gebeurtenistypen
        valid_event_types = ["add", "update", "delete"]
        if event_types:
            for event_type in event_types:
                if event_type not in valid_event_types:
                    return {
                        "success": False,
                        "message": f"Ongeldig gebeurtenistype: {event_type}. Moet zijn: {valid_event_types}"
                    }
        
        # Bereid de webhookgegevens voor
        webhook_data = {
            "url": url
        }
        
        if table_id:
            webhook_data["tableId"] = table_id
        
        if event_types:
            webhook_data["eventTypes"] = event_types
        
        if memo:
            webhook_data["memo"] = memo
        
        # Maak de webhook
        result = await client.create_webhooks(doc_id, [webhook_data])
        
        if result and len(result) > 0:
            webhook_id = result[0].get("id")
            return {
                "success": True,
                "message": f"Webhook succesvol gemaakt voor URL {url}",
                "webhook_id": webhook_id,
                "webhook": result[0]
            }
        else:
            return {
                "success": False,
                "message": "Geen webhook is gemaakt"
            }
    except Exception as e:
        logger.error(f"Error creating webhook: {e}")
        return {
            "success": False,
            "message": f"Fout bij het maken van webhook: {str(e)}"
        }


async def modify_webhook(
    doc_id: str,
    webhook_id: str,
    url: Optional[str] = None,
    table_id: Optional[str] = None,
    event_types: Optional[List[str]] = None,
    memo: Optional[str] = None,
    active: Optional[bool] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt een bestaande webhook.
    
    Vereisten:
        - list_webhooks: Om een geldige webhook_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        webhook_id: De ID van de webhook om te wijzigen
        url: Nieuwe URL van de webhook (optioneel)
        table_id: Nieuwe ID van de tabel om te bewaken (optioneel)
        event_types: Nieuwe typen van te bewaken gebeurtenissen (optioneel)
        memo: Nieuwe beschrijvende notitie (optioneel)
        active: Activeringstoestand van de webhook (optioneel)
        
    Returns:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_webhook with doc_id: {doc_id}, webhook_id: {webhook_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        # Valideer de gebeurtenistypen
        valid_event_types = ["add", "update", "delete"]
        if event_types:
            for event_type in event_types:
                if event_type not in valid_event_types:
                    return {
                        "success": False,
                        "message": f"Ongeldig gebeurtenistype: {event_type}. Moet zijn: {valid_event_types}"
                    }
        
        # Bereid wijzigingsgegevens voor
        webhook_data = {}
        
        if url is not None:
            webhook_data["url"] = url
        
        if table_id is not None:
            webhook_data["tableId"] = table_id
        
        if event_types is not None:
            webhook_data["eventTypes"] = event_types
        
        if memo is not None:
            webhook_data["memo"] = memo
        
        if active is not None:
            webhook_data["active"] = active
        
        if not webhook_data:
            return {
                "success": False,
                "message": "Geen wijzigingsgegevens opgegeven"
            }
        
        # Wijzig de webhook
        await client.modify_webhook(doc_id, webhook_id, webhook_data)
        
        return {
            "success": True,
            "message": f"Webhook {webhook_id} succesvol gewijzigd"
        }
    except Exception as e:
        logger.error(f"Error modifying webhook: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van webhook: {str(e)}"
        }


async def delete_webhook(
    doc_id: str,
    webhook_id: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Verwijdert een webhook.
    
    Vereisten:
        - list_webhooks: Om een geldige webhook_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        webhook_id: De ID van de webhook om te verwijderen
        
    Returns:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: delete_webhook with doc_id: {doc_id}, webhook_id: {webhook_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        result = await client.delete_webhook(doc_id, webhook_id)
        
        return {
            "success": True,
            "message": f"Webhook {webhook_id} succesvol verwijderd"
        }
    except Exception as e:
        logger.error(f"Error deleting webhook: {e}")
        return {
            "success": False,
            "message": f"Fout bij het verwijderen van webhook: {str(e)}"
        }


async def clear_webhook_queue(
    doc_id: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Wist de webhookwachtrij voor een document.
    
    Handig in geval van ophoping van niet-verzonden meldingen.
    
    Args:
        doc_id: De ID van het document
        
    Returns:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: clear_webhook_queue with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        await client.clear_webhook_queue(doc_id)
        
        return {
            "success": True,
            "message": f"Webhookwachtrij succesvol gewist voor document {doc_id}"
        }
    except Exception as e:
        logger.error(f"Error clearing webhook queue: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wissen van webhookwachtrij: {str(e)}"
        }
