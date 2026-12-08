<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "text": "Thinking...",
  "duration": 4
})
</script>

<template>
  <UChatShimmer v-bind="demoProps" />
</template>
