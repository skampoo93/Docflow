// Lit un cookie dans l'en-tête d'une requête (côté serveur)
export function lireCookie(request: Request, nom: string): string | undefined {
  const entete = request.headers.get("cookie") ?? "";
  for (const morceau of entete.split(";")) {
    const [cle, ...valeur] = morceau.trim().split("=");
    if (cle === nom) return decodeURIComponent(valeur.join("="));
  }
  return undefined;
}
