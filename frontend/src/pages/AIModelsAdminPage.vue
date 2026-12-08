<script setup lang="ts">
import { computed, h, onMounted, ref, resolveComponent } from 'vue'
import { createAIModelJob, getAIModelPreflight, getAIModels, pullOllamaModel, type AIModelAdmin, type AIModelPreflight } from '../api'
import AIJobProgressModal from '../components/AIJobProgressModal.vue'
import { useAsyncAIJob } from '../modules/async-ai/useAsyncAIJob'

const UBadge = resolveComponent('UBadge')
const models = ref<AIModelAdmin[]>([])
const loading = ref(true)
const action = ref('')
const loadError = ref('')
const pullName = ref('')
const provider = ref('all')
const providers = [
  { label: 'All providers', value: 'all' },
  { label: 'Ollama', value: 'ollama' },
  { label: 'NVIDIA', value: 'nvidia' },
]
const filtered = computed(() => provider.value === 'all' ? models.value : models.value.filter(m => m.provider === provider.value))

const selectedModel = ref<AIModelAdmin | null>(null)
const modalOpen = ref(false)
const modalMode = ref<'check' | 'prompt'>('prompt')
const modalPrompt = ref('Explain in one sentence what this model can help with.')
const { job, error: jobError, running, start, cancel, reset } = useAsyncAIJob()
const preflight = ref<AIModelPreflight | null>(null)
const preflightLoading = ref(false)
const pendingRun = ref(false)

const columns = [
  { accessorKey: 'provider_name', header: 'Provider' },
  { id: 'type', header: 'Type', cell: ({ row }: any) => h(UBadge, { variant: 'soft', color: 'neutral' }, () => row.original.provider === 'nvidia' ? 'openai-compatible' : 'ollama') },
  { accessorKey: 'model', header: 'Model' },
  { id: 'status', header: 'Status', cell: ({ row }: any) => h(UBadge, { variant: 'soft', color: row.original.status === 'OK' ? 'success' : 'warning' }, () => row.original.status) },
  { id: 'default', header: 'Default', cell: ({ row }: any) => row.original.default ? h(UBadge, { color: 'success', variant: 'soft' }, () => 'Default') : '—' },
  { id: 'actions', header: 'Actions' },
]

async function refresh() {
  loading.value = true
  loadError.value = ''
  try { models.value = (await getAIModels()).items }
  catch (e) { loadError.value = e instanceof Error ? e.message : 'Unable to load models' }
  finally { loading.value = false }
}

async function loadPreflight(model: AIModelAdmin) {
  preflightLoading.value = true
  try { preflight.value = await getAIModelPreflight(model.provider, model.id) }
  catch (e) { preflight.value = { provider: model.provider, model: model.id, status: 'UNKNOWN', reason: e instanceof Error ? e.message : 'Preflight failed' } }
  finally { preflightLoading.value = false }
}

async function executeModelJob(mode: 'check' | 'prompt', promptText: string, force = false) {
  const model = selectedModel.value
  if (!model || model.status !== 'OK') return
  const text = mode === 'check' ? 'Reply with OK only.' : promptText.trim()
  if (!text) return
  modalPrompt.value = text
  await loadPreflight(model)
  if (!force && preflight.value?.status === 'OOM RISK') { pendingRun.value = true; return }
  pendingRun.value = false
  await start(
    { message: text, model: model.id, task_type: `model-${mode}` },
    () => createAIModelJob({ provider: model.provider, model: model.id, prompt: text, action: mode }),
  )
}

async function openCheck(model: AIModelAdmin) {
  selectedModel.value = model
  modalMode.value = 'check'
  modalPrompt.value = 'Reply with OK only.'
  reset()
  preflight.value = null
  pendingRun.value = false
  modalOpen.value = true
  await executeModelJob('check', modalPrompt.value)
}

function openPrompt(model: AIModelAdmin) {
  selectedModel.value = model
  modalMode.value = 'prompt'
  modalPrompt.value = 'Explain in one sentence what this model can help with.'
  reset()
  preflight.value = null
  pendingRun.value = false
  modalOpen.value = true
  void loadPreflight(model)
}

async function runFromModal(promptText: string) {
  await executeModelJob(modalMode.value, promptText)
}
async function runAnyway() {
  await executeModelJob(modalMode.value, modalPrompt.value, true)
}

async function pull() {
  if (!pullName.value.trim()) return
  action.value = 'pull'
  loadError.value = ''
  try {
    await pullOllamaModel(pullName.value.trim())
    pullName.value = ''
    await refresh()
  } catch (e) {
    loadError.value = e instanceof Error ? e.message : 'Pull failed'
  } finally { action.value = '' }
}

onMounted(refresh)
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-start justify-between gap-4">
      <UPageHeader title="Models" description="Models from all AI providers: inspect status, check connectivity and run asynchronous test prompts." />
      <div class="flex items-center gap-3">
        <USelect v-model="provider" :items="providers" class="w-64" />
        <UButton icon="i-lucide-refresh-cw" label="Reload models" variant="outline" color="neutral" :loading="loading" @click="refresh" />
      </div>
    </div>

    <UAlert v-if="loadError" color="error" title="Model action failed" :description="loadError" />
    <UAlert v-if="jobError && !modalOpen" color="error" title="Async model job failed" :description="jobError" />

    <div class="max-w-2xl space-y-3">
      <h2 class="font-semibold">Pull Ollama model</h2>
      <div class="flex gap-2">
        <UInput v-model="pullName" placeholder="llama3.2:3b" class="w-full" />
        <UButton label="Pull / install" icon="i-lucide-download" :loading="action === 'pull'" @click="pull" />
      </div>
    </div>

    <UTable :data="filtered" :columns="columns" class="w-full">
      <template #actions-cell="{ row }">
        <div class="flex items-center justify-end gap-1">
          <UTooltip text="Check model asynchronously">
            <UButton
              icon="i-lucide-circle-check"
              size="sm"
              color="neutral"
              variant="ghost"
              :disabled="row.original.status !== 'OK' || running"
              @click="openCheck(row.original)"
            />
          </UTooltip>
          <UTooltip text="Run asynchronous test prompt">
            <UButton
              icon="i-lucide-message-square-code"
              size="sm"
              color="primary"
              variant="ghost"
              :disabled="row.original.status !== 'OK' || running"
              @click="openPrompt(row.original)"
            />
          </UTooltip>
        </div>
      </template>
    </UTable>

    <AIJobProgressModal
      v-model:open="modalOpen"
      v-model:prompt="modalPrompt"
      :job="job"
      :title="selectedModel ? `${selectedModel.provider_name} · ${selectedModel.model}` : 'Model job'"
      show-prompt
      :prompt-readonly="modalMode === 'check'"
      :run-label="modalMode === 'check' ? 'Run check again' : 'Run prompt'"
      :run-disabled="!selectedModel || selectedModel.status !== 'OK'"
      :preflight="preflight"
      :preflight-loading="preflightLoading"
      :run-blocked="pendingRun"
      @run="runFromModal"
      @run-anyway="runAnyway"
      @cancel="cancel"
    />
  </div>
</template>
