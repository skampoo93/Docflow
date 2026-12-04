// BFF du compteur : navigateur -> Next.js (ici) -> Django -> FastAPI
import { djangoFetch } from "@/lib/django";

export async function GET() {
  const reponse = await djangoFetch("/api/counter/");
  return Response.json(await reponse.json(), { status: reponse.status });
}

export async function POST(request: Request) {
  const { action } = await request.json(); // "increment" ou "decrement"
  if (action !== "increment" && action !== "decrement") {
    return Response.json({ erreur: "Action inconnue" }, { status: 400 });
  }
  const reponse = await djangoFetch(`/api/counter/${action}/`, { method: "POST" });
  return Response.json(await reponse.json(), { status: reponse.status });
}
