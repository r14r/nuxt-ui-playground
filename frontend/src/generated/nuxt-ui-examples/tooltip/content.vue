<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "content": {"align":"center","side":"bottom","sideOffset":8},
  "text": "Open on GitHub"
})
</script>

<template>
  <UTooltip v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
  </UTooltip>
</template>
