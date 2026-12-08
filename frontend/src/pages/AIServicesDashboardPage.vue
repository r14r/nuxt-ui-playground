<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { getAIServices } from '../api'
import type { AIService } from '../types'

const services = ref<AIService[]>([])
const loading = ref(true)
const error = ref('')

async function refresh() {
  loading.value = true
  error.value = ''
  try {
    const response = await getAIServices()
    services.value = response.items
  } catch (e) {
    error.value = e instanceof Error ? e.message : 'Unable to load AI services'
  } finally {
    loading.value = false
  }
}

onMounted(refresh)

function statusColor(status: string) {
  if (status === 'online' || status === 'completed') return 'success'
  if (status === 'pending' || status === 'unknown') return 'warning'
  return 'error'
}
</script>

<template>
  <div class="space-y-6">
    <div class="flex flex-wrap items-start justify-between gap-4">
      <UPageHeader title="AI Services Dashboard" description="Runtime status and launch points for the local AI stack." />
      <UButton icon="i-lucide-refresh-cw" label="Refresh" color="neutral" variant="outline" :loading="loading" @click="refresh" />
    </div>

    <UAlert v-if="error" color="error" title="Unable to query services" :description="error || undefined" />
    <USkeleton v-if="loading" class="h-40 w-full" />

    <div v-else class="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
      <UCard v-for="service in services" :key="service.slug">
        <div class="flex items-start justify-between gap-3">
          <div class="flex size-10 items-center justify-center rounded-lg bg-elevated">
            <UIcon :name="service.icon" class="size-5 text-primary" />
          </div>
          <UBadge :color="statusColor(service.status)" variant="soft">{{ service.status }}</UBadge>
        </div>
        <div class="mt-4 font-semibold">{{ service.name }}</div>
        <p class="mt-1 min-h-12 text-sm text-muted">{{ service.description }}</p>
        <p v-if="service.detail" class="mt-2 text-xs text-muted">{{ service.detail }}</p>
        <div class="mt-4 flex gap-2">
          <a v-if="service.public_url" :href="service.public_url" target="_blank" rel="noreferrer">
            <UButton size="sm" icon="i-lucide-external-link" label="Open" />
          </a>
          <RouterLink v-if="service.slug === 'ollama'" to="/ai/providers">
            <UButton size="sm" color="neutral" variant="outline" icon="i-lucide-settings" label="Providers" />
          </RouterLink>
        </div>
      </UCard>
    </div>

    <UCard>
      <template #header><h2 class="font-semibold">Architecture</h2></template>
      <div class="grid gap-3 text-sm md:grid-cols-3">
        <div class="rounded-lg border border-default p-4">
          <div class="font-medium">Model runtime</div>
          <div class="mt-1 text-muted">Ollama serves local models on port 11434. Ollama Init pulls the configured bootstrap models once.</div>
        </div>
        <div class="rounded-lg border border-default p-4">
          <div class="font-medium">Chat interfaces</div>
          <div class="mt-1 text-muted">Open WebUI and LibreChat both connect to the same Ollama service and therefore share its installed model catalog.</div>
        </div>
        <div class="rounded-lg border border-default p-4">
          <div class="font-medium">Application API</div>
          <div class="mt-1 text-muted">FastAPI exposes health and Ollama model administration to this Nuxt UI frontend.</div>
        </div>
      </div>
    </UCard>
  </div>
</template>
