<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "label": "Badge"
})
</script>

<template>
  <UBadge v-bind="demoProps" />
</template>
