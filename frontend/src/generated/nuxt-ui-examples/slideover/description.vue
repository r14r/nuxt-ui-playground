<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Slideover with description",
  "description": "Lorem ipsum dolor sit amet, consectetur adipiscing elit."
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
