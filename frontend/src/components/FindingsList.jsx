import React from 'react'

export default function FindingsList({ items }) {
  if (!items || items.length === 0) return <div className="card">No findings</div>

  return (
    <div>
      {items.map((it, idx) => (
        <div key={idx} className="finding card">
          <strong>{it.type || it.message}</strong>
          <div style={{color:'var(--muted)',marginTop:6}}>{it.message || JSON.stringify(it)}</div>
          {it.lineno ? <div style={{marginTop:6}}>Line: {it.lineno}</div> : null}
        </div>
      ))}
    </div>
  )
}
