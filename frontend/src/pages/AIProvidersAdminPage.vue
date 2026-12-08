<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { checkAIProvider, getAIProviders, type AIProviderAdmin } from '../api'
const items = ref<AIProviderAdmin[]>([])
const loading = ref(true); const checking = ref(''); const error = ref(''); const message = ref('')
async function refresh(){ loading.value=true; error.value=''; try{ items.value=(await getAIProviders()).items }catch(e){ error.value=e instanceof Error?e.message:'Unable to load providers' }finally{ loading.value=false } }
async function check(id:string){ checking.value=id; error.value=''; message.value=''; try{ message.value=(await checkAIProvider(id)).message; await refresh() }catch(e){ error.value=e instanceof Error?e.message:'Provider check failed' }finally{ checking.value='' } }
onMounted(refresh)
</script>
<template>
  <div class="space-y-6">
    <div class="flex items-start justify-between gap-4"><UPageHeader title="AI Providers" description="Provider configuration and connectivity for local Ollama and remote NVIDIA models."/><UButton icon="i-lucide-refresh-cw" label="Refresh" variant="outline" color="neutral" :loading="loading" @click="refresh"/></div>
    <UAlert v-if="error" color="error" title="Provider error" :description="error || undefined"/><UAlert v-if="message" color="success" title="Provider check" :description="message"/>
    <div class="grid gap-4 lg:grid-cols-2">
      <UCard v-for="provider in items" :key="provider.id">
        <template #header><div class="flex items-center justify-between"><div class="flex items-center gap-2"><UIcon :name="provider.id==='ollama'?'i-lucide-brain':'i-lucide-cloud'" class="size-5"/><h2 class="font-semibold">{{provider.name}}</h2></div><UBadge variant="soft">{{provider.status}}</UBadge></div></template>
        <dl class="grid gap-3 text-sm sm:grid-cols-2">
          <div><dt class="text-muted">Type</dt><dd>{{provider.type}}</dd></div><div><dt class="text-muted">Models</dt><dd>{{provider.model_count}}</dd></div>
          <div class="sm:col-span-2"><dt class="text-muted">Base URL</dt><dd class="break-all font-mono text-xs">{{provider.base_url}}</dd></div>
          <div v-if="provider.id==='nvidia'"><dt class="text-muted">API key</dt><dd><UBadge :color="provider.api_key_configured?'success':'warning'" variant="soft">{{provider.api_key_configured?'configured':'missing'}}</UBadge></dd></div>
          <div v-if="provider.config_path"><dt class="text-muted">Config</dt><dd class="font-mono text-xs">{{provider.config_path}}</dd></div>
        </dl>
        <template #footer><UButton size="sm" color="neutral" variant="outline" icon="i-lucide-activity" label="Check provider" :loading="checking===provider.id" @click="check(provider.id)"/></template>
      </UCard>
    </div>
  </div>
</template>
