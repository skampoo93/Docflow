# Le graphe LangGraph de l'agent.
# Étape 5 : START -> llm -> END (l'agent répond seulement aux questions).
# Étape 9 : on ajoute un nœud "tools" : llm -> tools -> llm, jusqu'à une réponse sans appel d'outil.
from langchain_core.messages import SystemMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from copilotkit import CopilotKitState

from app.agent.tools import TOUS_LES_OUTILS
from app.llm import llm


class AgentState(CopilotKitState):
    """État du graphe : les messages, plus deux champs remplis par Django."""
    outils_autorises: list[str]  # noms des outils permis pour le rôle de l'utilisateur
    jwt: str                     # JWT de l'utilisateur, pour appeler l'API Django


CONSIGNE = SystemMessage(
    content="Tu es l'assistant de DocFlow, une application de gestion documentaire. "
            "Réponds en français, simplement. Utilise les outils pour consulter ou modifier les documents."
)


async def noeud_llm(state: AgentState, config):
    # On ne donne au LLM que les outils autorisés par Django pour cet utilisateur
    autorises = [o for o in TOUS_LES_OUTILS if o.name in state.get("outils_autorises", [])]
    modele = llm.bind_tools(autorises) if autorises else llm
    reponse = await modele.ainvoke([CONSIGNE, *state["messages"]], config)
    return {"messages": [reponse]}


builder = StateGraph(AgentState)
builder.add_node("llm", noeud_llm)
builder.add_node("tools", ToolNode(TOUS_LES_OUTILS))
builder.add_edge(START, "llm")
builder.add_conditional_edges("llm", tools_condition)  # appel d'outil -> "tools", sinon -> END
builder.add_edge("tools", "llm")

# Le checkpointer garde la mémoire de chaque conversation (obligatoire pour le pont AG-UI)
graph = builder.compile(checkpointer=MemorySaver())
