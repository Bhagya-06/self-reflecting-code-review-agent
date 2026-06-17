import React from 'react'

export default function SummaryCard({ summary }) {
  return (
    <div className="card" style={{marginBottom:12}}>
      <h3>Summary</h3>
      <div className="summary" style={{marginTop:8}}>
        <div className="stat">
          <strong>Total</strong>
          <div>{summary.total_issues}</div>
        </div>
        <div className="stat">
          <strong>Syntax</strong>
          <div>{summary.syntax_errors}</div>
        </div>
        <div className="stat">
          <strong>AST</strong>
          <div>{summary.ast_findings}</div>
        </div>
      </div>
    </div>
  )
}
