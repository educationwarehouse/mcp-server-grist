# Grist MCP Server

[![PyPI version](https://img.shields.io/pypi/v/mcp-server-grist.svg)](https://pypi.org/project/mcp-server-grist/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-server-grist.svg)](https://pypi.org/project/mcp-server-grist/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Een MCP-server (Model Context Protocol) voor interactie met de Grist API. Deze server maakt het mogelijk om Grist-gegevens rechtstreeks vanuit taalmodellen zoals Claude te benaderen en te manipuleren.

## Projectstructuur

```
mcp-server-grist/
├── src/
│   └── mcp_server_grist/     # Hoofdpakket
│       ├── __init__.py       # Invoerpunt van het pakket
│       ├── __main__.py       # Ondersteuning voor uitvoering als module
│       ├── version.py        # Versiebeheer
│       ├── main.py           # Hoofdinvoerpunt
│       ├── server.py         # MCP-serverconfiguratie
│       ├── client.py         # Grist API-client
│       ├── tools/            # MCP-tools ingedeeld per categorie
│       └── models.py         # Pydantic-gegevensmodellen
├── tests/                    # Unit tests en integratietests
├── docs/                     # Gedetailleerde documentatie
├── requirements.txt          # Python-afhankelijkheden
├── pyproject.toml           # Moderne pakketchonfiguratie
├── Dockerfile               # Docker-configuratie
├── docker-compose.yml       # Multi-service configuratie
├── .env.template            # Template voor omgevingsvariabelen
└── README.md                # Hoofddocumentatie
```

## Vereisten

- Python 3.8+
- Een geldige Grist API-sleutel
- De volgende Python-pakketten : `fastmcp`, `httpx`, `pydantic`, `python-dotenv`

## Installatie

### Via pip (aanbevolen)

```bash
pip install mcp-server-grist
```

Na de installatie kunt u de server uitvoeren met:

```bash
mcp-server-grist
```

### Gebruik met Claude Desktop

Om deze MCP-server met Claude Desktop te gebruiken, voegt u de volgende configuratie toe aan uw `mcp_servers.json`-bestand:

```json
{
  "mcpServers": {
    "grist-mcp": {
      "command": "node",
      "args": [
        "chemin/vers/npm-wrapper/bin/start.js"
      ],
      "env": {
        "GRIST_API_KEY": "votre_clé_api_grist",
        "GRIST_API_URL": "https://docs.getgrist.com/api"
      }
    }
  }
}
```

Vervang `pad/naar/npm-wrapper/bin/start.js` door het absolute pad naar het `start.js`-script van de Node.js-wrapper in dit pakket.

### Installatie en mode développement

Om bij te dragen of de server aan te passen:

```bash
# Clone de repository
git clone https://github.com/modelcontextprotocol/mcp-server-grist.git
cd mcp-server-grist

# Installeren in ontwikkelingsmodus
pip install -e .

# Tests uitvoeren
python -m pytest tests
```

### Via Docker

Voor snelle implementatie met Docker:

```bash
# Bouw de image
docker build -t mcp/grist-mcp-server .

# Voer de container uit
docker run -it --rm \
  -e GRIST_API_KEY=votre_clé_api \
  -e GRIST_API_HOST=https://docs.getgrist.com/api \
  mcp/grist-mcp-server
```

### Via Docker Compose

Om meerdere transportmodi parallel in te zetten:

```bash
# Configureer de omgevingsvariabelen
cp .env.example .env
# Éditer le fichier .env avec votre clé API

# Start de services
docker-compose up
```

## Configuratie

### Omgevingsvariabelen

Maak een `.env`-bestand op basis van `.env.template` met de volgende variabelen:
```
GRIST_API_KEY=votre_clé_api
GRIST_API_HOST=https://docs.getgrist.com/api
LOG_LEVEL=INFO  # Options: DEBUG, INFO, WARNING, ERROR, CRITICAL
```

U vindt uw API-sleutel in de instellingen van uw Grist-account.

### Configuratie avec Claude Desktop

Voeg dit toe aan uw `claude_desktop_config.json`:

#### Python-versie

```json
{
  "mcpServers": {
    "grist-mcp": {
      "command": "python",
      "args": [
        "-m", "grist_mcp_server"
      ]
    }
  }
}
```

#### Docker-versie

```json
{
  "mcpServers": {
    "grist-mcp": {
      "command": "docker",
      "args": [
        "run",
        "--rm",
        "-i",
        "-e", "GRIST_API_KEY=votre_clé_api",
        "-e", "GRIST_API_HOST=https://docs.getgrist.com/api",
        "mcp/grist-mcp-server"
      ]
    }
  }
}
```

## Opties bij opstarten

De server ondersteunt meerdere transportmodi conform de MCP-standaard:

### In modulemodus (aanbevolen)

```bash
# Stdio-modus (standaard voor Claude)
python -m mcp_server_grist --transport stdio

# Streambare HTTP-modus (voor webintegratie)
python -m mcp_server_grist --transport streamable-http --host 127.0.0.1 --port 8000 --path /mcp

# Server-Sent Events-modus (verouderd volgens MCP 2025-03-26)
python -m mcp_server_grist --transport sse --host 127.0.0.1 --port 8000 --mount-path /sse

# Activeert foutopsporingmodus met gedetailleerde logging
python -m mcp_server_grist --debug
```

### Aanvullende opties

```
Options:
  --transport {stdio,streamable-http,sse}
                        Type transport dat moet worden gebruikt
  --host HOST           Host voor HTTP-transports (standaard: 127.0.0.1)
  --port PORT           Poort voor HTTP-transports (standaard: 8000)
  --path PATH           Pad voor streamable-http (standaard: /mcp)
  --mount-path MOUNT_PATH
                        Pad voor SSE (standaard: /sse)
  --debug               Activeert foutopsporingmodus
  --help                Toont hulp
```

### Transportbeveiliging

Voor HTTP- en SSE-transports raden we aan:

- Gebruik `127.0.0.1` (localhost) in plaats van `0.0.0.0` om toegang tot het lokale netwerk te beperken
- Schakel validatie van herkomst (`validate_origin`) in om DNS rebinding-aanvallen te voorkomen
- Voor blootstelling aan het internet een reverse proxy met HTTPS gebruiken

## Functies

- Toegang tot Grist-gegevens rechtstreeks vanuit taalmodellen
- Lijst van organisaties, werkruimten, documenten, tabellen en kolommen
- Beheer van records (aanmaken, lezen, bijwerken, verwijderen)
- Filteren en sorteren van gegevens met geavanceerde querymogelijkheden
- Ondersteuning voor SQL-query's (ALLEEN SELECT)
- Veilige authenticatie via API-sleutel
- Beheer van gebruikersrechten
- Export en download (SQLite, Excel, CSV)
- Beheer van bijlagen
- Webhook-beheer
- Intelligente validatie van formules

## Beschikbare tools

### Organisatie- en documentbeheer
- `list_organizations` : Lijst organisaties
- `describe_organization` : Haalt gedetailleerde informatie op over een organisatie
- `modify_organization` : Wijzigt een organisatie
- `delete_organization` : Verwijdert een organisatie
- `list_workspaces` : Lijst werkruimten dans une organisation
- `describe_workspace` : Haalt gedetailleerde informatie op over een werkruimte
- `create_workspace` : Maakt een nieuwe werkruimte
- `modify_workspace` : Wijzigt een werkruimte
- `delete_workspace` : Verwijdert een werkruimte
- `list_documents` : Lijst documenten dans un espace de travail
- `describe_document` : Haalt gedetailleerde informatie op over een document
- `create_document` : Maakt een nieuw document
- `modify_document` : Wijzigt een document
- `delete_document` : Verwijdert een document
- `move_document` : Verplaatst een document vers un autre espace de travail
- `force_reload_document` : Forceert het herladen van een document
- `delete_document_history` : Verwijdert de geschiedenis van een document

### Tabel- en kolombeheer
- `list_tables` : Lijst tabellen dans un document
- `create_table` : Maakt een nieuwe tabel
- `modify_table` : Wijzigt een tabel
- `list_columns` : Lijst kolommen dans une table
- `create_column` : Maakt een nieuwe kolom
- `create_column_with_feedback` : Maakt een kolom met validatie en gedetailleerde feedback
- `modify_column` : Wijzigt een kolom
- `delete_column` : Verwijdert een kolom
- `create_column_with_formula_safe` : Maakt een formelkolom met validatie
- `get_formula_helpers` : Haalt hulp op om formules te bouwen
- `validate_formula` : Valideert een formule en suggereert correcties
- `get_table_schema` : Haalt het schema van een tabel op

### Gegevensmanipulatie
- `list_records` : Lijst records met sortering en limiet
- `add_grist_records` : Voegt records toe
- `add_grist_records_safe` : Voegt records toe avec validation
- `update_grist_records` : Updatet records
- `delete_grist_records` : Verwijdert records

### Filteren en SQL-query's
- `filter_sql_query` : Geoptimaliseerde SQL-query voor eenvoudig filteren
  * Vereenvoudigde interface voor veelgebruikte filters
  * Ondersteuning voor sortering en limiet
  * Basisvoorwaarden WHERE
- `execute_sql_query` : Complexe SQL-query
  * Aangepaste SQL-query's
  * Ondersteuning voor JOIN en subquery's
  * Configureerbare parameters en timeout

### Toegangsbeheer
- `list_organization_access` : Lijsten gebruikers met toegang tot een organisatie
- `modify_organization_access` : Wijzigt de toegang van een gebruiker tot een organisatie
- `list_workspace_access` : Lijsten gebruikers met toegang tot een werkruimte
- `modify_workspace_access` : Wijzigt de toegang van een gebruiker tot een werkruimte
- `list_document_access` : Lijsten gebruikers met toegang tot een document
- `modify_document_access` : Wijzigt de toegang van een gebruiker tot een document

### Export en download
- `download_document_sqlite` : Download een document in SQLite-indeling
- `download_document_excel` : Download een document in Excel-indeling
- `download_table_csv` : Download een tabel in CSV-indeling

### Beheer van bijlagen
- `list_attachments` : Lijst bijlagen dans un document
- `get_attachment_info` : Haalt informatie op over een bijlage
- `download_attachment` : Download een bijlage
- `upload_attachment` : Upload een bijlage

### Webhook-beheer
- `list_webhooks` : Lijst webhooks d'un document
- `create_webhook` : Maakt een webhook
- `modify_webhook` : Wijzigt een webhook
- `delete_webhook` : Verwijdert een webhook
- `clear_webhook_queue` : Wist de webhook-wachtrij

## Gebruiksvoorbeelden

```python
# Lijst organisaties
orgs = await list_organizations()

# Lijst werkruimten
workspaces = await list_workspaces(org_id=1)

# Lijst documenten
docs = await list_documents(workspace_id=1)

# Lijst tabellen
tables = await list_tables(doc_id="abc123")

# Lijst kolommen
columns = await list_columns(doc_id="abc123", table_id="Table1")

# Lijst records met sortering en limiet
records = await list_records(
    doc_id="abc123",
    table_id="Table1",
    sort="name",
    limit=10
)

# Eenvoudig filteren avec filter_sql_query
filtered_records = await filter_sql_query(
    doc_id="abc123",
    table_id="Table1",
    columns=["name", "age", "status"],
    where_conditions={
        "organisation": "OPSIA",
        "status": "actif"
    },
    order_by="name",
    limit=10
)

# Complexe SQL-query avec execute_sql_query
sql_result = await execute_sql_query(
    doc_id="abc123",
    sql_query="""
        SELECT t1.name, t1.age, t2.department
        FROM Table1 t1
        JOIN Table2 t2 ON t1.id = t2.employee_id
        WHERE t1.status = ? AND t1.age > ?
        ORDER BY t1.name
        LIMIT ?
    """,
    parameters=["actif", 25, 10],
    timeout_ms=2000
)

# Records toevoegen
new_records = await add_grist_records(
    doc_id="abc123",
    table_id="Table1",
    records=[{"name": "John", "age": 30}]
)

# Records bijwerken
updated_records = await update_grist_records(
    doc_id="abc123",
    table_id="Table1",
    records=[{"id": 1, "name": "John", "age": 31}]
)

# Formelkolom aanmaken avec validation
formula_column = await create_column_with_formula_safe(
    doc_id="abc123",
    table_id="Table1",
    column_label="Total",
    formula="$Prix * $Quantité",
    column_type="Numeric"
)

# Document downloaden in Excel-indeling
excel_doc = await download_document_excel(
    doc_id="abc123",
    header_format="label"
)

# Toegangsbeheer
await modify_document_access(
    doc_id="abc123",
    user_email="utilisateur@exemple.com",
    access_level="editors"
)
```

## Gedetailleerde gebruiksscenario's

### Navigatie en verkenning
- `list_organizations`, `list_workspaces`, `list_documents`, `list_tables`, `list_columns`
  * Gebruikt om de Grist-structuur te verkennen et découvrir les données disponibles
  * Nodig om de ID's te krijgen voordat u specifieke bewerkingen uitvoert
  * Ideaal voor de initiële fase van gegevensanalyse

### Query's en filteren
- `list_records` : Om alle records op te halen van een tabel
- `filter_sql_query` : Voor eenvoudige filters op één tabel
- `execute_sql_query` : Voor complexe query's met joins en subquery's

### Gegevensmanipulatie
- `add_grist_records` et `add_grist_records_safe` : Pour ajouter des données met of zonder validatie
- `update_grist_records` : Pour modifier des enregistrements existants
- `delete_grist_records` : Pour supprimer des enregistrements

### Werken met formules
- `get_formula_helpers` : Pour obtenir la syntaxe correcte van kolomverwijzingen
- `validate_formula` : Pour vérifier et corriger automatiquement les formules
- `create_column_with_formula_safe` : Pour créer des colonnes calculées sécurisées

### Export en download
- `download_document_sqlite`, `download_document_excel`, `download_table_csv` : Pour exporter les données
- `download_attachment` : Pour récupérer les fichiers attachés

### Toegangsbeheer
- `list_*_access` et `modify_*_access` : Pour administrer les permissions utilisateurs

### Externe integraties
- `create_webhook`, `modify_webhook` : Pour connecter Grist à d'autres services

## Gebruiksscenario's

Le serveur MCP Grist est conçu pour :
- Grist-gegevens analyseren en samenvatten
- Records programmatisch aanmaken, bijwerken en verwijderen
- Rapporten en visualisaties maken
- Vragen over opgeslagen gegevens beantwoorden
- Grist verbinden met taalmodellen voor query's in natuurlijke taal
- Werkstromen automatiseren met Grist-gegevens
- Grist integreren met andere systemen via webhooks

## Bijdragen

Bijdragen zijn welkom ! Hier is hoe u kunt bijdragen :

1. Fork het project
2. Maak een branch voor uw functie
3. Voer uw wijzigingen in
4. Push naar de branch
5. Open een Pull Request

## Licentie

Deze MCP-server staat onder MIT-licentie.