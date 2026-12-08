<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "delayDuration": 0,
  "text": "Open on GitHub"
})
</script>

<template>
  <UTooltip v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
  </UTooltip>
</template>
