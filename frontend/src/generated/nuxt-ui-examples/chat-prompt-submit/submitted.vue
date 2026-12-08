<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "submittedColor": "neutral",
  "submittedVariant": "subtle",
  "submittedIcon": "i-lucide-square",
  "status": "submitted"
})
</script>

<template>
  <UChatPromptSubmit v-bind="demoProps" />
</template>
