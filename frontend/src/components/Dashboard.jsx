import React from 'react'
import { Bar } from 'react-chartjs-2'
import { Chart, BarElement, CategoryScale, LinearScale, Tooltip, Legend } from 'chart.js'

Chart.register(BarElement, CategoryScale, LinearScale, Tooltip, Legend)

export default function Dashboard({ teams = [], topScorers = [] }) {
  const totalGoals = topScorers.reduce((s, p) => s + (p.goals || 0), 0)

  const barData = {
    labels: topScorers.map((p) => p.name),
    datasets: [
      {
        label: 'Goles',
        data: topScorers.map((p) => p.goals || 0),
        backgroundColor: 'rgba(54, 162, 235, 0.6)'
      }
    ]
  }

  return (
    <div>
      <div style={{ display: 'flex', gap: 16, marginBottom: 20 }}>
        <div style={{ padding: 12, border: '1px solid #ddd' }}>
          <strong>Total de selecciones:</strong>
          <div>{teams.length}</div>
        </div>
        <div style={{ padding: 12, border: '1px solid #ddd' }}>
          <strong>Total de goles (top):</strong>
          <div>{totalGoals}</div>
        </div>
      </div>

      <div style={{ maxWidth: 800 }}>
        <h3>Máximos goleadores</h3>
        <Bar data={barData} />
      </div>
    </div>
  )
}
