<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "defaultValue": true,
  "label": "Check me"
})
</script>

<template>
  <UCheckbox v-bind="demoProps" />
</template>
