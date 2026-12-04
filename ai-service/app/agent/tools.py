# Les outils de l'agent. Chaque outil appelle l'API Django avec le JWT de l'utilisateur :
# c'est donc Django qui vérifie les permissions avant chaque action (403 si interdit).
import os
from typing import Annotated

import httpx
from langchain_core.tools import tool
from langgraph.prebuilt import InjectedState

DJANGO_URL = os.environ.get("DJANGO_URL", "http://localhost:8001")


def appeler_django(methode: str, chemin: str, state: dict, json: dict | None = None) -> dict:
    reponse = httpx.request(
        methode,
        f"{DJANGO_URL}{chemin}",
        json=json,
        headers={"Authorization": f"Bearer {state.get('jwt', '')}"},
        timeout=30,
    )
    if reponse.status_code == 403:
        return {"erreur": "Action refusée : votre rôle ne le permet pas."}
    if reponse.status_code == 204:
        return {"resultat": "OK"}
    return reponse.json()


@tool
def lister_documents(state: Annotated[dict, InjectedState]) -> dict:
    """Liste les documents (titre, statut, catégorie)."""
    return appeler_django("GET", "/api/documents/", state)


@tool
def consulter_document(document_id: int, state: Annotated[dict, InjectedState]) -> dict:
    """Donne toutes les informations d'un document à partir de son identifiant."""
    return appeler_django("GET", f"/api/documents/{document_id}/", state)


@tool
def changer_statut(document_id: int, statut: str, state: Annotated[dict, InjectedState]) -> dict:
    """Change le statut d'un document : brouillon, en_attente, valide ou archive."""
    return appeler_django("PATCH", f"/api/documents/{document_id}/", state, {"statut": statut})


@tool
def supprimer_document(document_id: int, state: Annotated[dict, InjectedState]) -> dict:
    """Supprime un document à partir de son identifiant."""
    return appeler_django("DELETE", f"/api/documents/{document_id}/", state)


TOUS_LES_OUTILS = [lister_documents, consulter_document, changer_statut, supprimer_document]
