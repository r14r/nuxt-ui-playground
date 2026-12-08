<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "side": "right",
  "inset": true,
  "title": "Slideover with inset"
})
</script>

<template>
  <USlideover v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
    <template #body>
      <Placeholder class="min-w-96 min-h-96 size-full" />
    </template>
  </USlideover>
</template>
