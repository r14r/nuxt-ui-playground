<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": ["Backlog","Todo"],
  "multiple": true,
  "deleteIcon": "i-lucide-trash",
  "items": ["Backlog","Todo","In Progress","Done"]
})
</script>

<template>
  <UInputMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
