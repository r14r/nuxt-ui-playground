<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "standalone": true,
  "inset": true
})
</script>

<template>
  <UChip v-bind="demoProps" />
</template>
