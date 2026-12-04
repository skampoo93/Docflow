// Runtime CopilotKit : il relaie le chat vers l'agent. Aucun LLM ni aucune clé ici.
import { CopilotRuntime, createCopilotRuntimeHandler } from "@copilotkit/runtime/v2";
import { HttpAgent } from "@ag-ui/client";

import { lireCookie } from "@/lib/cookies";

// Étape 9 : le chat passe par Django, qui vérifie le JWT et choisit les outils de l'agent
const AGENT_URL = process.env.AGENT_URL ?? "http://localhost:8001/api/agent/chat/";

const runtime = new CopilotRuntime({
  // Fonction appelée à chaque requête : on y ajoute le JWT de l'utilisateur connecté
  agents: ({ request }) => ({
    docflow: new HttpAgent({
      url: AGENT_URL,
      headers: { Authorization: `Bearer ${lireCookie(request, "access") ?? ""}` },
    }),
  }),
});

const handler = createCopilotRuntimeHandler({ runtime, basePath: "/api/copilotkit" });

export const GET = handler;
export const POST = handler;
