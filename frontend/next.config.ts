import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // cacheComponents (activé par défaut par create-next-app) est désactivé :
  // le chat CopilotKit et les pages qui lisent les cookies sont dynamiques.
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
