<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { getApps, getCatalog } from '../api'
import type { DemoAppMeta } from '../types'
import { useAppTheme } from '../composables/useAppTheme'

const componentCount = ref(0)
const apps = ref<DemoAppMeta[]>([])
const { themes, activeTheme, setTheme } = useAppTheme()

onMounted(async () => {
  const [catalog, appCatalog] = await Promise.all([getCatalog(), getApps()])
  componentCount.value = catalog.count
  apps.value = appCatalog.items
})
</script>

<template>
  <div class="space-y-8">
    <UPageHeader title="Nuxt Lab" description="A runnable Vue 3 + Vite + Nuxt UI component catalog and demo application suite backed by FastAPI." />

    <UBadge color="success" variant="subtle">Nuxt UI 4.13.1 · Nuxt Lab 0.10.0</UBadge>
    <UPageGrid>
      <UPageCard title="Components" :description="`${componentCount} component routes grouped in the side navigation.`" icon="i-lucide-blocks" />
      <UPageCard title="Demo apps" :description="`${apps.length} API-backed applications demonstrating realistic UI compositions.`" icon="i-lucide-layout-dashboard" />
      <UPageCard title="Backend" description="FastAPI supplies catalog metadata plus application-specific datasets." icon="i-lucide-server" />
      <UPageCard title="Runtime" description="Frontend and backend start together with Docker Compose." icon="i-lucide-container" />
    </UPageGrid>

    <UCard>
      <template #header>
        <div>
          <h2 class="text-lg font-semibold">Demo applications</h2>
          <p class="text-sm text-muted">Use them as reference implementations for dashboards, AI tools and business applications.</p>
        </div>
      </template>
      <div class="grid gap-3 sm:grid-cols-2 xl:grid-cols-3">
        <RouterLink v-for="app in apps" :key="app.slug" :to="`/apps/${app.slug}`" class="rounded-lg border border-default p-4 transition hover:bg-elevated">
          <div class="mb-3 flex size-10 items-center justify-center rounded-lg bg-elevated">
            <UIcon :name="app.icon" class="size-5 text-primary" />
          </div>
          <div class="font-semibold">{{ app.name }}</div>
          <div class="mt-1 text-sm text-muted">{{ app.description }}</div>
          <UBadge class="mt-3" color="neutral" variant="soft">{{ app.category }}</UBadge>
        </RouterLink>
      </div>
    </UCard>

    <UCard>
      <template #header>
        <div>
          <h2 class="text-lg font-semibold">Themes</h2>
          <p class="text-sm text-muted">Switch application design tokens independently of light/dark mode.</p>
        </div>
      </template>
      <div class="grid gap-3 sm:grid-cols-2 xl:grid-cols-4">
        <button
          v-for="theme in themes"
          :key="theme.id"
          type="button"
          class="theme-preview-card"
          :class="{ 'theme-preview-card-active': activeTheme === theme.id }"
          @click="setTheme(theme.id)"
        >
          <span class="theme-preview-swatch" :style="{ backgroundColor: theme.swatch }" />
          <span class="text-left">
            <span class="block font-medium">{{ theme.label }}</span>
            <span class="block text-xs text-muted">{{ theme.description }}</span>
          </span>
        </button>
      </div>
    </UCard>
  </div>
</template>
