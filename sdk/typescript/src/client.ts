import type { ReviewResult } from './types'

export class ReviewgateClient {
  private baseUrl: string
  private apiKey: string

  constructor(baseUrl = 'http://localhost:8000', apiKey = '') {
    this.baseUrl = baseUrl.replace(/\/$/, '')
    this.apiKey = apiKey
  }

  private async request<T>(method: string, path: string, payload?: unknown): Promise<T> {
    const headers: Record<string, string> = { Accept: 'application/json' }
    if (payload !== undefined) headers['Content-Type'] = 'application/json'
    if (this.apiKey) headers['X-API-Key'] = this.apiKey
    const res = await fetch(this.baseUrl + path, {
      method,
      headers,
      body: payload !== undefined ? JSON.stringify(payload) : undefined,
    })
    if (!res.ok) throw new Error(path + ' -> ' + res.status)
    return res.json() as Promise<T>
  }

  health(): Promise<{ status: string; version: string }> {
    return this.request('GET', '/healthz')
  }

  review(diff: string, target = 'sdk', useLlm = true): Promise<ReviewResult> {
    return this.request<ReviewResult>('POST', '/review', { diff, target, use_llm: useLlm })
  }

  rules(): Promise<unknown[]> {
    return this.request('GET', '/rules')
  }
}
