<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "highlight": true
})
</script>

<template>
  <UInputDate v-bind="demoProps" />
</template>
