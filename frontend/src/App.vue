<script setup lang="ts">
import { computed, onMounted, reactive, ref } from 'vue'
import { useRoute } from 'vue-router'
import { getApps, getCatalog, getRuntimeConfig } from './api'
import type { ComponentMeta, DemoAppMeta } from './types'
import composables from './composable-catalog.json'
import ThemeSwitcher from './components/ThemeSwitcher.vue'
import { useAppTheme } from './composables/useAppTheme'

const route = useRoute()
const catalog = ref<ComponentMeta[]>([])
const apps = ref<DemoAppMeta[]>([])
const search = ref('')
const componentsOpen = ref(true)
const composablesOpen = ref(false)
const componentGroupsOpen = reactive<Record<string, boolean>>({})
const appsOpen = ref(true)
const aiOpen = ref(true)
const aiUiOpen = ref(true)
const appTitle = ref('Nuxt Lab')
const apiDocsUrl = ref('#')
const serviceUrls = ref({ ollama: '#', openwebui: '#', librechat: '#' })

useAppTheme()

onMounted(async () => {
  const [componentResponse, appResponse, runtime] = await Promise.all([getCatalog(), getApps(), getRuntimeConfig()])
  catalog.value = componentResponse.items
  apps.value = appResponse.items
  appTitle.value = runtime.title
  apiDocsUrl.value = runtime.api_docs_url
  serviceUrls.value = runtime.services
})

const groupedComponents = computed(() => {
  const q = search.value.trim().toLowerCase()
  const filtered = catalog.value.filter(item =>
    !q || item.name.toLowerCase().includes(q) || item.category.toLowerCase().includes(q)
  )
  return filtered.reduce<Record<string, ComponentMeta[]>>((acc, item) => {
    ;(acc[item.category] ||= []).push(item)
    return acc
  }, {})
})

function isComponentGroupOpen(category: string, items: ComponentMeta[]) {
  if (search.value.trim()) return true
  if (items.some(item => route.path === `/components/${item.slug}`)) return true
  return componentGroupsOpen[category] ?? false
}

function toggleComponentGroup(category: string, items: ComponentMeta[]) {
  componentGroupsOpen[category] = !isComponentGroupOpen(category, items)
}

const filteredApps = computed(() => {
  const q = search.value.trim().toLowerCase()
  return apps.value.filter(item =>
    !q || item.name.toLowerCase().includes(q) || item.description.toLowerCase().includes(q)
  )
})
</script>

