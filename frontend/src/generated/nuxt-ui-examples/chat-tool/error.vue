<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "error": true,
  "text": "Failed to search components",
  "class": "w-60"
})
</script>

<template>
  <UChatTool v-bind="demoProps" />
</template>
