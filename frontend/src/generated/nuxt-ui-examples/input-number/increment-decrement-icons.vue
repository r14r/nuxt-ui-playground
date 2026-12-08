<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "modelValue": 5,
  "incrementIcon": "i-lucide-arrow-right",
  "decrementIcon": "i-lucide-arrow-left"
})
</script>

<template>
  <UInputNumber v-bind="demoProps" @update:model-value="demoProps.modelValue = $event" />
</template>
