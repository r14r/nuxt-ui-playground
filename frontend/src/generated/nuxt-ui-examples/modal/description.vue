<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Modal with description",
  "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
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
