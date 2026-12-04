# Microservice FastAPI : le compteur (étape 4) et l'agent LangGraph exposé en AG-UI (étape 5).
import os

from dotenv import load_dotenv

load_dotenv()  # lit le fichier .env avant tout le reste

from ag_ui_langgraph import add_langgraph_fastapi_endpoint  # noqa: E402
from copilotkit import LangGraphAGUIAgent  # noqa: E402
from fastapi import Depends, FastAPI, Header, HTTPException  # noqa: E402

from app.agent.graph import graph  # noqa: E402

SECRET_INTERNE = os.environ.get("AGENT_SECRET", "")


def seulement_django(x_internal_secret: str = Header(default="")):
    """Étape 9 : seul Django (qui connaît le secret) peut appeler ce microservice."""
    if not SECRET_INTERNE or x_internal_secret != SECRET_INTERNE:
        raise HTTPException(status_code=403, detail="Accès réservé à Django")


app = FastAPI(title="DocFlow - microservice IA")

# ----- Étape 4 : le compteur -----
compteur = {"valeur": 0}


@app.get("/counter", dependencies=[Depends(seulement_django)])
def lire_compteur():
    return compteur


@app.post("/counter/increment", dependencies=[Depends(seulement_django)])
def incrementer():
    compteur["valeur"] += 1
    return compteur


@app.post("/counter/decrement", dependencies=[Depends(seulement_django)])
def decrementer():
    compteur["valeur"] -= 1
    return compteur


# ----- Étape 5 : l'agent, exposé avec le protocole AG-UI -----
add_langgraph_fastapi_endpoint(
    app=app,
    agent=LangGraphAGUIAgent(name="docflow", description="Assistant DocFlow", graph=graph),
    path="/agent",
    dependencies=[Depends(seulement_django)],
)
