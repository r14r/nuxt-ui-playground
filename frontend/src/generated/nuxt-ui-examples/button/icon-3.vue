<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-search",
  "size": "md",
  "color": "primary",
  "variant": "solid"
})
</script>

<template>
  <UButton v-bind="demoProps" />
</template>