<template>
  <UApp>
    <div class="min-h-screen bg-default text-default">
      <header class="sticky top-0 z-50 border-b border-default bg-default/90 backdrop-blur">
        <div class="flex h-16 items-center gap-3 px-4 lg:px-5">
          <RouterLink to="/" class="flex items-center gap-2 font-semibold">
            <UIcon name="i-lucide-panels-top-left" class="size-5 text-primary" />
            <span class="hidden sm:inline">{{ appTitle }}</span>
          </RouterLink>
          <UBadge color="primary" variant="soft">FastAPI</UBadge>
          <div class="ml-auto flex items-center gap-2">
            <ThemeSwitcher />
            <UColorModeButton />
            <a :href="apiDocsUrl" target="_blank" rel="noreferrer">
              <UButton color="neutral" variant="outline" icon="i-lucide-braces" label="API Docs" class="hidden md:inline-flex" />
            </a>
          </div>
        </div>
      </header>

      <div class="grid min-h-[calc(100vh-4rem)] grid-cols-1 lg:grid-cols-[320px_minmax(0,1fr)]">
        <aside class="border-r border-default bg-elevated/20 p-3 lg:sticky lg:top-16 lg:h-[calc(100vh-4rem)] lg:overflow-y-auto">
          <UInput v-model="search" icon="i-lucide-search" placeholder="Search navigation..." class="mb-3 w-full" />

          <nav class="space-y-2">
            <RouterLink to="/" class="nav-item" :class="{ 'nav-item-active': route.path === '/' }">
              <UIcon name="i-lucide-house" class="size-4" />
              <span>Overview</span>
            </RouterLink>

            <section class="nav-section">
              <button type="button" class="nav-section-button" @click="componentsOpen = !componentsOpen">
                <span class="flex items-center gap-2">
                  <UIcon name="i-lucide-blocks" class="size-4" />
                  <span>Components</span>
                  <UBadge color="neutral" variant="soft" size="sm">{{ catalog.length }}</UBadge>
                </span>
                <UIcon :name="componentsOpen ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" class="size-4" />
              </button>

              <div v-if="componentsOpen" class="mt-1 space-y-0.5 pl-2">
                <div v-for="(items, category) in groupedComponents" :key="category">
                  <button
                    type="button"
                    class="nav-item nav-item-child w-full font-medium"
                    :class="{ 'nav-item-active': items.some(item => route.path === `/components/${item.slug}`) }"
                    @click="toggleComponentGroup(category, items)"
                  >
                    <UIcon name="i-lucide-folder" class="size-4 shrink-0" />
                    <span class="uppercase tracking-wide">{{ category }}</span>
                    <UBadge color="neutral" variant="soft" size="sm" class="ml-auto">{{ items.length }}</UBadge>
                    <UIcon
                      :name="isComponentGroupOpen(category, items) ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'"
                      class="size-3 shrink-0"
                    />
                  </button>

                  <div v-if="isComponentGroupOpen(category, items)" class="space-y-0.5 pl-4">
                    <RouterLink
                      v-for="item in items"
                      :key="item.slug"
                      :to="`/components/${item.slug}`"
                      class="nav-item nav-item-child"
                      :class="{ 'nav-item-active': route.path === `/components/${item.slug}` }"
                    >
                      <span>{{ item.name }}</span>
                    </RouterLink>
                  </div>
                </div>
              </div>
            </section>

            <section class="nav-section">
              <button type="button" class="nav-section-button" :aria-expanded="composablesOpen" @click="composablesOpen = !composablesOpen">
                <span class="flex items-center gap-2"><UIcon name="i-lucide-code" class="size-4" />Composables <UBadge color="neutral" variant="soft">{{ composables.length }}</UBadge></span>
                <UIcon :name="composablesOpen ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" class="size-4" />
              </button>
              <div v-if="composablesOpen || route.path.startsWith('/composables/') || search" class="pl-4">
                <RouterLink v-for="entry in composables.filter(x => !search || x.name.toLowerCase().includes(search.toLowerCase()))" :key="entry.slug" :to="`/composables/${entry.slug}`" class="nav-item nav-item-child" :class="{ 'nav-item-active': route.path === `/composables/${entry.slug}` }">{{ entry.name }}</RouterLink>
              </div>
            </section>

            <section class="nav-section">
              <button type="button" class="nav-section-button" @click="aiOpen = !aiOpen">
                <span class="flex items-center gap-2">
                  <UIcon name="i-lucide-brain-circuit" class="size-4" />
                  <span>AI Services</span>
                </span>
                <UIcon :name="aiOpen ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" class="size-4" />
              </button>

              <div v-if="aiOpen" class="mt-1 space-y-0.5 pl-2">
                <RouterLink to="/ai/dashboard" class="nav-item nav-item-child" :class="{ 'nav-item-active': route.path === '/ai/dashboard' }">
                  <UIcon name="i-lucide-gauge" class="size-4 shrink-0" />
                  <span>Dashboard</span>
                </RouterLink>
                <RouterLink to="/ai/playground" class="nav-item nav-item-child" :class="{ 'nav-item-active': route.path === '/ai/playground' }">
                  <UIcon name="i-lucide-flask-conical" class="size-4 shrink-0" />
                  <span>Playground</span>
                </RouterLink>

                <RouterLink to="/ai/providers" class="nav-item nav-item-child" :class="{ 'nav-item-active': route.path === '/ai/providers' }">
                  <UIcon name="i-lucide-plug-zap" class="size-4 shrink-0" />
                  <span>Providers</span>
                </RouterLink>
                <RouterLink to="/ai/models" class="nav-item nav-item-child" :class="{ 'nav-item-active': route.path === '/ai/models' }">
                  <UIcon name="i-lucide-boxes" class="size-4 shrink-0" />
                  <span>Models</span>
                </RouterLink>

                <button type="button" class="nav-item nav-item-child w-full" @click="aiUiOpen = !aiUiOpen">
                  <UIcon name="i-lucide-panels-top-left" class="size-4 shrink-0" />
                  <span>UI</span>
                  <UIcon :name="aiUiOpen ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" class="ml-auto size-3" />
                </button>
                <div v-if="aiUiOpen" class="space-y-0.5 pl-4">
                  <a :href="serviceUrls.openwebui" target="_blank" rel="noreferrer" class="nav-item nav-item-child"><UIcon name="i-lucide-message-square-text" class="size-4 shrink-0" /><span>Open WebUI</span><UIcon name="i-lucide-external-link" class="ml-auto size-3" /></a>
                  <a :href="serviceUrls.librechat" target="_blank" rel="noreferrer" class="nav-item nav-item-child"><UIcon name="i-lucide-messages-square" class="size-4 shrink-0" /><span>LibreChat</span><UIcon name="i-lucide-external-link" class="ml-auto size-3" /></a>
                  <a :href="serviceUrls.ollama" target="_blank" rel="noreferrer" class="nav-item nav-item-child"><UIcon name="i-lucide-brain" class="size-4 shrink-0" /><span>Ollama API</span><UIcon name="i-lucide-external-link" class="ml-auto size-3" /></a>
                </div>
              </div>
            </section>

            <section class="nav-section">
              <button type="button" class="nav-section-button" @click="appsOpen = !appsOpen">
                <span class="flex items-center gap-2">
                  <UIcon name="i-lucide-layout-dashboard" class="size-4" />
                  <span>Apps</span>
                  <UBadge color="primary" variant="soft" size="sm">{{ apps.length }}</UBadge>
                </span>
                <UIcon :name="appsOpen ? 'i-lucide-chevron-down' : 'i-lucide-chevron-right'" class="size-4" />
              </button>

              <div v-if="appsOpen" class="mt-1 space-y-0.5 pl-2">
                <RouterLink
                  v-for="app in filteredApps"
                  :key="app.slug"
                  :to="`/apps/${app.slug}`"
                  class="nav-item nav-item-child"
                  :class="{ 'nav-item-active': route.path === `/apps/${app.slug}` }"
                >
                  <UIcon :name="app.icon" class="size-4 shrink-0" />
                  <span class="truncate">{{ app.name }}</span>
                </RouterLink>
              </div>
            </section>
          </nav>
        </aside>

        <main class="min-w-0 p-5 md:p-8">
          <RouterView />
        </main>
      </div>
    </div>
  </UApp>
</template>
