export interface Finding {
  rule_id: string
  category: string
  severity: 'critical' | 'high' | 'medium' | 'low' | 'info'
  file: string
  line: number
  message: string
  suggestion: string
}

export interface ReviewResult {
  target: string
  provider: string
  verdict: string
  score: number
  files: number
  additions: number
  deletions: number
  findings: Finding[]
}

export interface RuleInfo {
  id: string
  category: string
  severity: string
  message: string
}
