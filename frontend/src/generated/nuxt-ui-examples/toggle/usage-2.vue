<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "defaultValue": true,
  "icon": "i-lucide-bold",
  "aria-label": "Toggle bold"
})
</script>

<template>
  <UToggle v-bind="demoProps" />
</template>
