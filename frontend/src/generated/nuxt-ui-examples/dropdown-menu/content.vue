<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"label":"Profile","icon":"i-lucide-user"},{"label":"Billing","icon":"i-lucide-credit-card"},{"label":"Settings","icon":"i-lucide-cog"}],
  "content": {"align":"start","side":"bottom","sideOffset":8},
  "ui": {"content":"w-48"}
})
</script>

<template>
  <UDropdownMenu v-bind="demoProps">
    <UButton label="Open" icon="i-lucide-menu" color="neutral" variant="outline" />
  </UDropdownMenu>
</template>
