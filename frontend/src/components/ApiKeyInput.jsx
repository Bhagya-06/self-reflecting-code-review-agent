import React from 'react'

export default function ApiKeyInput({ value, onChange }) {
  return (
    <div className="card">
      <h3>OpenAI API Key</h3>
      <div style={{marginTop:8}}>
        <input
          type="password"
          placeholder="sk-..."
          className="field"
          value={value}
          onChange={(e) => onChange(e.target.value)}
        />
      </div>
      <p style={{color:'var(--muted)',marginTop:8,fontSize:13}}>API key is sent only to the backend for review requests.</p>
    </div>
  )
}
