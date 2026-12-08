<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "uncheckedIcon": "i-lucide-x",
  "checkedIcon": "i-lucide-check",
  "defaultValue": true,
  "label": "Check me"
})
</script>

<template>
  <USwitch v-bind="demoProps" />
</template>
