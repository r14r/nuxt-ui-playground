<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Heads up!",
  "description": "You can change the primary color in your app config.",
  "color": "neutral",
  "variant": "outline",
  "close": {"color":"primary","variant":"outline","class":"rounded-full"}
})
</script>

<template>
  <UAlert v-bind="demoProps" />
</template>
