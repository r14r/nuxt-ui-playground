<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Slideover with close button",
  "close": {"color":"primary","variant":"outline","class":"rounded-full"}
})
</script>

<template>
  <USlideover v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
    <template #body>
      <Placeholder class="h-full" />
    </template>
  </USlideover>
</template>
