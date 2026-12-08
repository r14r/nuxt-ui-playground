<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-search",
  "size": "md",
  "variant": "outline",
  "placeholder": "Search..."
})
</script>

<template>
  <UInput v-bind="demoProps" />
</template>
