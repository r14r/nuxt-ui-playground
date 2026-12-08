<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "text": "Thinking...",
  "spread": 5
})
</script>

<template>
  <UChatShimmer v-bind="demoProps" />
</template>
