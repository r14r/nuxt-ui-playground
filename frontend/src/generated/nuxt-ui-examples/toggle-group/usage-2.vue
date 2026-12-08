<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": "left",
  "items": [{"value":"left","icon":"i-lucide-align-left","aria-label":"Align left"},{"value":"center","icon":"i-lucide-align-center","aria-label":"Align center"},{"value":"right","icon":"i-lucide-align-right","aria-label":"Align right"}]
})
</script>

<template>
  <UToggleGroup v-bind="demoProps" />
</template>
