// proxy.ts (Next.js 16, ancien middleware.ts) s'exécute avant chaque page et chaque route /api :
// 1. il renvoie vers /login si l'utilisateur n'est pas connecté ;
// 2. il renouvelle le jeton access (5 min) avec le jeton refresh (1 jour) quand il a expiré.
import { NextResponse, type NextRequest } from "next/server";

const DJANGO_URL = process.env.DJANGO_URL ?? "http://localhost:8001";

function nonConnecte(request: NextRequest) {
  const sortie = request.nextUrl.pathname.startsWith("/api/")
    ? NextResponse.json({ erreur: "Non connecté" }, { status: 401 })
    : NextResponse.redirect(new URL("/login", request.url));
  sortie.cookies.delete("refresh");
  return sortie;
}

export async function proxy(request: NextRequest) {
  const refresh = request.cookies.get("refresh")?.value;
  if (!refresh) return nonConnecte(request);

  // Le jeton access est encore valable : rien à faire
  if (request.cookies.has("access")) return NextResponse.next();

  // Le jeton access a expiré : on en demande un nouveau à Django
  const reponse = await fetch(`${DJANGO_URL}/api/token/refresh/`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ refresh }),
  });
  if (!reponse.ok) return nonConnecte(request);
  const { access } = await reponse.json();

  // Le nouveau jeton sert tout de suite à cette requête...
  request.cookies.set("access", access);
  const suite = NextResponse.next({ request: { headers: request.headers } });
  // ...et il est rangé dans le navigateur pour les suivantes
  suite.cookies.set("access", access, {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: 60 * 5,
  });
  return suite;
}

// Tout sauf /login, /api/auth (connexion, déconnexion) et les fichiers internes de Next.js
export const config = {
  matcher: ["/((?!login|api/auth|_next/static|_next/image|favicon.ico).*)"],
};
