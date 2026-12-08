<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "trailingIcon": "i-lucide-arrow-right",
  "size": "md"
})
</script>

<template>
  <UBadge v-bind="demoProps">
    Badge
  </UBadge>
</template>
