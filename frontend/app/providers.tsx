"use client";

import { CopilotKitProvider } from "@copilotkit/react-core/v2";

// Donne accès à CopilotKit dans toute l'application.
// Le chat parle au runtime /api/copilotkit (route serveur de Next.js).
export function Providers({ children }: { children: React.ReactNode }) {
  return <CopilotKitProvider runtimeUrl="/api/copilotkit">{children}</CopilotKitProvider>;
}
