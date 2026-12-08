<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Drawer with close button",
  "close": {"color":"primary","variant":"outline","class":"rounded-full"}
})
</script>

<template>
  <UDrawer v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" trailing-icon="i-lucide-chevron-up" />
    <template #body>
      <Placeholder class="h-48" />
    </template>
  </UDrawer>
</template>
