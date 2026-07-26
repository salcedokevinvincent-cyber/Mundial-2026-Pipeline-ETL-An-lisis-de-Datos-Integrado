const BASE = import.meta.env.VITE_API_BASE || 'http://127.0.0.1:8000'

export async function fetchTeams() {
  const res = await fetch(`${BASE}/api/v1/teams`)
  if (!res.ok) throw new Error('Network error')
  return res.json()
}

export async function fetchTopScorers(limit = 10) {
  const res = await fetch(`${BASE}/api/v1/players/top-scorers?limit=${limit}`)
  if (!res.ok) throw new Error('Network error')
  return res.json()
}
