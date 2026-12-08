<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "title": "Trusted and supported by our amazing community",
  "description": "We've built a strong, lasting partnership. Their trust is our driving force, propelling us towards shared success."
})
</script>

<template>
  <UPageCTA v-bind="demoProps" />
</template>
