import React from 'react'

export default function Loader(){
  return (
    <div className="card loader">
      <div className="spinner" style={{width:28,height:28,border:'4px solid rgba(255,255,255,0.08)',borderTop:'4px solid var(--accent)',borderRadius:20,animation:'spin 1s linear infinite'}} />
      <div>Reviewing your code... Please wait.</div>
      <style>{`@keyframes spin{to{transform:rotate(360deg)}}`}</style>
    </div>
  )
}
