<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Trusted and supported by our amazing community"
})
</script>

<template>
  <UPageCTA v-bind="demoProps" />
</template>
