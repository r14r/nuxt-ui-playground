<script setup lang="ts">
import { computed } from 'vue'
import type { AIJobSnapshot } from '../modules/async-ai/types'
const props=defineProps<{job:AIJobSnapshot|null; compact?:boolean; plain?:boolean}>()
const phaseLabels:Record<string,string>={queued:'Queued',model_loading:'Loading model',prompt_processing:'Processing prompt',generating:'Generating',finalizing:'Finalizing',completed:'Completed',failed:'Failed',cancelled:'Cancelled'}
const phaseLabel=computed(()=>props.job ? (phaseLabels[props.job.phase] || props.job.phase) : 'Idle')
const eta=computed(()=>{const j=props.job;if(!j||j.status==='completed')return j?.status==='completed'?'Done':null; const l=j.estimated_remaining_seconds_low,h=j.estimated_remaining_seconds_high; return l!=null&&h!=null?`~${l}–${h}s remaining`:'Learning ETA…'})
const color=computed(()=>props.job?.status==='failed'?'error':props.job?.status==='completed'?'success':props.job?.status==='cancelled'?'neutral':'primary')
</script>
<template>
  <div v-if="job" :class="plain ? 'py-3' : 'rounded-xl border border-default bg-elevated/40 p-3'">
    <div class="flex flex-wrap items-center gap-2">
      <UBadge :color="color" variant="soft"><span v-if="job.status==='running'" class="mr-1 inline-block size-1.5 animate-pulse rounded-full bg-current"/>{{ phaseLabel }}</UBadge>
      <span class="text-xs text-muted">{{ job.model }}</span><span class="text-xs text-muted">{{ job.elapsed_seconds.toFixed(1) }}s</span>
      <span v-if="eta" class="text-xs text-muted">{{ eta }}</span>
    </div>
    <UProgress v-if="['queued','running'].includes(job.status)" class="mt-2" />
    <div v-if="!compact" class="mt-2 grid grid-cols-2 gap-x-4 gap-y-1 text-xs text-muted sm:grid-cols-4">
      <span>Chunks: <b class="text-default">{{ job.chunks }}</b></span>
      <span>Tokens: <b class="text-default">{{ job.generated_tokens }}</b></span>
      <span>Speed: <b class="text-default">{{ job.tokens_per_second ? `${job.tokens_per_second.toFixed(1)} tok/s` : '—' }}</b></span>
      <span>Prompt: <b class="text-default">{{ job.prompt_tokens ?? '—' }}</b></span>
    </div>
    <div v-if="job.error" class="mt-2 text-xs text-error">{{ job.error }}</div>
  </div>
</template>
