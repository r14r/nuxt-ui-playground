<script setup lang="ts">
import { computed, defineAsyncComponent, onErrorCaptured, ref, watch } from 'vue'
import type { ComponentDemo } from '../types'

const props = defineProps<{ slug: string; demo: string; metadata?: ComponentDemo }>()
const modules = import.meta.glob('../generated/nuxt-ui-examples/**/*.vue')
const moduleKey = computed(() => `../generated/nuxt-ui-examples/${props.slug}/${props.demo}.vue`)
const loader = computed(() => modules[moduleKey.value])
const component = computed(() => loader.value ? defineAsyncComponent(loader.value as any) : null)
const error = ref('')
const values = ref<Record<string, any>>({})
watch(() => [props.slug, props.demo, props.metadata], () => {
  error.value = ''
  values.value = { ...props.metadata?.example_props }
  for (const option of props.metadata?.example_options || []) {
    if (option.name && option.default !== undefined) values.value[option.alias || option.name] = option.default
  }
}, { immediate: true })
onErrorCaptured((err) => { error.value = err instanceof Error ? err.message : String(err); return false })
</script>

<template>
  <UAlert v-if="error" color="error" title="Example runtime error" :description="error || undefined" />
  <template v-else-if="component">
    <div v-if="metadata?.example_options?.length" class="flex flex-wrap gap-3 mb-4">
      <UFormField v-for="option in metadata.example_options.filter(option => option.name && option.items?.length)" :key="option.name" :label="option.label || option.name">
        <USelect v-model="values[option.alias || option.name]" :items="option.items as any[]" :multiple="option.multiple" />
      </UFormField>
    </div>
    <Suspense>
      <component :is="component" :key="moduleKey" v-bind="values" />
      <template #fallback><USkeleton class="h-20 w-full" /></template>
    </Suspense>
  </template>
  <UAlert v-else color="warning" variant="subtle" title="Example source not available" description="Run just sync-demos to refresh the pinned documentation snapshot." />
</template>
