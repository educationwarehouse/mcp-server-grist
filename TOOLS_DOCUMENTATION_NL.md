# Grist MCP Server - Beschikbare Tools voor het Taalmodel

Dit document beschrijft alle **50 tools** beschikbaar voor het taalmodel (Claude) via Grist MCP.

---

## 📚 Inhoudsopgave

1. [Wat is dit?](#wat-is-dit)
2. [Alle tool-categorieën](#alle-tool-categorieën)
3. [Praktische voorbeelden](#praktische-voorbeelden)
4. [Veelgestelde vragen](#veelgestelde-vragen)

---

## Wat is dit?

Met Grist MCP kunt u Claude vragen om rechtstreeks met uw Grist-gegevens te werken:

- 📊 **Verkennen**: "Hoe veel documenten heb ik?"
- 📝 **Beheren**: "Voeg 100 klanten toe uit deze lijst"
- 🔍 **Opvragen**: "Toon alle taken die volgende week vervallen"
- 💾 **Exporteren**: "Download mijn budget als Excel"
- 👥 **Rechtenbeheer**: "Geef het team Editor-toegang"
- 🔗 **Integraties**: "Maak webhooks voor real-time updates"

---

## Alle Tool-Categorieën

### 1️⃣ ORGANISATIE & DOCUMENTEN (17 tools)

**Navigeren, creëren en beheren van uw Grist-structuur**

| Tool | Beschrijving |
|------|------------|
| `list_organizations` | Alle organisaties opsommen |
| `describe_organization` | Details van organisatie opvragen |
| `modify_organization` | Organisatie naam/instellingen wijzigen |
| `delete_organization` | Organisatie verwijderen (⚠️ onomkeerbaar) |
| `list_workspaces` | Werkruimten opsommen |
| `describe_workspace` | Werkruimtedetails opvragen |
| `create_workspace` | Nieuwe werkruimte maken |
| `modify_workspace` | Werkruimte wijzigen |
| `delete_workspace` | Werkruimte verwijderen (⚠️ onomkeerbaar) |
| `list_documents` | Documenten opsommen |
| `describe_document` | Documentdetails opvragen |
| `create_document` | Nieuw document maken |
| `modify_document` | Document naam/vastzetting wijzigen |
| `delete_document` | Document verwijderen (⚠️ onomkeerbaar) |
| `move_document` | Document naar andere werkruimte verplaatsen |
| `force_reload_document` | Document syncen (bij problemen) |
| `delete_document_history` | Geschiedenisgegevens wissen |

### 2️⃣ TABELLEN & KOLOMMEN (7 tools)

**Tabelstructuur verkennen en beheren**

| Tool | Beschrijving |
|------|------------|
| `list_tables` | Alle tabellen in document opsommen |
| `get_table_schema` | Gedetailleerd tabelschema opvragen |
| `create_table` | Nieuwe tabel maken |
| `modify_table` | Tabel hernoemen of wijzigen |
| `list_columns` | Kolommen van tabel opsommen |
| `create_column` | Nieuwe kolom maken |
| `modify_column` | Kolom wijzigen (type, formule, label) |
| `delete_column` | Kolom verwijderen (⚠️ gegevens verdwijnen) |

### 3️⃣ RECORDS & GEGEVENS (5 tools)

**Records toevoegen, wijzigen en verwijderen**

| Tool | Beschrijving |
|------|------------|
| `list_records` | Records opsommen met sortering/limiet |
| `add_grist_records` | Records toevoegen |
| `add_grist_records_safe` | Records met validatie toevoegen |
| `update_grist_records` | Bestaande records wijzigen |
| `delete_grist_records` | Records verwijderen |

### 4️⃣ QUERY'S & FILTERING (2 tools)

**Geavanceerd filteren en opvragen van gegevens**

| Tool | Beschrijving |
|------|------------|
| `filter_sql_query` | Eenvoudige filters (WHERE, ORDER, LIMIT) |
| `execute_sql_query` | Complexe SQL (JOINs, subqueries, aggregaties) |

**Voorbeeld SQL-query:**
```sql
SELECT orders.id, customers.name, orders.amount
FROM Orders orders
JOIN Customers customers ON orders.customer_id = customers.id
WHERE orders.status = 'pending'
ORDER BY orders.date DESC
LIMIT 20
```

### 5️⃣ RECHTENBEHEER (6 tools)

**Gebruikerstoegangen beheren**

| Tool | Beschrijving |
|------|------------|
| `list_organization_access` | Gebruikers met org-toegang |
| `modify_organization_access` | Org-toegang wijzigen (owners, editors, viewers) |
| `list_workspace_access` | Gebruikers met werkruimte-toegang |
| `modify_workspace_access` | Werkruimte-toegang wijzigen |
| `list_document_access` | Gebruikers met document-toegang |
| `modify_document_access` | Document-toegang wijzigen |

**Toegangsniveaus:**
- `owners` - Volledig beheer
- `editors` - Kan bewerken
- `viewers` - Alleen lezen
- `members` - Organisatielid (geen directe toegang)
- `null` - Toegang verwijderen

### 6️⃣ EXPORT & DOWNLOAD (3 tools)

**Gegevens exporteren in verschillende formaten**

| Tool | Beschrijving |
|------|------------|
| `download_document_sqlite` | Document als SQLite-database |
| `download_document_excel` | Document als Excel-bestand |
| `download_table_csv` | Tabel als CSV-bestand |

### 7️⃣ BIJLAGEN (4 tools)

**Bestanden in Grist beheren**

| Tool | Beschrijving |
|------|------------|
| `list_attachments` | Alle bijlagen opsommen |
| `get_attachment_info` | Bijlage-metadata opvragen |
| `download_attachment` | Bijlage downloaden |
| `upload_attachment` | Nieuw bestand uploaden |

### 8️⃣ WEBHOOKS (5 tools)

**Externe integraties met webhooks**

| Tool | Beschrijving |
|------|------------|
| `list_webhooks` | Alle webhooks opsommen |
| `create_webhook` | Nieuwe webhook maken |
| `modify_webhook` | Webhook wijzigen |
| `delete_webhook` | Webhook verwijderen |
| `clear_webhook_queue` | Wachtrij legen (bij stuk gebeurde meldingen) |

**Webhook events:** `add`, `update`, `delete`

### 9️⃣ FORMULES & VALIDATIE (2 tools)

**Hulp bij het maken van berekende kolommen**

| Tool | Beschrijving |
|------|------------|
| `get_formula_helpers` | Syntaxis en voorbeelden voor formules |
| `validate_formula` | Formule controleren en fixen |
| `create_column_with_formula_safe` | Formelkolom met validatie maken |

---

## Praktische Voorbeelden

### 📊 Voorbeeld 1: Gegevens Verkennen

**Vraag aan Claude:**
> "Geef me een overzicht van al mijn documenten met het aantal tabellen in elk"

**Claude zal gebruiken:**
1. `list_organizations()` - Alle org's ophalen
2. `list_workspaces()` - Voor elke org
3. `list_documents()` - Voor elke workspace
4. `list_tables()` - Voor elk document
5. → Presenteert een mooie samenvatting

---

### 📝 Voorbeeld 2: Bulk Gegevens Toevoegen

**Vraag aan Claude:**
> "Voeg deze 50 klanten toe aan mijn Klanten tabel: [CSV data]"

**Claude zal gebruiken:**
1. `list_documents()` - Document vinden
2. `list_tables()` - Klanten-tabel vinden
3. `list_columns()` - Kolommen begrijpen
4. `add_grist_records_safe()` - Records met validatie toevoegen
5. → Bevestigt hoeveel records zijn toegevoegd

---

### 🔍 Voorbeeld 3: Geavanceerde Query

**Vraag aan Claude:**
> "Geef alle orders van vorige maand per klant, gesorteerd op bedrag"

**Claude zal gebruiken:**
1. `execute_sql_query()` - SQL schrijven:
```sql
SELECT 
  customers.name,
  COUNT(orders.id) as order_count,
  SUM(orders.amount) as total_amount
FROM Orders orders
JOIN Customers customers ON orders.customer_id = customers.id
WHERE DATE(orders.created) >= DATE('now', '-1 month')
GROUP BY customers.id
ORDER BY total_amount DESC
```

---

### 💾 Voorbeeld 4: Gegevens Exporteren

**Vraag aan Claude:**
> "Maak een backup van mijn hele database"

**Claude zal gebruiken:**
1. `download_document_sqlite()` - Volledige SQLite-export
2. → Geeft je downloadlink voor volledige database

---

### 👥 Voorbeeld 5: Toegangen Beheren

**Vraag aan Claude:**
> "Geef het team RedactieRedactie-toegang tot het Marketing document"

**Claude zal gebruiken:**
1. `modify_document_access()` - Voor elk teamlid:

   - Email: "john@example.com"
   - Access: "editors"
2. → Bevestigt dat toegangen zijn gewijzigd

---

## Veelgestelde Vragen

### ❓ Kan ik onbeperkt veel records toevoegen?
**Ja!** Claude kan duizenden records tegelijk toevoegen via `add_grist_records_safe()`. Het systeem verdeelt grote batches automatisch.

### ❓ Kan ik SQL-query's uitvoeren?
**Ja!** Via `execute_sql_query()` kunt u complexe queries schrijven met:
- JOIN's tussen tabellen
- WHERE-filters
- GROUP BY aggregaties
- ORDER BY sortering
- LIMIT beperking

⚠️ **Alleen SELECT-query's** - geen INSERT/UPDATE/DELETE via SQL

### ❓ Hoe voeg ik bestanden toe aan records?
Gebruik `upload_attachment()` om bestanden te uploaden, dan kunt u de attachment_id in records opslaan.

### ❓ Kan ik automatische updates instellen?
Ja! Maak webhooks met `create_webhook()` - deze sturen meldingen naar uw systeem bij veranderingen.

### ❓ Wat gebeurt er als ik iets verwijder?
⚠️ **Waarschuwing:** `delete_document`, `delete_workspace`, `delete_organization` zijn **permanent en onomkeerbaar**. Maak altijd een backup met `download_document_sqlite()` eerst!

### ❓ Kan ik Excel-bestanden importeren?
Claude kan gegevens uit Excel parseren en via `add_grist_records()` importeren. Plaats de Excel-inhoud in CSV-formaat in uw vraag.

### ❓ Hoe werk ik met berekende kolommen?
Gebruik `create_column_with_formula_safe()` met een formule:

- `$Prijs * $Hoeveelheid` → Totaal berekenen
- `UPPER($Naam)` → Tekst omzetten naar HOOFDLETTERS
- `TODAY()` → Huidige datum

### ❓ Welke gegevenstypes bestaan?
- `Text` - Tekst
- `Numeric` - Getallen
- `Bool` - Ja/Nee
- `Date` - Datum
- `DateTime` - Datum + tijd
- `Choice` - Dropdown-lijst
- `Reference` - Link naar ander record
- `Attachment` - Bestandsbijlage

---

## 🎯 Snelle Referentie

### Start altijd met verkenning:

1. `list_organizations()` - Vind uw org
2. `list_workspaces(org_id)` - Vind uw workspace
3. `list_documents(workspace_id)` - Vind uw document
4. `list_tables(doc_id)` - Vind uw tabel
5. `list_columns(doc_id, table_id)` - Ken de structuur

### Veelgebruikte vragen voor Claude:

| Wat wilt u? | Vraag Claude | Tools gebruikt |
|------------|-------------|---|
| Overzicht | "Hoeveel documenten heb ik?" | `list_organizations`, `list_workspaces`, `list_documents` |
| Gegevens zien | "Toon de eerste 10 records" | `list_tables`, `list_records` |
| Filteren | "Alle actieve klanten" | `filter_sql_query` |
| Toevoegen | "Voeg deze 5 records toe" | `add_grist_records_safe` |
| Wijzigen | "Update het status-veld" | `update_grist_records` |
| Verwijderen | "Verwijder oude records" | `delete_grist_records` |
| Export | "Download als Excel" | `download_document_excel` |
| Backup | "Maak een volledige backup" | `download_document_sqlite` |
| Rechten | "Geef Marie lezer-toegang" | `modify_document_access` |
| Webhook | "Stuur events naar mijn API" | `create_webhook` |

---

## 📞 Ondersteuning

Voor vragen over deze tools of hoe Claude ze gebruikt:

1. **Vraag Claude direct:** "Wat zijn al mijn beschikbare tools?"
2. **Controleer logs:** Bekijk de MCP-server logs voor debug-informatie
3. **Consulter documentatie:** https://github.com/nic01asFr/mcp-server-grist

---

## 📊 Tool Statistieken

- **Totaal tools:** 50
- **Categorieën:** 9
- **Dat kunnen creëren:** ✅ (workspaces, documents, tables, columns, records)
- **Dat kunnen lezen:** ✅ (volledige toegang tot gegevens)
- **Dat kunnen wijzigen:** ✅ (records, schema, rechtenen)
- **Dat kunnen verwijderen:** ✅ (met waarschuwing)
- **SQL-query's:** ✅ (SELECT only)
- **Export-formaten:** 3 (SQLite, Excel, CSV)

---

**Laatste update:** December 2025  
**Server versie:** 0.1.0  
**Taal:** Nederlands
