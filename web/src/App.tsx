import { useEffect, useState } from 'react'
import { fetchHealth, fetchRules, submitReview } from './api'
import type { ReviewResult, RuleInfo } from './types'

export default function App() {
  const [health, setHealth] = useState<{ status: string; version: string } | null>(null)
  const [rules, setRules] = useState<RuleInfo[]>([])
  const [diff, setDiff] = useState('')
  const [useLlm, setUseLlm] = useState(true)
  const [result, setResult] = useState<ReviewResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    fetchHealth().then(setHealth).catch(() => setHealth(null))
    fetchRules().then(setRules).catch(() => setRules([]))
  }, [])

  async function runReview() {
    setLoading(true)
    setError('')
    try {
      const r = await submitReview(diff, useLlm)
      setResult(r)
    } catch (e) {
      setError(String(e))
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="app">
      <header>
        <h1>reviewgate</h1>
        <span className="tag">AI-Powered Code Review &amp; PR Governance</span>
        {health && <span className="health">v{health.version} · {health.status}</span>}
      </header>

      <main>
        <section className="panel">
          <h2>Submit a diff</h2>
          <textarea
            value={diff}
            onChange={(e) => setDiff(e.target.value)}
            placeholder="Paste a unified diff (git diff / PR diff) here..."
            rows={8}
          />
          <div className="controls">
            <label>
              <input type="checkbox" checked={useLlm} onChange={(e) => setUseLlm(e.target.checked)} />
              Use LLM review
            </label>
            <button onClick={runReview} disabled={loading || !diff.trim()}>
              {loading ? 'Reviewing…' : 'Run review'}
            </button>
          </div>
          {error && <div className="error">{error}</div>}
        </section>

        {result && (
          <section className="panel">
            <h2>Result</h2>
            <div className="metrics">
              <Metric label="Verdict" value={result.verdict} tone={result.verdict} />
              <Metric label="Score" value={result.score + '/100'} />
              <Metric label="Files" value={String(result.files)} />
              <Metric label="Findings" value={String(result.findings.length)} />
              <Metric label="+/-" value={'+' + result.additions + ' / -' + result.deletions} />
            </div>
            <FindingsTable findings={result.findings} />
          </section>
        )}

        <section className="panel">
          <h2>Static rules ({rules.length})</h2>
          <table>
            <thead>
              <tr><th>Rule</th><th>Category</th><th>Severity</th><th>Description</th></tr>
            </thead>
            <tbody>
              {rules.map((r) => (
                <tr key={r.id}>
                  <td><code>{r.id}</code></td>
                  <td>{r.category}</td>
                  <td><SevBadge sev={r.severity} /></td>
                  <td>{r.message}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      </main>
    </div>
  )
}

function Metric({ label, value, tone }: { label: string; value: string; tone?: string }) {
  return (
    <div className={'metric' + (tone ? ' tone-' + tone : '')}>
      <div className="k">{label}</div>
      <div className="v">{value}</div>
    </div>
  )
}

function SevBadge({ sev }: { sev: string }) {
  return <span className={'sev sev-' + sev}>{sev}</span>
}

function FindingsTable({ findings }: { findings: ReviewResult['findings'] }) {
  if (findings.length === 0) return <p className="ok">No findings 🎉</p>
  return (
    <table>
      <thead>
        <tr><th>Severity</th><th>Category</th><th>Location</th><th>Message</th></tr>
      </thead>
      <tbody>
        {findings.map((f, i) => (
          <tr key={i}>
            <td><SevBadge sev={f.severity} /></td>
            <td>{f.category}</td>
            <td>{f.file}:{f.line}</td>
            <td>{f.message}</td>
          </tr>
        ))}
      </tbody>
    </table>
  )
}
