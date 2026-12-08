<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "size": "xl",
  "items": [{"label":"Profile","icon":"i-lucide-user"},{"label":"Billing","icon":"i-lucide-credit-card"},{"label":"Settings","icon":"i-lucide-cog"}],
  "content": {"align":"start"},
  "ui": {"content":"w-48"}
})
</script>

<template>
  <UDropdownMenu v-bind="demoProps">
    <UButton size="xl" label="Open" icon="i-lucide-menu" color="neutral" variant="outline" />
  </UDropdownMenu>
</template>
