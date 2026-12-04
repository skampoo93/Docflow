"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Bot, FileText, Home, Plus } from "lucide-react";

import { Button } from "@/components/ui/button";

const liens = [
  { titre: "Accueil", url: "/", icone: Home },
  { titre: "Documents", url: "/documents", icone: FileText },
  { titre: "Compteur", url: "/counter", icone: Plus },
  { titre: "Assistant", url: "/assistant", icone: Bot },
];

export function AppSidebar() {
  const cheminActuel = usePathname(); // pour mettre en valeur la page ouverte

  return (
    <aside className="flex w-56 shrink-0 flex-col gap-1 border-r border-border bg-muted p-3">
      <p className="px-3 py-2 text-lg font-bold text-primary">DocFlow</p>
      {liens.map(({ titre, url, icone: Icone }) => (
        <Button
          key={url}
          asChild
          variant={cheminActuel === url ? "default" : "ghost"}
          className="justify-start"
        >
          <Link href={url}>
            <Icone className="size-4" />
            {titre}
          </Link>
        </Button>
      ))}
    </aside>
  );
}
