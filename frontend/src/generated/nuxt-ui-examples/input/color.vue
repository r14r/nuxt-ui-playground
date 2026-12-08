<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "highlight": true,
  "placeholder": "Search..."
})
</script>

<template>
  <UInput v-bind="demoProps" />
</template>
