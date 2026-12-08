<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "class": "font-bold rounded-full"
})
</script>

<template>
  <UBadge v-bind="demoProps">
    Badge
  </UBadge>
</template>
