import type { ChatMessage } from '../../api'

export type AIJobPhase = 'queued' | 'model_loading' | 'prompt_processing' | 'generating' | 'finalizing' | 'completed' | 'failed' | 'cancelled'
export type AIJobStatus = 'queued' | 'running' | 'completed' | 'failed' | 'cancelled'

export interface AIJobSnapshot {
  id: string
  provider?: string
  model: string
  prompt?: string
  task_type: string
  status: AIJobStatus
  phase: AIJobPhase
  created_at: string
  started_at?: string | null
  first_token_at?: string | null
  completed_at?: string | null
  elapsed_seconds: number
  output: string
  error?: string | null
  chunks: number
  generated_tokens: number
  prompt_tokens?: number | null
  tokens_per_second?: number | null
  estimated_remaining_seconds_low?: number | null
  estimated_remaining_seconds_high?: number | null
  last_chunk_at?: string | null
  done_reason?: string | null
  metadata?: Record<string, unknown>
  stream?: boolean
}

export interface AIJobEvent {
  sequence: number
  type: 'status' | 'chunk' | 'done' | 'error' | 'cancelled'
  at: string
  content?: string
  raw?: Record<string, unknown>
  error?: string
  snapshot?: AIJobSnapshot
}

export interface CreateAIJobInput {
  message: string
  model?: string | null
  messages?: ChatMessage[]
  system_prompt?: string | null
  task_type?: string
  metadata?: Record<string, unknown>
  stream?: boolean
}
