<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "streamingColor": "neutral",
  "streamingVariant": "subtle",
  "streamingIcon": "i-lucide-square",
  "status": "streaming"
})
</script>

<template>
  <UChatPromptSubmit v-bind="demoProps" />
</template>
