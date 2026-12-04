import { cookies } from "next/headers";

export async function POST() {
  const jar = await cookies();
  jar.delete("access");
  jar.delete("refresh");
  return Response.json({ ok: true });
}
