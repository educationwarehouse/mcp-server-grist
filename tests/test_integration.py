"""
Integratietests voor de MCP Server Grist.

Deze tests vereisen een echte Grist-instantie en een geldige API-sleutel.
Om deze tests uit te voeren, moet u de omgevingsvariabele GRIST_API_KEY instellen.

Opmerking: Deze tests zijn gemarkeerd als "optioneel" omdat zij externe configuratie vereisen.
"""
import os
import unittest
import sys
import json
import pytest
import asyncio

# Voeg de bovenliggende directory toe aan het pad om modules te importeren
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from grist_mcp_server import (
    GristClient,
    list_organizations,
    list_workspaces,
    list_documents,
    list_tables,
    list_columns,
    list_records,
    add_grist_records,
    update_grist_records,
    delete_grist_records
)
from fastmcp import Context

class TestIntegration(unittest.TestCase):
    """Integratietests voor de MCP Server Grist."""
    
    @classmethod
    def setUpClass(cls):
        """Configuratie voordat alle tests worden uitgevoerd."""
        # Controleer of de benodigde omgevingsvariabelen zijn ingesteld
        cls.api_key = os.environ.get("GRIST_API_KEY")
        cls.api_url = os.environ.get("GRIST_API_HOST", "https://docs.getgrist.com/api")
        
        # Indien de API-sleutel niet is ingesteld, alle tests markeren als genegeerd
        if not cls.api_key:
            pytest.skip("GRIST_API_KEY niet ingesteld. Integratietests genegeerd.", allow_module_level=True)
        
        # Maak een exemplaar van de Grist-client
        cls.client = GristClient(cls.api_key, cls.api_url)
        
        # Maak een gesimuleerde MCP-context
        cls.ctx = Context()
        cls.ctx.set_value("grist_client", cls.client)
        
        # Variabelen om de ID's op te slaan voor de tests
        cls.test_data = {}
    
    async def test_01_list_organizations(self):
        """Test de list_organizations tool met een echte API."""
        # Voer de tool uit
        result = await list_organizations(self.ctx)
        
        # Verificaties
        self.assertEqual(result["success"], True)
        self.assertIsInstance(result["organizations"], list)
        
        # Indien organisaties bestaan, sla het eerste ID op voor de volgende tests
        if result["organizations"]:
            self.__class__.test_data["org_id"] = result["organizations"][0]["id"]
            print(f"Organisatie-ID voor de tests: {self.__class__.test_data['org_id']}")
    
    async def test_02_list_workspaces(self):
        """Test de list_workspaces tool met een echte API."""
        # Controleer of een org_id in de vorige test is gevonden
        if "org_id" not in self.__class__.test_data:
            self.skipTest("Geen organisatie gevonden voor de test")
        
        # Voer de tool uit
        result = await list_workspaces(self.__class__.test_data["org_id"], self.ctx)
        
        # Verificaties
        self.assertEqual(result["success"], True)
        self.assertIsInstance(result["workspaces"], list)
        
        # Indien werkruimten bestaan, sla het eerste ID op voor de volgende tests
        if result["workspaces"]:
            self.__class__.test_data["workspace_id"] = result["workspaces"][0]["id"]
            print(f"Werkruimte-ID voor de tests: {self.__class__.test_data['workspace_id']}")
    
    async def test_03_list_documents(self):
        """Test de list_documents tool met een echte API."""
        # Controleer of een workspace_id in de vorige test is gevonden
        if "workspace_id" not in self.__class__.test_data:
            self.skipTest("Geen werkruimte gevonden voor de test")
        
        # Voer de tool uit
        result = await list_documents(self.__class__.test_data["workspace_id"], self.ctx)
        
        # Verificaties
        self.assertEqual(result["success"], True)
        self.assertIsInstance(result["documents"], list)
        
        # Indien documenten bestaan, sla het eerste ID op voor de volgende tests
        if result["documents"]:
            self.__class__.test_data["doc_id"] = result["documents"][0]["id"]
            print(f"Document-ID voor de tests: {self.__class__.test_data['doc_id']}")
    
    async def test_04_list_tables(self):
        """Test de list_tables tool met een echte API."""
        # Controleer of een doc_id in de vorige test is gevonden
        if "doc_id" not in self.__class__.test_data:
            self.skipTest("Geen document gevonden voor de test")
        
        # Voer de tool uit
        result = await list_tables(self.__class__.test_data["doc_id"], self.ctx)
        
        # Verificaties
        self.assertEqual(result["success"], True)
        self.assertIsInstance(result["tables"], list)
        
        # Indien tabellen bestaan, sla het eerste ID op voor de volgende tests
        if result["tables"]:
            self.__class__.test_data["table_id"] = result["tables"][0]["id"]
            print(f"Tabel-ID voor de tests: {self.__class__.test_data['table_id']}")
    
    async def test_05_list_columns(self):
        """Test de list_columns tool met een echte API."""
        # Controleer of de benodigde ID's in de vorige tests zijn gevonden
        if "doc_id" not in self.__class__.test_data or "table_id" not in self.__class__.test_data:
            self.skipTest("Geen document of tabel gevonden voor de test")
        
        # Voer de tool uit
        result = await list_columns(
            self.__class__.test_data["doc_id"],
            self.__class__.test_data["table_id"],
            self.ctx
        )
        
        # Verificaties
        self.assertEqual(result["success"], True)
        self.assertIsInstance(result["columns"], list)
        
        # Sla de kolommen op voor de volgende tests
        if result["columns"]:
            self.__class__.test_data["columns"] = result["columns"]
            print(f"Kolommen gevonden: {len(self.__class__.test_data['columns'])}")

    # Opmerking: De volgende tests voor add/update/delete zijn opgemerkt omdat zij de gegevens zouden wijzigen
    # Zij moeten alleen in een speciale testomgeving worden uitgevoerd
    
    """
    async def test_06_add_records(self):
        # Test de add_grist_records tool met een echte API.
        # Controleer of de benodigde ID's in de vorige tests zijn gevonden
        if ("doc_id" not in self.__class__.test_data or 
            "table_id" not in self.__class__.test_data or
            "columns" not in self.__class__.test_data):
            self.skipTest("Benodigde informatie niet gevonden voor de test")
        
        # Maak een testrij op basis van de beschikbare kolommen
        test_record = {}
        for column in self.__class__.test_data["columns"]:
            col_id = column["id"]
            col_type = column.get("fields", {}).get("type", "Text")
            
            # Vul met testwaarden op basis van het type
            if col_type == "Text":
                test_record[col_id] = "Test Value"
            elif col_type == "Numeric" or col_type == "Int":
                test_record[col_id] = 42
            elif col_type == "Bool":
                test_record[col_id] = True
            # Negeer andere typen om de test te vereenvoudigen
        
        # Voer de tool uit
        result = await add_grist_records(
            self.__class__.test_data["doc_id"],
            self.__class__.test_data["table_id"],
            [test_record],
            self.ctx
        )
        
        # Verificaties
        self.assertEqual(result["success"], True)
        self.assertIsInstance(result["record_ids"], list)
        
        # Sla de ID van de rij op voor de volgende tests
        if result["record_ids"]:
            self.__class__.test_data["record_id"] = result["record_ids"][0]
            print(f"Rij-ID gemaakt: {self.__class__.test_data['record_id']}")
    """

def run_test(test_name):
    """Voert een specifieke test asynchroon uit."""
    test = TestIntegration(test_name)
    loop = asyncio.get_event_loop()
    loop.run_until_complete(getattr(test, test_name)())

if __name__ == '__main__':
    # Voer de tests achtereenvolgens uit in de juiste volgorde
    tests = [
        'test_01_list_organizations',
        'test_02_list_workspaces',
        'test_03_list_documents',
        'test_04_list_tables',
        'test_05_list_columns',
        # 'test_06_add_records',  # Opgemerkt om wijziging van gegevens te voorkomen
    ]
    
    for test in tests:
        print(f"\nTest wordt uitgevoerd: {test}")
        try:
            run_test(test)
            print("✅ Test succesvol")
        except Exception as e:
            print(f"❌ Test mislukt: {str(e)}")
