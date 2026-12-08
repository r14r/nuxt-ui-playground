<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "loadingIcon": "i-lucide-loader",
  "placeholder": "Search...",
  "rows": 1
})
</script>

<template>
  <UTextarea v-bind="demoProps" />
</template>
