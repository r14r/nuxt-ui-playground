<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-file",
  "title": "No projects found",
  "description": "It looks like you haven't added any projects. Create one to get started.",
  "actions": [{"icon":"i-lucide-plus","label":"Create new"},{"icon":"i-lucide-refresh-cw","label":"Refresh","color":"neutral","variant":"subtle"}]
})
</script>

<template>
  <UEmpty v-bind="demoProps" />
</template>
