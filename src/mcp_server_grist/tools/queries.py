"""
SQL-querytools voor de Grist API.

Deze module bevat MCP-tools om SQL-query's uit te voeren
op Grist-gegevens, waardoor filteren, sorteren en analyseren mogelijk is.
"""

import logging
import re
from typing import Any, Dict, List, Optional, Union

from ..client import get_client

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def register_query_tools(mcp_server):
    """
    Registreert alle SQL-querytools op de MCP-server.
    
    Args:
        mcp_server: Het exemplaar van de MCP-server waarop de tools moeten worden geregistreerd.
    """
    # Registratie van tools op de MCP-server
    mcp_server.tool()(filter_sql_query)
    mcp_server.tool()(execute_sql_query)


async def filter_sql_query(
    doc_id: str,
    table_id: str,
    columns: Optional[List[str]] = None,
    where_conditions: Optional[Dict[str, Any]] = None,
    order_by: Optional[str] = None,
    limit: Optional[int] = None,
    ctx=None
) -> Dict[str, Any]:
    """
    Voert een vereenvoudigde SQL-filterquery uit op een Grist-tabel.
    
    Vereenvoudigde versie voor veelvoorkomende SQL-query's zonder SQL te schrijven.
    Voor complexe query's, gebruik execute_sql_query.
    
    Aanbevolen vereisten:
        - list_tables(doc_id) : Controleer het bestaan van de tabel
        - list_columns(doc_id, table_id) : Ken de beschikbare kolommen
    
    Alternatief voor:
        - list_records : Wanneer u moet filteren/sorteren
        - execute_sql_query : Vereenvoudigde versie voor veelvoorkomende gevallen
    
    Typische werkstroom:
        1. list_columns(doc_id, table_id) → identificeer kolommen
        2. filter_sql_query(doc_id, table_id, 
                          where_conditions={"status": "actief"},
                          order_by="date_creation DESC",
                          limit=10)
        3. Verwerk de geretourneerde records
    
    Gebruikscenario's:
        - Eenvoudig filteren: where_conditions={"status": "actief"}
        - Meerdere filters: where_conditions={"status": "actief", "type": "A"}
        - Sorteren: order_by="naam" of order_by="waarde DESC"
        - Paginering: limit=20
        - Specifieke kolommen: columns=["naam", "waarde", "datum"]
    
    Args:
        doc_id: ID van het document
        table_id: ID van de tabel om op te query
        columns: Lijst met kolommen om terug te geven (None = alles)
        where_conditions: Dict van voorwaarden (impliciete AND tussen voorwaarden)
        order_by: Sorteerkolom met optionele richting (bijv.: "naam DESC")
        limit: Max aantal resultaten
        
    Returns:
        Dict met gefilterde records en querymetagegevens
    """
    logger.info(f"Tool called: filter_sql_query for doc_id: {doc_id}, table_id: {table_id}")
    
    try:
        # Bouw de SQL-query
        columns_str = "*"
        if columns:
            columns_str = ", ".join([f'"{col}"' for col in columns])
        
        sql_query = f'SELECT {columns_str} FROM "{table_id}"'
        
        params = []
        
        # Voeg WHERE-voorwaarden toe
        if where_conditions:
            conditions = []
            for col, value in where_conditions.items():
                conditions.append(f'"{col}" = ?')
                params.append(value)
            
            if conditions:
                sql_query += f" WHERE {' AND '.join(conditions)}"
        
        # Voeg ORDER BY toe
        if order_by:
            sql_query += f" ORDER BY {order_by}"
        
        # Voeg LIMIT toe
        if limit is not None:
            sql_query += f" LIMIT {limit}"
        
        # Voer de gegenereerde SQL-query uit via execute_sql_query
        return await execute_sql_query(
            doc_id=doc_id,
            sql_query=sql_query,
            parameters=params,
            ctx=ctx
        )
        
    except Exception as e:
        logger.error(f"Error in filter_sql_query: {str(e)}")
        return {
            "success": False,
            "message": f"Fout bij SQL-filtering: {str(e)}",
            "query": "",
            "records": [],
            "record_count": 0
        }


async def execute_sql_query(
    doc_id: str,
    sql_query: str,
    parameters: Optional[List[Any]] = None,
    timeout_ms: Optional[int] = 1000,
    ctx=None
) -> Dict[str, Any]:
    """
    Voert een aangepaste SQL-query uit op een Grist-document.
    
    Sta toe dat complexe SQL-query's met joins, aggregaties
    en subquery's worden uitgevoerd.
    
    Vereisten:
        - list_tables: Om beschikbare tabelnamen te kennen
        - list_columns: Om beschikbare kolomnamen te kennen
    
    Typische werkstroom:
        1. list_tables(doc_id) → identificeer tabellen
        2. list_columns(doc_id, table_id) → identificeer kolommen
        3. execute_sql_query(doc_id, "SELECT t1.col1, t2.col2 FROM Table1 t1 
                                    JOIN Table2 t2 ON t1.id = t2.ref_id
                                    WHERE t1.status = ?", 
                          parameters=["actief"])
    
    Veiligheid:
        - Gebruik altijd gebonden parameters (?) voor variabele waarden
        - Alleen SELECT-query's zijn toegestaan
    
    Args:
        doc_id: ID van het document
        sql_query: SQL-query uit te voeren (alleen SELECT)
        parameters: Lijst met parameters voor placeholders '?' in de query
        timeout_ms: Timeout in milliseconden (standaard: 1000)
        
    Returns:
        Dict met queryresultaten en metagegevens
    """
    logger.info(f"Tool called: execute_sql_query for doc_id: {doc_id}")
    
    try:
        # Controleer of de query een SELECT-query is
        sql_query = sql_query.strip()
        if not re.match(r'^SELECT\s', sql_query, re.IGNORECASE):
            return {
                "success": False,
                "message": "Alleen SELECT-query's zijn om veiligheidsredenen toegestaan.",
                "query": sql_query,
                "records": [],
                "record_count": 0
            }
        
        client = get_client(ctx)
        if not client:
            return {
                "success": False,
                "message": "Grist-client niet geconfigureerd",
                "query": sql_query,
                "records": [],
                "record_count": 0
            }
        
        # Bereid de SQL-query voor
        query_data = {
            "sql": sql_query,
            "args": parameters or []
        }
        
        if timeout_ms:
            query_data["timeout"] = timeout_ms
        
        # Voer de SQL-query uit
        response = await client._request(
            method="POST",
            endpoint=f"/docs/{doc_id}/sql",
            json_data=query_data
        )
        
        # Extraheer en formatteer de resultaten
        statement = response.get("statement", sql_query)
        records = response.get("records", [])
        
        # Voeg ID's toe indien nodig
        for i, record in enumerate(records):
            if "id" not in record:
                record["id"] = i + 1
        
        return {
            "success": True,
            "message": f"SQL-query succesvol uitgevoerd. {len(records)} records gevonden.",
            "query": sql_query,
            "statement": statement,
            "records": records,
            "record_count": len(records)
        }
        
    except Exception as e:
        logger.error(f"Error in execute_sql_query: {str(e)}")
        return {
            "success": False,
            "message": f"Fout bij het uitvoeren van de SQL-query: {str(e)}",
            "query": sql_query,
            "records": [],
            "record_count": 0
        }
