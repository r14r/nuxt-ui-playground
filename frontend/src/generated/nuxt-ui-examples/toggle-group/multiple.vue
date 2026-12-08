<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "type": "multiple",
  "defaultValue": ["bold","italic"],
  "items": [{"value":"bold","icon":"i-lucide-bold","aria-label":"Toggle bold"},{"value":"italic","icon":"i-lucide-italic","aria-label":"Toggle italic"},{"value":"underline","icon":"i-lucide-underline","aria-label":"Toggle underline"}]
})
</script>

<template>
  <UToggleGroup v-bind="demoProps" />
</template>
