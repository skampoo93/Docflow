// Composant serveur : il appelle Django directement depuis le serveur Next.js
import { djangoFetch } from "@/lib/django";

type Document = { id: number; titre: string; statut: string; categorie_nom: string; proprietaire: string };

export default async function DocumentsPage() {
  const reponse = await djangoFetch("/api/documents/");
  if (!reponse.ok) {
    return <p>Impossible de charger les documents (code {reponse.status}).</p>;
  }
  const documents: Document[] = await reponse.json();

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-bold">Documents</h1>
      <table className="w-full border-collapse text-sm">
        <thead>
          <tr className="border-b border-border text-left">
            <th className="py-2">N°</th>
            <th>Titre</th>
            <th>Catégorie</th>
            <th>Statut</th>
            <th>Propriétaire</th>
          </tr>
        </thead>
        <tbody>
          {documents.map((d) => (
            <tr key={d.id} className="border-b border-border">
              <td className="py-2">{d.id}</td>
              <td>{d.titre}</td>
              <td>{d.categorie_nom}</td>
              <td>{d.statut}</td>
              <td>{d.proprietaire}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
