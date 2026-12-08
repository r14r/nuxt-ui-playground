<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "loading": true,
  "loadingIcon": "i-lucide-loader",
  "defaultValue": true,
  "label": "Check me"
})
</script>

<template>
  <USwitch v-bind="demoProps" />
</template>
