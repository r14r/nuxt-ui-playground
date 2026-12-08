import type { AIService, ComponentDetail, ComponentMeta, DemoAppDetail, DemoAppMeta, OllamaModel } from './types'

async function request<T>(url: string): Promise<T> {
  const response = await fetch(url)
  if (!response.ok) throw new Error(`Request failed: ${response.status} ${response.statusText}`)
  return response.json() as Promise<T>
}


export interface RuntimeConfig {
  version: string
  title: string
  backend_url: string
  api_docs_url: string
  services: {
    ollama: string
    openwebui: string
    librechat: string
  }
}

export function getRuntimeConfig(): Promise<RuntimeConfig> {
  return request('/api/runtime/config')
}

export function getCatalog(): Promise<{count:number;items:ComponentMeta[]}> {
  return request('/api/components')
}

export function getComponent(slug:string): Promise<ComponentDetail> {
  return request(`/api/components/${slug}`)
}

export function getApps(): Promise<{count:number;items:DemoAppMeta[]}> {
  return request('/api/apps')
}

export function getApp(slug:string): Promise<DemoAppDetail> {
  return request(`/api/apps/${slug}`)
}


export function getAIServices(): Promise<{count:number;online:number;items:AIService[]}> {
  return request('/api/ai/services')
}

export function getOllamaModels(): Promise<{count:number;items:OllamaModel[]}> {
  return request('/api/ai/ollama/models')
}

export async function pullOllamaModel(model:string): Promise<Record<string, any>> {
  const response = await fetch(`/api/ai/ollama/models/${encodeURIComponent(model)}/pull`, { method: 'POST' })
  if (!response.ok) throw new Error(`Pull failed: ${response.status} ${await response.text()}`)
  return response.json()
}

export async function deleteOllamaModel(model:string): Promise<Record<string, any>> {
  const response = await fetch(`/api/ai/ollama/models/${encodeURIComponent(model)}`, { method: 'DELETE' })
  if (!response.ok) throw new Error(`Delete failed: ${response.status} ${await response.text()}`)
  return response.json()
}


export interface ChatMessage {
  role: 'user' | 'assistant' | 'system'
  content: string
}

export interface ChatConfig { provider: 'ollama'; endpoint: string; stream_endpoint: string; default_model: string | null; models: string[]; model_count: number }

export interface ChatResponse {
  provider: 'ollama'
  endpoint: string
  model: string
  message: ChatMessage
  done: boolean
  total_duration?: number | null
  load_duration?: number | null
  prompt_eval_count?: number | null
  eval_count?: number | null
  eval_duration?: number | null
}

export function getChatConfig(): Promise<ChatConfig> {
  return request('/api/ai/chat/config')
}

export async function sendChatMessage(message:string, model:string | null, messages:ChatMessage[] = []): Promise<ChatResponse> {
  const response = await fetch('/api/ai/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message, model, messages }),
  })
  if (!response.ok) {
    let detail = `Chat failed: ${response.status} ${response.statusText}`
    try {
      const body = await response.json()
      if (body?.detail) detail = body.detail
    } catch {
      // Keep generic HTTP error if the response is not JSON.
    }
    throw new Error(detail)
  }
  return response.json() as Promise<ChatResponse>
}


export interface OllamaStreamChunk {
  model?: string
  created_at?: string
  message?: ChatMessage
  done?: boolean
  done_reason?: string
  total_duration?: number | null
  load_duration?: number | null
  prompt_eval_count?: number | null
  prompt_eval_duration?: number | null
  eval_count?: number | null
  eval_duration?: number | null
  error?: string
  [key: string]: unknown
}

