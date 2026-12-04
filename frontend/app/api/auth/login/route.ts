// Login côté serveur : Django renvoie les JWT, on les range dans des cookies httpOnly
import { cookies } from "next/headers";

const DJANGO_URL = process.env.DJANGO_URL ?? "http://localhost:8001";

export async function POST(request: Request) {
  const { username, password } = await request.json();

  const reponse = await fetch(`${DJANGO_URL}/api/token/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ username, password }),
  });
  if (!reponse.ok) {
    return Response.json({ erreur: "Identifiants incorrects" }, { status: 401 });
  }

  const { access, refresh } = await reponse.json();
  const jar = await cookies();
  const options = {
    httpOnly: true, // illisible par le JavaScript du navigateur
    sameSite: "lax" as const,
    secure: process.env.NODE_ENV === "production",
    path: "/",
  };
  jar.set("access", access, { ...options, maxAge: 60 * 5 }); // 5 minutes
  jar.set("refresh", refresh, { ...options, maxAge: 60 * 60 * 24 }); // 1 jour
  return Response.json({ ok: true });
}
