<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"label":"Backlog","icon":"i-lucide-circle-help","value":"backlog"},{"label":"Todo","icon":"i-lucide-circle-plus","value":"todo"},{"label":"In Progress","icon":"i-lucide-circle-arrow-up","value":"in_progress"},{"label":"Done","icon":"i-lucide-circle-check","value":"done"}],
  "class": "w-full"
})
</script>

<template>
  <UListbox v-bind="demoProps" />
</template>