export async function streamChatMessage(
  streamEndpoint:string,
  message:string,
  model:string | null,
  messages:ChatMessage[] = [],
  onChunk:(chunk:OllamaStreamChunk, raw:string) => void | Promise<void>,
  signal?:AbortSignal,
): Promise<void> {
  const response = await fetch(streamEndpoint, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'Accept': 'application/x-ndjson' },
    body: JSON.stringify({ message, model, messages }),
    signal,
  })
  if (!response.ok) {
    let detail = `Chat stream failed: ${response.status} ${response.statusText}`
    try {
      const body = await response.json()
      if (body?.detail) detail = body.detail
    } catch {}
    throw new Error(detail)
  }
  if (!response.body) throw new Error('Streaming response has no body')

  const reader = response.body.getReader()
  const decoder = new TextDecoder()
  let buffer = ''

  const dispatchLine = async (line:string) => {
    const raw = line.trim()
    if (!raw) return
    const chunk = JSON.parse(raw) as OllamaStreamChunk
    if (chunk.error) throw new Error(chunk.error)
    await onChunk(chunk, raw)
  }

  while (true) {
    const { value, done } = await reader.read()
    if (done) break
    buffer += decoder.decode(value, { stream: true })
    const lines = buffer.split(/\r?\n/)
    buffer = lines.pop() ?? ''
    for (const line of lines) await dispatchLine(line)
  }

  buffer += decoder.decode()
  if (buffer.trim()) await dispatchLine(buffer)
}

async function mutate<T>(url:string, method:string, body?:unknown): Promise<T> {
  const response = await fetch(url, {
    method,
    headers: body === undefined ? undefined : { 'Content-Type': 'application/json' },
    body: body === undefined ? undefined : JSON.stringify(body),
  })
  if (!response.ok) throw new Error(`Request failed: ${response.status} ${await response.text()}`)
  return response.json() as Promise<T>
}

export function importDemoDocument(values:Record<string, unknown>): Promise<Record<string, any>> {
  return mutate('/api/apps/knowledge-base/documents', 'POST', { values })
}

export function saveRetrievalSettings(values:{embedding_model:string;top_k:number;chunk_size:number}): Promise<Record<string, any>> {
  return mutate('/api/apps/knowledge-base/settings', 'PUT', values)
}

export function createDemoCustomer(values:Record<string, unknown>): Promise<Record<string, any>> {
  return mutate('/api/apps/customer-crm/customers', 'POST', { values })
}

export function createDemoProduct(values:Record<string, unknown>): Promise<Record<string, any>> {
  return mutate('/api/apps/product-catalog/products', 'POST', { values })
}

export function refreshDemoJobs(): Promise<Record<string, any>> {
  return mutate('/api/apps/job-monitor/refresh', 'POST')
}

export interface MailProvider { id:string; name:string; type:string; address:string; status:string; color?:string }
export interface MailMessage { id:string; provider:string; folder:string; from:string; to:string; subject:string; preview:string; body:string; date:string; read:boolean; starred:boolean }
export function getMailProviders(): Promise<{count:number;items:MailProvider[]}> { return request('/api/mail/providers') }
export function getMailMessages(provider='all', folder='Inbox'): Promise<{count:number;items:MailMessage[]}> { return request(`/api/mail/messages?provider=${encodeURIComponent(provider)}&folder=${encodeURIComponent(folder)}`) }
export function sendMail(values:{provider:string;to:string;subject:string;body:string}): Promise<MailMessage> { return mutate('/api/mail/send','POST',values) }

export interface RagDocument { id:string; name:string; chunks?:number; chars:number; created_at:string }
export function getRagDocuments(): Promise<{count:number;items:RagDocument[]}> { return request('/api/rag/documents') }
export async function uploadRagDocuments(files:File[]): Promise<{count:number;items:RagDocument[]}> {
  const body = new FormData(); files.forEach(file => body.append('files', file))
  const response = await fetch('/api/rag/documents',{method:'POST',body})
  if (!response.ok) throw new Error(`Upload failed: ${response.status} ${await response.text()}`)
  return response.json()
}
export function queryRag(values:{question:string;model:string|null;top_k:number}): Promise<{answer:string;sources:{name:string;excerpt:string}[];model:string}> { return mutate('/api/rag/query','POST',values) }

