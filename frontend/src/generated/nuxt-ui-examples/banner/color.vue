<script setup lang="ts">
// @ts-nocheck

import { reactive } from 'vue'
const demoProps = reactive({
  "color": "neutral",
  "icon": "i-lucide-info",
  "title": "This is a banner with an icon."
})
</script>

<template>
  <UBanner v-bind="demoProps" />
</template>
