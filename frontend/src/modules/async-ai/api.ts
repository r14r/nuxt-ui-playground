import type { AIJobEvent, AIJobSnapshot, CreateAIJobInput } from './types'

async function checkedJson<T>(response: Response): Promise<T> {
  if (!response.ok) {
    let detail = `${response.status} ${response.statusText}`
    try { const body = await response.json(); detail = body?.detail || detail } catch {}
    throw new Error(detail)
  }
  return response.json() as Promise<T>
}

export async function createAIJob(input: CreateAIJobInput): Promise<AIJobSnapshot> {
  return checkedJson(await fetch('/api/ai/jobs', {
    method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(input),
  }))
}

export async function getAIJob(id: string): Promise<AIJobSnapshot> {
  return checkedJson(await fetch(`/api/ai/jobs/${encodeURIComponent(id)}`))
}

export async function cancelAIJob(id: string): Promise<void> {
  await checkedJson(await fetch(`/api/ai/jobs/${encodeURIComponent(id)}/cancel`, {method:'POST'}))
}

export async function streamAIJob(id: string, onEvent: (event: AIJobEvent) => void | Promise<void>, signal?: AbortSignal): Promise<void> {
  const response = await fetch(`/api/ai/jobs/${encodeURIComponent(id)}/stream`, {
    headers: {'Accept':'application/x-ndjson'}, signal,
  })
  if (!response.ok) throw new Error(`Job stream failed: ${response.status} ${await response.text()}`)
  if (!response.body) throw new Error('Job stream has no body')
  const reader = response.body.getReader(); const decoder = new TextDecoder(); let buffer = ''
  const dispatch = async (line: string) => { const raw=line.trim(); if(raw) await onEvent(JSON.parse(raw) as AIJobEvent) }
  while (true) {
    const {value, done}=await reader.read(); if(done) break
    buffer += decoder.decode(value,{stream:true}); const lines=buffer.split(/\r?\n/); buffer=lines.pop() || ''
    for (const line of lines) await dispatch(line)
  }
  buffer += decoder.decode(); if(buffer.trim()) await dispatch(buffer)
}
