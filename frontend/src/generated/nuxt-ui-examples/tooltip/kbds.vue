<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "text": "Open on GitHub",
  "kbds": ["meta","G"]
})
</script>

<template>
  <UTooltip v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
  </UTooltip>
</template>
