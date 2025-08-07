"use client";

import { useEffect, useState } from "react";
import { getLeague, advanceWeek } from "../../lib/api";
import Link from "next/link";

export default function LeaguePage({ params }: { params: { id: string } }) {
  const [data, setData] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);
  const id = params.id;

  const refresh = async () => {
    const d = await getLeague(id);
    setData(d);
  };

  useEffect(() => { refresh(); }, [id]);

  const onAdvance = async () => {
    setLoading(true);
    try {
      const d = await advanceWeek(id);
      setData(d);
    } finally {
      setLoading(false);
    }
  };

  if (!data) return <div>Loading...</div>;

  return (
    <div style={{ maxWidth: 900 }}>
      <Link href="/">← Back</Link>
      <h2>{data.name}</h2>
      <p>Week: {data.current_week} / {data.num_weeks}</p>
      <button onClick={onAdvance} disabled={loading || data.current_week > data.num_weeks}>
        {loading ? "Simulating..." : (data.current_week > data.num_weeks ? "Season Complete" : "Advance Week")}
      </button>

      <h3 style={{ marginTop: 24 }}>Standings</h3>
      <table border={1} cellPadding={6}>
        <thead>
          <tr><th>Team</th><th>W</th><th>L</th><th>T</th></tr>
        </thead>
        <tbody>
          {data.standings.map((t: any) => (
            <tr key={t.id}>
              <td>{t.name}</td>
              <td>{t.wins}</td>
              <td>{t.losses}</td>
              <td>{t.ties}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h3 style={{ marginTop: 24 }}>Most recent week results</h3>
      <ul>
        {data.recent_games.map((g: any) => (
          <li key={g.id}>
            Week {g.week}: {g.home_id} vs {g.away_id} — {g.home_pts}-{g.away_pts}
          </li>
        ))}
      </ul>
    </div>
  );
}
