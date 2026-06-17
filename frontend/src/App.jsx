import React, { useState } from 'react'
import ApiKeyInput from './components/ApiKeyInput'
import CodeEditor from './components/CodeEditor'
import SummaryCard from './components/SummaryCard'
import FindingsList from './components/FindingsList'
import IterationPanel from './components/IterationPanel'
import Recommendations from './components/Recommendations'
import Loader from './components/Loader'
import { reviewCode } from './services/api'

export default function App() {
  const [apiKey, setApiKey] = useState('')
  const [code, setCode] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')

  const handleReview = async () => {
    setError('')
    if (!apiKey) return setError('Please provide an API key.')
    if (!code.trim()) return setError('Please paste some Python code.')

    setLoading(true)
    setResult(null)
    try {
      const res = await reviewCode(code, apiKey)
      setResult(res.data)
    } catch (err) {
      setError(err.response?.data?.detail || err.message || 'Network error')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header className="header">
        <div>
          <h1>AI Python Code Reviewer</h1>
          <p>Paste Python code, review issues, and receive beginner-friendly AI recommendations in three review iterations.</p>
        </div>
      </header>

      <main className="main">
        <aside className="left">
          <div className="panel card">
            <ApiKeyInput value={apiKey} onChange={setApiKey} />
            <CodeEditor value={code} onChange={setCode} />
            <div className="hint">Your API key is never stored in the browser.</div>
            <div className="controls">
              <button onClick={handleReview} className="btn primary">Review Code</button>
            </div>
            {error && <div className="error">{error}</div>}
          </div>
        </aside>

        <section className="right">
          <div className="panel card">
            <div className="section-header">
              <h2>Review results</h2>
              <p className="muted">Results appear here after your code is reviewed.</p>
            </div>
             {loading && <Loader />}
             {result && (
               <>
                 <SummaryCard summary={result.summary} />
                 <h3 className="section-title">Syntax Errors</h3>
                 <FindingsList items={result.syntax_errors} />
                 <h3 className="section-title">AST Findings</h3>
                 <FindingsList items={result.ast_findings} />
                 <h3 className="section-title">AI Iterations</h3>
                 <IterationPanel iterations={result.iterations} />
                 <h3 className="section-title">Final Recommendations</h3>
                 <Recommendations items={result.final_recommendations} />
               </>
             )}
          </div>
         </section>
       </main>
     </div>
   )
 }
