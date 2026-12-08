<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "legend": "Theme",
  "defaultValue": "System",
  "items": ["System","Light","Dark"]
})
</script>

<template>
  <URadioGroup v-bind="demoProps" />
</template>
