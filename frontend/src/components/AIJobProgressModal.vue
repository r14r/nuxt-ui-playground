<script setup lang="ts">
import { computed } from 'vue'
import type { AIJobSnapshot } from '../modules/async-ai/types'
import type { AIModelPreflight } from '../api'
import AIJobStatusCard from './AIJobStatusCard.vue'
import MarkdownText from './MarkdownText.vue'

const props = withDefaults(defineProps<{
  open: boolean
  job: AIJobSnapshot | null
  title?: string
  prompt?: string
  showPrompt?: boolean
  promptReadonly?: boolean
  runLabel?: string
  runDisabled?: boolean
  showOutput?: boolean
  preflight?: AIModelPreflight | null
  preflightLoading?: boolean
  runBlocked?: boolean
}>(), {
  showPrompt: false,
  promptReadonly: false,
  runLabel: 'Run prompt',
  runDisabled: false,
  showOutput: true,
  preflightLoading: false,
  runBlocked: false,
})

const emit = defineEmits<{
  'update:open': [boolean]
  'update:prompt': [string]
  cancel: []
  run: [string]
  'run-anyway': []
}>()

function fmtBytes(value?: number | null) { if (!value && value !== 0) return '—'; const units=['B','KB','MB','GB','TB']; let v=value, i=0; while(v>=1024&&i<units.length-1){v/=1024;i++} return `${v.toFixed(i>=3?1:0)} ${units[i]}` }
const running = computed(() => !!props.job && ['queued', 'running'].includes(props.job.status))
const phases = ['model_loading', 'prompt_processing', 'generating', 'completed'] as const
const phaseIndex = computed(() => {
  if (!props.job) return -1
  if (props.job.status === 'completed') return phases.length - 1
  return phases.indexOf(props.job.phase as typeof phases[number])
})
const phaseLabels: Record<string, string> = {
  model_loading: 'Connect / load model',
  prompt_processing: 'Process prompt',
  generating: 'Generate response',
  completed: 'Completed',
}
function phaseState(index: number) {
  if (!props.job) return 'pending'
  if (props.job.status === 'failed' || props.job.status === 'cancelled') return index <= phaseIndex.value ? 'done' : 'pending'
  if (index < phaseIndex.value || props.job.status === 'completed') return 'done'
  if (index === phaseIndex.value) return 'active'
  return 'pending'
}
</script>

<template>
  <UModal
    :open="open"
    :title="title || 'AI job progress'"
    description="Live status, prompt, execution steps and response for the asynchronous model request."
    @update:open="emit('update:open', $event)"
  >
    <template #body>
      <div class="space-y-5">
        <div v-if="showPrompt" class="space-y-2">
          <div class="flex items-center justify-between gap-3">
            <h3 class="font-medium">Prompt</h3>
            <UBadge v-if="job?.provider" color="neutral" variant="soft">{{ job.provider }}</UBadge>
          </div>
          <UTextarea
            :model-value="prompt ?? job?.prompt ?? ''"
            :rows="5"
            class="w-full"
            :readonly="promptReadonly"
            @update:model-value="emit('update:prompt', String($event ?? ''))"
          />
          <div class="flex justify-end">
            <UButton
              :label="runLabel"
              icon="i-lucide-play"
              :loading="running"
              :disabled="runDisabled || running || !(prompt ?? job?.prompt ?? '').trim()"
              @click="emit('run', prompt ?? job?.prompt ?? '')"
            />
          </div>
        </div>

        <div v-if="preflight || preflightLoading" class="space-y-2 border-t border-default pt-4">
          <div class="flex items-center justify-between gap-3"><h3 class="font-medium">Memory preflight</h3><UBadge v-if="preflight" :color="preflight.status === 'OK' ? 'success' : preflight.status === 'WARN' || preflight.status === 'UNKNOWN' ? 'warning' : 'error'" variant="soft">{{ preflight.status }}</UBadge></div>
          <div v-if="preflightLoading" class="flex items-center gap-2 text-sm text-muted"><UIcon name="i-lucide-loader-circle" class="size-4 animate-spin"/>Checking model and available memory…</div>
          <template v-else-if="preflight">
            <p class="text-sm text-muted">{{ preflight.reason }}</p>
            <div v-if="!preflight.remote" class="grid gap-3 sm:grid-cols-2 text-sm">
              <div><div class="text-xs text-muted">Model size</div><div class="font-medium">{{ fmtBytes(preflight.model_size_bytes) }}</div></div>
              <div><div class="text-xs text-muted">Estimated required</div><div class="font-medium">{{ fmtBytes(preflight.estimated_required_bytes) }}</div></div>
              <div><div class="text-xs text-muted">Available now</div><div class="font-medium">{{ fmtBytes(preflight.available_bytes) }}</div></div>
              <div><div class="text-xs text-muted">Headroom</div><div class="font-medium">{{ fmtBytes(preflight.headroom_bytes) }}</div></div>
            </div>
            <UAlert v-if="runBlocked" color="error" title="High memory risk" description="The model is likely to be killed while loading. The request was not started automatically." />
            <div v-if="runBlocked" class="flex justify-end"><UButton color="warning" variant="soft" icon="i-lucide-triangle-alert" label="Run anyway" @click="emit('run-anyway')" /></div>
          </template>
        </div>

        <AIJobStatusCard :job="job" />

        <div class="space-y-2">
          <h3 class="font-medium">Execution steps</h3>
          <div class="grid gap-2 sm:grid-cols-4">
            <div
              v-for="(phase, index) in phases"
              :key="phase"
              class="flex items-center gap-2 border-l-2 py-1 pl-3 text-sm"
              :class="phaseState(index) === 'active' ? 'border-primary text-default' : phaseState(index) === 'done' ? 'border-success text-muted' : 'border-default text-muted'"
            >
              <UIcon
                :name="phaseState(index) === 'done' ? 'i-lucide-circle-check' : phaseState(index) === 'active' ? 'i-lucide-loader-circle' : 'i-lucide-circle'"
                class="size-4 shrink-0"
                :class="{ 'animate-spin': phaseState(index) === 'active' }"
              />
              <span>{{ phaseLabels[phase] }}</span>
            </div>
          </div>
        </div>

        <div v-if="job" class="grid gap-3 sm:grid-cols-2">
          <div><div class="text-xs text-muted">Task type</div><div class="mt-1 font-medium">{{ job.task_type }}</div></div>
          <div><div class="text-xs text-muted">Job ID</div><div class="mt-1 break-all font-mono text-xs">{{ job.id }}</div></div>
          <div><div class="text-xs text-muted">First token</div><div class="mt-1 font-medium">{{ job.first_token_at ? 'received' : 'waiting' }}</div></div>
          <div><div class="text-xs text-muted">Last chunk</div><div class="mt-1 font-medium">{{ job.last_chunk_at || '—' }}</div></div>
        </div>

        <div v-if="showOutput && job?.output" class="space-y-2">
          <h3 class="font-medium">Response</h3>
          <div class="max-h-80 overflow-y-auto border-t border-default pt-3">
            <MarkdownText :content="job.output" />
          </div>
        </div>
      </div>
    </template>

    <template #footer>
      <div class="flex w-full justify-between">
        <UButton color="neutral" variant="ghost" label="Close" @click="emit('update:open', false)" />
        <UButton v-if="running" color="error" variant="soft" icon="i-lucide-square" label="Stop" @click="emit('cancel')" />
      </div>
    </template>
  </UModal>
</template>
