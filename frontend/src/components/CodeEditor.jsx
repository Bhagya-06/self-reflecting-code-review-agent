import React from 'react'

const SAMPLE = `def divide(a,b=[]):
    try:
        return eval(input())
    except:
        pass
`

export default function CodeEditor({ value, onChange }) {
  return (
    <div className="card" style={{marginTop:12}}>
      <h3>Python Code</h3>
      <textarea value={value} onChange={(e)=>onChange(e.target.value)} placeholder="Paste Python code here..." />
      <div className="controls" style={{marginTop:8}}>
        <button className="btn" onClick={()=>onChange(SAMPLE)}>Load Sample</button>
        <button className="btn" onClick={()=>onChange('')}>Clear</button>
      </div>
    </div>
  )
}
