<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "variant": "outline"
})
</script>

<template>
  <UButton v-bind="demoProps">
    Button
  </UButton>
</template>
