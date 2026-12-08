<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "disabled": true,
  "defaultValue": "System",
  "items": ["System","Light","Dark"]
})
</script>

<template>
  <URadioGroup v-bind="demoProps" />
</template>
