"""
Hoofdingang van de MCP Grist server.

Deze module bevat de main() functie die de commandoreargumenten analyseert
en start de MCP server met het juiste transport.
"""

import argparse
import asyncio
import logging
import os
import sys
from typing import Dict, Optional, Union

from .server import create_mcp_server

# Configureer de logger
logger = logging.getLogger("grist_mcp_server")


def parse_args():
    """
    Analyseert de commandoreargumenten.
    
    Returns:
        De geanalyseerde argumenten.
    """
    parser = argparse.ArgumentParser(description='MCP Server voor de Grist API')
    
    # Transportopties
    parser.add_argument(
        '--transport',
        choices=['stdio', 'streamable-http', 'sse'],
        default='stdio',
        help='Type transport om te gebruiken (standaard: stdio)'
    )
    
    # Opties voor HTTP-transports
    parser.add_argument(
        '--host',
        default='127.0.0.1',
        help='Host voor HTTP-transports (standaard: 127.0.0.1)'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=8000,
        help='Poort voor HTTP-transports (standaard: 8000)'
    )
    
    # Opties specifiek voor verschillende HTTP-transports
    parser.add_argument(
        '--path',
        default='/mcp',
        help='Pad voor streamable-http (standaard: /mcp)'
    )
    parser.add_argument(
        '--mount-path',
        default='/sse',
        help='Pad voor SSE (standaard: /sse)'
    )
    
    # Overige opties
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Activeert debugmodus'
    )
    
    return parser.parse_args()


def main() -> int:
    """
    Hoofdfunctie die de MCP server start.
    
    Deze functie parseert de argumenten, initialiseert de MCP server
    en start deze met het opgegeven transport. Deze ondersteunt
    de transports stdio, streamable-http en sse (verouderd).
    
    Returns:
        Uitvoercode: 0 bij succes, ander waarde bij fout.
    """
    args = parse_args()
    
    try:
        # Haal de MCP-parameters uit de omgeving
        parameters = {}
        if os.environ.get("MCP_PARAMETERS"):
            import json
            try:
                parameters = json.loads(os.environ.get("MCP_PARAMETERS", "{}"))
            except json.JSONDecodeError:
                logger.warning("Kan de MCP-parameters niet decoderen")
        
        # Maak de MCP server
        mcp = create_mcp_server(debug=args.debug, parameters=parameters)
        
        # Configureer en start het juiste transport
        if args.transport == 'stdio':
            logger.info("MCP server starten met stdio transport")
            asyncio.run(mcp.run())
            return 0
        
        elif args.transport == 'streamable-http':
            # Beveiligingswaarschuwing voor 0.0.0.0
            if args.host == '0.0.0.0':
                logger.warning(
                    "BEVEILIGINGSWAARSCHUWING: Het gebruik van host='0.0.0.0'. "
                    "Dit stelt de server bloot aan alle netwerken. "
                    "Gebruik '127.0.0.1' om toegang tot localhost te beperken."
                )
            
            logger.info(
                f"MCP server starten met streamable-http transport "
                f"op {args.host}:{args.port}{args.path}"
            )
            asyncio.run(mcp.run(
                transport="streamable-http",
                host=args.host,
                port=args.port,
                path=args.path
                # validate_origin wordt niet ondersteund in deze versie van FastMCP
            ))
            return 0
        
        elif args.transport == 'sse':
            # Verouderingswaarschuwing voor SSE
            logger.warning(
                "Het SSE transport is verouderd volgens de nieuwste MCP-specificaties. "
                "Overweeg in plaats daarvan streamable-http te gebruiken."
            )
            
            # Beveiligingswaarschuwing voor 0.0.0.0
            if args.host == '0.0.0.0':
                logger.warning(
                    "BEVEILIGINGSWAARSCHUWING: Het gebruik van host='0.0.0.0'. "
                    "Dit stelt de server bloot aan alle netwerken. "
                    "Gebruik '127.0.0.1' om toegang tot localhost te beperken."
                )
            
            logger.info(
                f"MCP server starten met SSE transport (verouderd) "
                f"op {args.host}:{args.port}{args.mount_path}"
            )
            asyncio.run(mcp.run(
                transport="sse",
                host=args.host,
                port=args.port,
                mount_path=args.mount_path
                # validate_origin wordt niet ondersteund in deze versie van FastMCP
            ))
            return 0
        
        else:
            logger.error(f"Transport niet ondersteund: {args.transport}")
            return 1
        
    except KeyboardInterrupt:
        logger.info("MCP server gestopt (toetsenbordinterruptie)")
        return 0
    except Exception as e:
        logger.error(f"Fout bij starten van de MCP server: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
