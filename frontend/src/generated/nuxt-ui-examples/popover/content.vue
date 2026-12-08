<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "content": {"align":"center","side":"bottom","sideOffset":8}
})
</script>

<template>
  <UPopover v-bind="demoProps">
    <UButton label="Open" color="neutral" variant="subtle" />
    <template #content>
      <Placeholder class="size-48 m-4 inline-flex" />
    </template>
  </UPopover>
</template>
