"use client";

import { useEffect, useState } from "react";
import { createLeague, getLeagues } from "../lib/api";
import Link from "next/link";

export default function HomePage() {
  const [name, setName] = useState("Sandbox League");
  const [leagues, setLeagues] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    getLeagues().then(setLeagues).catch(() => {});
  }, []);

  const onCreate = async () => {
    setLoading(true);
    try {
      const league = await createLeague(name);
      window.location.href = `/league/${league.id}`;
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: 800 }}>
      <h2>Create or open a league</h2>
      <div style={{ display: "flex", gap: 8 }}>
        <input value={name} onChange={(e) => setName(e.target.value)} />
        <button onClick={onCreate} disabled={loading}>
          {loading ? "Creating..." : "Create League"}
        </button>
      </div>

      <h3 style={{ marginTop: 24 }}>Existing leagues</h3>
      <ul>
        {leagues.map((l) => (
          <li key={l.id}>
            <Link href={`/league/${l.id}`}>{l.name}</Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
