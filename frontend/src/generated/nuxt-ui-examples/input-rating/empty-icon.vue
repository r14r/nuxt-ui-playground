<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "emptyIcon": "i-lucide-circle",
  "icon": "i-lucide-circle-check",
  "defaultValue": 3
})
</script>

<template>
  <UInputRating v-bind="demoProps" />
</template>
