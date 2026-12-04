# DocFlow – Application Full Stack avec un agent IA

TP du module IA Générative (UMMTO, 2026/2027) : une application de gestion documentaire avec un assistant IA qui n'agit que dans la limite des droits de l'utilisateur.

## Architecture

```
Navigateur → Next.js (frontend + BFF) → Django REST Framework → FastAPI + LangGraph → LLM (Groq via LiteLLM)
```

- **Next.js** affiche les pages et le chat CopilotKit. Le navigateur ne parle qu'au serveur Next.js (BFF).
- **Django** est le point de passage obligatoire : il gère le JWT, les groupes Admin et Reader, et les données.
- **FastAPI** contient l'agent LangGraph. Il n'accepte que les requêtes de Django (secret interne).
- La clé du LLM n'existe que dans `ai-service/.env`.

## Structure

```
docflow/
├── frontend/      Next.js (TypeScript, App Router, Tailwind, shadcn/ui, CopilotKit)
├── backend/       Django REST Framework (documents, comptes, relais vers l'agent)
└── ai-service/    FastAPI + LangGraph (compteur et agent IA)
```

## Où trouver chaque étape du TP

| Étape | Fichiers |
|---|---|
| 2. Next.js : sidebar, navbar, Home, Login | `frontend/app/(app)/layout.tsx`, `frontend/components/`, `frontend/app/(app)/page.tsx`, `frontend/app/login/page.tsx` |
| 3. CopilotKit | `frontend/app/providers.tsx`, `frontend/app/(app)/assistant/page.tsx`, `frontend/app/api/copilotkit/[[...slug]]/route.ts` |
| 4. FastAPI + compteur (BFF) | `ai-service/app/main.py`, `frontend/app/api/counter/route.ts`, `frontend/app/(app)/counter/page.tsx` |
| 5. LangGraph + LiteLLM | `ai-service/app/llm.py`, `ai-service/app/agent/graph.py` |
| 6–7. Django REST : application métier | `backend/documents/` (models, serializers, views, urls) |
| 8. JWT + groupes Admin / Reader | `backend/config/urls.py`, `backend/accounts/migrations/0001_creer_groupes.py`, `backend/documents/permissions.py`, `frontend/app/api/auth/`, `frontend/proxy.ts` |
| 9. Django comme BFF vers l'agent | `backend/agent_proxy/views.py`, `ai-service/app/agent/tools.py` |

Le graphe a d'abord été construit en START → LLM → END (étape 5). À l'étape 9, on lui ajoute un nœud `tools` : LLM → tools → LLM.

## Comment l'étape 9 contrôle les droits de l'agent

1. Next.js envoie le message du chat à Django avec le JWT de l'utilisateur.
2. Django vérifie le JWT et choisit les outils permis : un Reader reçoit `lister_documents` et `consulter_document` ; un Admin reçoit aussi `changer_statut` et `supprimer_document`.
3. Django relaie la conversation vers FastAPI en streaming, avec le secret interne.
4. Chaque outil appelle l'API Django avec le JWT de l'utilisateur : Django vérifie la permission avant chaque action et répond 403 si elle est interdite.

## Installation

Prérequis : Node.js 20 ou plus, Python 3.11 ou plus, une clé API Groq (console.groq.com).

**1. Microservice IA**

```bash
cd ai-service
python -m venv .venv
source .venv/bin/activate          # Windows : .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # puis remplir GROQ_API_KEY, LLM_MODEL et AGENT_SECRET
```

**2. Django**

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env               # même AGENT_SECRET que dans ai-service/.env
python manage.py migrate           # crée la base et les groupes Admin et Reader
python manage.py creer_demo        # comptes admin_demo et reader_demo (mot de passe : docflow123)
```

**3. Next.js**

```bash
cd frontend
npm install
cp .env.example .env.local
```

## Lancement (trois terminaux)

```bash
# Terminal 1
cd ai-service && source .venv/bin/activate && uvicorn app.main:app --reload --port 8000

# Terminal 2
cd backend && source .venv/bin/activate && python manage.py runserver 8001

# Terminal 3
cd frontend && npm run dev
```

Ouvrir http://localhost:3000 et se connecter.

## Scénario de démonstration

1. Connecté en `reader_demo` : la page Documents s'affiche, le compteur fonctionne. Dans l'Assistant, demander « Liste les documents » fonctionne ; demander « Supprime le document 1 » est refusé.
2. Connecté en `admin_demo` : l'assistant peut aussi changer le statut d'un document ou le supprimer.

## Tests

```bash
cd backend && python manage.py test
```

Les tests vérifient : les groupes créés, le refus sans JWT (401), un Reader qui ne peut pas créer (403), un Admin qui crée, modifie et supprime, et les outils transmis à l'agent selon le rôle.

## Remarques

- Les fichiers `.env` ne sont jamais poussés sur GitHub (voir `.gitignore`) ; seuls les `.env.example` le sont.
- La sidebar est construite avec le composant `Button` de shadcn/ui. Pour utiliser la sidebar officielle de shadcn : `npx shadcn@latest add sidebar`.
- Choisir le modèle `LLM_MODEL` dans le catalogue Groq au moment de l'utilisation (format `groq/nom-du-modele`).
