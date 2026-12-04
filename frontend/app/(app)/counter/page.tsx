"use client"; // composant exécuté dans le navigateur (il utilise useState)

import { useEffect, useState } from "react";

import { Button } from "@/components/ui/button";

export default function CounterPage() {
  const [valeur, setValeur] = useState(0); // l'état du compteur

  // Au chargement de la page : on lit la valeur actuelle
  useEffect(() => {
    fetch("/api/counter")
      .then((r) => r.json())
      .then((data) => setValeur(data.valeur));
  }, []);

  async function changer(action: "increment" | "decrement") {
    const r = await fetch("/api/counter", {
      method: "POST",
      body: JSON.stringify({ action }),
    });
    const data = await r.json();
    setValeur(data.valeur); // React réaffiche la page tout seul, sans rechargement
  }

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold">Compteur</h1>
      <div className="flex items-center gap-4">
        <Button onClick={() => changer("decrement")}>−</Button>
        <span className="w-12 text-center text-3xl font-bold">{valeur}</span>
        <Button onClick={() => changer("increment")}>+</Button>
      </div>
    </div>
  );
}
