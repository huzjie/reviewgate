import type { ReviewResult, RuleInfo } from './types'

const BASE = '/api'

export async function submitReview(diff: string, useLlm: boolean): Promise<ReviewResult> {
  const res = await fetch(BASE + '/review', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ diff, target: 'console', use_llm: useLlm }),
  })
  if (!res.ok) throw new Error('review failed: ' + res.status)
  return res.json()
}

export async function fetchRules(): Promise<RuleInfo[]> {
  const res = await fetch(BASE + '/rules')
  if (!res.ok) throw new Error('rules failed: ' + res.status)
  return res.json()
}

export async function fetchHealth(): Promise<{ status: string; version: string }> {
  const res = await fetch(BASE + '/healthz')
  return res.json()
}
