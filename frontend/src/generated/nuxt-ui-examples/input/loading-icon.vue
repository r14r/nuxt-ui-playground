<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "loadingIcon": "i-lucide-loader",
  "placeholder": "Search..."
})
</script>

<template>
  <UInput v-bind="demoProps" />
</template>
