<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "streaming": true,
  "text": "Searching components...",
  "class": "w-60"
})
</script>

<template>
  <UChatTool v-bind="demoProps" />
</template>
