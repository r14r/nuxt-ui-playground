<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Modal with close button",
  "close": {"color":"primary","variant":"outline","class":"rounded-full"}
})
</script>

<template>
  <UModal v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
    <template #body>
      <Placeholder class="h-48" />
    </template>
  </UModal>
</template>
