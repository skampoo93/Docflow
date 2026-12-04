# Le LLM est créé à un seul endroit, avec LiteLLM.
# Pour changer de fournisseur (Groq, OpenRouter, Ollama...), on change seulement LLM_MODEL dans .env
import os

from langchain_litellm import ChatLiteLLM

# Exemple : LLM_MODEL=groq/nom-du-modele (LiteLLM lit GROQ_API_KEY dans l'environnement)
llm = ChatLiteLLM(model=os.environ.get("LLM_MODEL", "groq/nom-du-modele"), temperature=0.3)
