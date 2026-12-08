<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "loadingIcon": "i-lucide-loader"
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
