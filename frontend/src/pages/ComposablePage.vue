<script setup lang="ts">
import { computed, defineAsyncComponent } from 'vue'
import { useRoute } from 'vue-router'
import catalog from '../composable-catalog.json'
const route = useRoute()
const item = computed(() => catalog.find(x => x.slug === route.params.slug))
const modules = import.meta.glob('../composable-demos/*.vue')
const source = import.meta.glob('../composable-demos/*.vue', { query: '?raw', import: 'default', eager: true }) as Record<string, string>
const demos = computed(() => Object.keys(modules).filter(path => path.split('/').pop()?.startsWith(item.value?.slug + '-')).map(path => ({
  path, title: path.split('/').pop()!.replace(item.value!.slug + '-', '').replace('.vue','').replaceAll('-', ' '), component: defineAsyncComponent(modules[path] as any)
})))
</script>
<template>
  <div v-if="item" class="space-y-6">
    <UPageHeader :title="item.name" :description="item.description" />
    <UButton :to="`https://ui.nuxt.com/docs/composables/${item.slug}`" target="_blank" icon="i-lucide-book-open" variant="outline">Official documentation</UButton>
    <UCard v-for="demo in demos" :key="demo.path">
      <template #header><span class="capitalize font-semibold">{{ demo.title }}</span></template>
      <Suspense><component :is="demo.component" /><template #fallback><USkeleton class="h-20" /></template></Suspense>
      <template #footer><details><summary>Example source</summary><pre class="overflow-x-auto p-3 text-xs"><code>{{ source[demo.path] }}</code></pre></details></template>
    </UCard>
  </div>
  <UAlert v-else title="Composable not found" color="error" />
</template>
