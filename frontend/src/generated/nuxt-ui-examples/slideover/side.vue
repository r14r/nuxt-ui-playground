<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "side": "left",
  "title": "Slideover with side"
})
</script>

<template>
  <USlideover v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
    <template #body>
      <Placeholder class="h-full min-h-48" />
    </template>
  </USlideover>
</template>
