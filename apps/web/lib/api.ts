const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

export async function createLeague(name: string) {
  const res = await fetch(`${API_BASE}/league`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
    cache: "no-store",
  });
  if (!res.ok) throw new Error("Failed to create league");
  return res.json();
}

export async function getLeagues() {
  const res = await fetch(`${API_BASE}/leagues`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to fetch leagues");
  return res.json();
}

export async function getLeague(id: number | string) {
  const res = await fetch(`${API_BASE}/league/${id}`, { cache: "no-store" });
  if (!res.ok) throw new Error("Failed to fetch league");
  return res.json();
}

export async function advanceWeek(id: number | string) {
  const res = await fetch(`${API_BASE}/league/${id}/advance`, {
    method: "POST",
    cache: "no-store",
  });
  if (!res.ok) throw new Error("Failed to advance week");
  return res.json();
}
