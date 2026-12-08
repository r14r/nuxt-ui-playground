<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": "Backlog",
  "loading": true,
  "loadingIcon": "i-lucide-loader",
  "items": ["Backlog","Todo","In Progress","Done"],
  "class": "w-48"
})
</script>

<template>
  <USelectMenu v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
