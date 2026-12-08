<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "errorColor": "error",
  "errorVariant": "soft",
  "errorIcon": "i-lucide-rotate-ccw",
  "status": "error"
})
</script>

<template>
  <UChatPromptSubmit v-bind="demoProps" />
</template>
