"use client";

import { CopilotChat } from "@copilotkit/react-core/v2";

export default function AssistantPage() {
  return (
    <div className="flex h-[calc(100vh-8rem)] flex-col gap-4">
      <h1 className="text-2xl font-bold">Assistant</h1>
      <div className="flex-1 overflow-hidden rounded-md border border-border">
        {/* "docflow" doit être le même nom que dans le runtime et dans FastAPI */}
        <CopilotChat
          agentId="docflow"
          labels={{ chatInputPlaceholder: "Posez une question sur vos documents…" }}
        />
      </div>
    </div>
  );
}
