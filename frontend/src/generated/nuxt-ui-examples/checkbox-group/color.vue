<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "defaultValue": ["System"],
  "items": ["System","Light","Dark"]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" />
</template>
