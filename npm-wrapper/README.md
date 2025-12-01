# MCP-server voor Grist

Dit pakket biedt un serveur MCP (Model Context Protocol) voor de API Grist, waardoor AI-modellen comme Claude met uw avec gegevens kunnen interageren Grist.

## Vereisten

- Node.js 14+
- Python 3.8+
- Het Python `mcp-server-grist` geïnstalleerd

## Installatie

```bash
npm install -g @modelcontextprotocol/server-grist
```

## Gebruik met Claude Desktop

In uw bestand configuratie `mcp_servers.json` :

```json
{
  "servers": [
    {
      "id": "grist",
      "name": "Grist MCP Server",
      "description": "MCP-server voor de API Grist",
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-grist"
      ],
      "env": {
        "GRIST_API_KEY": "uw_grist_api_sleutel",
        "GRIST_API_URL": "https://docs.getgrist.com/api"
      }
    }
  ]
}
```

## Omgevingsvariabelen

- `GRIST_API_KEY` (verplicht) : Uw API-sleutel Grist
- `GRIST_API_URL` (optioneel) : URL van de Grist API, standaard "https://docs.getgrist.com/api"

## Functies

Ce serveur MCP stelt bloot 50 tools om mee te werken avec de Grist API, met name :

- Navigation (lister les organisations, espaces de travail, documents, tables, etc.)
- Gestion des enregistrements (ajouter, modifier, supprimer)
- Requêtes SQL
- Administration (créer, modifier, supprimer des ressources)
- Gestion des pièces jointes
- Gestion des webhooks

## Licence

MIT
