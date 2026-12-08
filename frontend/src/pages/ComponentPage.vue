<script setup lang="ts">
import { computed, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import { getComponent } from '../api'
import DemoRenderer from '../components/DemoRenderer.vue'
import type { ComponentDemo, ComponentDetail } from '../types'

const route = useRoute()
const item = ref<ComponentDetail | null>(null)
const error = ref('')
const liveDemoOpen = ref(false)
const activeDemo = ref<ComponentDemo | null>(null)

async function load() {
  try {
    error.value = ''
    liveDemoOpen.value = false
    item.value = await getComponent(String(route.params.slug))
    activeDemo.value = item.value.demos?.[0] || null
  } catch (e: any) {
    error.value = e.message
  }
}

const liveDemos = computed(() => (item.value?.demos || []).filter(demo => demo.runtime_status !== 'SOURCE ONLY'))
const demos = computed(() => item.value?.demos?.length ? item.value.demos : [])
const groupedDemos = computed(() => {
  const groups = new Map<string, ComponentDemo[]>()
  for (const demo of demos.value) groups.set(demo.section || 'Examples', [...(groups.get(demo.section || 'Examples') || []), demo])
  return [...groups.entries()].map(([section, items]) => ({ section, items }))
})

function openDemo(demo: ComponentDemo) {
  activeDemo.value = demo
  liveDemoOpen.value = true
}

onMounted(load)
watch(() => route.params.slug, load)
</script>

<template>
  <div v-if="item" class="space-y-8">
    <div class="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
      <div>
        <div class="mb-2 flex flex-wrap items-center gap-2">
          <UBadge variant="soft">{{ item.category }}</UBadge>
          <UKbd>{{ item.component }}</UKbd>
          <UBadge color="success" variant="subtle">{{ demos.length }} documentation example{{ demos.length === 1 ? '' : 's' }}</UBadge>
        </div>
        <h1 class="text-3xl font-semibold tracking-tight">{{ item.name }}</h1>
        <p class="mt-2 text-muted">{{ item.description }}</p>
      </div>

      <div class="flex flex-wrap gap-2">
        <UButton v-if="liveDemos[0]" icon="i-lucide-play" label="LiveDemo" @click="openDemo(liveDemos[0])" />
        <UButton :to="item.docs_url" target="_blank" color="neutral" variant="outline" icon="i-lucide-book-open" label="Documentation" />
        <UButton :to="item.github_url" target="_blank" color="neutral" variant="outline" icon="i-lucide-github" label="GitHub Source" />
      </div>
    </div>

    <UAlert v-if="demos.length > 1" color="success" variant="subtle" icon="i-lucide-layers-3" :title="`${demos.length} documentation demos available`" description="Nuxt Lab renders every discovered component-example/component-code entry from the Nuxt UI v4 documentation instead of collapsing the component to a single sample." />

    <div class="grid min-w-0 gap-8 xl:grid-cols-[minmax(0,1fr)_16rem]">
      <div class="min-w-0 space-y-8">
    <section v-for="group in groupedDemos" :key="group.section" class="space-y-4">
      <div class="flex items-center gap-3">
        <h2 class="text-xl font-semibold">{{ group.section }}</h2>
        <UBadge color="neutral" variant="soft">{{ group.items.length }}</UBadge>
      </div>

      <UCard v-for="demo in group.items" :id="demo.id" :key="demo.id">
        <template #header>
          <div class="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
            <div>
              <div class="flex flex-wrap items-center gap-2">
                <div class="font-medium">{{ demo.title }}</div>
                <UBadge v-if="demo.runtime_status === 'SOURCE BACKED'" color="success" variant="subtle" size="sm">Source backed</UBadge>
                <UBadge v-else-if="demo.runtime_status" color="warning" variant="subtle" size="sm">{{ demo.runtime_status }}</UBadge>
              </div>
              <div class="mt-1 text-sm text-muted">{{ demo.description }}</div>
            </div>
            <div class="flex shrink-0 flex-wrap gap-2">
              <UButton v-if="demo.runtime_status !== 'SOURCE ONLY'" size="sm" icon="i-lucide-maximize-2" variant="soft" @click="openDemo(demo)">LiveDemo</UButton>
              <UButton v-if="demo.docs_url" size="sm" :to="demo.docs_url" target="_blank" icon="i-lucide-book-open" color="neutral" variant="ghost">Docs</UButton>
              <UButton v-if="demo.source_url" size="sm" :to="demo.source_url" target="_blank" icon="i-lucide-github" color="neutral" variant="ghost">Example source</UButton>
            </div>
          </div>
        </template>

        <UAlert v-if="demo.runtime_status === 'ADAPTER REQUIRED' || demo.runtime_status === 'SOURCE UNAVAILABLE'" color="warning" variant="subtle" title="Standalone Vue adapter needed" :description="(demo.adapter_reasons || []).join(', ') || 'The original source is not a standalone runnable example. Showing the Nuxt Lab fallback below.'" class="mb-4" />
        <DemoRenderer v-if="demo.runtime_status !== 'SOURCE ONLY'" :name="item.name" :slug="item.slug" :demo="demo.id" :source-backed="demo.runtime_status === 'SOURCE BACKED'" :data="item.data" :metadata="demo" />

        <template #footer>
          <details>
            <summary class="cursor-pointer text-sm font-medium">Example source</summary>
            <pre class="mt-3 overflow-x-auto whitespace-pre rounded-lg bg-elevated p-4 text-sm"><code>{{ demo.source_code }}</code></pre>
          </details>
        </template>
      </UCard>
    </section>

    <div class="grid gap-4 md:grid-cols-2">
      <UCard>
        <template #header><div class="font-medium">Official documentation</div></template>
        <p class="mb-3 break-all text-sm text-muted">{{ item.docs_url }}</p>
        <UButton :to="item.docs_url" target="_blank" icon="i-lucide-external-link" variant="outline">Open docs</UButton>
      </UCard>
      <UCard>
        <template #header><div class="font-medium">Nuxt UI v4 source</div></template>
        <p class="mb-3 break-all text-sm text-muted">{{ item.github_url }}</p>
        <UButton :to="item.github_url" target="_blank" icon="i-lucide-github" variant="outline">Open GitHub</UButton>
      </UCard>
    </div>

    <UAccordion :items="[{ label: 'Backend payload', content: JSON.stringify(item.data, null, 2) }]" />
      </div>

      <aside v-if="demos.length > 1" class="hidden xl:block">
        <div class="sticky top-20 max-h-[calc(100vh-7rem)] overflow-y-auto border-l border-default pl-5">
          <div class="mb-3 text-sm font-semibold">On this page</div>
          <div v-for="group in groupedDemos" :key="`toc-${group.section}`" class="mb-4">
            <div class="mb-1 text-xs font-semibold uppercase tracking-wide text-muted">{{ group.section }}</div>
            <nav class="space-y-1">
              <a v-for="demo in group.items" :key="`toc-${demo.id}`" :href="`#${demo.id}`" class="block truncate py-1 text-sm text-muted hover:text-primary" :title="demo.title">{{ demo.title }}</a>
            </nav>
          </div>
        </div>
      </aside>
    </div>

    <UModal v-model:open="liveDemoOpen" :title="`${item.name} – ${activeDemo?.title || 'LiveDemo'}`" description="Isolated interactive Nuxt UI component demo" :ui="{ content: 'sm:max-w-6xl' }">
      <template #body>
        <div class="min-h-64 rounded-lg border border-default bg-default p-6">
          <DemoRenderer v-if="activeDemo" :name="item.name" :slug="item.slug" :demo="activeDemo.id" :source-backed="activeDemo.runtime_status === 'SOURCE BACKED'" :data="item.data" :metadata="activeDemo" />
        </div>
      </template>
    </UModal>
  </div>

  <UAlert v-else-if="error" color="error" title="Could not load component" :description="error || undefined" />
  <div v-else class="space-y-3"><USkeleton class="h-8 w-56" /><USkeleton class="h-64 w-full" /></div>
</template>
