<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "variant": "card",
  "text": "Searched components",
  "icon": "i-lucide-search",
  "chevron": "trailing",
  "class": "w-60"
})
</script>

<template>
  <UChatTool v-bind="demoProps">
    Tool output content
  </UChatTool>
</template>
