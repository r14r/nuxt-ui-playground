<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "activeColor": "neutral",
  "defaultValue": true,
  "label": "Bold"
})
</script>

<template>
  <UToggle v-bind="demoProps" />
</template>
