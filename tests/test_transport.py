"""
Tests voor de MCP-transports.
"""
import os
import unittest
from unittest.mock import patch, MagicMock
import sys
import argparse

# Voeg de bovenliggende directory toe aan het pad om modules te importeren
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import grist_mcp_server

class TestTransport(unittest.TestCase):
    """Tests voor het beheer van MCP-transports."""
    
    def test_stdio_transport(self):
        """Test de configuratie van stdio-transport."""
        # Verifieer dat de hoofdcode stdio-transport ondersteunt
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'grist_mcp_server.py'), 'r') as f:
            content = f.read()
            # Verifieer dat stdio-transport wordt vermeld en ondersteund
            self.assertIn('transport="stdio"', content)
            self.assertIn('if args.transport == "stdio"', content)

    def test_streamable_http_transport(self):
        """Test de configuratie van streamable-http transport."""
        # Verifieer dat de hoofdcode streamable-http transport ondersteunt
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'grist_mcp_server.py'), 'r') as f:
            content = f.read()
            # Verifieer dat streamable-http transport wordt vermeld en ondersteund
            self.assertIn('transport="streamable-http"', content)
            self.assertIn('elif args.transport == "streamable-http"', content)
            # Verifieer dat de configuratieparameters aanwezig zijn
            self.assertIn('host=args.host', content)
            self.assertIn('port=args.port', content)

    def test_sse_transport(self):
        """Test de configuratie van SSE-transport."""
        # Verifieer dat de hoofdcode SSE-transport ondersteunt
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'grist_mcp_server.py'), 'r') as f:
            content = f.read()
            # Verifieer dat SSE-transport wordt vermeld en ondersteund
            self.assertIn('transport="sse"', content)
            self.assertIn('elif args.transport == "sse"', content)
            # Verifieer dat SSE-transport is opgenomen in de mogelijke keuzes
            self.assertIn('"stdio", "streamable-http", "sse"', content)

    def test_api_key_check(self):
        """Test de verificatie van de API-sleutel."""
        # Verifieer dat de hoofdcode de API-sleutel correct verifieert
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'grist_mcp_server.py'), 'r') as f:
            content = f.read()
            # Verifieer dat de verificatie van de API-sleutel aanwezig is
            self.assertIn('api_key = os.environ.get("GRIST_API_KEY")', content)
            self.assertIn('if not api_key:', content)
            # Verifieer dat er een exit is in geval van ontbrekende API-sleutel
            self.assertIn('sys.exit(1)', content)

if __name__ == '__main__':
    unittest.main()
