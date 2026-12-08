<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "overlay": false,
  "title": "Modal without overlay"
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
