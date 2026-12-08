<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"- label":"Benjamin","avatar":{"src":"https://github.com/benjamincanac.png","loading":"lazy"},"type":"label"},{"- label":"Profile","icon":"i-lucide-user"},{"- label":"Team","icon":"i-lucide-users","filter":{"placeholder":"Search members..."},"children":[{"- label":"benjamincanac","avatar":{"src":"https://github.com/benjamincanac.png","loading":"lazy"}}]},{"- label":"GitHub","icon":"i-simple-icons-github","to":"https://github.com/nuxt/ui","target":"_blank"},{"- label":"Logout","icon":"i-lucide-log-out","color":"error","kbds":["shift","meta","q"]}]
})
</script>

<template>
  <UDropdownMenu v-bind="demoProps">
    <UButton icon="i-lucide-menu" color="neutral" variant="outline" />
  </UDropdownMenu>
</template>
