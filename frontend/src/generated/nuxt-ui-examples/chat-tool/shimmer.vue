<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "streaming": true,
  "text": "Searching components...",
  "shimmer": {"duration":2,"spread":2},
  "class": "w-60"
})
</script>

<template>
  <UChatTool v-bind="demoProps" />
</template>
