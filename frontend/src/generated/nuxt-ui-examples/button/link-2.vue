<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "active": true,
  "color": "neutral",
  "variant": "outline",
  "activeColor": "primary",
  "activeVariant": "solid"
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
