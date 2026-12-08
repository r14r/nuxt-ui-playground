<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "highlight": true
})
</script>

<template>
  <UInputTime v-bind="demoProps" />
</template>
