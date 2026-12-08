<script setup lang="ts">
import { onMounted, ref, watch } from 'vue'
import { getChatConfig } from '../api'
import AIJobStatusCard from './AIJobStatusCard.vue'
import AIJobProgressModal from './AIJobProgressModal.vue'
import { useAsyncAIJob } from '../modules/async-ai/useAsyncAIJob'
const text=ref('Explain Nuxt UI in one short paragraph.');const models=ref<string[]>([]);const model=ref<string|undefined>(undefined);const answer=ref('');const open=ref(false);const {job,running,start,cancel,error}=useAsyncAIJob();watch(job,j=>{if(j)answer.value=j.output})
async function run(){if(!text.value.trim()||!model.value)return;answer.value='';const done=await start({message:text.value,model:model.value,task_type:'ui-sample'});answer.value=done?.output||''}
onMounted(async()=>{const c=await getChatConfig();models.value=c.models;model.value=c.default_model ?? undefined})
</script>
<template><div class="space-y-3"><div class="flex gap-2"><UChatPrompt v-model="text" class="flex-1" placeholder="Ask Ollama..."/><UChatPromptSubmit :status="running?'streaming':'ready'" @click="run"/></div><div class="flex gap-2"><USelect v-model="model" :items="models" class="min-w-56"/><UButton size="sm" color="neutral" variant="outline" label="Progress" :disabled="!job" @click="open=true"/><UButton v-if="running" size="sm" color="error" variant="soft" label="Stop" @click="cancel"/></div><UAlert v-if="error" color="error" :description="error || undefined"/><AIJobStatusCard :job="job" compact/><div v-if="answer||running" class="rounded-lg border border-default p-3 whitespace-pre-wrap">{{answer||'…'}}</div><AIJobProgressModal v-model:open="open" :job="job" title="UI sample prompt progress" @cancel="cancel"/></div></template>
