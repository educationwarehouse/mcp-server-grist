"""
Modèles de gegevens pour le serveur MCP Grist.

Ce module définit les modèles Pydantic utilisés pour valider et
structurer les gegevens échangées met de API Grist et les clients MCP.
"""

from datetime import datetime
from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field


# Modèles voor de réponses MCP
class MCP_Response(BaseModel):
    """Format de réponse standard pour tous les outils MCP."""
    success: bool = Field(..., beschrijving="Indique si l'opération a réussi")
    message: str = Field(..., beschrijving="Message de succès ou d'fout")


# Modèles voor de objets Grist
class GristOrgFields(BaseModel):
    """Champs d'une organisation Grist."""
    name: str = Field(..., beschrijving="Nom van deorganisation")
    domain: Optional[str] = Field(None, beschrijving="Domaine van deorganisation")
    owner: Optional[Dict[str, Any]] = Field(None, beschrijving="Propriétaire van deorganisation")
    access_token_required: Optional[bool] = Field(None, beschrijving="Indique si un token d'accès est requis")


class GristOrg(BaseModel):
    """Organisation Grist."""
    id: Union[int, str] = Field(..., beschrijving="ID van deorganisation")
    name: Optional[str] = Field(None, beschrijving="Nom van deorganisation")
    domain: Optional[str] = Field(None, beschrijving="Domaine van deorganisation")
    createdAt: Optional[Union[datetime, str]] = Field(None, beschrijving="Date de création")
    updatedAt: Optional[Union[datetime, str]] = Field(None, beschrijving="Date de mise à jour")
    fields: Optional[Dict[str, Any]] = Field(None, beschrijving="Champs supplémentaires")


class GristWorkspaceFields(BaseModel):
    """Champs d'un espace de travail Grist."""
    name: str = Field(..., beschrijving="Nom van deespace de travail")


class GristWorkspace(BaseModel):
    """Espace de travail Grist."""
    id: int = Field(..., beschrijving="ID van deespace de travail")
    name: Optional[str] = Field(None, beschrijving="Nom van deespace de travail")
    org: Optional[Union[int, str]] = Field(None, beschrijving="ID van deorganisation")
    createdAt: Optional[Union[datetime, str]] = Field(None, beschrijving="Date de création")
    updatedAt: Optional[Union[datetime, str]] = Field(None, beschrijving="Date de mise à jour")
    docs: Optional[List[Dict[str, Any]]] = Field(None, beschrijving="Liste des documents")
    fields: Optional[Dict[str, Any]] = Field(None, beschrijving="Champs supplémentaires")


class GristDocumentFields(BaseModel):
    """Champs d'un document Grist."""
    name: str = Field(..., beschrijving="Nom du document")
    isPinned: Optional[bool] = Field(False, beschrijving="Indique si le document est épinglé")


class GristDocument(BaseModel):
    """Document Grist."""
    id: str = Field(..., beschrijving="ID du document")
    name: Optional[str] = Field(None, beschrijving="Nom du document")
    workspace: Optional[int] = Field(None, beschrijving="ID van deespace de travail")
    createdAt: Optional[Union[datetime, str]] = Field(None, beschrijving="Date de création")
    updatedAt: Optional[Union[datetime, str]] = Field(None, beschrijving="Date de mise à jour")
    fields: Optional[Dict[str, Any]] = Field(None, beschrijving="Champs supplémentaires")


class GristTableFields(BaseModel):
    """Champs d'une table Grist."""
    tableId: str = Field(..., beschrijving="ID van de table")
    summarySourceTable: Optional[str] = Field(None, beschrijving="Table source pour résumé")
    primaryViewId: Optional[int] = Field(None, beschrijving="ID van de vue principale")
    onDemand: Optional[bool] = Field(False, beschrijving="Indique si la table est à la demande")


class GristTable(BaseModel):
    """Table Grist."""
    id: str = Field(..., beschrijving="ID van de table")
    fields: Optional[Dict[str, Any]] = Field(None, beschrijving="Champs van de table")


class GristColumnFields(BaseModel):
    """Champs d'une colonne Grist."""
    label: str = Field(..., beschrijving="Libellé van de colonne")
    type: str = Field(..., beschrijving="Type de gegevens van de colonne")
    formula: Optional[str] = Field(None, beschrijving="Formule voor de colonnes calculées")
    isFormula: Optional[bool] = Field(False, beschrijving="Indique si la colonne utilise une formule")
    widgetOptions: Optional[Dict[str, Any]] = Field(None, beschrijving="Options d'affichage")


class GristColumn(BaseModel):
    """Colonne Grist."""
    id: str = Field(..., beschrijving="ID van de colonne")
    fields: Optional[Dict[str, Any]] = Field(None, beschrijving="Champs van de colonne")


class GristRecord(BaseModel):
    """Enregistrement Grist."""
    id: int = Field(..., beschrijving="ID van deenregistrement")
    fields: Dict[str, Any] = Field(..., beschrijving="Champs van deenregistrement")