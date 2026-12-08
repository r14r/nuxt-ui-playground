<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "chevronIcon": "i-lucide-arrow-down",
  "text": "Searched components",
  "class": "w-60"
})
</script>

<template>
  <UChatTool v-bind="demoProps">
    Tool output content
  </UChatTool>
</template>
