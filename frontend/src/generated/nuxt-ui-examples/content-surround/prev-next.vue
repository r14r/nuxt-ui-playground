<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "prevIcon": "i-lucide-chevron-left",
  "nextIcon": "i-lucide-chevron-right",
  "surround": null
})
</script>

<template>
  <UContentSurround v-bind="demoProps" />
</template>
