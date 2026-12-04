"use client";

import { useState } from "react";

import { Button } from "@/components/ui/button";

export default function LoginPage() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [erreur, setErreur] = useState("");

  async function seConnecter(e: React.FormEvent) {
    e.preventDefault();
    const r = await fetch("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ username, password }),
    });
    // Rechargement complet : chaque utilisateur démarre avec un chat vide
    // eslint-disable-next-line @next/next/no-location-assign-relative-destination -- rechargement complet voulu
    if (r.ok) window.location.href = "/";
    else setErreur("Identifiants incorrects");
  }

  const champ = "h-9 rounded-md border border-border px-3 text-sm";

  return (
    <div className="flex min-h-screen items-center justify-center bg-muted">
      <form onSubmit={seConnecter} className="flex w-80 flex-col gap-3 rounded-lg border border-border bg-background p-6">
        <h1 className="text-xl font-bold text-primary">Connexion à DocFlow</h1>
        <input className={champ} placeholder="Nom d'utilisateur" value={username} onChange={(e) => setUsername(e.target.value)} />
        <input className={champ} type="password" placeholder="Mot de passe" value={password} onChange={(e) => setPassword(e.target.value)} />
        <Button type="submit">Se connecter</Button>
        {erreur && <p className="text-sm text-destructive">{erreur}</p>}
      </form>
    </div>
  );
}
