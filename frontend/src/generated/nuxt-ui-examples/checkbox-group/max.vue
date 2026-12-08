<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "max": 2,
  "defaultValue": ["System","Light"],
  "items": ["System","Light","Dark"]
})
</script>

<template>
  <UCheckboxGroup v-bind="demoProps" />
</template>
