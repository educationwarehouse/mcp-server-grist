"""
Gegevensmodellen voor de MCP Grist server.

Deze module definieert de Pydantic-modellen die worden gebruikt om te valideren en
de gegevens die worden uitgewisseld met de Grist API en MCP-clients te structureren.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field


# Modellen voor MCP-antwoorden
class MCP_Response(BaseModel):
    """Standaard antwoordformat voor alle MCP-tools."""
    success: bool = Field(..., description="Geeft aan of de bewerking is geslaagd")
    message: str = Field(..., description="Bericht van succes of fout")


# Modellen voor Grist-objecten
class GristOrgFields(BaseModel):
    """Velden van een Grist-organisatie."""
    name: str = Field(..., description="Naam van de organisatie")
    domain: Optional[str] = Field(None, description="Domein van de organisatie")
    owner: Optional[Dict[str, Any]] = Field(None, description="Eigenaar van de organisatie")
    access_token_required: Optional[bool] = Field(None, description="Geeft aan of een toegangstoken vereist is")


class GristOrg(BaseModel):
    """Grist-organisatie."""
    id: Union[int, str] = Field(..., description="ID van de organisatie")
    name: Optional[str] = Field(None, description="Naam van de organisatie")
    domain: Optional[str] = Field(None, description="Domein van de organisatie")
    createdAt: Optional[Union[datetime, str]] = Field(None, description="Aanmaakdatum")
    updatedAt: Optional[Union[datetime, str]] = Field(None, description="Bijwerkingsdatum")
    fields: Optional[Dict[str, Any]] = Field(None, description="Aanvullende velden")


class GristWorkspaceFields(BaseModel):
    """Velden van een Grist-werkruimte."""
    name: str = Field(..., description="Naam van de werkruimte")


class GristWorkspace(BaseModel):
    """Grist-werkruimte."""
    id: int = Field(..., description="ID van de werkruimte")
    name: Optional[str] = Field(None, description="Naam van de werkruimte")
    org: Optional[Union[int, str]] = Field(None, description="ID van de organisatie")
    createdAt: Optional[Union[datetime, str]] = Field(None, description="Aanmaakdatum")
    updatedAt: Optional[Union[datetime, str]] = Field(None, description="Bijwerkingsdatum")
    docs: Optional[List[Dict[str, Any]]] = Field(None, description="Lijst met documenten")
    fields: Optional[Dict[str, Any]] = Field(None, description="Aanvullende velden")


class GristDocumentFields(BaseModel):
    """Velden van een Grist-document."""
    name: str = Field(..., description="Naam van het document")
    isPinned: Optional[bool] = Field(False, description="Geeft aan of het document is vastgemaakt")


class GristDocument(BaseModel):
    """Grist-document."""
    id: str = Field(..., description="ID van het document")
    name: Optional[str] = Field(None, description="Naam van het document")
    workspace: Optional[int] = Field(None, description="ID van de werkruimte")
    createdAt: Optional[Union[datetime, str]] = Field(None, description="Aanmaakdatum")
    updatedAt: Optional[Union[datetime, str]] = Field(None, description="Bijwerkingsdatum")
    fields: Optional[Dict[str, Any]] = Field(None, description="Aanvullende velden")


class GristTableFields(BaseModel):
    """Velden van een Grist-tabel."""
    tableId: str = Field(..., description="ID van de tabel")
    summarySourceTable: Optional[str] = Field(None, description="Brontabel voor samenvatting")
    primaryViewId: Optional[int] = Field(None, description="ID van de primaire weergave")
    onDemand: Optional[bool] = Field(False, description="Geeft aan of de tabel on-demand is")


class GristTable(BaseModel):
    """Grist-tabel."""
    id: str = Field(..., description="ID van de tabel")
    fields: Optional[Dict[str, Any]] = Field(None, description="Velden van de tabel")


class GristColumnFields(BaseModel):
    """Velden van een Grist-kolom."""
    label: str = Field(..., description="Label van de kolom")
    type: str = Field(..., description="Gegevenstype van de kolom")
    formula: Optional[str] = Field(None, description="Formule voor berekende kolommen")
    isFormula: Optional[bool] = Field(False, description="Geeft aan of de kolom een formule gebruikt")
    widgetOptions: Optional[Dict[str, Any]] = Field(None, description="Weergaveopties")


class GristColumn(BaseModel):
    """Grist-kolom."""
    id: str = Field(..., description="ID van de kolom")
    fields: Optional[Dict[str, Any]] = Field(None, description="Velden van de kolom")


class GristRecord(BaseModel):
    """Grist-record."""
    id: int = Field(..., description="ID van het record")
    fields: Dict[str, Any] = Field(..., description="Velden van het record")
