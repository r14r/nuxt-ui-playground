<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": {"label":"Backlog","icon":"i-lucide-circle-help"},
  "searchInput": {"placeholder":"Filter...","icon":"i-lucide-search"},
  "items": [{"label":"Backlog","icon":"i-lucide-circle-help"},{"label":"Todo","icon":"i-lucide-circle-plus"},{"label":"In Progress","icon":"i-lucide-circle-arrow-up"},{"label":"Done","icon":"i-lucide-circle-check"}],
  "class": "w-48"
})
</script>

<template>
  <USelectMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
