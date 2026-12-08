<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "range": true,
  "separatorIcon": "i-lucide-arrow-right"
})
</script>

<template>
  <UInputDate v-bind="demoProps" />
</template>
