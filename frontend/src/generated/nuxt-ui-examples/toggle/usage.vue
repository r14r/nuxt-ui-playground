<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": true,
  "icon": "i-lucide-bold",
  "aria-label": "Toggle bold"
})
</script>

<template>
  <UToggle v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
