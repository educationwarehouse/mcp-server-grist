"""
Export- en downloadtools voor de Grist API.

Deze module bevat MCP-tools om Grist-documenten en tabellen 
in verschillende formaten te exporteren en downloaden.
"""

import base64
import logging
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_export_tools(mcp_server):
    """
    Registreert alle exporttools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    mcp_server.tool()(download_document_sqlite)
    mcp_server.tool()(download_document_excel)
    mcp_server.tool()(download_table_csv)


async def download_document_sqlite(
    doc_id: str,
    nohistory: bool = False,
    template: bool = False,
    ctx=None
) -> Dict[str, Any]:
    """
    Downloadt een Grist-document in SQLite-formaat.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        nohistory: Indien True, sluit de wijzigingsgeschiedenis uit
        template: Indien True, downloadt als sjabloon (zonder gebruikersgegevens)
        
    Returns:
        Dict met status, bericht en base64-gecodeerde inhoud
    """
    logger.info(f"Tool called: download_document_sqlite with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        content = await client.download_doc(doc_id, nohistory=nohistory, template=template)
        
        # Codeer de binaire inhoud in base64
        encoded_content = base64.b64encode(content).decode('utf-8')
        
        return {
            "success": True,
            "message": f"Document {doc_id} succesvol gedownload in SQLite-formaat",
            "content_type": "application/x-sqlite3",
            "filename": f"{doc_id}.sqlite",
            "content_base64": encoded_content,
            "size_bytes": len(content)
        }
    except Exception as e:
        logger.error(f"Error downloading document as SQLite: {e}")
        return {
            "success": False,
            "message": f"Fout bij het downloaden van het document in SQLite-formaat: {str(e)}"
        }


async def download_document_excel(
    doc_id: str,
    header: str = "label",
    ctx=None
) -> Dict[str, Any]:
    """
    Downloadt een Grist-document in Excel-formaat.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        header: Indeling van koppen (label, id, of geen)
        
    Returns:
        Dict met status, bericht en base64-gecodeerde inhoud
    """
    logger.info(f"Tool called: download_document_excel with doc_id: {doc_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        if header not in ["label", "id", "none"]:
            return {
                "success": False,
                "message": "Ongeldige kopindeling. Moet zijn: label, id, of geen"
            }
        
        content = await client.download_doc_xlsx(doc_id, header=header)
        
        # Codeer de binaire inhoud in base64
        encoded_content = base64.b64encode(content).decode('utf-8')
        
        return {
            "success": True,
            "message": f"Document {doc_id} succesvol gedownload in Excel-formaat",
            "content_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            "filename": f"{doc_id}.xlsx",
            "content_base64": encoded_content,
            "size_bytes": len(content)
        }
    except Exception as e:
        logger.error(f"Error downloading document as Excel: {e}")
        return {
            "success": False,
            "message": f"Fout bij het downloaden van het document in Excel-formaat: {str(e)}"
        }


async def download_table_csv(
    doc_id: str,
    table_id: str,
    header: str = "label",
    ctx=None
) -> Dict[str, Any]:
    """
    Downloadt een Grist-tabel in CSV-formaat.
    
    Vereisten:
        - list_documents: Om een geldige doc_id te verkrijgen
        - list_tables: Om een geldige table_id te verkrijgen
    
    Args:
        doc_id: De ID van het document
        table_id: De ID van de tabel
        header: Indeling van koppen (label, id, of geen)
        
    Returns:
        Dict met status, bericht en CSV-inhoud
    """
    logger.info(f"Tool called: download_table_csv with doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd"
            }
        
        if header not in ["label", "id", "none"]:
            return {
                "success": False,
                "message": "Ongeldige kopindeling. Moet zijn: label, id, of geen"
            }
        
        content = await client.download_table_csv(doc_id, table_id, header=header)
        
        return {
            "success": True,
            "message": f"Tabel {table_id} van document {doc_id} succesvol gedownload in CSV-formaat",
            "content_type": "text/csv",
            "filename": f"{table_id}.csv",
            "content": content,
            "size_bytes": len(content.encode('utf-8'))
        }
    except Exception as e:
        logger.error(f"Error downloading table as CSV: {e}")
        return {
            "success": False,
            "message": f"Fout bij het downloaden van de tabel in CSV-formaat: {str(e)}"
        }
