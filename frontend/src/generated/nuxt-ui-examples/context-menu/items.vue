<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "items": [{"- label":"Appearance","children":[{"label":"System","icon":"i-lucide-monitor"},{"label":"Light","icon":"i-lucide-sun"},{"label":"Dark","icon":"i-lucide-moon"}]},{"- label":"Show Sidebar","kbds":["meta","s"]},{"- label":"Refresh the Page"}],
  "ui": {"content":"w-48"}
})
</script>

<template>
  <UContextMenu v-bind="demoProps">
    <div class="flex items-center justify-center rounded-md border border-dashed border-accented text-sm aspect-video w-72">
  Right click here
  </div>
  </UContextMenu>
</template>
