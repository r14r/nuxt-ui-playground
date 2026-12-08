<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "variant": "subtle",
  "title": "Heads up!",
  "description": "You can change the primary color in your app config.",
  "icon": "i-lucide-terminal"
})
</script>

<template>
  <UAlert v-bind="demoProps" />
</template>
