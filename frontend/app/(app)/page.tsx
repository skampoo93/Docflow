import Link from "next/link";

import { Button } from "@/components/ui/button";

export default function Home() {
  return (
    <div className="max-w-2xl space-y-4">
      <h1 className="text-2xl font-bold">Bienvenue sur DocFlow</h1>
      <p className="text-muted-foreground">
        Déposez, classez et consultez vos documents. L&apos;assistant IA vous aide à les retrouver,
        dans la limite de vos droits : un Reader peut seulement consulter, un Admin peut aussi
        modifier et supprimer.
      </p>
      <div className="flex gap-3">
        <Button asChild>
          <Link href="/documents">Voir les documents</Link>
        </Button>
        <Button asChild variant="outline">
          <Link href="/assistant">Parler à l&apos;assistant</Link>
        </Button>
      </div>
    </div>
  );
}
