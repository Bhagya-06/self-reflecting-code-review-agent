import React from 'react'

export default function Recommendations({ items }) {
  if (!items || items.length === 0) return <div className="card">No recommendations yet.</div>
  return (
    <div className="card">
      <ol>
        {items.map((it, idx) => (
          <li key={idx} style={{marginBottom:6}}>{it}</li>
        ))}
      </ol>
    </div>
  )
}
