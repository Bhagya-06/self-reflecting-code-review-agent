import React from 'react'

export default function IterationPanel({ iterations }) {
  if (!iterations || iterations.length === 0) return <div className="card">No AI iterations yet.</div>
  return (
    <div>
      {iterations.map((it) => (
        <div key={it.iteration} className="card" style={{marginBottom:8}}>
          <strong>Iteration {it.iteration}</strong>
          <pre style={{whiteSpace:'pre-wrap',marginTop:8}}>{it.content}</pre>
        </div>
      ))}
    </div>
  )
}
