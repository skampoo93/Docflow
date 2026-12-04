// Appelle Django depuis le serveur Next.js, avec le JWT rangé dans le cookie
import { cookies } from "next/headers";

const DJANGO_URL = process.env.DJANGO_URL ?? "http://localhost:8001";

export async function djangoFetch(chemin: string, init: RequestInit = {}) {
  const jar = await cookies();
  const access = jar.get("access")?.value ?? "";
  return fetch(`${DJANGO_URL}${chemin}`, {
    ...init,
    headers: {
      ...init.headers,
      "Content-Type": "application/json",
      Authorization: `Bearer ${access}`,
    },
    cache: "no-store",
  });
}
