<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "indicator": "hidden",
  "variant": "card",
  "icon": "i-lucide-heart",
  "defaultValue": true,
  "label": "Check me"
})
</script>

<template>
  <UCheckbox v-bind="demoProps" />
</template>
