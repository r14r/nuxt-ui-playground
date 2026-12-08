import { computed, ref } from 'vue'
import { cancelAIJob, createAIJob, streamAIJob } from './api'
import type { AIJobEvent, AIJobSnapshot, CreateAIJobInput } from './types'

export function useAsyncAIJob() {
  const job = ref<AIJobSnapshot | null>(null)
  const chunks = ref<AIJobEvent[]>([])
  const error = ref('')
  const controller = ref<AbortController | null>(null)
  const running = computed(() => !!job.value && ['queued','running'].includes(job.value.status))

  async function start(input: CreateAIJobInput, createFn: ((input: CreateAIJobInput) => Promise<AIJobSnapshot>) = createAIJob) {
    if (running.value) await cancel()
    error.value=''; chunks.value=[]; job.value=await createFn(input)
    controller.value = new AbortController()
    try {
      await streamAIJob(job.value.id, async event => {
        if (event.snapshot) job.value = event.snapshot
        if (event.type === 'chunk') chunks.value.push(event)
        if (event.type === 'error') error.value = event.error || event.snapshot?.error || 'AI job failed'
      }, controller.value.signal)
    } catch (e) {
      if ((e as Error).name !== 'AbortError') error.value = e instanceof Error ? e.message : String(e)
    } finally { controller.value=null }
    return job.value
  }

  async function attach(snapshot: AIJobSnapshot) {
    job.value=snapshot; error.value=''; chunks.value=[]; controller.value=new AbortController()
    try {
      await streamAIJob(snapshot.id, event => {
        if(event.snapshot) job.value=event.snapshot
        if(event.type==='chunk') chunks.value.push(event)
        if(event.type==='error') error.value=event.error || event.snapshot?.error || 'AI job failed'
      }, controller.value.signal)
    } finally { controller.value=null }
    return job.value
  }

  async function cancel() {
    if (!job.value || !running.value) return
    await cancelAIJob(job.value.id).catch(()=>undefined)
    controller.value?.abort(); controller.value=null
  }

  function reset() { controller.value?.abort(); controller.value=null; job.value=null; chunks.value=[]; error.value='' }
  return { job, chunks, error, running, start, attach, cancel, reset }
}
