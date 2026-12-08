<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "filter": {"icon":"i-lucide-search"},
  "items": [{"label":"Profile","icon":"i-lucide-user"},{"label":"Billing","icon":"i-lucide-credit-card"},{"label":"Settings","icon":"i-lucide-cog"},{"label":"Team","icon":"i-lucide-users"},{"label":"Invite users","icon":"i-lucide-user-plus"},{"label":"New team","icon":"i-lucide-plus"}],
  "content": {"align":"start"},
  "ui": {"content":"w-48"}
})
</script>

<template>
  <UDropdownMenu v-bind="demoProps">
    <UButton label="Open" icon="i-lucide-menu" color="neutral" variant="outline" />
  </UDropdownMenu>
</template>
