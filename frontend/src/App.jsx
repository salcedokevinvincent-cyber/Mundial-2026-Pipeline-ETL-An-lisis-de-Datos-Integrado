import React, { useEffect, useState } from 'react'
import Dashboard from './components/Dashboard'
import { fetchTeams, fetchTopScorers } from './services/api'

export default function App() {
  const [teams, setTeams] = useState([])
  const [topScorers, setTopScorers] = useState([])
  const [error, setError] = useState(null)

  useEffect(() => {
    async function load() {
      try {
        const t = await fetchTeams()
        const s = await fetchTopScorers()
        setTeams(t)
        setTopScorers(s)
      } catch (e) {
        setError('Lo sentimos, no pudimos conectar con el servidor en este momento.')
      }
    }
    load()
  }, [])

  return (
    <div style={{ padding: 20, fontFamily: 'Arial, sans-serif' }}>
      <h1>World Cup Analytics 2026</h1>
      {error ? (
        <div style={{ color: 'crimson' }}>{error}</div>
      ) : (
        <Dashboard teams={teams} topScorers={topScorers} />
      )}
    </div>
  )
}
