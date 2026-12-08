<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "actions": [{"label":"Approve"},{"label":"Deny","color":"neutral","variant":"soft"}],
  "text": "Run terminal command",
  "variant": "card",
  "icon": "i-lucide-terminal",
  "class": "w-60"
})
</script>

<template>
  <UChatTool v-bind="demoProps">
    $ pnpm run lint
  </UChatTool>
</template>
