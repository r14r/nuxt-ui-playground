<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Backlog",
  "selectedIcon": "i-lucide-flame",
  "size": "md",
  "items": ["Backlog","Todo","In Progress","Done"]
})
</script>

<template>
  <UInputMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
