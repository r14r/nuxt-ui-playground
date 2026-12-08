<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Heads up!",
  "description": "You can change the primary color in your app config.",
  "color": "neutral",
  "variant": "outline",
  "orientation": "horizontal",
  "actions": [{"label":"Action 1"},{"label":"Action 2","color":"neutral","variant":"subtle"}]
})
</script>

<template>
  <UAlert v-bind="demoProps" />
</template>
