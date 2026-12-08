<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "icon": "i-lucide-clock"
})
</script>

<template>
  <UInputTime v-bind="demoProps" />
</template>
