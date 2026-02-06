"""
Toegangsbeheerstools voor de Grist API.

Deze module bevat MCP-tools om toegangsrechten te beheren
voor organisaties, werkruimten en Grist-documenten.
"""

import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_access_tools(mcp_server):
    """
    Registreert alle toegangsbeheerstools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    # Organisatie
    mcp_server.tool()(list_organization_access)
    mcp_server.tool()(modify_organization_access)
    
    # Werkruimte
    mcp_server.tool()(list_workspace_access)
    mcp_server.tool()(modify_workspace_access)
    
    # Document
    mcp_server.tool()(list_document_access)
    mcp_server.tool()(modify_document_access)


# --- Organisatietoegang ---

async def list_organization_access(
    org_id: Union[int, str], 
    ctx=None
) -> Dict[str, Any]:
    """
    Geeft een lijst met gebruikers die toegang hebben tot een organisatie.
    
    Vereisten:
        - list_organizations: Om een geldige org_id te verkrijgen
    
    Args:
        org_id: De ID van de organisatie
        
    Returns:
        Dict met status, bericht en toegangsgegevens
    """
    logger.info(f"Tool called: list_organization_access with org_id: {org_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        access_info = await client.list_org_access(org_id)
        
        return {
            "success": True,
            "message": f"Toegang tot organisatie {org_id} succesvol opgehaald",
            "access": access_info
        }
    except Exception as e:
        logger.error(f"Error listing organization access: {e}")
        return {
            "success": False,
            "message": f"Fout bij het ophalen van organisatietoegang: {str(e)}"
        }


async def modify_organization_access(
    org_id: Union[int, str], 
    user_email: str,
    access_level: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de organisatietoegang van een gebruiker.
    
    Vereisten:
        - list_organizations: Om een geldige org_id te verkrijgen
        - list_organization_access: Om huidige toegang te zien
    
    Args:
        org_id: De ID van de organisatie
        user_email: E-mailadres van de gebruiker
        access_level: Toegangsniveau (owners, editors, viewers, members, of null om te verwijderen)
        
    Returns:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_organization_access with org_id: {org_id}, user_email: {user_email}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        if access_level not in ["owners", "editors", "viewers", "members", "null"]:
            return {
                "success": False,
                "message": "Ongeldig toegangsniveau. Moet zijn: owners, editors, viewers, members, of null"
            }
        
        access_delta = {
            "users": {
                user_email: None if access_level == "null" else access_level
            }
        }
        
        await client.modify_org_access(org_id, access_delta)
        
        action = "verwijderd" if access_level == "null" else f"ingesteld op {access_level}"
        return {
            "success": True,
            "message": f"Toegang voor {user_email} succesvol {action}"
        }
    except Exception as e:
        logger.error(f"Error modifying organization access: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van organisatietoegang: {str(e)}"
        }


# --- Werkruimtetoegang ---

async def list_workspace_access(
    workspace_id: int, 
    ctx=None
) -> Dict[str, Any]:
    """
    Geeft een lijst met gebruikers die toegang hebben tot een werkruimte.
    
    Vereisten:
        - list_workspaces: Om een geldige workspace_id te verkrijgen
    
    Args:
        workspace_id: De ID van de werkruimte
        
    Returns:
        Dict met status, bericht en toegangsgegevens
    """
    logger.info(f"Tool called: list_workspace_access with workspace_id: {workspace_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        access_info = await client.list_workspace_access(workspace_id)
        
        return {
            "success": True,
            "message": f"Toegang tot werkruimte {workspace_id} succesvol opgehaald",
            "access": access_info
        }
    except Exception as e:
        logger.error(f"Error listing workspace access: {e}")
        return {
            "success": False,
            "message": f"Fout bij het ophalen van werkruimtetoegang: {str(e)}"
        }


async def modify_workspace_access(
    workspace_id: int, 
    user_email: str,
    access_level: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de werkruimtetoegang van een gebruiker.
    
    Vereisten:
        - list_workspaces: Om een geldige workspace_id te verkrijgen
        - list_workspace_access: Om huidige toegang te zien
    
    Args:
        workspace_id: De ID van de werkruimte
        user_email: E-mailadres van de gebruiker
        access_level: Toegangsniveau (owners, editors, viewers, of null om te verwijderen)
        
    Returns:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_workspace_access with workspace_id: {workspace_id}, user_email: {user_email}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        if access_level not in ["owners", "editors", "viewers", "null"]:
            return {
                "success": False,
                "message": "Ongeldig toegangsniveau. Moet zijn: owners, editors, viewers, of null"
            }
        
        access_delta = {
            "users": {
                user_email: None if access_level == "null" else access_level
            }
        }
        
        await client.modify_workspace_access(workspace_id, access_delta)
        
        action = "verwijderd" if access_level == "null" else f"ingesteld op {access_level}"
        return {
            "success": True,
            "message": f"Toegang voor {user_email} succesvol {action}"
        }
    except Exception as e:
        logger.error(f"Error modifying workspace access: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van werkruimtetoegang: {str(e)}"
        }


# --- Documenttoegang ---

async def list_document_access(
    doc_id: str, 
    ctx=None
) -> Dict[str, Any]:
    """
    Geeft een lijst met gebruikers die toegang hebben tot een document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        
    Returns:
        Dict met status, bericht en toegangsgegevens
    """
    logger.info(f"Tool called: list_document_access with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        access_info = await client.list_doc_access(doc_id)
        
        return {
            "success": True,
            "message": f"Toegang tot document {doc_id} succesvol opgehaald",
            "access": access_info
        }
    except Exception as e:
        logger.error(f"Error listing document access: {e}")
        return {
            "success": False,
            "message": f"Fout bij het ophalen van documenttoegang: {str(e)}"
        }


async def modify_document_access(
    doc_id: str, 
    user_email: str,
    access_level: str,
    ctx=None
) -> Dict[str, Any]:
    """
    Wijzigt de documenttoegang van een gebruiker.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
        - list_document_access: Om huidge toegang te zien
    
    Args:
        doc_id: De ID van het document
        user_email: E-mailadres van de gebruiker
        access_level: Toegangsniveau (owners, editors, viewers, of null om te verwijderen)
        
    Returns:
        Dict met status en bericht van de bewerking
    """
    logger.info(f"Tool called: modify_document_access with doc_id: {doc_id}, user_email: {user_email}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        if access_level not in ["owners", "editors", "viewers", "null"]:
            return {
                "success": False,
                "message": "Ongeldig toegangsniveau. Moet zijn: owners, editors, viewers, of null"
            }
        
        access_delta = {
            "users": {
                user_email: None if access_level == "null" else access_level
            }
        }
        
        await client.modify_doc_access(doc_id, access_delta)
        
        action = "verwijderd" if access_level == "null" else f"ingesteld op {access_level}"
        return {
            "success": True,
            "message": f"Toegang voor {user_email} succesvol {action}"
        }
    except Exception as e:
        logger.error(f"Error modifying document access: {e}")
        return {
            "success": False,
            "message": f"Fout bij het wijzigen van documenttoegang: {str(e)}"
        }