export function runResearch(values:{prompt:string;model:string|null}): Promise<{result:string;model:string}> { return mutate('/api/ai-demos/research','POST',values) }
export function analyzeDocument(values:{prompt:string;model:string|null}): Promise<{result:string;model:string}> { return mutate('/api/ai-demos/document-intelligence','POST',values) }
export function analyzeData(values:{csv_text:string;question:string;model:string|null}): Promise<{result:string;model:string;profile:Record<string,unknown>}> { return mutate('/api/ai-demos/data-analyst','POST',values) }
export function runAgentWorkflow(values:{objective:string;model:string|null}): Promise<{plan:string;execution:string;model:string}> { return mutate('/api/ai-demos/agent-workflow','POST',values) }

// Async AI demo job factories -----------------------------------------------------
import type { AIJobSnapshot } from './modules/async-ai/types'
export async function createRagJob(values:{question:string;model:string|null;top_k:number}):Promise<{job:AIJobSnapshot;sources:{name:string;excerpt:string}[]}>{ return mutate('/api/rag/jobs','POST',values) }
export async function createResearchJob(values:{prompt:string;model:string|null}):Promise<AIJobSnapshot>{ return mutate('/api/ai-demos/research/jobs','POST',values) }
export async function createDocumentIntelligenceJob(values:{prompt:string;model:string|null}):Promise<AIJobSnapshot>{ return mutate('/api/ai-demos/document-intelligence/jobs','POST',values) }
export async function createDataAnalystJob(values:{csv_text:string;question:string;model:string|null}):Promise<{job:AIJobSnapshot;profile:Record<string,unknown>}>{ return mutate('/api/ai-demos/data-analyst/jobs','POST',values) }
export async function createAgentWorkflowJob(values:{objective:string;model:string|null}):Promise<AIJobSnapshot>{ return mutate('/api/ai-demos/agent-workflow/jobs','POST',values) }

export interface AIProviderAdmin {
  id: string
  name: string
  type: string
  base_url: string
  status: string
  model_count: number
  api_key_configured: boolean
  config_path?: string
}
export interface AIModelAdmin {
  provider: 'ollama' | 'nvidia'
  provider_name: string
  id: string
  model: string
  installed: boolean
  pullable: boolean
  size?: number | null
  modified_at?: string | null
  base_url?: string | null
  default?: boolean
  status: 'OK' | 'NO APIKEY' | 'NO NAME' | 'NO URL'
  capabilities?: Record<string, boolean>
}
export function getAIProviders(): Promise<{count:number;items:AIProviderAdmin[]}> { return request('/api/ai/providers') }
export function getAIModels(): Promise<{count:number;items:AIModelAdmin[]}> { return request('/api/ai/models') }
export interface AIModelPreflight { provider:string; model:string; status:'OK'|'WARN'|'OOM RISK'|'UNKNOWN'; reason:string; remote?:boolean; model_size_bytes?:number|null; estimated_required_bytes?:number|null; available_bytes?:number|null; headroom_bytes?:number|null; memory_source?:string; already_loaded?:boolean; loaded_models_bytes?:number|null; quantization_level?:string|null; parameter_size?:string|null }
export function getAIModelPreflight(provider:string, model:string): Promise<AIModelPreflight> { return request(`/api/ai/models/preflight?provider=${encodeURIComponent(provider)}&model=${encodeURIComponent(model)}`) }
export function createAIModelJob(values:{provider:string;model:string;prompt:string;action:'check'|'prompt'}): Promise<AIJobSnapshot> { return mutate('/api/ai/models/jobs','POST',values) }
export function checkAIModel(values:{provider:string;model:string}): Promise<{ok:boolean;provider:string;model:string;response:string}> { return mutate('/api/ai/models/check','POST',{...values,prompt:'Reply with OK only.'}) }
export function promptAIModel(values:{provider:string;model:string;prompt:string}): Promise<{provider:string;model:string;response:string}> { return mutate('/api/ai/models/prompt','POST',values) }
export function checkAIProvider(provider:string): Promise<{ok:boolean;provider:string;message:string}> { return mutate(`/api/ai/providers/${encodeURIComponent(provider)}/check`,'POST') }
