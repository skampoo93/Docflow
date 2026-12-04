"use client";

import { Button } from "@/components/ui/button";

export function Navbar() {
  async function seDeconnecter() {
    await fetch("/api/auth/logout", { method: "POST" });
    // Rechargement complet : la conversation du chat est effacée au changement d'utilisateur
    // eslint-disable-next-line @next/next/no-location-assign-relative-destination -- rechargement complet voulu
    window.location.href = "/login";
  }

  return (
    <header className="flex h-14 items-center justify-between border-b border-border px-6">
      <span className="font-semibold">Gestion documentaire</span>
      <Button variant="outline" size="sm" onClick={seDeconnecter}>
        Déconnexion
      </Button>
    </header>
  );
}
