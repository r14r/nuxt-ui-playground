<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "overlay": false,
  "title": "Slideover without overlay"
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
