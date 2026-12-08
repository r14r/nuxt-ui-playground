<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "shouldScaleBackground": true,
  "setBackgroundColorOnScale": true
})
</script>

<template>
  <UDrawer v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" trailing-icon="i-lucide-chevron-up" />
    <template #content>
      <Placeholder class="h-48 m-4" />
    </template>
  </UDrawer>
</template>
