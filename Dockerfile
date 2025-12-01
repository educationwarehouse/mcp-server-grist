FROM python:3.10-slim

# Stel omgevingsvariabelen in
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONIOENCODING=utf-8
ENV LOG_LEVEL=INFO

# Maak en stel de werkmap in
WORKDIR /app

# Kopieer de afhankelijkheidsbestanden en installeer afhankelijkheden
COPY requirements.txt .
COPY pyproject.toml .
COPY src ./src
RUN pip install --no-cache-dir -U pip && \
    pip install --no-cache-dir -r requirements.txt && \
    pip install --no-cache-dir -e .

# Kopieer de rest van de code
COPY . .

# Stel poorten in voor HTTP-modi
EXPOSE 8000

# Stel omgevingsvariabelen in voor Grist-configuratie
ENV GRIST_API_KEY=""
ENV GRIST_API_HOST="https://grist.numerique.gouv.fr/api"

# Invoerpunt met ondersteuning voor verschillende transportmodi
ENTRYPOINT ["python", "-m", "mcp_server_grist"]

# Standaard stdio-modus gebruiken
CMD ["--transport", "stdio"]

# Voorbeelden van containergebruik:
# Stdio-modus (standaard):
#   docker run --rm -i -e GRIST_API_KEY=your_key mcp/grist-mcp-server
# 
# Streamable-http-modus:
#   docker run --rm -p 8000:8000 -e GRIST_API_KEY=your_key mcp/grist-mcp-server --transport streamable-http
#
# SSE-modus:
#   docker run --rm -p 8000:8000 -e GRIST_API_KEY=your_key mcp/grist-mcp-server --transport sse