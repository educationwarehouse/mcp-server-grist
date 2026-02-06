"""
Bijlagebeheertools voor de Grist API.

Deze module bevat MCP-tools om bijlagen te beheren
in Grist-documenten: weergave, downloaden, uploaden.
"""

import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_attachment_tools(mcp_server):
    """
    Registreert alle bijlagebeheertools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    mcp_server.tool()(list_attachments)
    mcp_server.tool()(get_attachment_info)
    mcp_server.tool()(download_attachment)
    mcp_server.tool()(upload_attachment)


async def list_attachments(
    doc_id: str,
    sort: Optional[str] = None,
    limit: Optional[int] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Geeft een lijst met bijlagen van een Grist-document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        sort: Sorteerkolom (optioneel)
        limit: Maximaal aantal resultaten (optioneel)
        
    Returns:
        Dict met status, bericht en lijst met bijlagen
    """
    logger.info(f"Tool called: list_attachments with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "attachments": []
            }
        
        attachments = await client.list_attachments(doc_id, sort=sort, limit=limit)
        
        return {
            "success": True,
            "message": f"{len(attachments)} bijlagen gevonden in document {doc_id}",
            "attachments": attachments
        }
    except Exception as e:
        logger.error(f"Error listing attachments: {e}")
        return {
            "success": False,
            "message": f"Fout bij het ophalen van bijlagen voor document {doc_id}: {str(e)}",
            "attachments": []
        }


async def get_attachment_info(
    doc_id: str,
    attachment_id: int,
    ctx=None
) -> Dict[str, Any]:
    """
    Haalt de metadata van een bijlage op.
    
    Vereisten:
        - list_attachments: Om een geldige attachment_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        attachment_id: De ID van de bijlage
        
    Returns:
        Dict met status, bericht en metadata van de bijlage
    """
    logger.info(f"Tool called: get_attachment_info with doc_id: {doc_id}, attachment_id: {attachment_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        attachment_info = await client.get_attachment_metadata(doc_id, attachment_id)
        
        return {
            "success": True,
            "message": f"Metadata van bijlage {attachment_id} succesvol opgehaald",
            "attachment": attachment_info
        }
    except Exception as e:
        logger.error(f"Error getting attachment info: {e}")
        return {
            "success": False,
            "message": f"Fout bij het ophalen van bijlagemetadata: {str(e)}"
        }


async def download_attachment(
    doc_id: str,
    attachment_id: int,
    ctx=None
) -> Dict[str, Any]:
    """
    Downloadt de inhoud van een bijlage.
    
    Vereisten:
        - list_attachments: Om een geldige attachment_id te verkrijgen
        - get_attachment_info: Om metadata op te halen (type, naam)
    
    Args:
        doc_id: De ID van het document
        attachment_id: De ID van de bijlage
        
    Returns:
        Dict met status, bericht en base64-gecodeerde inhoud
    """
    logger.info(f"Tool called: download_attachment with doc_id: {doc_id}, attachment_id: {attachment_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        # Haal eerst de metadata op voor naam en type
        metadata = await client.get_attachment_metadata(doc_id, attachment_id)
        
        # Download de inhoud
        content = await client.download_attachment(doc_id, attachment_id)
        
        # Codeer de binaire inhoud in base64
        import base64
        encoded_content = base64.b64encode(content).decode('utf-8')
        
        filename = metadata.get("fileName", f"attachment_{attachment_id}")
        content_type = metadata.get("fileType", "application/octet-stream")
        
        return {
            "success": True,
            "message": f"Bijlage {attachment_id} succesvol gedownload",
            "filename": filename,
            "content_type": content_type,
            "content_base64": encoded_content,
            "size_bytes": len(content)
        }
    except Exception as e:
        logger.error(f"Error downloading attachment: {e}")
        return {
            "success": False,
            "message": f"Fout bij het downloaden van de bijlage: {str(e)}"
        }


async def upload_attachment(
    doc_id: str,
    filename: str,
    content_base64: str,
    content_type: str = "application/octet-stream",
    ctx=None
) -> Dict[str, Any]:
    """
    Uploadt een bijlage naar een Grist-document.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        filename: Bestandsnaam
        content_base64: Bestandsinhoud gecodeerd in base64
        content_type: MIME-type van het bestand
        
    Returns:
        Dict met status, bericht en ID van de gemaakte bijlage
    """
    logger.info(f"Tool called: upload_attachment with doc_id: {doc_id}, filename: {filename}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        # Decodeer de base64-inhoud
        import base64
        content = base64.b64decode(content_base64)
        
        # Bereid de gegevens voor upload voor
        files = [(filename, content, content_type)]
        
        # Upload de bijlage
        result = await client.upload_attachments(doc_id, files)
        
        attachment_ids = [attachment.get("id") for attachment in result]
        
        return {
            "success": True,
            "message": f"Bijlage '{filename}' succesvol geüpload",
            "attachment_ids": attachment_ids
        }
    except Exception as e:
        logger.error(f"Error uploading attachment: {e}")
        return {
            "success": False,
            "message": f"Fout bij het uploaden van de bijlage: {str(e)}"
        }
