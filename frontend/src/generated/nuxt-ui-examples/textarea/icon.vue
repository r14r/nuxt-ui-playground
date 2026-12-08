<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-search",
  "size": "md",
  "variant": "outline",
  "placeholder": "Search...",
  "rows": 1
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
