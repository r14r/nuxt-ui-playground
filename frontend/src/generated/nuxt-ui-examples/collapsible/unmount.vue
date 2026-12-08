<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "unmountOnHide": false,
  "class": "flex flex-col gap-2 w-48"
})
</script>

<template>
  <UCollapsible v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" trailing-icon="i-lucide-chevron-down" block />
    <template #content>
      <Placeholder class="h-48" />
    </template>
  </UCollapsible>
</template>
