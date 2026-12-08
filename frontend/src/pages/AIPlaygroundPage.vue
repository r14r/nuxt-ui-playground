<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { getChatConfig, type ChatMessage } from '../api'
import AIJobStatusCard from '../components/AIJobStatusCard.vue'
import MarkdownText from '../components/MarkdownText.vue'
import AIJobProgressModal from '../components/AIJobProgressModal.vue'
import { useAsyncAIJob } from '../modules/async-ai/useAsyncAIJob'

type Turn={id:string;question:string;answer:string;jobId:string}
const models=ref<string[]>([]);const model=ref<string|undefined>(undefined);const prompt=ref('');const turns=ref<Turn[]>([]);const progressOpen=ref(false);const currentTurn=ref<Turn|null>(null)
const {job,chunks,error,running,start,cancel}=useAsyncAIJob()
const history=computed<ChatMessage[]>(()=>turns.value.flatMap(t=>[{role:'user' as const,content:t.question},{role:'assistant' as const,content:t.answer}]))
watch(job,j=>{if(currentTurn.value&&j)currentTurn.value.answer=j.output})
async function send(){const q=prompt.value.trim();if(!q||!model.value||running.value)return;const previous=[...history.value];const turn={id:crypto.randomUUID(),question:q,answer:'',jobId:''};turns.value.push(turn);currentTurn.value=turn;prompt.value='';const done=await start({message:q,model:model.value,messages:previous,system_prompt:'Respond in well-structured Markdown. Use headings, lists, code fences, tables, and emphasis when they improve readability.',task_type:'playground'});if(done){turn.jobId=done.id;turn.answer=done.output}}
function clear(){turns.value=[]}
onMounted(async()=>{const c=await getChatConfig();models.value=c.models;model.value=c.default_model ?? undefined})
</script>
<template><div class="mx-auto max-w-4xl space-y-6"><UPageHeader title="AI Playground" description="Asynchronous Ollama chat with live chunks, status, runtime metrics and adaptive ETA."/>
<UCard><div class="flex items-end gap-3"><UFormField label="Model" class="min-w-0 flex-1"><USelect v-model="model" :items="models" class="w-full"/></UFormField><div class="flex shrink-0 gap-2"><UButton color="neutral" variant="outline" icon="i-lucide-chart-no-axes-column-increasing" label="Progress" :disabled="!job" @click="progressOpen=true"/><UButton color="neutral" variant="ghost" icon="i-lucide-eraser" label="Clear" :disabled="running" @click="clear"/></div></div></UCard>
<UAlert v-if="error" color="error" title="AI job failed" :description="error || undefined"/>
<div v-if="!turns.length" class="py-14 text-center text-muted">Ask a question to start an asynchronous Ollama job.</div>
<div v-for="turn in turns" :key="turn.id" class="space-y-3">
  <div class="py-3"><div class="mb-1 text-xs font-semibold text-muted">Question</div><div class="whitespace-pre-wrap">{{ turn.question }}</div></div>
  <div class="rounded-2xl border border-default p-4"><div class="mb-1 text-xs font-semibold text-muted">Answer</div><MarkdownText v-if="turn.answer" :content="turn.answer" class="min-h-6"/><div v-else-if="currentTurn?.id===turn.id && running" class="min-h-6 text-muted">…</div></div>
</div>
<form class="rounded-2xl border border-default bg-default p-3" @submit.prevent="send"><UTextarea v-model="prompt" :rows="3" placeholder="Ask Ollama…" class="w-full" @keydown.enter.exact.prevent="send"/><div class="mt-2 flex items-center justify-between"><div class="text-xs text-muted">{{ job?.chunks || 0 }} chunks received</div><div class="flex gap-2"><UButton v-if="running" color="error" variant="soft" icon="i-lucide-square" label="Stop" @click="cancel"/><UButton v-else type="submit" icon="i-lucide-send" label="Send async" :disabled="!prompt.trim()||!model"/></div></div></form>
<AIJobProgressModal v-model:open="progressOpen" :job="job" title="Playground job progress" @cancel="cancel"/>
<div v-if="running && job" class="fixed inset-x-0 bottom-0 z-50 border-t border-default bg-default/95 px-4 py-3 shadow-lg backdrop-blur"><div class="mx-auto max-w-4xl"><AIJobStatusCard :job="job" plain compact/></div></div>
<div v-if="running" class="h-24" aria-hidden="true"/>
</div></template>
